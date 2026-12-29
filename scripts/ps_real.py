"""Photographer's-shadow test, real frames: automatic glow fit on the 1100 x 1240 previews. Usage: ps_real.py
Reads results/ps/real_geo.json (frame centre from the picture edges, skyline fit). Saves results/ps/real_fit.json."""
import sys, json; sys.path.insert(0, 'scripts')
import numpy as np, ps
from load import load, lin
geo = json.load(open('results/ps/real_geo.json')); out = {}
for n in (5882, 5906, 5930, 5941, 5961, 5928, 5962):
    g = geo[str(n)]; a = lin(load('work/pv/%d.bmp' % n)).mean(2)
    try: fit = ps.glow_fit(a, g['cx'], g['cy'], g['skyline'])
    except Exception as e: print(n, 'fit failed:', e, flush=True); out[n] = None; continue
    out[n] = fit; print(n, 'glow height %.2f (%.1f to %.1f) bearing %+.1f k %.2f rms %.3f n %d centre px %.0f %.0f' % (fit['height'], fit['height_lo'], fit['height_hi'], fit['bearing'], fit['k'], fit['rms'], fit['n'], *fit['centre_px']), flush=True)
json.dump(out, open('results/ps/real_fit.json', 'w'), indent=1)
