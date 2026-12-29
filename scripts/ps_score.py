"""Photographer's-shadow test: score. Usage: ps_score.py
Head-top heights from the three blind markers (median mark), glow-fit heights, drawn scenes against the truth, then the real frames. Saves results/ps/scored.json."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, ps
names = json.load(open('results/ps/kit_names.json')); inv = {v: k for k, v in names.items()}; M = [json.load(open('results/ps/marker%d.json' % i)) for i in (1, 2, 3)]
def marks(f): return np.array([m[inv[f]]['head_top'][:2] for m in M], float)
def head(f, cx, cy, sky):
    P = marks(f); each = [ps.head_top_height(p, cx, cy, sky)[0] for p in P]; med = np.median(P, 0); h, d, az = ps.head_top_height(med, cx, cy, sky)
    band = [ps.head_top_height(med, cx, cy, sky, h=hh, c=cc, f=ff)[0] for hh in (1.85, 1.95) for cc in (1.33, 1.47) for ff in (0.10, 0.30)]
    return {'height': h, 'depression': d, 'bearing': az, 'each': each, 'band': [min(band), max(band)], 'mark': med.tolist(), 'mark_spread_px': float(np.abs(P - med).max())}
out = {'drawn': {}, 'real': {}}; T = {t['frame']: t for t in json.load(open('results/ps/truth.json'))}; D = json.load(open('results/ps/drawn_fit.json'))
print('DRAWN  frame kind  true | glow err | head err | centre err px | head mark err px')
for n in range(9101, 9110):
    d = D[str(n)]; t = T[n]; h = head(n, d['cx'], d['cy'], d['skyline']); g = d['glow']
    r = {'kind': t['kind'], 'lamp_distance': t['lamp_distance'], 'true': t['light_height'], 'glow': g['height'], 'glow_range': [g['height_lo'], g['height_hi']], 'head': h['height'], 'glow_err': g['height'] - t['light_height'], 'head_err': h['height'] - t['light_height'],
         'centre_err_px': [d['cx'] - t['cx'], d['cy'] - t['cy']], 'roll_err': d['skyline']['roll'] - t['roll'], 'pitch_err': d['skyline']['pitch'] - t['pitch'], 'head_mark_err_px': float(np.hypot(*(np.array(h['mark']) - t['head_top_px']))), 'glow_centre_err_px': float(np.hypot(*(np.array(g['centre_px']) - t['centre_px']))), 'B0': t['B0'], 'h': t['h']}
    out['drawn'][n] = r; print(n, '%-4s %5.2f | %5.2f %+5.2f | %5.2f %+5.2f | %+.1f %+.1f | %.1f | pitch err %+.2f' % (t['kind'] + ('' if not t['lamp_distance'] else ''), r['true'], r['glow'], r['glow_err'], r['head'], r['head_err'], *r['centre_err_px'], r['head_mark_err_px'], r['pitch_err']), t['lamp_distance'] or '')
sun = [r for r in out['drawn'].values() if r['kind'] == 'sun']; lamp = [r for r in out['drawn'].values() if r['kind'] == 'lamp']
for k in ('glow', 'head'):
    e = np.abs([r[k + '_err'] for r in sun]); print(k, 'sunlit: within 0.7 deg %d of 6, median |err| %.2f, max %.2f | lamp errs' % ((e <= 0.7).sum(), np.median(e), e.max()), ['%+.2f' % r[k + '_err'] for r in lamp], 'lamp spread %.1f (true %.1f)' % (np.ptp([r[k] for r in lamp]), np.ptp([r['true'] for r in lamp])))
G = json.load(open('results/ps/real_geo.json')); R = json.load(open('results/ps/real_fit.json'))
print('REAL  frame | glow (range) bearing | head (band) bearing, each marker | sideways gap deg | diff')
for n in (5882, 5906, 5930, 5941, 5961, 5928, 5962):
    g = G[str(n)]; f = R[str(n)]; h = head(n, g['cx'], g['cy'], g['skyline'])
    out['real'][n] = {'glow': f['height'], 'glow_range': [f['height_lo'], f['height_hi']], 'glow_bearing': f['bearing'], 'head': h, 'sideways_gap': f['bearing'] - h['bearing'], 'roll': g['skyline']['roll'], 'pitch': g['skyline']['pitch']}
    print(n, '| %.2f (%.1f to %.1f) %+.1f | %.2f (%.1f to %.1f) %+.1f' % (f['height'], f['height_lo'], f['height_hi'], f['bearing'], h['height'], *h['band'], h['bearing']), ['%.2f' % v for v in h['each']], '| %+.2f | %+.2f' % (f['bearing'] - h['bearing'], f['height'] - h['height']), 'mark spread %.1f px' % h['mark_spread_px'])
json.dump(out, open('results/ps/scored.json', 'w'), indent=1)
