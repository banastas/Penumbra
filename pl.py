"""Pilot pipeline: shared functions. Run from the repo root with the Ghost venv python -I."""
import numpy as np, json, os, sys, math
sys.path.insert(0, '.')
from rawload import rawload
from load import save_png

F_PX = 61.1 * 200.0      # 60 mm Biogon, calibrated focal length about 61.1 mm, at 200 px/mm
GRID = 2000.0            # cross marks are 10 mm apart

def path(n): return 'raw%d/AS11-40-%d.tif' % (n, n)

def quarter(n):
    """Green channel averaged 4x4, cached as .npy next to the scan."""
    p = 'raw%d/q.npy' % n
    if os.path.exists(p): return np.load(p, mmap_mode='r')
    a, _, _ = rawload(path(n)); H, W = a.shape[0] // 4 * 4, a.shape[1] // 4 * 4
    out = np.zeros((H // 4, W // 4), np.float32)
    for y0 in range(0, H, 2000):
        y1 = min(H, y0 + 2000); g = np.asarray(a[y0:y1, :W, 1], dtype=np.float32)
        out[y0 // 4:y1 // 4] = g.reshape((y1 - y0) // 4, 4, W // 4, 4).mean((1, 3))
    np.save(p, out); return out

def boxmean(a, k):
    """Mean over a (2k+1) square, by cumulative sums."""
    p = np.pad(a, k, mode='edge').astype(np.float64); c = p.cumsum(0).cumsum(1)
    c = np.pad(c, ((1, 0), (1, 0))); n = 2 * k + 1
    return ((c[n:, n:] - c[:-n, n:] - c[n:, :-n] + c[:-n, :-n]) / n / n).astype(np.float32)

def linemean(a, k, axis):
    p = np.pad(a, [(k, k) if i == axis else (0, 0) for i in range(2)], mode='edge').astype(np.float64)
    c = np.cumsum(p, axis); c = np.pad(c, [(1, 0) if i == axis else (0, 0) for i in range(2)]); n = 2 * k + 1
    sl = lambda s: tuple(s if i == axis else slice(None) for i in range(2))
    return ((c[sl(slice(n, None))] - c[sl(slice(None, -n))]) / n).astype(np.float32)

def _dip(prof):
    """Narrow dark line in a 1-D profile: position and strength in robust sigmas."""
    k = 9; pad = np.pad(prof, k, mode='edge'); med = np.array([np.median(pad[i:i + 2 * k + 1]) for i in range(len(prof))])
    sm = np.convolve(prof, np.ones(3) / 3, 'same'); d = (med - sm) / np.maximum(med, 50); d[:3] = 0; d[-3:] = 0
    i = int(d.argmax()); rest = np.delete(d, range(max(0, i - 6), min(len(d), i + 7)))
    sig = 1.4826 * np.median(np.abs(rest - np.median(rest))) + 1e-6
    return i, float((d[i] - np.median(rest)) / sig), float(d[i])

def crosses(n, verbose=False, start=None):
    """Find the 25 cross marks at full resolution. Each is a line 4 px wide with arms about 100 px each way
    (the centre one is longer). Returns centre (raw px), spacing, rotation, and the marks found."""
    a, _, _ = rawload(path(n)); ARM = 90
    P = np.array([[7132.0, 7348.0], [2003.0, 0.0], [0.0, 2003.0]])     # centre, step per column, step per row
    if start is not None: P[0] = start                                 # rough centre read off a preview, when the frame sits elsewhere on the scan
    def node(i, j, r):
        x, y = P[0] + i * P[1] + j * P[2]; x, y = int(round(x)), int(round(y))
        if y - r - ARM < 0 or x - r - ARM < 0 or y + r + ARM >= a.shape[0] or x + r + ARM >= a.shape[1]: return None
        w = np.asarray(a[y - r - ARM:y + r + ARM + 1, x - r - ARM:x + r + ARM + 1, 1], dtype=np.float32)
        iy, zy, _ = _dip(w[ARM:-ARM, :].mean(1)); ix, zx, _ = _dip(w[:, ARM:-ARM].mean(0))
        return (i, j, x - r + ix, y - r + iy, min(zx, zy), x, y)
    ij = [(i, j) for j in range(-2, 3) for i in range(-2, 3)]
    f0 = [f for f in (node(i, j, 450) for i, j in ij) if f and f[4] > 8]         # coarse: where is the grid?
    if len(f0) >= 3:
        off = np.array([(f[2] - f[5], f[3] - f[6]) for f in f0]); med = np.median(off, 0)
        if (np.hypot(*(off - med).T) < 60).sum() >= 3: P[0] += med
    good = []
    for r, zmin in ((70, 6), (25, 6), (12, 6)):
        f = [g for g in (node(i, j, r) for i, j in ij) if g and g[4] > zmin]
        if len(f) < 4: break
        A = np.array([[1, g[0], g[1]] for g in f], float); XY = np.array([[g[2], g[3]] for g in f], float)
        for _ in range(8):
            Pn = np.linalg.lstsq(A, XY, rcond=None)[0]; res = np.hypot(*(A @ Pn - XY).T); keep = res < max(5, 3 * np.median(res))
            if keep.all() or keep.sum() < 4: break
            A, XY = A[keep], XY[keep]
        P = Pn; good = (A, XY, res[keep] if not keep.all() else res)
    if not good: return {'frame': n, 'found': 0}
    A, XY, res = good
    free = float((np.hypot(*P[1]) + np.hypot(*P[2])) / 2)
    # rigid fit with the scanner's own scale (2020.8 px per 10 mm, from frames with 20+ marks)
    S0 = 2020.8; ang = math.atan2(P[1, 1], P[1, 0])
    for _ in range(3):
        c, s_ = math.cos(ang), math.sin(ang); M = S0 * np.stack([A[:, 1] * c - A[:, 2] * s_, A[:, 1] * s_ + A[:, 2] * c], 1)
        t = (XY - M).mean(0); d = XY - t; ang += float(np.mean((M[:, 0] * d[:, 1] - M[:, 1] * d[:, 0]) / np.maximum((M ** 2).sum(1), 1)[np.newaxis][0].clip(1)) if (M ** 2).sum() > 0 else 0)
    c, s_ = math.cos(ang), math.sin(ang); M = S0 * np.stack([A[:, 1] * c - A[:, 2] * s_, A[:, 1] * s_ + A[:, 2] * c], 1); t = (XY - M).mean(0)
    res = np.hypot(*(XY - t - M).T)
    if np.sqrt((res ** 2).mean()) > 3:      # some false marks: fall back to the scanner's usual rotation and a median position
        ang = math.radians(-0.30); c, s_ = math.cos(ang), math.sin(ang); M = S0 * np.stack([A[:, 1] * c - A[:, 2] * s_, A[:, 1] * s_ + A[:, 2] * c], 1)
        T = XY - M; votes = [(np.hypot(*(T - t0).T) < 6).sum() for t0 in T]; t = T[int(np.argmax(votes))]
        ok = np.hypot(*(T - t).T) < 6; t = T[ok].mean(0); A, XY, M = A[ok], XY[ok], M[ok]; res = np.hypot(*(XY - t - M).T)
    P = np.array([t, [S0 * c, S0 * s_], [-S0 * s_, S0 * c]])
    fin = [g for g in (node(i, j, 10) for i, j in ij) if g and g[4] > 5]
    if len(fin) >= 3:
        A = np.array([[1, g[0], g[1]] for g in fin], float); XY = np.array([[g[2], g[3]] for g in fin], float)
        M = S0 * np.stack([A[:, 1] * c - A[:, 2] * s_, A[:, 1] * s_ + A[:, 2] * c], 1); t = np.median(XY - M, 0); res = np.hypot(*(XY - t - M).T)
        ok = res < 5; A, XY, res = A[ok], XY[ok], res[ok]; P[0] = t
    return {'frame': n, 'found': int(len(A)), 'cx': float(P[0, 0]), 'cy': float(P[0, 1]), 'spacing': S0, 'free_spacing': free,
            'rot_deg': float(math.degrees(math.atan2(P[1, 1], P[1, 0]))), 'rms': float(np.sqrt((res ** 2).mean())),
            'crosses': [(int(r[1]), int(r[2]), float(x), float(y)) for r, (x, y) in zip(A, XY)]}

def skyline(n, geo):
    """Fit a straight skyline. Returns roll (deg), pitch (deg, + = camera tilted down), rms (raw px), or None."""
    q = np.asarray(quarter(n)); H, W = q.shape
    x0, x1 = int((geo['cx'] - 5300) / 4), int((geo['cx'] + 5300) / 4); y0, y1 = int((geo['cy'] - 5300) / 4), int((geo['cy'] + 5300) / 4)
    sm = boxmean(q, 3); pts = []
    for x in range(x0 + 20, x1 - 20, 8):
        col = sm[y0 + 20:y1 - 20, x]; sky = np.median(col[:60]);
        if sky > 1500: continue                      # top of the column is not sky
        thr = max(2.5 * sky, sky + 300.0); run = np.convolve((col > thr).astype(np.float32), np.ones(24) / 24, 'valid')
        k = np.where(run > 0.9)[0]
        if len(k): pts.append((4.0 * x + 2, 4.0 * (y0 + 20 + k[0]) + 2))
    if len(pts) < 40: return None
    P = np.array(pts); rng = np.random.default_rng(1); best = (0, None)
    for _ in range(600):
        a, b = P[rng.choice(len(P), 2, replace=False)]
        if abs(a[0] - b[0]) < 800: continue
        m = (b[1] - a[1]) / (b[0] - a[0]); c = a[1] - m * a[0]; inl = np.abs(P[:, 1] - (m * P[:, 0] + c)) < 40
        if inl.sum() > best[0]: best = (inl.sum(), inl)
    if best[1] is None or best[0] < 0.35 * len(P): return None
    inl = best[1]; m, c = np.polyfit(P[inl, 0], P[inl, 1], 1); rms = float(np.sqrt(((P[inl, 1] - (m * P[inl, 0] + c)) ** 2).mean()))
    roll = math.degrees(math.atan(m)); yc = m * geo['cx'] + c
    pitch = math.degrees(math.atan((geo['cy'] - yc) * math.cos(math.atan(m)) / F_PX))   # + when skyline is above centre
    return {'roll': roll, 'pitch': pitch, 'rms': rms, 'm': float(m), 'c': float(c), 'inliers': int(inl.sum()), 'columns': len(P)}

def rays(pts, geo, roll, pitch):
    """Pixel -> (azimuth rad, elevation rad) in a level frame. pitch + = optical axis below the skyline."""
    p = np.atleast_2d(np.asarray(pts, float)); x = p[:, 0] - geo['cx']; y = p[:, 1] - geo['cy']
    F_PX = 61.1 * geo.get('spacing', GRID) / 10.0
    r = math.radians(roll); xr = x * math.cos(r) + y * math.sin(r); yr = -x * math.sin(r) + y * math.cos(r)
    v = np.stack([xr, -yr, np.full(len(p), F_PX)], 1); v /= np.linalg.norm(v, axis=1)[:, None]
    t = math.radians(pitch); ct, st = math.cos(t), math.sin(t)       # tilt the axis down by pitch
    up = v[:, 1] * ct - v[:, 2] * st; fw = v[:, 1] * st + v[:, 2] * ct
    return np.arctan2(v[:, 0], fw), np.arcsin(np.clip(up, -1, 1))

def ground(pts, geo, roll, pitch):
    """Pixel -> ground position in units of camera height (x right, z forward). NaN if at or above the skyline."""
    az, el = rays(pts, geo, roll, pitch); rng = np.where(el < -1e-4, 1 / np.tan(-el), np.nan)
    return np.stack([rng * np.sin(az), rng * np.cos(az)], 1)

def sun_height(top, base, tip, geo, roll, pitch):
    """Sun elevation (deg) from one object's top, base, and shadow tip; also shadow bearing (deg) and range of the base."""
    B = ground([base], geo, roll, pitch)[0]; S = ground([tip], geo, roll, pitch)[0]
    azT, elT = rays([top], geo, roll, pitch); rB = float(np.hypot(*B))
    T = np.array([rB * math.sin(azT[0]), rB * math.cos(azT[0])]); Hh = 1 + rB * math.tan(elT[0])   # height above ground, camera heights
    L = float(np.hypot(*(S - T)))
    return math.degrees(math.atan2(Hh, L)), math.degrees(math.atan2(S[0] - T[0], S[1] - T[1])), rB, Hh, L

def mc_sun(top, base, tip, geo, sky, N=2000, jit=15, tilt=2.0, seed=0):
    rng = np.random.default_rng(seed); out = []
    for _ in range(N):
        j = lambda p: (p[0] + rng.uniform(-jit, jit), p[1] + rng.uniform(-jit, jit))
        r = sun_height(j(top), j(base), j(tip), geo, sky['roll'] + rng.uniform(-tilt, tilt), sky['pitch'] + rng.uniform(-tilt, tilt))
        if all(np.isfinite(r)) and r[3] > 0: out.append(r[:2])
    o = np.array(out);
    if len(o) < N / 2: return None
    lo, med, hi = np.percentile(o[:, 0], [16, 50, 84]); return {'el': float(med), 'lo': float(lo), 'hi': float(hi), 'bearing': float(np.median(o[:, 1])), 'ok_share': len(o) / N}

def vecs(pts, geo, roll, pitch):
    """Pixel -> unit vector in a level frame (x right, y up, z forward)."""
    az, el = rays(pts, geo, roll, pitch); return np.stack([np.cos(el) * np.sin(az), np.sin(el), np.cos(el) * np.cos(az)], 1)

def sun_lines(tops, tips, geo, roll, pitch):
    """Light direction from tops and shadow tips of two or more objects, with no ground points.
    Each top and tip, with the camera, span a plane; the light direction is the line the planes share.
    Returns elevation (deg), azimuth from the view direction (deg), and the rms angle (deg) by which the planes miss that line."""
    n = np.cross(vecs(tops, geo, roll, pitch), vecs(tips, geo, roll, pitch)); n /= np.linalg.norm(n, axis=1)[:, None]
    d = np.linalg.svd(n)[2][-1]; d = d if d[1] > 0 else -d
    return math.degrees(math.asin(d[1])), math.degrees(math.atan2(d[0], d[2])), float(np.degrees(np.sqrt(np.mean(np.arcsin(np.clip(n @ d, -1, 1)) ** 2))))

def mc_lines(tops, tips, geo, sky, N=2000, jit=15, tilt=0.5, seed=0):
    rng = np.random.default_rng(seed); T = np.asarray(tops, float); S = np.asarray(tips, float)
    o = np.array([sun_lines(T + rng.uniform(-jit, jit, T.shape), S + rng.uniform(-jit, jit, S.shape), geo, sky['roll'] + rng.uniform(-tilt, tilt), sky['pitch'] + rng.uniform(-tilt, tilt))[:2] for _ in range(N)])
    lo, med, hi = np.percentile(o[:, 0], [16, 50, 84]); return {'el': float(med), 'lo': float(lo), 'hi': float(hi), 'az': float(np.median(o[:, 1]))}

def preview(n, out, x0=None, y0=None, x1=None, y1=None, step=12, grid=1000, gamma=0.4, marks=()):
    a, _, _ = rawload(path(n)); x0 = x0 or 0; y0 = y0 or 0; x1 = x1 or a.shape[1]; y1 = y1 or a.shape[0]
    s = a[y0:y1:step, x0:x1:step].astype(np.float64); p = (s / max(np.percentile(s, 99.9), 1)).clip(0, 1) ** gamma * 255
    if grid:
        for g in range((x0 // grid + 1) * grid, x1, grid): p[:, (g - x0) // step] = [255, 0, 0]
        for g in range((y0 // grid + 1) * grid, y1, grid): p[(g - y0) // step, :] = [255, 0, 0]
    for (mx, my, col) in marks:
        cx, cy = int((mx - x0) / step), int((my - y0) / step)
        if 3 <= cy < p.shape[0] - 3 and 3 <= cx < p.shape[1] - 3: p[cy - 3:cy + 4, cx - 3:cx + 4] = col
    save_png(p, out); return p.shape

def grain_tiles(n, geo, B=32):
    """Grain against brightness over the whole picture area. Returns share of flat tiles more than 25% off the frame's own curve."""
    a, _, _ = rawload(path(n)); x0, x1 = int(geo['cx'] - 5200), int(geo['cx'] + 5200); y0, y1 = int(geo['cy'] - 5200), int(geo['cy'] + 5200)
    M, S, XY = [], [], []
    for ya in range(y0, y1 - B, 1024):
        yb = min(y1, ya + 1024) // 1 ; g = np.asarray(a[ya:yb, x0:x1, 1], dtype=np.float32); H, W = (g.shape[0] // B) * B, (g.shape[1] // B) * B; g = g[:H, :W]
        d = np.zeros_like(g); d[:, 1:-1] = g[:, 1:-1] - 0.5 * (g[:, :-2] + g[:, 2:])
        gb = g.reshape(H // B, B, W // B, B).swapaxes(1, 2).reshape(-1, B * B); db = d.reshape(H // B, B, W // B, B).swapaxes(1, 2).reshape(-1, B * B)
        m = gb.mean(1); s = 1.4826 * np.median(np.abs(db - np.median(db, 1, keepdims=True)), 1)
        sub = gb.reshape(-1, B // 8, 8, B // 8, 8).mean((2, 4)).reshape(len(m), -1); flat = (sub.max(1) - sub.min(1)) < 0.35 * np.maximum(m, 50)
        yy, xx = np.meshgrid(np.arange(H // B), np.arange(W // B), indexing='ij')
        M.append(m[flat]); S.append(s[flat]); XY.append(np.stack([x0 + xx.ravel()[flat] * B, ya + yy.ravel()[flat] * B], 1))
    m = np.concatenate(M); s = np.concatenate(S); xy = np.concatenate(XY); ok = (m > 700) & (m < 60000) & (s > 0); m, s, xy = m[ok], s[ok], xy[ok]
    lm = np.log(m); bins = np.linspace(lm.min(), lm.max() + 1e-6, 25); idx = np.digitize(lm, bins) - 1; ratio = np.full(len(m), np.nan)
    for b in range(24):
        k = idx == b
        if k.sum() >= 30: ratio[k] = s[k] / np.median(s[k])
    v = np.isfinite(ratio); off = v & ((ratio > 1.25) | (ratio < 0.75))
    return {'tiles': int(v.sum()), 'off_share': float(off.sum() / max(v.sum(), 1)), 'low_share': float((v & (ratio < 0.75)).sum() / max(v.sum(), 1)),
            'high_share': float((v & (ratio > 1.25)).sum() / max(v.sum(), 1)), 'off_xy': xy[off].tolist(), 'spread': float(np.nanstd(np.log(ratio[v])))}
