"""Clean rerun, step 1: frame centre, cross-mark spacing (across and up-down), and skyline for each pan frame. Usage: pan_clean_geo.py  -> results/panscale2/geo.json"""
import sys, json, math, os; sys.path.insert(0, 'scripts')
import numpy as np
from load import load, lin
S0 = 752.25; HALF = 5260 * S0 / 2020.8; FR = [n for n in range(5905, 5916) if os.path.exists('work/pan2bmp/%d.bmp' % n)]
def box(a, k, axis): c = np.cumsum(np.insert(a, 0, 0, axis=axis), axis=axis); n = a.shape[axis]; lo = np.clip(np.arange(n) - k, 0, n); hi = np.clip(np.arange(n) + k + 1, 0, n); return (np.take(c, hi, axis) - np.take(c, lo, axis)) / np.expand_dims(hi - lo, 1 - axis if a.ndim == 2 else 0)
def edges(Y):
    def step(prof, lo, hi, sign): p = np.convolve(prof, np.ones(5) / 5, 'same'); g = sign * (p[lo + 4:hi + 4] - p[lo - 4:hi - 4]); return lo + int(np.argmax(g))
    H, W = Y.shape; rowp = np.percentile(Y[:, 900:3500:4], 80, axis=1); yb = step(rowp, 3300, H - 10, -1); colp = np.percentile(Y[yb - 700:yb - 40:4], 80, axis=0); xl = step(colp, 10, 800, +1); xr = step(colp, 3600, W - 10, -1); return (xl + xr) / 2, yb - HALF, xr - xl
def cross_score(Y, x, y, r=34):
    """Best cross position within +-r of (x, y): dark thin arms 30 px each way on brighter ground. Returns (score, x, y) with sub-pixel position."""
    x, y = int(round(x)), int(round(y)); m = r + 45
    if not (m < x < Y.shape[1] - m and m < y < Y.shape[0] - m): return None
    C = Y[y - m:y + m + 1, x - m:x + m + 1]; h = box(box(C, 30, 1), 1, 0); v = box(box(C, 30, 0), 1, 1); bg = (np.roll(h, 7, 0) + np.roll(h, -7, 0) + np.roll(v, 7, 1) + np.roll(v, -7, 1)) / 4; s = 1 - np.maximum(h, v) / np.maximum(bg, 1e-4); s = s[45:-45, 45:-45]
    i, j = np.unravel_index(np.argmax(s), s.shape)
    if not (0 < i < s.shape[0] - 1 and 0 < j < s.shape[1] - 1) or bg[45 + i, 45 + j] < 0.01: return None
    def sub(l, c, rr): d = l - 2 * c + rr; return 0.5 * (l - rr) / d if d != 0 else 0.0
    return float(s[i, j]), x - r + j + sub(s[i, j - 1], s[i, j], s[i, j + 1]), y - r + i + sub(s[i - 1, j], s[i, j], s[i + 1, j])
def skyline(Y, cx, cy):
    y0 = max(int(cy - HALF) + 12, 0); pts = []; g = np.median(Y[int(cy):int(cy) + 800, int(cx) - 1500:int(cx) + 1500])
    for x in range(int(cx - HALF) + 40, int(cx + HALF) - 40, 8):
        col = Y[y0:int(cy) + 900, x - 2:x + 3].mean(1); sky = np.median(col[:60])
        if sky > 0.25 * g: continue
        thr = sky + 0.3 * (g - sky); run = np.convolve((col > thr).astype(float), np.ones(24) / 24, 'valid'); k = np.where(run > 0.9)[0]
        if len(k) and k[0] > 6: pts.append((x, y0 + k[0]))
    if len(pts) < 60: return None
    P = np.array(pts, float); rng = np.random.default_rng(1); best = (0, None)
    for _ in range(600):
        a, b = P[rng.choice(len(P), 2, replace=False)]
        if abs(a[0] - b[0]) < 300: continue
        m = (b[1] - a[1]) / (b[0] - a[0]); c = a[1] - m * a[0]; inl = np.abs(P[:, 1] - (m * P[:, 0] + c)) < 10
        if inl.sum() > best[0]: best = (inl.sum(), inl)
    if best[1] is None or best[0] < 0.4 * len(P): return None
    inl = best[1]; m, c = np.polyfit(P[inl, 0], P[inl, 1], 1); return {'a': float(c), 'b': float(m), 'inliers': int(inl.sum()), 'columns': len(P)}
if __name__ == '__main__':
    out = {}; os.makedirs('results/panscale2', exist_ok=True)
    for n in FR:
        Y = lin(load('work/pan2bmp/%d.bmp' % n)).mean(2); ex, ey, w = edges(Y); I, X = [], []
        for j in range(-2, 3):
            for i in range(-2, 3):
                c = cross_score(Y, ex + i * S0, ey + j * S0)
                if c and c[0] > 0.12: I.append((i, j, 1)); X.append(c[1:])
        I = np.array(I, float); X = np.array(X); M, *_ = np.linalg.lstsq(I, X, rcond=None); res = X - I @ M; keep = np.hypot(*res.T) < 6
        M, *_ = np.linalg.lstsq(I[keep], X[keep], rcond=None); res = X[keep] - I[keep] @ M; sx = float(np.hypot(*M[0])); sy = float(np.hypot(*M[1])); cx, cy = float(M[2][0]), float(M[2][1]); sk = skyline(Y, cx, cy)
        out[n] = {'cx': cx, 'cy': cy, 'sx': sx, 'sy': sy, 'crosses': int(keep.sum()), 'cross_rms': float(np.sqrt((res ** 2).sum(1).mean())), 'edge_centre': [float(ex), float(ey)], 'width': float(w), 'sky': sk}
        print(n, 'crosses %2d rms %.2f | centre %.1f %.1f (edges %.0f %.0f, width %.0f vs %.0f) | spacing across %.2f up-down %.2f (%.2f%%, %.2f%% from 752.25; differ %.2f%%) | skyline y=%.0f%+.4fx inliers %d of %d' % (keep.sum(), out[n]['cross_rms'], cx, cy, ex, ey, w, 2 * HALF, sx, sy, (sx / S0 - 1) * 100, (sy / S0 - 1) * 100, (sx / sy - 1) * 100, *((sk['a'], sk['b'], sk['inliers'], sk['columns']) if sk else (0, 0, 0, 0))), 'NO SKYLINE' if not sk else '', flush=True)
    json.dump(out, open('results/panscale2/geo.json', 'w'), indent=1)
