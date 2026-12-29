"""Clean rerun, step 2: match features between neighboring frames automatically and solve. Usage: pan_clean_real.py  -> results/panscale2/matches.json, results/panscale2/result.json
The first frame of a pair is the one with a skyline (the earlier frame if both have one). Aim: each candidate is first looked for across the whole upper part of the other frame at quarter size;
the rotation most of those coarse matches agree on (within 40 px, so either 61.1 mm or 71 mm passes) centres a +-60 px full-size search, run twice. Kept: correlation >= 0.6 and a backward match within 1.5 px."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from load import load, lin
import pan_scale as ps, pan_clean as pc
G = json.load(open('results/panscale2/geo.json')); FR = sorted(int(k) for k in G); T, W = 20, 60
def blur(a, s):
    fy = np.fft.fftfreq(a.shape[0])[:, None]; fx = np.fft.fftfreq(a.shape[1])[None, :]; return np.real(np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * np.pi ** 2 * s ** 2 * (fx ** 2 + fy ** 2))))
img, small = {}, {}
for n in FR:
    g = np.log(np.maximum(lin(load('work/pan2bmp/%d.bmp' % n)).mean(2)[:3200], 1e-3)); img[n] = blur(g, 1.5) - blur(g, 8.0); q = blur(g, 3.0) - blur(g, 16.0); small[n] = q[::4, ::4]
def ncc_map(R, t):
    t = t - t.mean(); tn = math.sqrt((t * t).sum()); w = swv(R, t.shape); m = w.mean((2, 3)); return np.einsum('ijkl,kl->ij', w, t) / (np.sqrt(np.maximum((w * w).sum((2, 3)) - m * m * t.size, 1e-12)) * tn)
def find(A, B, pa, guess):
    ax, ay = int(round(pa[0])), int(round(pa[1])); gx, gy = int(round(guess[0])), int(round(guess[1]))
    if not (T < ax < A.shape[1] - T and T < ay < A.shape[0] - T and T + W < gx < B.shape[1] - T - W and T + W < gy < B.shape[0] - T - W): return None
    c = ncc_map(B[gy - W - T:gy + W + T + 1, gx - W - T:gx + W + T + 1], A[ay - T:ay + T + 1, ax - T:ax + T + 1]); i, j = np.unravel_index(np.argmax(c), c.shape)
    if not (0 < i < c.shape[0] - 1 and 0 < j < c.shape[1] - 1): return None
    def sub(l, m0, r): d = l - 2 * m0 + r; return 0.5 * (l - r) / d if d != 0 else 0.0
    return gx - W + j + sub(c[i, j - 1], c[i, j], c[i, j + 1]) + (pa[0] - ax), gy - W + i + sub(c[i - 1, j], c[i, j], c[i + 1, j]) + (pa[1] - ay), float(c[i, j])
def proj(p, R, ca, cb): v = ps.dirs([p], ps.F0, ca)[0] @ R; return (cb[0] + ps.F0 * v[0] / v[2], cb[1] - ps.F0 * v[1] / v[2]) if v[2] > 0.2 else None
out = {'pairs': []}; pairs = []; rng = np.random.default_rng(3)
for n in FR[:-1]:
    m = n + 1
    if m not in FR: continue
    a, b = (n, m) if G[str(n)]['sky'] else (m, n)
    if not G[str(a)]['sky']: print(n, '->', m, 'neither frame has a skyline: skipped'); out['pairs'].append({'frames': [n, m], 'skipped': 'no skyline'}); pairs.append(None); continue
    A, B = img[a], img[b]; ga, gb = G[str(a)], G[str(b)]; ca, cb = (ga['cx'], ga['cy']), (gb['cx'], gb['cy']); sa = ga['sky']
    e = blur(A * A, 6.0); cand = []
    for x in range(260, 4140, 6):
        ys = sa['a'] + sa['b'] * x
        for y in range(int(ys) + 10, int(ys) + 100, 6): cand.append((e[y, x], x, y))
    cand.sort(reverse=True); pick = []
    for s, x, y in cand:
        if all(abs(x - q[0]) > 45 or abs(y - q[1]) > 45 for q in pick): pick.append((x, y))
        if len(pick) >= 110: break
    # coarse aim at quarter size: search the whole upper part of B
    sA, sB = small[a], small[b]; top = max(int((gb['cy'] - 1958) / 4) + 2, 0); bot = int(((gb['sky']['a'] + 400) if gb['sky'] else (gb['cy'] - 1958 + 1700)) / 4); reg = sB[top:bot, 60:1040]; CA, CB = [], []
    for x, y in pick:
        qx, qy = x // 4, y // 4; c = ncc_map(reg, sA[qy - 6:qy + 7, qx - 6:qx + 7]); i, j = np.unravel_index(np.argmax(c), c.shape)
        if c[i, j] > 0.7: CA.append((x, y)); CB.append(((60 + j + 6) * 4 + x % 4, (top + i + 6) * 4 + y % 4))
    best = (0, None)
    if len(CA) >= 4:
        DA, DB = ps.dirs(CA, ps.F0, ca), ps.dirs(CB, ps.F0, cb); CBa = np.array(CB, float)
        for _ in range(400):
            idx = rng.choice(len(CA), 3, replace=False); R = ps.kabsch(DA[idx], DB[idx]); pr = [proj(p, R, ca, cb) for p in CA]; ok = np.array([q is not None and math.hypot(q[0] - c2[0], q[1] - c2[1]) < 40 for q, c2 in zip(pr, CBa)])
            if ok.sum() > best[0]: best = (int(ok.sum()), ok)
    if best[0] < 6: print(n, '->', m, 'no automatic aim (coarse matches %d, agreeing %d): skipped' % (len(CA), best[0]), flush=True); out['pairs'].append({'frames': [n, m], 'skipped': 'no aim'}); pairs.append(None); continue
    R = ps.kabsch(DA[best[1]], DB[best[1]])
    for rnd in (1, 2):
        PA, PB, NC = [], [], []
        for p in pick:
            g = proj(p, R, ca, cb); f = find(A, B, p, g) if g else None
            if not f or f[2] < 0.6: continue
            r = find(B, A, f[:2], p)
            if not r or math.hypot(r[0] - p[0], r[1] - p[1]) > 1.5: continue
            PA.append([float(p[0]), float(p[1])]); PB.append([f[0], f[1]]); NC.append(f[2])
        if rnd == 1 and len(PA) >= 6: R = ps.kabsch(ps.dirs(PA, ps.F0, ca), ps.dirs(PB, ps.F0, cb))
    PAa = np.array(PA).reshape(-1, 2); dep = PAa[:, 1] - (sa['a'] + sa['b'] * PAa[:, 0]); yaw = math.degrees(math.atan2(R[2, 0], R[2, 2]))
    print(n, '->', m, '(first frame %d) coarse %d agreeing %d | two-way matches %d | turn about %.0f deg' % (a, len(CA), best[0], len(PA), abs(yaw)), flush=True)
    out['pairs'].append({'frames': [n, m], 'first': a, 'a': PA, 'b': PB, 'ca': ca, 'cb': cb, 'dep': dep.tolist(), 'ncc': NC}); pairs.append((PAa, ca, np.array(PB).reshape(-1, 2), cb, dep))
json.dump(out, open('results/panscale2/matches.json', 'w'))
real = [p for p in pairs if p is not None and len(p[0]) >= 1]; rows, joint = pc.judge(real); k = 0; res = {'pairs': [], 'joint': joint}
print('pair | matches | span px | best ratio | misfit at best / 1.00 / 1.16 (px rms) | usable')
for o, p in zip(out['pairs'], pairs):
    if p is None or len(p[0]) < 1: res['pairs'].append({'frames': o['frames'], 'skipped': o.get('skipped', 'no matches')}); print(o['frames'], 'skipped:', o.get('skipped', 'no matches')); continue
    r = rows[k]; k += 1; r['frames'] = o['frames']; res['pairs'].append(r); print(o['frames'], r['n'], '%.0f' % r['span'], ('%.3f | %.2f / %.2f / %.2f' % (r['best'], r['rms'], r['rms_100'], r['rms_116'])) if 'best' in r else '-', '| USABLE' if r['usable'] else '| no')
if joint: b = pc.boot(real, rows, np.random.default_rng(9)); res['boot'] = b; print('JOINT over %d usable pairs, %d matches: ratio %.3f = %.1f mm | misfit %.2f at best, %.2f at 1.00, %.2f at 1.16 | resampled 68%% range %.3f to %.3f' % (joint['pairs'], joint['n'], joint['ratio'], joint['ratio'] * 61.1, joint['rms'], joint['rms_100'], joint['rms_116'], b[0], b[2]))
else: print('NO USABLE PAIR')
json.dump(res, open('results/panscale2/result.json', 'w'), indent=1)
