"""Independent re-marking test. Usage: remark_measure.py KIT_DIR
Protocol: predictions/independent-remarking.md. Reads each fresh marker's marks.json from the kit, copies them into remark/, measures every set, then scores.
Sets per frame: 'me' (my original marks) plus three fresh markers. Spread = highest minus lowest Sun height among the sets that gave a number."""
import sys, json, math, os, shutil; sys.path.insert(0, 'scripts')
import numpy as np, pl
kit = sys.argv[1]; os.makedirs('results/remark', exist_ok=True)
names = {'A': 9014, 'B': 9011, 'C': 9016, 'D': 9012, 'E': 9015, 'F': 9013, 'G': 5931, 'H': 5920}
keys = {'drawn': ('top_arm_end', 'top_arm_shadow', 'lower_arm_end', 'lower_arm_shadow'), 5931: ('grip', 'grip_shadow', 'loop', 'loop_shadow'), 5920: ('cloth_top', 'cloth_top_shadow', 'cloth_corner', 'cloth_corner_shadow')}
mine = {9011: ((3868, 6553), (7094, 7508), (4112, 7028), (6220, 7670)), 9012: ((7930, 6988), (3764, 7858), (8250, 7405), (5600, 7942)),
        9013: ((3705, 6298), (8906, 8290), (4072, 6905), (7310, 8266)), 9014: ((11383, 6820), (7460, 8108), (11082, 7488), (8770, 8218)),
        9015: ((11670, 6345), (6840, 7650), (11615, 6910), (8480, 7726)), 9016: ((4893, 6090), (10500, 8640), (4638, 6925), (6588, 7903)),
        5931: ((8710, 7912), (6468, 8630), (8910, 8579), (7500, 8936)), 5920: ((5190, 3640), (2430, 5555), (5420, 4200), (2890, 5785))}
sets = {f: {'me': {'pts': [list(p) for p in m], 'sure': None}} for f, m in mine.items()}
for i, grp in ((1, 'drawn'), (2, 'drawn'), (3, 'drawn'), (4, 'real'), (5, 'real'), (6, 'real')):
    src = '%s/m%d/marks.json' % (kit, i)
    if not os.path.exists(src): print('marker', i, 'gave no file'); continue
    shutil.copy(src, 'results/remark/marker%d.json' % i); d = json.load(open(src))
    for nm, m in d.items():
        f = names[nm]; kk = keys['drawn'] if f > 9000 else keys[f]; pts = [m.get(k) for k in kk]
        sets[f]['m%d' % i] = {'pts': [p and [p[0], p[1]] for p in pts], 'sure': [bool(p and p[2]) for p in pts], 'notes': [p[3] if p and len(p) > 3 else None for p in pts]}
def geom(f):
    if f > 9000: g = {'cx': 7104.0, 'cy': 8008.0, 'spacing': 2020.8}; return g, pl.skyline(f, g), 0.5
    a = json.load(open('results/real4/auto_%d.json' % f)); return a['geo'], a['skyline'], 2.0
truth = {t['frame']: t for t in json.load(open('results/synth3/truth.json'))}; out = {}
for f in sorted(sets):
    geo, sky, tilt = geom(f); R = {}
    for who, s in sets[f].items():
        p = s['pts']
        if any(q is None for q in p): R[who] = {'el': None, 'pts': p, 'sure': s['sure'], 'notes': s.get('notes')}; continue
        T = [p[0], p[2]]; S = [p[1], p[3]]; el, az, rms = pl.sun_lines(T, S, geo, sky['roll'], sky['pitch']); mc = pl.mc_lines(T, S, geo, sky, tilt=tilt, seed=f)
        R[who] = {'el': float(el), 'lo': mc['lo'], 'hi': mc['hi'], 'pts': p, 'sure': s['sure'], 'notes': s.get('notes')}
        if f > 9000:
            t = truth[f]; tp = [t['arm1_end_px'], t['arm1_shadow_px'], t['arm2_end_px'], t['arm2_shadow_px']]; R[who]['mark_err_px'] = [float(math.hypot(a[0] - b[0], a[1] - b[1])) for a, b in zip(p, tp)]
    els = [r['el'] for r in R.values() if r['el'] is not None]; fresh = [r['el'] for w, r in R.items() if w != 'me' and r['el'] is not None]
    summ = {'n': len(els), 'n_fresh': len(fresh), 'spread': max(els) - min(els), 'median': float(np.median(els)), 'flagged': bool(max(els) - min(els) > 2.0), 'fresh_spread': (max(fresh) - min(fresh)) if fresh else None}
    if f > 9000: summ['true'] = truth[f]['light_height']; summ['median_err'] = summ['median'] - summ['true']
    out[f] = {'sets': R, 'summary': summ}
    print(f, ' '.join('%s %s' % (w, '%5.2f' % r['el'] if r['el'] is not None else ' none') for w, r in R.items()), '| spread %.2f  median %.2f %s %s' % (
        summ['spread'], summ['median'], 'FLAGGED' if summ['flagged'] else 'quiet', ('| true %.2f, median off %+.2f' % (summ['true'], summ['median_err'])) if f > 9000 else ''))
    for w, r in R.items():
        if w != 'me': print('      %s pts %s sure %s%s' % (w, r['pts'], r['sure'], (' err px ' + ' '.join('%.0f' % e for e in r['mark_err_px'])) if 'mark_err_px' in r else ''))
sh = [r['mark_err_px'][k] for f in out if f > 9000 for w, r in out[f]['sets'].items() if w != 'me' and 'mark_err_px' in r for k in (1, 3)]
ar = [r['mark_err_px'][k] for f in out if f > 9000 for w, r in out[f]['sets'].items() if w != 'me' and 'mark_err_px' in r for k in (0, 2)]
print('fresh shadow ends within 20 px: %d of %d; arm ends within 20 px: %d of %d' % (sum(e <= 20 for e in sh), len(sh), sum(e <= 20 for e in ar), len(ar)))
json.dump(out, open('results/remark/scored.json', 'w'), indent=1)
