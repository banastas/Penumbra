"""Horizon audit: link pan frames the scale check could not aim automatically. Usage: hz_link.py 5905,5906 5906,5907 ...   -> results/horizon/extra_matches.json
Aim: unroll a thin band along each frame's own skyline into (bearing, height below skyline) and slide one band along the other. The skylines are only used to aim.
The matches themselves are free: 41 px patches searched +-60 px, kept at correlation >= 0.6 with a backward match within 1.5 px."""
import sys, json, math, os; sys.path.insert(0, 'scripts')
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from load import load, lin
import pan_scale as ps, hz, hz_real as hr
F = ps.F0; T, W = 20, 60; STEP = math.radians(0.0125)
G = json.load(open('results/panscale2/geo.json')); cen = {int(k): (v['cx'], v['cy']) for k, v in G.items()}
def blur(a, s):
    fy = np.fft.fftfreq(a.shape[0])[:, None]; fx = np.fft.fftfreq(a.shape[1])[None, :]; return np.real(np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * np.pi ** 2 * s ** 2 * (fx ** 2 + fy ** 2))))
def ncc_map(R, t):
    t = t - t.mean(); tn = math.sqrt((t * t).sum()); w = swv(R, t.shape); m = w.mean((2, 3)); return np.einsum('ijkl,kl->ij', w, t) / (np.sqrt(np.maximum((w * w).sum((2, 3)) - m * m * t.size, 1e-12)) * tn)
def find(A, B, pa, guess):
    ax, ay = int(round(pa[0])), int(round(pa[1])); gx, gy = int(round(guess[0])), int(round(guess[1]))
    if not (T < ax < A.shape[1] - T and T < ay < A.shape[0] - T and T + W < gx < B.shape[1] - T - W and T + W < gy < B.shape[0] - T - W): return None
    c = ncc_map(B[gy - W - T:gy + W + T + 1, gx - W - T:gx + W + T + 1], A[ay - T:ay + T + 1, ax - T:ax + T + 1]); i, j = np.unravel_index(np.argmax(c), c.shape)
    if not (0 < i < c.shape[0] - 1 and 0 < j < c.shape[1] - 1): return None
    def sub(l, m0, r): d = l - 2 * m0 + r; return 0.5 * (l - r) / d if d != 0 else 0.0
    return gx - W + j + sub(c[i, j - 1], c[i, j], c[i, j + 1]) + (pa[0] - ax), gy - W + i + sub(c[i - 1, j], c[i, j], c[i + 1, j]) + (pa[1] - ay), float(c[i, j])
class Frame:
    def __init__(s, n):
        s.n = n; s.c = cen[n]; Y = lin(load('work/pan2bmp/%d.bmp' % n)).mean(2); s.sk = hr.sky_points(Y, *s.c); g = np.log(np.maximum(Y[:3200], 1e-3)); s.img = blur(g, 1.5) - blur(g, 8.0)
        roll, pitch = hr.own_fit(s.sk[1], s.sk[2], *s.c); d = ps.dirs(s.sk[0], F, s.c); best = None
        for sr in (1, -1):
            for sp in (1, -1):
                L = hz.cam(0, sp * pitch, sr * roll).T; e = np.abs((d @ L)[:, 1]).mean()
                if best is None or e < best[0]: best = (e, L)
        s.L = best[1]
    def azel(s, P): d = ps.dirs(P, F, s.c) @ s.L; return np.arctan2(d[:, 0], d[:, 2]), np.arcsin(d[:, 1])
    def px(s, az, el): az, el = np.broadcast_arrays(az, el); w = np.stack([np.cos(el) * np.sin(az), np.sin(el), np.cos(el) * np.cos(az)], -1) @ s.L.T; return s.c[0] + F * w[..., 0] / w[..., 2], s.c[1] - F * w[..., 1] / w[..., 2]
    def strip(s):
        az = np.arange(-math.radians(22), math.radians(22), STEP); el = -np.arange(-10, 110) * STEP; x, y = s.px(az[None, :], el[:, None]); xi = np.clip(np.round(x).astype(int), 0, s.img.shape[1] - 1); yi = np.clip(np.round(y).astype(int), 0, s.img.shape[0] - 1)
        ok = (x > s.c[0] - hr.HALF + 30) & (x < s.c[0] + hr.HALF - 30) & (y > 5) & (y < s.img.shape[0] - 5); return np.where(ok, s.img[yi, xi], 0.0), ok
def aim(a, b):
    """Bearing difference d with az_b = az_a - d, by sliding b's band along a's. Returns d (rad) and the peak correlation."""
    SA, oa = a.strip(); SB, ob = b.strip(); n = SA.shape[1]; best = (-1, 0)
    for sh in list(range(-int(0.85 * n), -int(0.15 * n), 2)) + list(range(int(0.15 * n), int(0.85 * n), 2)):          # column j of a lines up with column j - sh of b
        if sh > 0: A, B, m = SA[:, sh:], SB[:, :n - sh], oa[:, sh:] & ob[:, :n - sh]
        else: A, B, m = SA[:, :n + sh], SB[:, -sh:], oa[:, :n + sh] & ob[:, -sh:]
        if m.sum() < 20000: continue
        x, y = A[m], B[m]; x = x - x.mean(); y = y - y.mean(); c = float((x * y).sum() / math.sqrt((x * x).sum() * (y * y).sum() + 1e-12))
        if c > best[0]: best = (c, sh)
    return best[1] * STEP, best[0]
def match(a, b, d):
    e = blur(a.img * a.img, 6.0); m, c0 = a.sk[1], a.sk[2]; cand = []
    for x in range(int(a.c[0] - hr.HALF) + 80, int(a.c[0] + hr.HALF) - 80, 6):
        ys = c0 + m * x
        for y in range(int(ys) + 10, int(ys) + 100, 6): cand.append((e[y, x], x, y))
    cand.sort(reverse=True); pick = []
    for s, x, y in cand:
        if all(abs(x - q[0]) > 45 or abs(y - q[1]) > 45 for q in pick): pick.append((x, y))
        if len(pick) >= 160: break
    PA, PB, NC = [], [], []
    for p in pick:
        az, el = a.azel([p]); gx, gy = b.px(az - d, el); f = find(a.img, b.img, p, (gx[0], gy[0]))
        if f is None or f[2] < 0.6: continue
        back = find(b.img, a.img, f[:2], p)
        if back is None or math.hypot(back[0] - p[0], back[1] - p[1]) > 1.5: continue
        PA.append([float(p[0]), float(p[1])]); PB.append([float(f[0]), float(f[1])]); NC.append(f[2])
    return PA, PB, NC
if __name__ == '__main__':
    fr = {}; out = {'pairs': []}
    for arg in sys.argv[1:]:
        na, nb = (int(x) for x in arg.split(','))
        for n in (na, nb):
            if n not in fr: fr[n] = Frame(n)
        d, c = aim(fr[na], fr[nb]); PA, PB, NC = match(fr[na], fr[nb], d); msg = ''
        if len(PA) >= 3: R, rms, kept = hr.link(PA, cen[na], PB, cen[nb]); msg = 'rotation fit keeps %d, rms %.3f deg, x span %.0f px' % (kept, rms, np.ptp(np.array(PA)[:, 0]))
        print('%d-%d: aim %.1f deg (band correlation %.2f), %d matches; %s' % (na, nb, math.degrees(d), c, len(PA), msg), flush=True)
        out['pairs'].append({'frames': [na, nb], 'first': na, 'a': PA, 'b': PB, 'ncc': NC, 'aim_deg': math.degrees(d), 'band_corr': c, 'extra': True})
    os.makedirs('results/horizon', exist_ok=True); json.dump(out, open('results/horizon/extra_matches.json', 'w'), indent=1)
