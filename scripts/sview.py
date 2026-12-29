"""Stack several gridded crops of a drawn scene into one picture. Usage: sview.py frame out x0,y0,x1,y1,up [...]
Crops are packed left to right, top to bottom, in the order given, separated by white bars. Blue lines every 200 raw px, red every 1000."""
import sys, numpy as np; sys.path.insert(0, 'scripts')
import synth2
from load import load, save_png
frame = int(sys.argv[1]); tiles = []
for a in sys.argv[3:]:
    x0, y0, x1, y1, up = [int(v) for v in a.split(',')]; synth2.view(frame, 'work/_t.png', x0, y0, x1, y1, grid=200, down=1, up=up)
    im = np.load('raw%d/q.npy' % frame, mmap_mode='r'); c = np.array(im[y0 // 4:y1 // 4, x0 // 4:x1 // 4]); c = np.repeat(np.repeat(c, up, 0), up, 1)
    p = (c / 34000).clip(0, 1) ** 0.5 * 255; p = np.stack([p] * 3, -1); k = up / 4
    for gx in range((x0 // 200 + 1) * 200, x1, 200): p[:, min(p.shape[1] - 1, int((gx - x0) * k))] = [255, 0, 0] if gx % 1000 == 0 else [60, 110, 200]
    for gy in range((y0 // 200 + 1) * 200, y1, 200): p[min(p.shape[0] - 1, int((gy - y0) * k)), :] = [255, 0, 0] if gy % 1000 == 0 else [60, 110, 200]
    tiles.append(p)
Wmax = 1500; rows = [[]]
for t in tiles:
    if rows[-1] and sum(q.shape[1] + 12 for q in rows[-1]) + t.shape[1] > Wmax: rows.append([])
    rows[-1].append(t)
hs = [max(q.shape[0] for q in r) for r in rows]; sheet = np.full((sum(hs) + 12 * len(rows), Wmax, 3), 255.0); y = 0; pos = []
for r, hh in zip(rows, hs):
    x = 0
    for q in r: sheet[y:y + q.shape[0], x:x + q.shape[1]] = q; pos.append((x, y)); x += q.shape[1] + 12
    y += hh + 12
save_png(sheet, sys.argv[2]); print(sheet.shape[:2], pos)
