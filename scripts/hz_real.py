"""Horizon audit, check B on the real pans: link frames by their matched features, put every skyline point in one set of directions, fit a cone. Usage: hz_real.py [focal ratio]
Reads results/panscale/matches.json + results/panscale/sky.json (Little West, 5956-5961) and results/panscale2/matches.json + results/panscale2/geo.json (beside the lander). Saves results/horizon/pans.json."""
import sys, json, math, os; sys.path.insert(0, 'scripts')
import numpy as np
from load import load, lin
import pan_scale as ps, hz
RATIO = float(sys.argv[1]) if len(sys.argv) > 1 and __name__ == '__main__' else 1.0; F = ps.F0 * RATIO; HALF = 5260 * 752.25 / 2020.8

def sky_points(Y, cx, cy, tol=40):
    """Ground/sky boundary per column, then a straight line by consensus; returns the points within tol px of the line, and the line."""
    y0 = max(int(cy - HALF) + 12, 0); pts = []; g = np.median(Y[int(cy):int(cy) + 800, int(cx) - 1500:int(cx) + 1500])
    for x in range(int(cx - HALF) + 40, int(cx + HALF) - 40, 8):
        col = Y[y0:int(cy) + 900, x - 2:x + 3].mean(1); sky = np.median(col[:60])
        if sky > 0.25 * g: continue
        thr = sky + 0.3 * (g - sky); run = np.convolve((col > thr).astype(float), np.ones(24) / 24, 'valid'); k = np.where(run > 0.9)[0]
        if len(k) and k[0] > 6: pts.append((x, y0 + k[0]))
    if len(pts) < 60: return None
    P = np.array(pts, float); rng = np.random.default_rng(1); best = (0, None)
    for _ in range(800):
        a, b = P[rng.choice(len(P), 2, replace=False)]
        if abs(a[0] - b[0]) < 300: continue
        m = (b[1] - a[1]) / (b[0] - a[0]); c = a[1] - m * a[0]; inl = np.abs(P[:, 1] - (m * P[:, 0] + c)) < 10
        if inl.sum() > best[0]: best = (inl.sum(), inl)
    if best[1] is None or best[0] < 0.4 * len(P): return None
    m, c = np.polyfit(P[best[1], 0], P[best[1], 1], 1); keep = np.abs(P[:, 1] - (m * P[:, 0] + c)) < tol
    return P[keep], float(m), float(c), int(best[0]), len(P)

def inputs():
    """Centres and matched pairs for the two pans."""
    s = json.load(open('results/panscale/sky.json')); cen1 = {int(k): (v['cx'], v['cy']) for k, v in s.items()}; pr1 = [{'fa': p['frames'][0], 'fb': p['frames'][1], 'a': p['a'], 'b': p['b']} for p in json.load(open('results/panscale/matches.json'))['pairs']]
    g = json.load(open('results/panscale2/geo.json')); cen2 = {int(k): (v['cx'], v['cy']) for k, v in g.items()}; pr2 = []; extra = 'results/horizon/extra_matches.json'
    src = json.load(open('results/panscale2/matches.json'))['pairs'] + (json.load(open(extra))['pairs'] if os.path.exists(extra) else [])
    for p in src:
        if p.get('skipped') or len(p.get('a', [])) < 15: continue
        fa = p['first']; fb = [n for n in p['frames'] if n != fa][0]
        if set(p['frames']) == {5905, 5906} and 'extra' not in p: continue          # the scale check's 5905-5906 link had a bad aim (36 px rms): not used
        pr2.append({'fa': fa, 'fb': fb, 'a': p['a'], 'b': p['b']})
    return (cen1, pr1, [5956, 5957, 5958, 5959, 5960, 5961], 'work/panbmp/%d.bmp'), (cen2, pr2, [5907, 5908, 5909, 5910, 5911, 5906, 5905, 5912, 5913, 5914], 'work/pan2bmp/%d.bmp')

KEEP = {}                                                          # the last run's directions, frame tags, rotations and fit, for other scripts
def link(PA, ca, PB, cb):
    """Rotation taking frame-a directions to frame-b directions, trimmed twice at 2.5 x the median misfit. Returns R, rms (deg), matches kept."""
    A = ps.dirs(PA, F, ca); B = ps.dirs(PB, F, cb); keep = np.ones(len(A), bool)
    for _ in range(3):
        R = ps.kabsch(A[keep], B[keep]); e = np.degrees(np.arccos(np.clip(((A @ R) * B).sum(1), -1, 1))); keep = e < 2.5 * max(np.median(e[keep]), 0.01)
    return R, float(np.sqrt((e[keep] ** 2).mean())), int(keep.sum())

def own_fit(m, c, cx, cy):
    """Roll and pitch of a frame from its own straight skyline (same convention as ps.skyline: pitch + = axis below the skyline)."""
    yc = m * cx + c; return math.degrees(math.atan(m)), math.degrees(math.atan((cy - yc) * math.cos(math.atan(m)) / F))

def skylines(frames, centre, bmp):
    sk = {}
    for n in frames:
        Y = lin(load(bmp % n)).mean(2); r = sky_points(Y, *centre[n])
        if r is None: print(n, 'no skyline', flush=True); continue
        sk[n] = r; print(n, 'skyline points %d (consensus %d of %d columns)' % (len(r[0]), r[3], r[4]), flush=True)
    return sk

def run(name, frames, centre, bmp, pairs, sk=None):
    print('==', name, 'focal ratio %.2f' % RATIO, flush=True)
    if sk is None: sk = skylines(frames, centre, bmp)
    R = {frames[0]: np.eye(3)}; todo = list(pairs); links = []
    while todo:                                                    # chain every frame to the first one
        prog = False
        for p in list(todo):
            a, b = p['fa'], p['fb']
            if (a in R) == (b in R):
                if a in R: todo.remove(p)
                continue
            Rab, rms, n = link(p['a'], centre[a], p['b'], centre[b]); links.append({'frames': [a, b], 'rms_deg': rms, 'kept': n, 'of': len(p['a'])}); print('link %d-%d: %d of %d matches kept, rms %.3f deg' % (a, b, n, len(p['a']), rms), flush=True)
            if b in R: R[a] = Rab @ R[b]
            else: R[b] = Rab.T @ R[a]
            todo.remove(p); prog = True
        if not prog: break
    use = [n for n in frames if n in R and n in sk]; S, tag = [], []
    for n in use: d = ps.dirs(sk[n][0], F, centre[n]) @ R[n]; S.append(d); tag += [n] * len(d)
    S = np.vstack(S); tag = np.array(tag); fit = hz.cone_fit(S); z0 = np.array([0, 0, 1.0]); yaw = {}
    for n in use: v = z0 @ R[n]; yaw[n] = math.degrees(math.atan2(v[0], v[2]))
    span = max(yaw.values()) - min(yaw.values())
    # block bootstrap: resample 10-degree stretches of skyline
    az = np.degrees(np.arctan2(S[:, 0], S[:, 2])); blk = np.floor(az / 10).astype(int); ids = np.unique(blk); rng = np.random.default_rng(5); bs = []
    for _ in range(400):
        pick = rng.choice(ids, len(ids)); idx = np.concatenate([np.where(blk == i)[0] for i in pick])
        if len(set(pick)) < 4: continue
        bs.append(hz.cone_fit(S[idx])['eps'])
    lo, hi = np.percentile(bs, [16, 84]); drop = {}
    for n in use:
        if len(use) > 3: drop[n] = hz.cone_fit(S[tag != n])['eps']
    print('frames used: %s, yaw span %.0f deg (plus the 46 deg frame width)' % (use, span)); print('RAISE %.2f deg (resampled %.2f to %.2f); rms from cone %.3f deg, from flat plane %.3f deg' % (fit['eps'], lo, hi, fit['rms_cone'], fit['rms_plane']))
    print('leaving one frame out:', {n: round(v, 2) for n, v in drop.items()}); per = {}
    for n in use:
        ro, po = own_fit(sk[n][1], sk[n][2], *centre[n]); res = {}
        for key in ('up', 'plane_up'):
            u = fit[key] @ R[n].T; res[key] = (math.degrees(math.atan(u[0] / u[1])), -math.degrees(math.asin(u[2])))
        e = np.degrees(np.arcsin(np.clip(S[tag == n] @ fit['plane_up'], -1, 1)))
        per[n] = {'yaw': yaw[n], 'own_roll': ro, 'own_pitch': po, 'cone_roll': res['up'][0], 'cone_level_pitch': res['up'][1], 'plane_roll': res['plane_up'][0], 'plane_pitch': res['plane_up'][1], 'skyline_above_plane_mean': float(e.mean()), 'skyline_above_plane_min': float(e.min()), 'skyline_above_plane_max': float(e.max())}
        print('%d yaw %+6.1f | own fit roll %+.2f pitch %.2f | pan plane roll %+.2f pitch %.2f (difference %+.2f, %+.2f) | cone level pitch %.2f | skyline above pan plane: mean %+.2f, %+.2f to %+.2f deg' % (n, yaw[n], ro, po, *res['plane_up'], res['plane_up'][0] - ro, res['plane_up'][1] - po, res['up'][1], e.mean(), e.min(), e.max()), flush=True)
    KEEP.update({'S': S, 'tag': tag, 'R': R, 'fit': fit, 'centre': centre})
    return {'frames': use, 'yaw_span': span, 'raise': fit['eps'], 'raise_lo': float(lo), 'raise_hi': float(hi), 'rms_cone': fit['rms_cone'], 'rms_plane': fit['rms_plane'], 'leave_one_out': drop, 'links': links, 'per_frame': per}

if __name__ == '__main__':
    out = {}; (c1, p1, f1, b1), (c2, p2, f2, b2) = inputs()
    out['little_west'] = run('Little West 5956-5961', f1, c1, b1, p1)
    out['lander'] = run('Beside the lander, from 5907', f2, c2, b2, p2)
    os.makedirs('results/horizon', exist_ok=True); json.dump(out, open('results/horizon/pans%s.json' % ('' if RATIO == 1.0 else '_%.2f' % RATIO), 'w'), indent=1, default=float)
