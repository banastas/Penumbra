"""Height map check: the terrain's skyline against the photographed one. Usage: hm.py  -> results/heightmap/result.json, results/heightmap/profiles.json
Stations are metres east and north of the lander. Bearings clockwise from north."""
import sys, json, math, os, io, contextlib; sys.path.insert(0, 'scripts')
import numpy as np
import dtm, hz, hz_real as hr, pan_scale as ps
LANDER = (0.0, 0.0); WEST_RIM = (55.0, 4.0); RULE = (65.0, 3.7)          # WEST_RIM: Little West station used; RULE: where the predictions' rule puts it (inside the crater)
def photo(which):
    """Photographed skyline of one pan in a level frame: bearing offset from a reference frame's axis, height above the cone's level, frame tag. Also each frame's axis offset."""
    (c1, p1, f1, b1), (c2, p2, f2, b2) = hr.inputs()
    with contextlib.redirect_stdout(io.StringIO()): r = hr.run(which, *( (f1, c1, b1, p1) if which == 'little_west' else (f2, c2, b2, p2)))
    K = hr.KEEP; u = K['fit']['up']; ref = 5961 if which == 'little_west' else 5906; z = np.array([0, 0, 1.0]) @ K['R'][ref]; fwd = z - (z @ u) * u; fwd /= np.linalg.norm(fwd); right = np.cross(u, fwd)
    S = K['S']; off = np.degrees(np.arctan2(S @ right, S @ fwd)); el = np.degrees(np.arcsin(np.clip(S @ u, -1, 1))); ax = {}
    for n in set(K['tag'].tolist()): v = np.array([0, 0, 1.0]) @ K['R'][n]; ax[n] = math.degrees(math.atan2(v @ right, v @ fwd))
    def offset_of(px, n): d = ps.dirs([px], hr.F, K['centre'][n])[0] @ K['R'][n]; return math.degrees(math.atan2(d @ right, d @ fwd))
    return {'off': off, 'el': el, 'tag': K['tag'], 'axis': ax, 'raise': r['raise'], 'offset_of': offset_of}
def cone_of(az, el): a, e = np.radians(az), np.radians(el); return hz.cone_fit(np.stack([np.cos(e) * np.sin(a), np.sin(e), np.cos(e) * np.cos(a)], 1))
def slope_west(e, n, d0, d1):
    """Plane fit to the ground between d0 and d1 metres out, in the quarter facing west. Returns the rise toward the west and toward the north, in degrees."""
    az = np.radians(np.arange(225, 315.1, 1.0))[:, None]; d = np.arange(d0, d1 + 0.1, 2.0)[None, :]; x = (d * np.sin(az)).ravel(); y = (d * np.cos(az)).ravel(); h = dtm.height(e + x, n + y); ok = ~np.isnan(h)
    c = np.linalg.lstsq(np.stack([x[ok], y[ok], np.ones(ok.sum())], 1), h[ok], rcond=None)[0]; return math.degrees(math.atan(-c[0])), math.degrees(math.atan(c[1]))
def station(name, st, ph, zero, out):
    """zero: absolute bearing of the photo's reference direction (offset 0)."""
    az = (ph['off'] + zero) % 360; res = {'station': st, 'zero_bearing': zero, 'photo_raise': ph['raise'], 'frame_axes': {int(k): (v + zero) % 360 for k, v in ph['axis'].items()}}
    print('== %s at %+.0f E %+.0f N | frame axes (bearing):' % (name, *st), {k: round(v) for k, v in sorted(res['frame_axes'].items())}, flush=True)
    for dmin in (30, 60, 100):
        a, el, dist = dtm.skyline(*st, dmin=dmin, az=az); fit = cone_of(a, el); res['dmin_%d' % dmin] = {'terrain_raise': fit['eps'], 'terrain_mean': float(el.mean()), 'median_distance': float(np.median(dist)), 'rms_cone': fit['rms_cone'], 'rms_plane': fit['rms_plane']}
        print('  ground beyond %3d m: terrain raise (cone fit) %+.2f deg | plain mean height of skyline %+.2f deg | skyline formed at %0.f m (median), %0.f to %0.f m' % (dmin, fit['eps'], el.mean(), np.median(dist), *np.percentile(dist, [10, 90])), flush=True)
    print('  photographs: raise %+.2f deg' % ph['raise']); return res, az
if __name__ == '__main__':
    os.makedirs('results/heightmap', exist_ok=True); out = {}; prof = {}
    # lander pan: 5906's own shadow points down-Sun; its head-top mark is 2.0 deg right of the frame's axis, so the axis is taken as 268
    pl = photo('lander'); out['lander'], azl = station('Beside the lander', LANDER, pl, 268.0, out)
    # Little West: the lander's roof-to-footpad centre in 5961 is at about (1530, 1585) on the 4400 px file; its bearing from the station fixes the zero
    pw = photo('little_west'); lm_off = pw['offset_of']((1530.0, 1585.0), 5961); res = {}
    for nm, st in (('west_rim', WEST_RIM), ('rule', RULE)):
        zero = (math.degrees(math.atan2(-st[0], -st[1])) - lm_off) % 360; out['little_west_' + nm], azw = station('Little West (%s)' % nm, st, pw, zero, out)
        if nm == 'west_rim': azw_keep, zero_w = azw, zero
    # sensitivity to where the station is
    for nm, st, ph, zero0, step in (('lander', LANDER, pl, 268.0, 20.0), ('little_west', WEST_RIM, pw, None, 15.0)):
        rows = {}
        for de, dn in ((0, 0), (step, 0), (-step, 0), (0, step), (0, -step)):
            s2 = (st[0] + de, st[1] + dn); zero = zero0 if zero0 is not None else (math.degrees(math.atan2(-s2[0], -s2[1])) - lm_off) % 360; a, el, _ = dtm.skyline(*s2, dmin=30, az=(ph['off'] + zero) % 360); rows['%+.0f,%+.0f' % (de, dn)] = cone_of(a, el)['eps']
        out[nm + '_moved'] = rows; print(nm, 'terrain raise with the station moved (m east, m north):', {k: round(v, 2) for k, v in rows.items()}, flush=True)
    # slope to the west
    for nm, st in (('lander', LANDER), ('little_west', WEST_RIM)):
        out[nm + '_slope'] = {'%d-%d' % (a, b): slope_west(*st, a, b) for a, b in ((10, 300), (10, 100), (10, 40), (100, 300))}; print(nm, 'rise toward the west, deg (and toward the north):', {k: (round(v[0], 2), round(v[1], 2)) for k, v in out[nm + '_slope'].items()}, flush=True)
    # skyline height in the down-Sun direction, and all round
    for nm, st in (('lander', LANDER), ('little_west', WEST_RIM)):
        a, el, dist = dtm.skyline(*st, dmin=30); out[nm + '_allround'] = {'bearing_step': 30, 'mean_by_sector': [float(el[(a >= b) & (a < b + 30)].mean()) for b in range(0, 360, 30)]}; w = (a >= 255) & (a <= 285)
        out[nm + '_west'] = {'mean': float(el[w].mean()), 'min': float(el[w].min()), 'max': float(el[w].max()), 'distance': float(np.median(dist[w]))}
        print(nm, 'terrain skyline by 30-deg sector from north:', [round(v, 2) for v in out[nm + '_allround']['mean_by_sector']], '| due west (255-285): mean %+.2f, formed at %.0f m' % (el[w].mean(), np.median(dist[w])), flush=True)
    # bumps: photographed skyline shape against the terrain's
    for nm, st, ph, zero in (('lander', LANDER, pl, 268.0), ('little_west', WEST_RIM, pw, zero_w)):
        o = np.argsort(ph['off']); off, pel = ph['off'][o], ph['el'][o]; grid = np.arange(off.min(), off.max(), 0.25); pp = np.array([np.median(pel[np.abs(off - g) < 0.25]) if (np.abs(off - g) < 0.25).any() else np.nan for g in grid]); ok = ~np.isnan(pp)
        def detr(v, g): c = np.polyfit(g, v, 2); return v - np.polyval(c, g)
        pd = detr(pp[ok], grid[ok]); cors = {}
        for sl in np.arange(-180, 180, 0.5):
            a, el, _ = dtm.skyline(*st, dmin=30, az=(grid[ok] + zero + sl) % 360); cors[float(sl)] = float(np.corrcoef(pd, detr(el, grid[ok]))[0, 1])
        near = {k: v for k, v in cors.items() if abs(k) <= 15}; best = max(near, key=near.get); far = np.array([v for k, v in cors.items() if abs(k) > 20])
        out[nm + '_bumps'] = {'at_zero': cors[0.0], 'best_slide': best, 'best': near[best], 'wrong_bearing_median': float(np.median(far)), 'wrong_bearing_95': float(np.percentile(far, 95)), 'wrong_bearing_max': float(far.max()), 'photo_rms': float(pd.std())}
        print(nm, 'bumps: correlation at zero slide %.2f | best within 15 deg: %.2f at %+.1f | wrong bearings: median %.2f, 95th %.2f, max %.2f | photo bump size %.3f deg rms' % (cors[0.0], near[best], best, np.median(far), np.percentile(far, 95), far.max(), pd.std()), flush=True)
        a, el, dist = dtm.skyline(*st, dmin=30, az=(grid[ok] + zero) % 360); prof[nm] = {'bearing': ((grid[ok] + zero) % 360).tolist(), 'photo': pp[ok].tolist(), 'terrain': el.tolist(), 'terrain_distance': dist.tolist()}
    json.dump(out, open('results/heightmap/result.json', 'w'), indent=1, default=float); json.dump(prof, open('results/heightmap/profiles.json', 'w'))
