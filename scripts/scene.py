"""Scene size: does the sideways slide between pan frames keep shrinking toward the skyline (open ground), or stop shrinking (a backdrop at one distance)?
Usage: scene.py [trim]   -> results/scene/result.json (or results/scene/result_trim.json). 'trim' drops matches whose up-down misfit is over 2.5 x the pair's median (the slide model does not touch up-down).
Model per pair: a small rotation, plus a sideways slide k * max(depth - cut, 0), depth = px below frame a's skyline line. cut = 0 is open ground; cut = CAM * F / wall distance."""
import sys, json, math, os; sys.path.insert(0, 'scripts')
import numpy as np, pan_scale as ps, hz_real as hr
F = ps.F0; CAM = 1.4; CUTS = np.arange(0, 101, 2.0); TRIM = len(sys.argv) > 1 and sys.argv[1] == 'trim'; rng = np.random.default_rng(7)
wall = lambda cut: CAM * F / cut if cut > 0 else float('inf'); cut_of = lambda W: CAM * F / W

def proj(A, R, cb): v = A @ R; return np.stack([cb[0] + F * v[:, 0] / v[:, 2], cb[1] - F * v[:, 1] / v[:, 2]], 1)
def rotv(w):
    t = np.linalg.norm(w)
    if t < 1e-12: return np.eye(3)
    k = w / t; K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K

class Pair:
    def __init__(s, fa, fb, a, b, ca, cb, sky):
        s.fa, s.fb, s.a, s.b, s.ca, s.cb = fa, fb, np.array(a, float), np.array(b, float), ca, cb; s.dep = s.a[:, 1] - (sky['a'] + sky['b'] * s.a[:, 0]); s.prep()
    def prep(s):
        A = ps.dirs(s.a, F, s.ca); s.R = ps.kabsch(A, ps.dirs(s.b, F, s.cb)); s.p0 = proj(A, s.R, s.cb); s.r0 = (s.b - s.p0).ravel(); e = 1e-4
        s.J = np.stack([((proj(A, s.R @ rotv(np.eye(3)[i] * e), s.cb) - s.p0) / e).ravel() for i in range(3)], 1)
    def slide_col(s, cut):
        h = np.maximum(s.dep - cut, 0.0); a2 = s.a.copy(); a2[:, 0] += h; return (proj(ps.dirs(a2, F, s.ca), s.R, s.cb) - s.p0).ravel()
    def fit(s, cut, r=None, idx=None):
        """Least squares for 3 rotation terms + slide size. cut None = rotation only. Returns cost (sum of squares, px^2), k."""
        r = s.r0 if r is None else r; M = s.J if cut is None else np.column_stack([s.J, s.slide_col(cut)])
        if idx is not None: ii = np.concatenate([2 * idx, 2 * idx + 1]); M, r = M[ii], r[ii]
        x, *_ = np.linalg.lstsq(M, r, rcond=None); res = r - M @ x; return float(res @ res), (float(x[3]) if cut is not None else 0.0)
    def trim(s):
        r = s.r0.reshape(-1, 2); x, *_ = np.linalg.lstsq(s.J, s.r0, rcond=None); dy = np.abs((s.r0 - s.J @ x).reshape(-1, 2)[:, 1]); keep = dy < 2.5 * max(np.median(dy), 0.5); n = len(s.a)
        s.a, s.b, s.dep = s.a[keep], s.b[keep], s.dep[keep]; s.prep(); return n - int(keep.sum())

def load():
    sky1 = json.load(open('results/panscale/sky.json')); geo = json.load(open('results/panscale2/geo.json')); sky2 = {k: v['sky'] for k, v in geo.items()}; out = {}
    for name, (cen, pr, fr, bmp), sky in zip(('Little West', 'Beside the lander'), hr.inputs(), (sky1, sky2)):
        out[name] = [Pair(p['fa'], p['fb'], p['a'], p['b'], cen[p['fa']], cen[p['fb']], sky[str(p['fa'])]) for p in pr]
    return out

def scan(P, rs=None, idxs=None):
    """Total cost over pairs at each cut, plus rotation-only total. Returns costs[cut], cost_rot, k[pair][cut]."""
    C = np.zeros(len(CUTS)); K = np.zeros((len(P), len(CUTS))); c0 = 0.0
    for j, p in enumerate(P):
        r = None if rs is None else rs[j]; ix = None if idxs is None else idxs[j]; c0 += p.fit(None, r, ix)[0]
        for i, c in enumerate(CUTS): cc, K[j, i] = p.fit(c, r, ix); C[i] += cc
    return C, c0, K
def stats(C, c0): i = int(np.argmin(C)); return {'best_cut': float(CUTS[i]), 'slope_gain': c0 - C[0], 'kink_gain': C[0] - C[i]}       # slope_gain: what the open-ground slide buys over rotation alone; kink_gain: what a cutoff buys over open ground

def world(P, ks, cutW, sig):
    """Made-up residual vectors: the real match positions and rotations, slide ks[j] * max(depth - cutW, 0), noise sig[j] px per axis. cutW None = no slide at all."""
    return [(0 if cutW is None else ks[j] * p.slide_col(cutW)) + rng.normal(0, sig[j], len(p.r0)) for j, p in enumerate(P)]

if __name__ == '__main__':
    os.makedirs('results/scene', exist_ok=True); D = load(); out = {'trim': TRIM, 'pans': {}}; NS = 300
    for name, P in D.items():
        dropped = [p.trim() for p in P] if TRIM else [0] * len(P); C, c0, K = scan(P); st = stats(C, c0); n = sum(len(p.a) for p in P); o = {'pairs': [], 'matches': n, 'dropped': int(sum(dropped))}
        print('\n== %s%s: %d matches in %d pairs (%d dropped) ==' % (name, ' (trimmed)' if TRIM else '', n, len(P), sum(dropped)))
        print('pair | matches | depth below skyline px (min, median, max) | rms rotation only -> with open-ground slide (cut in misfit) | slide per px of depth k | camera movement cm')
        sig = []
        for j, p in enumerate(P):
            a, _ = p.fit(None); b, k = p.fit(0.0); m = 2 * len(p.a); sig.append(math.sqrt(b / max(m - 4, 1))); o['pairs'].append({'frames': [p.fa, p.fb], 'n': len(p.a), 'dep': [float(p.dep.min()), float(np.median(p.dep)), float(p.dep.max())], 'rms_rot': math.sqrt(a / m), 'rms_slide': math.sqrt(b / m), 'k': k, 'move_cm': k * CAM * 100})
            print('%d-%d | %d | %.0f, %.0f, %.0f | %.2f -> %.2f px (%.0f%%) | %+.3f | %+.0f' % (p.fa, p.fb, len(p.a), p.dep.min(), np.median(p.dep), p.dep.max(), math.sqrt(a / m), math.sqrt(b / m), 100 * (1 - math.sqrt(b / a)), k, k * CAM * 100))
        print('all pairs: best cutoff %.0f px (wall at %s m) | open-ground slide cuts the squared misfit by %.0f | a cutoff cuts it by a further %.1f' % (st['best_cut'], '%.0f' % wall(st['best_cut']) if st['best_cut'] else 'none', st['slope_gain'], st['kink_gain']))
        print('misfit by cutoff (px: wall m: total squared misfit):', ' '.join('%d:%s:%.0f' % (c, '%.0f' % wall(c) if c else 'inf', v) for c, v in zip(CUTS[::5], C[::5])))
        # resampled range of the best cutoff
        bc = []
        for _ in range(NS): idxs = [rng.integers(0, len(p.a), len(p.a)) for p in P]; Cb, c0b, _ = scan(P, None, idxs); bc.append(CUTS[int(np.argmin(Cb))])
        lo, hi = np.percentile(bc, [2.5, 97.5]); print('resampled best cutoff: median %.0f px, 95%% range %.0f to %.0f px (wall no nearer than %.0f m at the top of the range)' % (np.median(bc), lo, hi, wall(hi) if hi else float('inf')))
        # made-up scenes
        k0 = K[:, 0]; sims = {}
        for label, cw, ks in [('no slide at all', None, k0), ('open ground', 0.0, k0)] + [('wall at %d m' % W, cut_of(W), K[:, int(np.argmin(abs(CUTS - min(cut_of(W), CUTS[-1]))))]) for W in (60, 100, 150, 200, 400)]:
            S = [stats(*scan(P, world(P, ks, cw, sig))[:2]) for _ in range(NS)]; sims[label] = {'cut': cw, 'slope_gain': [s['slope_gain'] for s in S], 'kink_gain': [s['kink_gain'] for s in S], 'best_cut': [s['best_cut'] for s in S]}
        t_slope = float(np.percentile(sims['no slide at all']['slope_gain'], 95)); t_kink = float(np.percentile(sims['open ground']['kink_gain'], 95))
        print('thresholds from made-up scenes: slide present if gain > %.1f; cutoff present if further gain > %.1f' % (t_slope, t_kink))
        print('made-up scene | read as open ground (slide, no cutoff) | flagged: no slide | flagged: cutoff | median best cutoff px')
        for label, s in sims.items():
            sg, kg = np.array(s['slope_gain']), np.array(s['kink_gain']); op = (sg > t_slope) & (kg <= t_kink); s['read_open'] = float(op.mean()); s['flag'] = float(1 - op.mean())
            print('%-16s | %3.0f%% | %3.0f%% | %3.0f%% | %.0f' % (label, 100 * op.mean(), 100 * (sg <= t_slope).mean(), 100 * ((sg > t_slope) & (kg > t_kink)).mean(), np.median(s['best_cut'])))
        # is each wall distance ruled out by the real data? compare the real "gain of the best cutoff over this wall's cutoff" with made-up scenes that have that wall
        print('wall m | real: misfit at this wall minus best | 95% of made-up scenes with this wall stay under | ruled out?')
        ex = {}
        for W in (60, 100, 150, 200, 400):
            i = int(np.argmin(abs(CUTS - min(cut_of(W), CUTS[-1])))); real = C[i] - C.min(); T = []
            for _ in range(NS): Cs, _, _ = scan(P, world(P, K[:, i], cut_of(W), sig)); T.append(Cs[i] - Cs.min())
            th = float(np.percentile(T, 95)); ex[W] = {'real': float(real), 'threshold': th, 'ruled_out': bool(real > th)}; print('%d | %.1f | %.1f | %s' % (W, real, th, 'yes' if real > th else 'no'))
        real_read = 'open ground (slide, no cutoff)' if st['slope_gain'] > t_slope and st['kink_gain'] <= t_kink else ('no slide' if st['slope_gain'] <= t_slope else 'cutoff'); print('REAL reads as:', real_read)
        # plain look: sideways misfit after rotation only, in bins of depth
        print('plain look, sideways misfit (px) after rotation only, by depth below skyline:')
        for p in P:
            x, *_ = np.linalg.lstsq(p.J, p.r0, rcond=None); dx = (p.r0 - p.J @ x).reshape(-1, 2)[:, 0]; q = np.quantile(p.dep, [0, .25, .5, .75, 1]); print('  %d-%d' % (p.fa, p.fb), ' '.join('[%.0f-%.0f px: %+.1f]' % (q[i], q[i + 1], dx[(p.dep >= q[i]) & (p.dep <= q[i + 1])].mean()) for i in range(4)))
        o.update({'best_cut': st['best_cut'], 'slope_gain': st['slope_gain'], 'kink_gain': st['kink_gain'], 'costs': dict(zip(map(float, CUTS), map(float, C))), 'cost_rot': c0, 'boot': [float(np.median(bc)), float(lo), float(hi)], 't_slope': t_slope, 't_kink': t_kink, 'sims': {k: {'read_open': v['read_open'], 'median_best_cut': float(np.median(v['best_cut']))} for k, v in sims.items()}, 'ruled_out': ex, 'reads': real_read}); out['pans'][name] = o
    json.dump(out, open('results/scene/result_trim.json' if TRIM else 'results/scene/result.json', 'w'), indent=1, default=float)
