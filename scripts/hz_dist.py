"""Horizon audit, after the fact: could lens distortion fake a raised skyline? Usage: hz_dist.py
Model: a point at radius r from the frame centre is displaced outward by k * r * (r / HALF)^2, so k is the fractional displacement at the picture's side edge (+ = pincushion).
For each trial k, undo the displacement on every matched point and skyline point, relink, and refit the cone. The matches alone (no skyline) say which k fits best."""
import sys, json, io, contextlib; sys.path.insert(0, 'scripts')
import numpy as np
import hz, hz_real as hr, pan_scale as ps
K = [0.0]; base = ps.dirs
def dirs(P, F, c):
    P = np.asarray(P, float); d = P - np.asarray(c, float); r2 = (d ** 2).sum(1) / hr.HALF ** 2; return base(np.asarray(c, float) + d / (1 + K[0] * r2)[:, None], F, c)
ps.dirs = dirs; out = {}
for name, (cen, pr, fr, bmp) in zip(('little_west', 'lander'), hr.inputs()):
    sk = hr.skylines(fr, cen, bmp); rows = []
    for k in np.arange(-0.010, 0.0201, 0.002):
        K[0] = k
        with contextlib.redirect_stdout(io.StringIO()): r = hr.run(name, fr, cen, bmp, pr, sk)
        n = sum(l['kept'] for l in r['links']); rms = (sum(l['rms_deg'] ** 2 * l['kept'] for l in r['links']) / n) ** 0.5
        rows.append({'k': float(k), 'raise': r['raise'], 'match_rms_deg': rms, 'kept': n, 'rms_cone': r['rms_cone']}); print('%-12s k %+.3f: match misfit %.4f deg (%d kept) | raise %+.2f deg | skyline rms from cone %.3f' % (name, k, rms, n, r['raise'], r['rms_cone']), flush=True)
    out[name] = rows
json.dump(out, open('results/horizon/distortion.json', 'w'), indent=1)
