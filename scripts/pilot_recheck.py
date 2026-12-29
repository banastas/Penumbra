"""Recheck of the pilot after the cross-mark finder fault. Usage: pilot_recheck.py
The finder used to start from one fixed centre, but the picture sits at a different height on each scan.
Here it starts from a centre confirmed against the picture's bottom edge (or, for 5850, the long-armed centre cross seen by eye),
then the skyline and the Sun's height are recomputed from the pilot's original marks. No mark is changed."""
import sys, json; sys.path.insert(0, 'scripts')
import pl
START = {5850: (7150, 7840), 5874: (7089, 7972), 5886: (7067, 8658), 5910: (7083, 8284), 5934: (7094, 7997), 5946: (7064, 7083), 5958: (7122, 7460)}
picks = json.load(open('results/pilot/picks.json')); old = json.load(open('results/pilot/sun_height.json')); res = {}
for n, st in START.items():
    oa = json.load(open('results/pilot/auto_%d.json' % n)); og = oa['geo']; g = pl.crosses(n, start=st); sky = pl.skyline(n, g)
    R = {'old_centre': [og.get('cx'), og.get('cy')], 'old_found': og.get('found'), 'new_centre': [g['cx'], g['cy']], 'new_found': g['found'],
         'old_skyline': oa.get('skyline') and {k: oa['skyline'][k] for k in ('roll', 'pitch')}, 'new_skyline': sky and {k: sky[k] for k in ('roll', 'pitch')}, 'objects': []}
    print(n, 'centre (%s, %s) %s marks -> (%.0f, %.0f) %d marks | pitch %s -> %s' % (og.get('cx') and round(og['cx']), og.get('cy') and round(og['cy']), og.get('found'), g['cx'], g['cy'], g['found'],
          oa.get('skyline') and round(oa['skyline']['pitch'], 2), sky and round(sky['pitch'], 2)))
    for i, o in enumerate(picks[str(n)].get('objects', [])):
        r0 = pl.sun_height(o['top'], o['base'], o['tip'], g, sky['roll'], sky['pitch']); mc = pl.mc_sun(o['top'], o['base'], o['tip'], g, sky, seed=i)
        oo = old[str(n)]['objects'][i]; R['objects'].append({'name': o['name'], 'old_el': oo['el'], 'old_bar': [oo['mc']['lo'], oo['mc']['hi']] if oo['mc'] else None, 'new_el': r0[0], 'new_bar': [mc['lo'], mc['hi']] if mc else None})
        print('    %-28s %5.1f (%s)  ->  %5.1f (%s)' % (o['name'], oo['el'], '%.1f to %.1f' % (oo['mc']['lo'], oo['mc']['hi']) if oo['mc'] else '-', r0[0], '%.1f to %.1f' % (mc['lo'], mc['hi']) if mc else '-'))
    res[n] = R
json.dump(res, open('results/pilot/recheck.json', 'w'), indent=1)
