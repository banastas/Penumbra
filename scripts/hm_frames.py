"""Height map check, after the fact: what the terrain's skyline to the west does to the seven head-top readings, and where it says the skyline should cross the lander in 5961.
Usage: hm_frames.py  -> results/heightmap/frames.json"""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, dtm, ps, hm
F7 = json.load(open('results/horizon/frames.json')); S = json.load(open('results/ps/scored.json'))['real']; out = {}
def west(e, n, half=15.0): a, el, d = dtm.skyline(e, n, dmin=30, az=np.arange(270 - half, 270 + half + .01, 0.25)); return float(el.mean()), float(np.median(d))
def true_height(dmeas, eps, tau, h=ps.H_HEAD, c=ps.C_CAM, f=ps.F_FWD):
    """Light height that gives a head-top mark dmeas deg below the skyline, when the skyline is eps deg above level and the ground under the shadow rises tau deg away from the light."""
    lo, hi = 3.0, 40.0
    for _ in range(60):
        e = (lo + hi) / 2; x = h / (math.tan(math.radians(e)) + math.tan(math.radians(tau))); d = math.degrees(math.atan((c - x * math.tan(math.radians(tau))) / (x - f))) + eps
        if d < dmeas: lo = e
        else: hi = e
    return (lo + hi) / 2
print('terrain skyline due west (255-285), by station:')
for nm, st in (('lander', (0, 0)), ('lander 20 m E', (20, 0)), ('lander 20 m W', (-20, 0)), ('lander 20 m N', (0, 20)), ('lander 20 m S', (0, -20)), ('lander 40 m W', (-40, 0)), ('Little West west rim', hm.WEST_RIM), ('rim 10 m W', (45, 4)), ('rim 10 m S', (55, -6)), ('rim 10 m N', (55, 14))):
    e, d = west(*st); out['west ' + nm] = {'skyline': e, 'distance': d, 'ground': float(dtm.height(*st) - dtm.height(0, 0))}; print('  %-22s %+.2f deg, formed at %.0f m; ground %.1f m relative to the lander' % (nm, e, d, out['west ' + nm]['ground']))
ew_l = out['west lander']['skyline']; ew_r = out['west Little West west rim']['skyline']; sl_l = hm.slope_west(0, 0, 10, 100)[0]; sl_r = hm.slope_west(*hm.WEST_RIM, 10, 100)[0]
print('frame | as read | terrain skyline, level ground under the shadow | terrain skyline, ground under the shadow rising as the 10-100 m fit (%.1f lander, %.1f rim)' % (sl_l, sl_r)); rows = {}
for n in ('5882', '5906', '5928', '5930', '5941', '5961', '5962'):
    d = S[n]['head']['depression']; eps, tau = (ew_r, sl_r) if n == '5961' else (ew_l, sl_l); rows[n] = {'read': S[n]['head']['height'], 'level_ground': true_height(d, eps, 0.0), 'sloped_ground': true_height(d, eps, tau), 'eps': eps, 'tau': tau}
    print('%s | %.2f | %.2f | %.2f' % (n, rows[n]['read'], rows[n]['level_ground'], rows[n]['sloped_ground']))
for k in ('read', 'level_ground', 'sloped_ground'): v = [r[k] for r in rows.values()]; print(k, 'median %.2f, range %.2f to %.2f' % (np.median(v), min(v), max(v)))
out['frames'] = rows
# where the terrain says the skyline should cross the lander, seen from the rim
for nm, st in (('west rim', hm.WEST_RIM), ('rim 10 m S', (55, -6)), ('rim 10 m N', (55, 14)), ('rim 10 m W', (45, 4))):
    D = math.hypot(*st); b = math.degrees(math.atan2(-st[0], -st[1])) % 360; a, el, _ = dtm.skyline(*st, dmin=D + 15, az=np.arange(b - 2, b + 2.01, 0.25)); ring = [dtm.height(12 * math.sin(t), 12 * math.cos(t)) for t in np.radians(np.arange(0, 360, 30))]; foot = float(np.mean(ring))
    cut = float(dtm.height(*st)) + 1.4 + D * math.tan(math.radians(el.mean())) - foot; out['cut ' + nm] = {'distance': D, 'skyline_behind_lander': float(el.mean()), 'cut_m': cut}; print('from %-11s lander at %.0f m; terrain skyline behind it %+.2f deg; skyline should cross the lander %.1f m above the footpads' % (nm, D, el.mean(), cut))
json.dump(out, open('results/heightmap/frames.json', 'w'), indent=1, default=float)
