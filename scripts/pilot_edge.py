"""Width of the light from the soft band at a shadow edge. Usage: pilot_edge.py"""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, pl
from rawload import rawload
def prof(a, at, along, half=90, avg=70):
    u = np.array(along, float); u /= np.hypot(*u); nrm = np.array([-u[1], u[0]]); ts = np.arange(-half, half + 1); out = []
    for t in ts:
        pts = np.array(at)[None] + t * nrm[None] + np.arange(-avg, avg + 1, 2)[:, None] * u[None]
        out.append(np.median(a[np.round(pts[:, 1]).astype(int), np.round(pts[:, 0]).astype(int), 1].astype(float)))
    return ts, np.array(out), nrm
def w1090(ts, p):
    lo, hi = np.median(p[:15]), np.median(p[-15:])
    if lo > hi: p = p[::-1]; lo, hi = hi, lo
    s = np.convolve(p, np.ones(5) / 5, 'same'); f = (s - lo) / (hi - lo); i10 = np.where(f > 0.1)[0][0]; i90 = np.where(f > 0.9)[0][0]
    return float(abs(i90 - i10)), int(i10), int(i90), float(hi / max(lo, 1))
# blur floor: a cross mark's line (4 px wide on the plate) in a well-lit frame
a68, _, _ = rawload(pl.path(5868)); g68 = json.load(open('results/pilot/auto_5868.json'))['geo'] if __import__('os').path.exists('results/pilot/auto_5868.json') else pl.crosses(5868)
fw = []
for c in g68['crosses']:
    x, y = int(c[2]), int(c[3]); w = np.asarray(a68[y - 30:y + 31, x + 25:x + 85, 1], dtype=float).mean(1)
    if np.median(w) < 5000: continue
    d = np.median(w) - w; d /= d.max(); k = np.where(d > 0.5)[0]; fw.append(k[-1] - k[0] + 1)
fwhm = float(np.median(fw)); sig = math.sqrt(max(fwhm ** 2 - 4 ** 2, 1)) / 2.355; blur1090 = 2.563 * sig
print('cross-mark line: full width at half depth %.1f px on %d marks -> blur 10-90 width %.1f px (scanner and film only, not the lens)' % (fwhm, len(fw), blur1090))
picks = json.load(open('results/pilot/picks.json')); out = {'blur1090_px': blur1090}
for n, p in picks.items():
    if n[0] == '_' or 'edge' not in p: continue
    e = p['edge']; a, _, _ = rawload(pl.path(int(n)))
    geo = {'cx': p['centre_assumed'][0], 'cy': p['centre_assumed'][1], 'spacing': 2020.8} if 'centre_assumed' in p else json.load(open('results/pilot/auto_%s.json' % n))['geo']
    sky = pl.skyline(int(n), geo); print(n, 'skyline', sky and {k: round(v, 2) for k, v in sky.items()})
    rng = np.random.default_rng(0); th = []
    for it in range(400):
        at = np.array(e['at'], float) + (rng.uniform(-60, 60) * np.array(e['along']) / np.hypot(*e['along']) if it else 0)
        ts, pr, nrm = prof(a, at, e['along']); m, i10, i90, contrast = w1090(ts, pr)
        if it == 0: print('   profile 10-90 width %.0f px, contrast %.1fx' % (m, contrast)); first = m
        roll = sky['roll'] + (rng.uniform(-2, 2) if it else 0); pitch = sky['pitch'] + (rng.uniform(-2, 2) if it else 0)
        j = lambda q: (q[0] + (rng.uniform(-15, 15) if it else 0), q[1] + (rng.uniform(-15, 15) if it else 0))
        G = pl.ground([at + ts[i10] * nrm, at + ts[i90] * nrm, at, j(e['base'])], geo, roll, pitch)
        u = G[2] - G[3]; L = np.hypot(*u); u /= L; d = G[1] - G[0]; wperp_meas = abs(d[0] * u[1] - d[1] * u[0])
        frac = math.sqrt(max(m ** 2 - blur1090 ** 2, 0)) / max(m, 1e-6)
        th.append(math.degrees(wperp_meas * frac / 0.69 * math.cos(math.radians(14.6)) / L))
    lo, med, hi = np.percentile(th, [16, 50, 84]); print('   width of the light: %.2f deg (68%%: %.2f to %.2f); an upper limit, since lens blur is still in it' % (med, lo, hi))
    out[n] = {'name': e['name'], 'width_deg': med, 'lo': lo, 'hi': hi, 'profile1090_px': first}
json.dump(out, open('results/pilot/light_width.json', 'w'), indent=1)
