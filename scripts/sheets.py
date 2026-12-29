"""Contact sheets of the magazine's previews, 12 per sheet, each tile labelled by position. Usage: sheets.py"""
import sys, numpy as np; sys.path.insert(0, 'scripts')
from load import load, save_png
frames = list(range(5850, 5971)); T = 440
for s in range(0, len(frames), 12):
    sheet = np.zeros((3 * T, 4 * T, 3), np.uint8)
    for k, n in enumerate(frames[s:s + 12]):
        a = load('previews/bmp/AS11-40-%d.bmp' % n); h, w = a.shape[:2]; m = min(h, w, T); y0 = (h - m) // 2; x0 = (w - m) // 2
        r, c = divmod(k, 4); sheet[r * T:r * T + m, c * T:c * T + m] = a[y0:y0 + m, x0:x0 + m]; sheet[r * T:r * T + 3, c * T:(c + 1) * T] = [255, 0, 0]; sheet[r * T:(r + 1) * T, c * T:c * T + 3] = [255, 0, 0]
    save_png(sheet, 'work/sheets/s%d.png' % frames[s]); print(frames[s], frames[s:s + 12][-1])
