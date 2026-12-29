"""Sun's height from the marked objects, with error bars. Usage: pilot_measure.py"""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, pl
picks = json.load(open('results/pilot/picks.json')); res = {}
for n in sorted(k for k in picks if k[0] != '_'):
    p = picks[n]; auto = json.load(open('results/pilot/auto_%s.json' % n)) if __import__('os').path.exists('results/pilot/auto_%s.json' % n) else None
    if 'objects' not in p: res[n] = {'usable': False, 'why': p.get('unusable')}; continue
    geo = auto['geo']; sky = auto.get('skyline')
    if not sky: res[n] = {'usable': False, 'why': 'no skyline'}; continue
    out = []
    for i, o in enumerate(p['objects']):
        r0 = pl.sun_height(o['top'], o['base'], o['tip'], geo, sky['roll'], sky['pitch']); mc = pl.mc_sun(o['top'], o['base'], o['tip'], geo, sky, seed=i)
        out.append({'name': o['name'], 'el': r0[0], 'range_camera_heights': r0[2], 'height_camera_heights': r0[3], 'mc': mc})
        print(n, '%-28s el %5.1f  range %4.1f  height %.3f  ' % (o['name'], r0[0], r0[2], r0[3]), ('68%%: %.1f to %.1f (median %.1f)' % (mc['lo'], mc['hi'], mc['el'])) if mc else 'no stable answer')
    res[n] = {'usable': True, 'objects': out, 'pitch': sky['pitch'], 'roll': sky['roll']}
json.dump(res, open('results/pilot/sun_height.json', 'w'), indent=1)
