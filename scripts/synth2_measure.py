"""Synthetic test 2: measure the drawn scenes from hand marks, save, then open the truth. Usage: synth2_measure.py
Marks are raw pixel coordinates read by eye off gridded crops (sview.py). Each row: name, top, base, shadow tip, sure.
sure = False where the shadow's end was a fading row of dashes or could belong to another pole."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, pl
marks = {
 9003: [('A', (9900, 6256), (9908, 7650), (5456, 7986), True), ('B', (8880, 7106), (8954, 7874), (6490, 8052), True), ('C', (7990, 6880), (8344, 8244), (3490, 8630), True),
        ('D', (11394, 7030), (11384, 8190), (7804, 8504), True), ('E', (10496, 7000), (11116, 9130), (3300, 9936), True), ('F', (9530, 8216), (9110, 9616), (4976, 10090), True)],
 9004: [('N1', (3676, 9676), (3726, 10696), (8102, 10720), True), ('N2', (8914, 8252), (8888, 8890), (11948, 8936), True), ('M', (7096, 6278), (7092, 7116), (10380, 7124), True),
        ('F1', (3598, 5464), (3656, 6680), (9700, 6806), True), ('F2', (4242, 5430), (4280, 6496), (9074, 6486), True), ('F3', (5890, 5234), (5900, 6308), (10894, 6330), False)],
 9005: [('N1', (6406, 9626), (6416, 10634), (9916, 11412), True), ('N2', (2576, 7622), (2632, 8566), (5314, 8996), True), ('M1', (4430, 6336), (4476, 7670), (9652, 8152), True),
        ('M2', (3380, 6350), (3424, 7288), (5398, 7348), False), ('F1', (5128, 5914), (5156, 6966), (8856, 7048), True), ('F2', (7504, 5840), (7504, 6770), (11214, 6796), False)],
 9006: [('N1', (9012, 8982), (9012, 10050), (5802, 10324), True), ('N2', (8518, 7086), (8518, 8434), (3634, 8700), True), ('M1', (7898, 6506), (7910, 7730), (3520, 7812), True),
        ('R', (11172, 6072), (11136, 7438), (6720, 7516), True), ('F1', (7458, 6106), (7468, 7116), (3900, 7094), False), ('F2', (9110, 6204), (9110, 7140), (6040, 7120), False)],
 9007: [('N1', (3264, 11432), (3326, 12004), (5256, 12460), True), ('N2', (7042, 8046), (7112, 9376), (11940, 9758), True), ('M1', (4966, 6586), (5076, 8006), (9474, 8040), True),
        ('F1', (3218, 6030), (3326, 7082), (5930, 7016), False), ('F2', (5506, 5800), (5608, 7250), (10510, 7262), True), ('F3', (7220, 5850), (7282, 7064), (11464, 7022), False)]}
geo = {'cx': 7104.0, 'cy': 8008.0, 'spacing': 2020.8}; res = {}
for f, objs in marks.items():
    sky = pl.skyline(f, geo); R = {'skyline': sky, 'objects': []}
    for i, (name, t, b, s, sure) in enumerate(objs):
        r0 = pl.sun_height(t, b, s, geo, sky['roll'], sky['pitch']); mc = pl.mc_sun(t, b, s, geo, sky, seed=i)
        R['objects'].append({'name': name, 'sure': sure, 'el': r0[0], 'lo': mc['lo'], 'hi': mc['hi'], 'range_ch': r0[2]})
    for key, sel in (('lines_all', objs), ('lines_sure', [o for o in objs if o[4]])):
        T = [o[1] for o in sel]; S = [o[3] for o in sel]; el, az, rms = pl.sun_lines(T, S, geo, sky['roll'], sky['pitch']); mc = pl.mc_lines(T, S, geo, sky, seed=f)
        R[key] = {'n': len(sel), 'el': el, 'az': az, 'rms': rms, 'lo': mc['lo'], 'hi': mc['hi']}
    if f != 9003:
        e = [o['el'] for o in R['objects']]; R['old_range'] = max(e) - min(e); R['call'] = 'lamp' if R['old_range'] > 3.0 else 'sun'
        e = [o['el'] for o in R['objects'] if o['sure']]; R['old_range_sure'] = max(e) - min(e)
    res[f] = R
json.dump(res, open('results/synth2/measured.json', 'w'), indent=1)          # saved before the truth is opened
truth = {t['frame']: t for t in json.load(open('results/synth2/truth.json'))}
for f, R in res.items():
    T = truth[f]; sun = T['mode'] == 'sun'; print('\nscene %d  truth: %s%s  light height at centre %.2f, az %.1f | skyline roll %.2f pitch %.2f (true %.2f %.2f)' % (
        f, T['mode'], '' if sun else ' at %.0f m' % T['lamp_distance_m'], T['light_height_at_centre'], T['light_az_deg'], R['skyline']['roll'], R['skyline']['pitch'], T['roll'], T['pitch']))
    for o, m in zip(R['objects'], marks[f]):
        to = min(T['objects'], key=lambda q: math.hypot(m[2][0] - q['base_px'][0], m[2][1] - q['base_px'][1]))     # pair each mark with the truth row whose base is nearest
        o['true_el'] = to['light_el_at_top']; o['err'] = o['el'] - to['light_el_at_top']; o['inside'] = bool(o['lo'] <= to['light_el_at_top'] <= o['hi'])
        o['tip_err_px'] = float(math.hypot(m[3][0] - to['tip_px'][0], m[3][1] - to['tip_px'][1])); o['top_err_px'] = float(math.hypot(m[1][0] - to['top_px'][0], m[1][1] - to['top_px'][1]))
        o['base_err_px'] = float(math.hypot(m[2][0] - to['base_px'][0], m[2][1] - to['base_px'][1])); o.update({k: to[k] for k in ('range', 'lean', 'lean_toward_cam', 'lean_sideways')})
        print('   %-3s %s range %4.1f m  lean %4.1f (toward camera %+5.1f, sideways %+5.1f)  old %5.2f (%5.2f to %5.2f)  true at pole %5.2f  error %+5.2f  tip mark off by %4.0f px' % (
            o['name'], ' ' if o['sure'] else '?', to['range'], to['lean'], to['lean_toward_cam'], to['lean_sideways'], o['el'], o['lo'], o['hi'], o['true_el'], o['err'], o['tip_err_px']) + '  top %3.0f base %3.0f' % (o['top_err_px'], o['base_err_px']))
    tel, taz = (T['light_height_at_centre'], T['light_az_deg']) if sun else (T['lamp_from_camera_el'], T['lamp_from_camera_az'])
    for key in ('lines_all', 'lines_sure'):
        L = R[key]; L['true_el'] = tel; L['err'] = L['el'] - tel; print('   shadow lines (%s, %d poles): %5.2f (%5.2f to %5.2f), az %6.1f, fit rms %.2f | true %s %5.2f, az %6.1f | error %+5.2f' % (
            key[6:], L['n'], L['el'], L['lo'], L['hi'], L['az'], L['rms'], 'Sun' if sun else 'camera-to-lamp', tel, taz, L['err']))
    if f != 9003: R['correct'] = R['call'] == T['mode']; print('   old-method range over six poles %.2f (sure tips only %.2f)  ->  call: %s   truth: %s   %s' % (R['old_range'], R['old_range_sure'], R['call'], T['mode'], 'RIGHT' if R['correct'] else 'WRONG'))
json.dump({'measured': res, 'truth': list(truth.values())}, open('results/synth2/scored.json', 'w'), indent=1)
