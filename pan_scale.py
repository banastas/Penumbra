"""Scale check from overlapping pan frames. A camera that only rotates sees the same angle between two distant features in every frame, but only if the focal length used is right.
For a trial focal length F, turn matched points into directions, find the best rotation between each pair of frames (closed form), and total the leftover misfit. The F with the least misfit is the estimate.
Usage: pan_scale.py sim   (made-up points, to learn how sharp the method is)      pan_scale.py real   (reads pan/matches.json)"""
import sys, json, math; import numpy as np
F0 = 6.11 * 752.25                                     # 61.1 mm at 752.25 px per 10 mm in the 4400 x 4600 pan JPEGs
def dirs(P, F, c): P = np.asarray(P, float); v = np.stack([P[:, 0] - c[0], -(P[:, 1] - c[1]), np.full(len(P), F)], 1); return v / np.linalg.norm(v, axis=1)[:, None]
def kabsch(A, B):
    U, S, Vt = np.linalg.svd(A.T @ B); d = np.sign(np.linalg.det(U @ Vt)); R = U @ np.diag([1, 1, d]) @ Vt; return R          # A @ R ~ B
def misfit(F, pairs):
    """pairs: list of (ptsA, cA, ptsB, cB). Returns the sum of squared angular misfit (in px at F0) and the count."""
    s = 0.0; n = 0
    for PA, cA, PB, cB in pairs:
        A = dirs(PA, F, cA); B = dirs(PB, F, cB); R = kabsch(A, B); e = np.arccos(np.clip(((A @ R) * B).sum(1), -1, 1)) * F0; s += (e ** 2).sum(); n += len(e)
    return s, n
def best_F(pairs, lo=0.75, hi=1.35):
    fs = F0 * np.arange(lo, hi + 1e-9, 0.0025); c = np.array([misfit(f, pairs)[0] for f in fs]); i = int(np.argmin(c)); n = misfit(fs[i], pairs)[1]; dof = max(n * 2 - 3 * len(pairs) - 1, 1)
    return fs[i], math.sqrt(c[i] / max(n, 1)), fs, c
def boot(pairs, rng, k=200):
    out = []
    for _ in range(k):
        bp = []
        for PA, cA, PB, cB in pairs:
            idx = rng.integers(0, len(PA), len(PA))
            if len(set(idx)) < 3: idx = np.arange(len(PA))
            bp.append((np.asarray(PA)[idx], cA, np.asarray(PB)[idx], cB))
        out.append(best_F(bp)[0])
    return np.percentile(out, [16, 50, 84])
def simulate(rng, Ftrue, npts, noise, shift, near):
    """Six frames at the yaws of the real pan; features on the ground from `near` m out to 2 km; the camera swings on a 0.25 m arm and steps up to `shift` m between frames."""
    yaws = np.radians([0, 25, 56, 67, 86, 105]); c = (2112.0, 2330.0); cams = []
    for y in yaws:
        p = math.radians(rng.uniform(5, 12)); r = math.radians(rng.uniform(-3, 3)); Ry = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]]); Rx = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]]); Rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
        pos = np.array([0.25 * math.sin(y), 1.5, 0.25 * math.cos(y)]) + np.append(rng.uniform(-shift, shift, 2), 0)[[0, 2, 1]]; cams.append((Ry @ Rx @ Rz, pos))
    pairs = []
    for i in range(5):
        mid = (yaws[i] + yaws[i + 1]) / 2; PA, PB = [], []
        while len(PA) < npts:
            az = mid + math.radians(rng.uniform(-30, 30)); d = math.exp(rng.uniform(math.log(near), math.log(2000))); X = np.array([d * math.sin(az), rng.uniform(-0.01, 0.02) * d, d * math.cos(az)]); px = []
            for R, pos in (cams[i], cams[i + 1]):
                v = (X - pos) @ R
                if v[2] <= 0: break
                x = c[0] + Ftrue * v[0] / v[2]; y = c[1] - Ftrue * v[1] / v[2]
                if not (150 < x < 4250 and 300 < y < 4300): break
                px.append((x + rng.normal(0, noise), y + rng.normal(0, noise)))
            if len(px) == 2: PA.append(px[0]); PB.append(px[1])
        pairs.append((np.array(PA), c, np.array(PB), c))
    return pairs
if __name__ == '__main__':
    rng = np.random.default_rng(5)
    if sys.argv[1] == 'sim':
        print('true F ratio | points per pair | mark noise px | step m | nearest m | recovered ratio: median (16th to 84th pct of 60 runs)')
        for ratio in (1.0, 1.16):
            for npts, noise, shift, near in ((8, 2, 0.0, 300), (8, 2, 0.15, 300), (8, 2, 0.15, 60), (8, 2, 0.3, 30), (15, 2, 0.15, 60), (15, 4, 0.3, 30), (15, 2, 0.15, 300)):
                r = [best_F(simulate(rng, F0 * ratio, npts, noise, shift, near))[0] / F0 for _ in range(60)]; print('%.2f | %2d | %d | %.2f | %3d | %.3f (%.3f to %.3f)' % (ratio, npts, noise, shift, near, *np.percentile(r, [50, 16, 84])), flush=True)
    else:
        M = json.load(open('pan/matches.json')); pairs = [(np.array(m['a']), tuple(m['ca']), np.array(m['b']), tuple(m['cb'])) for m in M['pairs']]
        f, rms, fs, c = best_F(pairs); b = boot(pairs, rng); print('best F = %.1f px = %.2f mm (ratio %.3f), rms misfit %.1f px, points %d' % (f, f / 752.25 * 10, f / F0, rms, sum(len(p[0]) for p in pairs))); print('bootstrap 16/50/84 pct ratio: %.3f %.3f %.3f' % tuple(b / F0))
        for r in (0.9, 1.0, 1.08, 1.16): print('  rms misfit at ratio %.2f: %.1f px' % (r, math.sqrt(misfit(F0 * r, pairs)[0] / misfit(F0 * r, pairs)[1])))
        json.dump({'F_px': f, 'F_mm': f / 75.225, 'ratio': f / F0, 'rms_px': rms, 'boot': (b / F0).tolist()}, open('pan/scale_result.json', 'w'), indent=1)
