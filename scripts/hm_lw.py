"""Height map check, Little West figures redone with the station the shadow and the first terrain-match fit agree on. Usage: hm_lw.py  -> results/heightmap/little_west_redo.json
The check used (55 E, 4 N) with 5961's axis at 272.5. The shadow in 5961 gives (54.1 E, 9.8 S) and 287.5; the terrain-match fit gave (59.2 E, 9.6 S) and 285.8."""
import sys, json, math, io, contextlib; sys.path.insert(0, 'scripts'); sys.argv = sys.argv[:1]
import numpy as np, dtm, hm, hm_frames as hf
S = json.load(open('results/ps/scored.json'))['real']; d5961 = S['5961']['head']['depression']; out = {}
with contextlib.redirect_stdout(io.StringIO()): pw = hm.photo('little_west')
print('station | 5961 axis | terrain raise (cone fit over the pan) | skyline due west, formed at | rise to the west 10-300 m, 10-100 m | 5961 corrected: level ground, rising ground | skyline crosses the lander at')
for nm, st, zero in (('as used in the check', hm.WEST_RIM, None), ('shadow', (54.1, -9.8), 287.5), ('terrain-match fit', (59.2, -9.6), 285.8)):
    if zero is None: zero = (math.degrees(math.atan2(-st[0], -st[1])) - pw['offset_of']((1530.0, 1585.0), 5961)) % 360
    a, el, _ = dtm.skyline(*st, dmin=30, az=(pw['off'] + zero) % 360); eps = hm.cone_of(a, el)['eps']; w, dw = hf.west(*st); s300 = hm.slope_west(*st, 10, 300)[0]; s100 = hm.slope_west(*st, 10, 100)[0]
    D = math.hypot(*st); b = math.degrees(math.atan2(-st[0], -st[1])) % 360; a2, e2, _ = dtm.skyline(*st, dmin=D + 15, az=np.arange(b - 2, b + 2.01, 0.25)); foot = float(np.mean([dtm.height(12 * math.sin(t), 12 * math.cos(t)) for t in np.radians(np.arange(0, 360, 30))])); cut = float(dtm.height(*st)) + 1.4 + D * math.tan(math.radians(e2.mean())) - foot
    lv = hf.true_height(d5961, w, 0.0); sl = hf.true_height(d5961, w, s100); out[nm] = {'station': st, 'axis_5961': zero, 'terrain_raise': eps, 'west_skyline': w, 'west_distance': dw, 'rise_10_300': s300, 'rise_10_100': s100, '5961_level': lv, '5961_sloped': sl, 'cut_m': cut, 'ground_rel_lander': float(dtm.height(*st) - dtm.height(0, 0))}
    print('%-21s (%.0f E, %+.0f N) | %.1f | %+.2f | %+.2f deg, %.0f m | %.2f, %.2f | %.2f, %.2f | %.1f m' % (nm, st[0], st[1], zero, eps, w, dw, s300, s100, lv, sl, cut))
json.dump(out, open('results/heightmap/little_west_redo.json', 'w'), indent=1, default=float)
