"""Automatic part of the pilot: cross marks, skyline, grain, and a gridded preview. Usage: pilot_auto.py 5850 5862 ..."""
import sys, json, os; sys.path.insert(0, 'scripts')
import pl
os.makedirs('results/pilot', exist_ok=True)
for n in map(int, sys.argv[1:]):
    g = pl.crosses(n); out = {'frame': n, 'geo': g}
    if 'cx' in g:
        out['skyline'] = pl.skyline(n, g); t = pl.grain_tiles(n, g); out['grain'] = {k: v for k, v in t.items() if k != 'off_xy'}; out['grain_off_xy'] = t['off_xy'][:4000]
    json.dump(out, open('results/pilot/auto_%d.json' % n, 'w'))
    pl.preview(n, 'work/p%d.png' % n, marks=[(c[2], c[3], [0, 255, 0]) for c in g.get('crosses', [])])
    print(n, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in g.items() if k != 'crosses'})
    print('   skyline', out.get('skyline')); print('   grain', out.get('grain'))
