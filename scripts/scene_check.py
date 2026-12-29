"""Scene size, checks added after the first run (not pre-registered). Usage: scene_check.py  -> results/scene/checks.json
The first run pooled raw squared misfit, so two noisy pairs carried it, and its made-up scenes assumed bell-curve noise. Here each pair is weighed by its own noise, and the range comes from resampling.
1. Per pair: how much worse each wall distance fits than that pair's best, in units of the pair's own noise (dchi2; 3.84 = the usual 95% line for one number).
2. Pooled over pairs, per pan: the same, and the largest cutoff still inside the 95% line -> nearest wall allowed.
3. The same with matches trimmed on up-down misfit, with each pair left out in turn, and at other focal lengths (a wrong focal length also makes a sideways misfit that grows with depth)."""
import sys, json, math; sys.path.insert(0, 'scripts'); sys.argv = sys.argv[:1]
import numpy as np, pan_scale as ps, scene as sc
CUTS = sc.CUTS; rng = np.random.default_rng(11); SHOW = [0, 8, 16, 24, 32, 48, 64, 100]
def profile(p, idx=None):
    c = np.array([p.fit(x, None, idx)[0] for x in CUTS]); dof = 2 * (len(p.a) if idx is None else len(idx)) - 5; return dof * (c / c.min() - 1), c
def pooled(P, idxs=None): return sum(profile(p, None if idxs is None else idxs[j])[0] for j, p in enumerate(P))
def bound(d):
    """Largest cutoff whose pooled dchi2 (measured from the minimum) is under 3.84, and the best cutoff."""
    d = d - d.min(); ok = np.where(d < 3.84)[0]; return float(CUTS[ok.max()]), float(CUTS[int(np.argmin(d))])
def line(P, label):
    d = pooled(P); d0 = d - d.min(); hi, best = bound(d); boot = []
    for _ in range(300): idxs = [rng.integers(0, len(p.a), len(p.a)) for p in P]; boot.append(bound(pooled(P, idxs))[1])
    b95 = float(np.percentile(boot, 95)); w = lambda c: '%.0f m' % sc.wall(c) if c > 0 else 'no limit'
    print('%-34s | best %2.0f px | 95%% line at %2.0f px (wall no nearer than %s) | resampled best: 95%% under %2.0f px (%s) | dchi2 at 400/200/150/100 m: %s' % (label, best, hi, w(hi), b95, w(b95), ' / '.join('%.0f' % d0[int(np.argmin(abs(CUTS - sc.cut_of(W))))] for W in (400, 200, 150, 100))))
    return {'best': best, 'line95_px': hi, 'wall_min_m': sc.wall(hi) if hi > 0 else None, 'boot95_px': b95, 'dchi2': {W: float(d0[int(np.argmin(abs(CUTS - sc.cut_of(W))))]) for W in (400, 200, 150, 100)}}
out = {}
for ratio in (1.0, 0.97, 1.03, 1.08):
    sc.F = ps.F0 * ratio; D = sc.load(); print('\n######## focal length x %.2f ########' % ratio); out[ratio] = {}
    for name, P in D.items():
        o = {}; print('\n== %s ==' % name)
        if ratio == 1.0:
            print('pair | k at open ground | matches by depth: skyline edge (<12 px) / between / 48 px and deeper | dchi2 at cutoff px ' + ' '.join(map(str, SHOW)) + ' | pair alone: best, 95% line')
            for p in P:
                d, c = profile(p); k = p.fit(0.0)[1]; hi, best = bound(d); print('%d-%d | %+.3f | %d / %d / %d | %s | %.0f, %.0f' % (p.fa, p.fb, k, (p.dep < 12).sum(), ((p.dep >= 12) & (p.dep < 48)).sum(), (p.dep >= 48).sum(), ' '.join('%.0f' % (d - d.min())[int(np.argmin(abs(CUTS - s)))] for s in SHOW), best, hi))
        o['all'] = line(P, 'all pairs, all matches')
        if ratio == 1.0:
            for j in range(len(P)): o['without %d-%d' % (P[j].fa, P[j].fb)] = line(P[:j] + P[j + 1:], 'without %d-%d' % (P[j].fa, P[j].fb))
            good = [p for p in P if abs(p.fit(0.0)[1]) * sc.CAM <= 0.60]; o['plausible movement only'] = line(good, 'only pairs with movement <= 60 cm (%d)' % len(good))
        T = sc.load()[name]; n = sum(p.trim() for p in T); o['trimmed'] = line(T, 'trimmed on up-down misfit (-%d)' % n); print('   k per pair:', ' '.join('%d-%d %+.3f' % (p.fa, p.fb, p.fit(0.0)[1]) for p in P))
        out[ratio][name] = o
json.dump(out, open('results/scene/checks.json', 'w'), indent=1, default=float)
