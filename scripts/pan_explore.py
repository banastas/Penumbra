"""After-the-fact look at the pan scale result (not pre-registered). Usage: pan_explore.py
1. Best focal length for each pair alone.  2. Is the sideways misfit tied to how far below the skyline a feature is (the mark of the camera having moved)?
3. Refit with one extra number per pair: a sideways shift in proportion to distance below the skyline (what camera movement does on level ground)."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, pan_scale as ps
M = json.load(open('pan/matches.json')); sky = json.load(open('pan/sky.json')); P = []
for m in M['pairs']:
    a = np.array(m['a']); s = sky[str(m['frames'][0])]; dep = a[:, 1] - (s['a'] + s['b'] * a[:, 0]); P.append((m['frames'], a, tuple(m['ca']), np.array(m['b']), tuple(m['cb']), dep))
fs = ps.F0 * np.arange(0.8, 1.3001, 0.005)
def fit(F, a, ca, b, cb, dep, k):
    a2 = a.copy(); a2[:, 0] += k * dep; A = ps.dirs(a2, F, ca); B = ps.dirs(b, F, cb); R = ps.kabsch(A, B); v = A @ R; x = cb[0] + F * v[:, 0] / v[:, 2]; y = cb[1] - F * v[:, 1] / v[:, 2]; return x - b[:, 0], y - b[:, 1]
print('pair | matches | best ratio alone | at 61.1 mm: sideways rms, up-down rms, link between sideways misfit and depth below skyline (r)')
for fr, a, ca, b, cb, dep in P:
    c = [sum(np.square(fit(F, a, ca, b, cb, dep, 0)).sum(0) if False else (np.square(fit(F, a, ca, b, cb, dep, 0)[0]) + np.square(fit(F, a, ca, b, cb, dep, 0)[1]))) for F in fs]; dx, dy = fit(ps.F0, a, ca, b, cb, dep, 0)
    print(fr, len(a), '%.3f' % (fs[int(np.argmin(c))] / ps.F0), '| %.1f px, %.1f px, r = %+.2f' % (dx.std(), dy.std(), np.corrcoef(dx, dep)[0, 1]))
ks = np.arange(-0.6, 0.601, 0.02); tot = []
for F in fs:
    t = 0
    for fr, a, ca, b, cb, dep in P: t += min((np.square(fit(F, a, ca, b, cb, dep, k)[0]) + np.square(fit(F, a, ca, b, cb, dep, k)[1])).sum() for k in ks)
    tot.append(t)
tot = np.array(tot); n = sum(len(p[1]) for p in P); i = int(np.argmin(tot)); print('with a camera-movement term: best ratio %.3f, rms %.1f px | rms at 1.00: %.1f, at 1.08: %.1f, at 1.16: %.1f' % (fs[i] / ps.F0, math.sqrt(tot[i] / n), *[math.sqrt(tot[int(np.argmin(abs(fs / ps.F0 - r)))] / n) for r in (1.0, 1.08, 1.16)]))
for fr, a, ca, b, cb, dep in P:
    k = ks[int(np.argmin([(np.square(fit(ps.F0, a, ca, b, cb, dep, kk)[0]) + np.square(fit(ps.F0, a, ca, b, cb, dep, kk)[1])).sum() for kk in ks]))]; dx, dy = fit(ps.F0, a, ca, b, cb, dep, k); print(' ', fr, 'shift per px of depth %+.2f -> sideways rms %.1f px' % (k, dx.std()))
