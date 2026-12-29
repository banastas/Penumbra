"""Photographer's-shadow test: shared code. Works at preview scale (1100 x 1240 px, about 12.92 scan px per px).
Camera model is pl.rays (level frame: x right, y up, z forward; roll and pitch in degrees, pitch + = axis below the skyline)."""
import sys, math, json; sys.path.insert(0, 'scripts')
import numpy as np, pl
SCALE = 14213 / 1100.0; F = 61.1 * 202.08 / SCALE; HALF = 5260 / SCALE          # focal length and picture half-size in preview px
H_HEAD, C_CAM, F_FWD = 1.90, 1.40, 0.20                                          # head top, camera lens height, camera in front of the body axis (m)

def geo(cx, cy): return {'cx': float(cx), 'cy': float(cy), 'spacing': F / 6.11}

def skyline(img, cx, cy):
    """Straight-line fit to the ground/sky boundary. img is linear brightness, 2-D. Returns roll, pitch, rms (px), points used."""
    x0, x1 = int(cx - HALF + 8), int(cx + HALF - 8); y0 = int(cy - HALF + 6); y1 = int(cy + HALF - 6); pts = []; g = np.median(img[int(cy):y1, x0:x1])
    for x in range(x0, x1, 2):
        col = img[max(0, y0):y1, x - 1:x + 2].mean(1); sky = np.median(col[:25])
        if sky > 0.25 * g: continue
        thr = sky + 0.3 * (g - sky); run = np.convolve((col > thr).astype(float), np.ones(8) / 8, 'valid'); k = np.where(run > 0.9)[0]
        if len(k) and k[0] > 3:
            j = k[0]; a, b = col[j - 1], col[j]; pts.append((x, max(0, y0) + j - 1 + (thr - a) / (b - a) if b > a else max(0, y0) + j))
    if len(pts) < 40: return None
    P = np.array(pts, float); rng = np.random.default_rng(1); best = (0, None)
    for _ in range(500):
        a, b = P[rng.choice(len(P), 2, replace=False)]
        if abs(a[0] - b[0]) < 80: continue
        m = (b[1] - a[1]) / (b[0] - a[0]); c = a[1] - m * a[0]; inl = np.abs(P[:, 1] - (m * P[:, 0] + c)) < 3
        if inl.sum() > best[0]: best = (inl.sum(), inl)
    if best[1] is None or best[0] < 0.35 * len(P): return None
    inl = best[1]; m, c = np.polyfit(P[inl, 0], P[inl, 1], 1); yc = m * cx + c
    return {'roll': math.degrees(math.atan(m)), 'pitch': math.degrees(math.atan((cy - yc) * math.cos(math.atan(m)) / F)), 'rms': float(np.sqrt(((P[inl, 1] - (m * P[inl, 0] + c)) ** 2).mean())),
            'm': float(m), 'c': float(c), 'inliers': int(inl.sum()), 'columns': len(P)}

def _pava_dec(v, w):
    """Weighted least-squares fit of a non-increasing sequence to v (pool adjacent violators)."""
    vals, wts, cnt = [], [], []
    for x, ww in zip(v, w):
        vals.append(x); wts.append(ww); cnt.append(1)
        while len(vals) > 1 and vals[-2] < vals[-1]:
            tw = wts[-2] + wts[-1]; vals[-2] = (vals[-2] * wts[-2] + vals[-1] * wts[-1]) / tw if tw > 0 else vals[-2]; wts[-2] = tw; cnt[-2] += cnt[-1]; vals.pop(); wts.pop(); cnt.pop()
    return np.repeat(vals, cnt)

def glow_fit(img, cx, cy, sky, gmax=70.0, krange=(0.3, 2.0), erange=(4.0, 28.0), arange=20.0):
    """Centre of the soil's glow opposite the light. Model: log I = k * log(mu0 / (mu0 + mu)) + curve(angle from centre), mu0 = sin(light height), light height = depression of the centre.
    Every candidate centre is judged on the same pixels: all sunlit ground more than 3 deg below the skyline.
    The curve is free except that it may not rise with angle from the centre (lunar soil is brightest straight back toward the light). k is limited to krange.
    Returns the light height, bearing from the view direction, k, the residual, and the range of heights whose misfit is within 2% of the best."""
    G = geo(cx, cy); r, p = sky['roll'], sky['pitch']; x0, x1 = int(cx - HALF + 10), int(cx + HALF - 10); y0, y1 = int(cy - HALF + 10), int(cy + HALF - 10)
    yy, xx = np.mgrid[max(0, y0):y1:2, x0:x1:2]; I = img[max(0, y0):y1:2, x0:x1:2]; az, el = pl.rays(np.stack([xx.ravel(), yy.ravel()], 1), G, r, p); I = I.ravel()
    ground = el < math.radians(-3.0); med = np.median(I[ground]); d = (I < 0.4 * med).reshape(xx.shape)
    for _ in range(3): d[1:] |= d[:-1].copy(); d[:-1] |= d[1:].copy(); d[:, 1:] |= d[:, :-1].copy(); d[:, :-1] |= d[:, 1:].copy()   # grow the shadow mask past its soft edge
    ok = ground & ~d.ravel() & (I > 0); V = np.stack([np.cos(el) * np.sin(az), np.sin(el), np.cos(el) * np.cos(az)], 1)[ok]; y = np.log(I[ok]); mu = -V[:, 1]
    edges = np.concatenate([np.arange(0, 4, 0.25), np.arange(4, 20, 0.5), np.arange(20, gmax + 0.01, 2.0)]); nb = len(edges); ks = np.arange(krange[0], krange[1] + 1e-9, 0.05)
    def cost(a, e, keep=None, full=False):
        c = np.array([math.cos(e) * math.sin(a), -math.sin(e), math.cos(e) * math.cos(a)]); g = np.degrees(np.arccos(np.clip(V @ c, -1, 1))); s = g < gmax
        if keep is not None: s &= keep
        n = int(s.sum())
        if n < 2000: return (1e9, 0, None, 0)
        b = np.digitize(g[s], edges) - 1; x = np.log(math.sin(e) / (math.sin(e) + mu[s])); yv = y[s]
        N = np.bincount(b, minlength=nb).astype(float); Sy = np.bincount(b, yv, nb); Sx = np.bincount(b, x, nb); Syy = (yv * yv).sum(); Sxx = (x * x).sum(); Sxy = (x * yv).sum(); has = N > 0; best = (1e18, 0, None)
        for k in ks:
            m = np.where(has, (Sy - k * Sx) / np.where(has, N, 1), 0); v = np.zeros(nb); v[has] = _pava_dec(m[has], N[has])
            res = Syy - 2 * k * Sxy + k * k * Sxx - 2 * (v * (Sy - k * Sx)).sum() + (N * v * v).sum()
            if res < best[0]: best = (res, k, v)
        if full: return (best[0] / n, best[1], (s, yv - best[1] * x - best[2][b]), n)
        return (best[0] / n, best[1], None, n)
    def search(a, e, span, step, keep=None):
        best = (1e9, a, e, 0, 0)
        for da in np.arange(-span, span + 1e-9, step):
            for de in np.arange(-span, span + 1e-9, step):
                aa, ee = a + math.radians(da), e + math.radians(de)
                if not (erange[0] <= math.degrees(ee) <= erange[1]) or abs(math.degrees(aa)) > arange: continue
                c = cost(aa, ee, keep)
                if c[0] < best[0]: best = (c[0], aa, ee, c[1], c[3])
        return best
    b = search(0.0, math.radians((erange[0] + erange[1]) / 2), max(arange, (erange[1] - erange[0]) / 2), 1.0); b = search(b[1], b[2], 1.0, 0.25)
    c0 = cost(b[1], b[2], full=True); s, res = c0[2]; keep = np.ones(len(y), bool); keep[np.where(s)[0][np.abs(res) > 2.5 * res.std()]] = False   # drop rocks and craters once
    b = search(b[1], b[2], 1.0, 0.25, keep); b = search(b[1], b[2], 0.25, 0.05, keep); rms, a, e, k, n = b
    lo = hi = e
    for de in np.arange(-5, 5.01, 0.1):
        ee = e + math.radians(de)
        if not (erange[0] <= math.degrees(ee) <= erange[1]): continue
        if min(cost(a + math.radians(da), ee, keep)[0] for da in (-0.5, -0.25, 0, 0.25, 0.5)) < 1.02 * rms: lo = min(lo, ee); hi = max(hi, ee)
    c = np.array([math.cos(e) * math.sin(a), -math.sin(e), math.cos(e) * math.cos(a)])
    return {'height': math.degrees(e), 'bearing': math.degrees(a), 'k': float(k), 'rms': float(math.sqrt(rms)), 'n': n, 'centre_px': unproject(c, G, r, p), 'height_lo': math.degrees(lo), 'height_hi': math.degrees(hi)}

def unproject(v, G, roll, pitch):
    """Level-frame unit vector -> pixel. Inverse of pl.rays."""
    t = math.radians(pitch); ct, st = math.cos(t), math.sin(t); vy = v[1] * ct + v[2] * st; vz = -v[1] * st + v[2] * ct          # undo the pitch
    xr = v[0] / vz * F; yr = -vy / vz * F; r = math.radians(roll); return [float(G['cx'] + xr * math.cos(r) - yr * math.sin(r)), float(G['cy'] + xr * math.sin(r) + yr * math.cos(r))]

def head_top_height(pt, cx, cy, sky, h=H_HEAD, c=C_CAM, f=F_FWD):
    """Light height from the head-top shadow on level ground: tan(height) = h / (c / tan(d) + f), d = depression of the mark. Also returns d and the mark's bearing."""
    az, el = pl.rays([pt], geo(cx, cy), sky['roll'], sky['pitch']); d = -float(el[0])
    if d <= 0: return None
    return math.degrees(math.atan(h / (c / math.tan(d) + f))), math.degrees(d), math.degrees(float(az[0]))

def frame_centre(img):
    """Picture centre from its edges: left and right edges give cx, the bottom edge gives cy (the top edge is usually black sky). Half-size is fixed (HALF).
    Edges are looked for only where a picture edge can be, so the film's sprocket holes are ignored. Returns cx, cy, and the measured width (should be about 2 * HALF)."""
    def step(prof, lo, hi, sign):                       # sub-pixel position of the strongest step of the given sign between lo and hi
        p = np.convolve(prof, np.ones(3) / 3, 'same'); g = sign * (p[lo + 2:hi + 2] - p[lo - 2:hi - 2]); i = lo + int(np.argmax(g)); a, b = (i - 4, i + 4) if sign > 0 else (i + 4, i - 4)
        thr = 0.5 * (p[a] + p[b]); j = i - 4
        while j < i + 4 and (p[j + 1] - thr) * (p[j] - thr) > 0: j += 1
        return j + (thr - p[j]) / (p[j + 1] - p[j]) if p[j + 1] != p[j] else float(j)
    rowp = np.percentile(img[:, 220:880], 80, axis=1); ybot = step(rowp, 960, 1165, -1); b = int(ybot); colp = np.percentile(img[b - 170:b - 12], 80, axis=0)
    xl = step(colp, 110, 230, +1); xr = step(colp, 870, 1000, -1); return (xl + xr) / 2, ybot - HALF, xr - xl
