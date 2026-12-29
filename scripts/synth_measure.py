"""Measure the drawn scenes from hand marks, save, then open the truth. Usage: synth_measure.py"""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, pl
P = lambda x, y: [8 * x + 4, 8 * y + 4]      # marks were read off the 1/8-scale picture
marks = {9001: [('pole A', 'pole', (951, 858), (950, 1045), (413, 1053)), ('pole B', 'pole', (1462, 901), (1450, 1120), (840, 1134)), ('pole C', 'pole', (1349, 947), (1335, 1298), (313, 1336)),
                ('rock 1', 'rock', (608, 1164), (608, 1202), (512, 1197)), ('rock 2', 'rock', (820, 1209), (820, 1263), (698, 1253)), ('rock 3', 'rock', (1145, 1311), (1145, 1368), (1007, 1358)),
                ('rock 4', 'rock', (763, 1533), (763, 1610), (595, 1590)), ('rock 5', 'rock', (982, 1557), (982, 1630), (857, 1615))],
         9002: [('pole A', 'pole', (1004, 708), (997, 942), (485, 895)), ('pole B', 'pole', (1310, 719), (1295, 941), (735, 906)), ('pole C', 'pole', (880, 880), (880, 1010), (588, 972)),
                ('rock 1', 'rock', (662, 1172), (662, 1230), (540, 1205)), ('rock 2', 'rock', (1110, 1131), (1110, 1203), (922, 1172)), ('rock 3', 'rock', (1448, 1061), (1448, 1090), (1348, 1081)),
                ('rock 4', 'rock', (1408, 1174), (1408, 1205), (1332, 1190)), ('rock 5', 'rock', (602, 1373), (602, 1423), (474, 1398))]}
geo = {'cx': 7104.0, 'cy': 8008.0, 'spacing': 2020.8}; res = {}
for f, objs in marks.items():
    sky = pl.skyline(f, geo); res[f] = {'skyline': sky, 'objects': []}
    for i, (name, kind, t, b, s) in enumerate(objs):
        r0 = pl.sun_height(P(*t), P(*b), P(*s), geo, sky['roll'], sky['pitch']); mc = pl.mc_sun(P(*t), P(*b), P(*s), geo, sky, seed=i)
        res[f]['objects'].append({'name': name, 'kind': kind, 'el': r0[0], 'lo': mc['lo'], 'hi': mc['hi']})
json.dump(res, open('results/synth/measured.json', 'w'), indent=1)          # saved before the truth is opened
truth = {t['frame']: t for t in json.load(open('results/synth/truth.json'))}
for f in res:
    T = truth[f]; print('scene %d (%s ground): true Sun height %.2f | skyline fit roll %.2f pitch %.2f, true %.2f %.2f' % (f, 'flat' if T['amp'] == 0 else 'rolling', T['sun_height'], res[f]['skyline']['roll'], res[f]['skyline']['pitch'], T['roll'], T['pitch']))
    for o in res[f]['objects']:
        err = o['el'] - T['sun_height']; inside = o['lo'] <= T['sun_height'] <= o['hi']
        print('   %-7s measured %5.1f (68%%: %4.1f to %4.1f)  error %+5.1f  truth inside bar: %s' % (o['name'], o['el'], o['lo'], o['hi'], err, inside)); o['err'] = err; o['inside'] = bool(inside)
    for kind in ('pole', 'rock'):
        e = np.array([o['err'] for o in res[f]['objects'] if o['kind'] == kind]); print('   %ss: mean error %+.1f, spread %.1f, worst %.1f, truth inside bar %d of %d' % (kind, e.mean(), e.std(), np.abs(e).max(), sum(o['inside'] for o in res[f]['objects'] if o['kind'] == kind), len(e)))
json.dump({'measured': res, 'truth': list(truth.values())}, open('results/synth/scored.json', 'w'), indent=1)
