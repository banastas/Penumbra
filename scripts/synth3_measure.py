"""Synthetic test 3: one object, two matched points. Measure from hand marks, save, then open the truth. Usage: synth3_measure.py
Each row: top-arm free end, its shadow, lower-arm free end, its shadow. Raw pixel coordinates read by eye off gridded crops (sview.py)."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, pl
marks = {9011: ((3868, 6553), (7094, 7508), (4112, 7028), (6220, 7670)), 9012: ((7930, 6988), (3764, 7858), (8250, 7405), (5600, 7942)),
         9013: ((3705, 6298), (8906, 8290), (4072, 6905), (7310, 8266)), 9014: ((11383, 6820), (7460, 8108), (11082, 7488), (8770, 8218)),
         9015: ((11670, 6345), (6840, 7650), (11615, 6910), (8480, 7726)), 9016: ((4893, 6090), (10500, 8640), (4638, 6925), (6588, 7903))}
geo = {'cx': 7104.0, 'cy': 8008.0, 'spacing': 2020.8}; res = {}
def plane_angle(T, S, sky):
    v = pl.vecs(list(T) + list(S), geo, sky['roll'], sky['pitch']); n = np.cross(v[:2], v[2:]); n /= np.linalg.norm(n, axis=1)[:, None]; return float(np.degrees(np.arccos(min(1, abs(n[0] @ n[1])))))
for f, (a1, s1, a2, s2) in marks.items():
    sky = pl.skyline(f, geo); T = [a1, a2]; S = [s1, s2]; el, az, rms = pl.sun_lines(T, S, geo, sky['roll'], sky['pitch']); mc = pl.mc_lines(T, S, geo, sky, seed=f)
    res[f] = {'skyline': {k: sky[k] for k in ('roll', 'pitch')}, 'el': el, 'az': az, 'lo': mc['lo'], 'hi': mc['hi'], 'stable': bool(mc['hi'] - mc['lo'] <= 6.0), 'plane_angle': plane_angle(T, S, sky)}
json.dump(res, open('results/synth3/measured.json', 'w'), indent=1)          # saved before the truth is opened
truth = {t['frame']: t for t in json.load(open('results/synth3/truth.json'))}
for f, R in res.items():
    t = truth[f]; m = marks[f]; tp = [t['arm1_end_px'], t['arm1_shadow_px'], t['arm2_end_px'], t['arm2_shadow_px']]
    R['true_el'] = t['light_height']; R['err'] = R['el'] - t['light_height']; R['inside'] = bool(R['lo'] <= t['light_height'] <= R['hi']); R['mark_err_px'] = [float(math.hypot(a[0] - b[0], a[1] - b[1])) for a, b in zip(m, tp)]
    R['range'] = t['range']; sky = {'roll': t['roll'], 'pitch': t['pitch']}
    R['el_from_true_points'] = pl.sun_lines([tp[0], tp[2]], [tp[1], tp[3]], geo, t['roll'], t['pitch'])[0]; R['true_plane_angle'] = plane_angle([tp[0], tp[2]], [tp[1], tp[3]], sky)
    sim = pl.mc_lines([tp[0], tp[2]], [tp[1], tp[3]], geo, sky, seed=f); R['bar_from_true_points'] = [sim['lo'], sim['hi']]
    print('%d  range %4.1f m  planes %4.1f deg apart | measured %5.2f (%5.2f to %5.2f) %s | true %5.2f | error %+5.2f  %s | marks off by %s px | from the true points %5.2f' % (
        f, t['range'], R['plane_angle'], R['el'], R['lo'], R['hi'], 'stable' if R['stable'] else 'UNSTABLE', R['true_el'], R['err'], 'inside' if R['inside'] else 'OUTSIDE',
        ' '.join('%3.0f' % e for e in R['mark_err_px']), R['el_from_true_points']))
e = np.array([abs(R['err']) for R in res.values()]); print('median error %.2f, worst %.2f, inside the bar %d of 6, marks within 20 px: %d of 24' % (
    np.median(e), e.max(), sum(R['inside'] for R in res.values()), sum(x <= 20 for R in res.values() for x in R['mark_err_px'])))
json.dump({'measured': res, 'truth': list(truth.values())}, open('results/synth3/scored.json', 'w'), indent=1)
