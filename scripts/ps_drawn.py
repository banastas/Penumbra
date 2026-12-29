"""Photographer's-shadow test, drawn scenes: automatic glow fit. Usage: ps_drawn.py
Finds the frame centre and skyline from each picture, fits the glow centre, and saves results/ps/drawn_fit.json. Does not open the truth."""
import sys, json; sys.path.insert(0, 'scripts')
import numpy as np, ps
out = {}
for n in range(9101, 9110):
    img = np.load('raw%d/p.npy' % n).astype(float); cx, cy, w = ps.frame_centre(img); sky = ps.skyline(img, cx, cy); fit = ps.glow_fit(img, cx, cy, sky)
    out[n] = {'cx': cx, 'cy': cy, 'width': w, 'skyline': sky, 'glow': fit}
    print(n, 'centre %.1f %.1f width %.1f | roll %+.2f pitch %.2f rms %.2f | glow height %.2f (%.1f to %.1f) bearing %+.1f k %.2f' % (cx, cy, w, sky['roll'], sky['pitch'], sky['rms'], fit['height'], fit['height_lo'], fit['height_hi'], fit['bearing'], fit['k']), flush=True)
json.dump(out, open('results/ps/drawn_fit.json', 'w'), indent=1)
