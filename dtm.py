"""Height map of the Apollo 11 site (LRO NAC_DTM_APOLLO11, 2 m per pixel, equirectangular about 1 deg N). Shared code.
Positions are (east, north) in metres from the lander. Bearings are degrees clockwise from north."""
import math, numpy as np
R = 1737400.0; W, H, OFF, PX = 2111, 13978, 112495, 2.0000000000006; X0, Y0 = -4748754.0000014, 37496.000000011; LM_LAT, LM_LON = 0.67416, 23.47314
_d = None
def data():
    global _d
    if _d is None: a = np.memmap('lro/dtm/NAC_DTM_APOLLO11.TIF', dtype='<f4', mode='r', offset=OFF, shape=(H, W)); _d = np.where(a < -1e30, np.nan, a).astype(np.float64)
    return _d
def ll2px(lat, lon): x = R * math.radians(lon - 180.0) * math.cos(math.radians(1.0)); y = R * math.radians(lat); return (x - X0) / PX - 0.5, (Y0 - y) / PX - 0.5          # column, row of the pixel centre grid
LMC, LMR = ll2px(LM_LAT, LM_LON)
def height(e, n):
    """Bilinear height at metres east and north of the lander (arrays allowed). NaN outside the map."""
    D = data(); c = LMC + np.asarray(e, float) / PX; r = LMR - np.asarray(n, float) / PX; c0 = np.floor(c).astype(int); r0 = np.floor(r).astype(int); ok = (c0 >= 0) & (c0 < W - 1) & (r0 >= 0) & (r0 < H - 1); c0 = np.clip(c0, 0, W - 2); r0 = np.clip(r0, 0, H - 2); fc = c - c0; fr = r - r0
    v = D[r0, c0] * (1 - fc) * (1 - fr) + D[r0, c0 + 1] * fc * (1 - fr) + D[r0 + 1, c0] * (1 - fc) * fr + D[r0 + 1, c0 + 1] * fc * fr; return np.where(ok, v, np.nan)
DIST = np.concatenate([np.arange(6, 200, 1.0), np.arange(200, 1000, 2.0), np.arange(1000, 6000, 4.0)])
def skyline(e, n, cam=1.4, dmin=30.0, az=None):
    """Highest angle (deg) the ground reaches above level in each bearing, seen from cam metres above the ground at (e, n), with the Moon's curve. Returns bearings, angles, and the distance of the ground that forms the skyline."""
    az = np.arange(0, 360, 0.25) if az is None else np.asarray(az, float); d = DIST[DIST >= dmin]; a = np.radians(az)[:, None]; h = height(e + d[None, :] * np.sin(a), n + d[None, :] * np.cos(a)); h0 = float(height(e, n)) + cam
    el = np.degrees(np.arctan((h - h0 - d[None, :] ** 2 / (2 * R)) / d[None, :])); el = np.where(np.isnan(el), -90, el); i = el.argmax(1); return az, el[np.arange(len(az)), i], d[i]
