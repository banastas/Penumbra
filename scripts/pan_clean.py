"""Clean rerun of the pan scale check: shared fit, the usable-pair rule, and a run on made-up points. Usage: pan_clean.py sim
For each pair of neighboring frames and each trial focal length: best rotation plus ONE camera-movement number (a sideways shift in proportion to how far below the skyline a feature sits). Misfit is in pixels in the second frame.
A pair is usable if it has at least MINN two-way matches spanning at least SPAN px across the first frame and its best misfit is under LIMIT px rms. The answer is the joint best focal length over the usable pairs."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, pan_scale as ps
F0 = ps.F0; MINN, SPAN, LIMIT = 20, 1200, 2.5; RATIOS = np.arange(0.80, 1.3001, 0.005); KS = np.arange(-0.6, 0.601, 0.02)
def resid(F, a, ca, b, cb, dep, k):
    a2 = a.copy(); a2[:, 0] += k * dep; A = ps.dirs(a2, F, ca); B = ps.dirs(b, F, cb); R = ps.kabsch(A, B); v = A @ R; return np.stack([cb[0] + F * v[:, 0] / v[:, 2] - b[:, 0], cb[1] - F * v[:, 1] / v[:, 2] - b[:, 1]], 1)
def curve(pair):
    """Sum of squared misfit at each trial ratio, minimised over the movement number."""
    a, ca, b, cb, dep = pair; return np.array([min((resid(F0 * r, a, ca, b, cb, dep, k) ** 2).sum() for k in KS) for r in RATIOS])
def judge(pairs):
    """Returns per-pair rows and the joint estimate over usable pairs (None if no pair is usable)."""
    rows = []; tot = np.zeros(len(RATIOS)); n = 0
    for p in pairs:
        a = p[0]; c = curve(p) if len(a) >= 6 else None; row = {'n': len(a), 'span': float(np.ptp(a[:, 0])) if len(a) else 0.0}
        if c is not None: i = int(np.argmin(c)); row.update(best=float(RATIOS[i]), rms=float(math.sqrt(c[i] / len(a))), rms_100=float(math.sqrt(c[int(np.argmin(abs(RATIOS - 1.0)))] / len(a))), rms_116=float(math.sqrt(c[int(np.argmin(abs(RATIOS - 1.16)))] / len(a))))
        row['usable'] = bool(c is not None and row['n'] >= MINN and row['span'] >= SPAN and row['rms'] < LIMIT)
        if row['usable']: tot += c; n += len(a)
        rows.append(row)
    if n == 0: return rows, None
    i = int(np.argmin(tot)); return rows, {'ratio': float(RATIOS[i]), 'rms': float(math.sqrt(tot[i] / n)), 'rms_100': float(math.sqrt(tot[int(np.argmin(abs(RATIOS - 1.0)))] / n)), 'rms_116': float(math.sqrt(tot[int(np.argmin(abs(RATIOS - 1.16)))] / n)), 'n': n, 'pairs': int(sum(r['usable'] for r in rows))}
def boot(pairs, rows, rng, k=100):
    use = [p for p, r in zip(pairs, rows) if r['usable']]; out = []
    for _ in range(k):
        tot = np.zeros(len(RATIOS))
        for a, ca, b, cb, dep in use: i = rng.integers(0, len(a), len(a)); tot += curve((a[i], ca, b[i], cb, dep[i]))
        out.append(RATIOS[int(np.argmin(tot))])
    return [float(v) for v in np.percentile(out, [16, 50, 84])]
def simulate(rng, Ftrue, npts, noise, shift, near, relief):
    """Ten pairs at 30 deg steps. Features on ground with relief (fraction of distance), from `near` m to 2 km; only those within 100 px below the level horizon are kept, as in the real run."""
    yaws = np.radians(np.arange(11) * 30.0); c = (2112.0, 2330.0); cams = []
    for y in yaws:
        p = math.radians(rng.uniform(5, 12)); r = math.radians(rng.uniform(-3, 3)); Ry = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]]); Rx = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]]); Rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
        st = rng.uniform(-shift, shift, 2); cams.append((Ry @ Rx @ Rz, np.array([0.25 * math.sin(y) + st[0], 1.5, 0.25 * math.cos(y) + st[1]])))
    pairs = []
    for i in range(10):
        mid = (yaws[i] + yaws[i + 1]) / 2; PA, PB, DP = [], [], []; tries = 0
        while len(PA) < npts and tries < 20000:
            tries += 1; az = mid + math.radians(rng.uniform(-30, 30)); d = math.exp(rng.uniform(math.log(near), math.log(2000))); h = rng.uniform(-relief, relief) * d; dep = F0 * (1.5 - h) / d
            if not (10 < dep < 100): continue
            X = np.array([d * math.sin(az), h, d * math.cos(az)]); px = []
            for R, pos in (cams[i], cams[i + 1]):
                v = (X - pos) @ R
                if v[2] <= 0: break
                x = c[0] + Ftrue * v[0] / v[2]; y = c[1] - Ftrue * v[1] / v[2]
                if not (150 < x < 4250 and 100 < y < 4400): break
                px.append((x + rng.normal(0, noise), y + rng.normal(0, noise)))
            if len(px) == 2: PA.append(px[0]); PB.append(px[1]); DP.append(dep)
        pairs.append((np.array(PA), c, np.array(PB), c, np.array(DP)))
    return pairs
if __name__ == '__main__' and sys.argv[1] == 'sim':
    rng = np.random.default_rng(11); print('true ratio | step m | nearest m | relief | usable pairs (median of 12 runs) | recovered ratio: median (min to max) | runs with no usable pair')
    for ratio in (1.0, 1.16):
        for shift, near, relief in ((0.05, 60, 0.005), (0.15, 60, 0.01), (0.3, 30, 0.01), (0.3, 30, 0.03), (0.5, 20, 0.03)):
            res = []; up = []
            for _ in range(12):
                rows, j = judge(simulate(rng, F0 * ratio, 40, 1.0, shift, near, relief)); up.append(sum(r['usable'] for r in rows))
                if j: res.append(j['ratio'])
            print('%.2f | %.2f | %2d | %.3f | %d | %s | %d' % (ratio, shift, near, relief, np.median(up), ('%.3f (%.3f to %.3f)' % (np.median(res), min(res), max(res))) if res else 'none', 12 - len(res)), flush=True)
