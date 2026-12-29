"""Draw test scenes with a hidden Sun height. Usage: synth.py  (prints nothing about the truth)
Same camera model as pl.rays. World axes: X right, Y up, Z forward, metres. Frames are numbered 9001 (flat) and 9002 (rolling)."""
import numpy as np, json, os, math, sys
sys.path.insert(0, 'scripts')
import pl
from load import save_png
W8, H8 = 1776, 2002; CX, CY = 7104.0, 8008.0; F = 61.1 * 202.08; CAM = 1.5

def terrain(amp, rng):
    ks = [(rng.uniform(1.2, 3.0) * rng.choice([-1, 1]), rng.uniform(1.2, 3.0) * rng.choice([-1, 1]), rng.uniform(0, 6.28)) for _ in range(3)]
    def h(x, z): return sum(amp * np.sin(kx * x + kz * z + ph) for kx, kz, ph in ks)
    def grad(x, z): return (sum(amp * kx * np.cos(kx * x + kz * z + ph) for kx, kz, ph in ks), sum(amp * kz * np.cos(kx * x + kz * z + ph) for kx, kz, ph in ks))
    return h, grad

def hit_cyl(O, D, c, r, y0, y1):
    ox, oz = O[..., 0] - c[0], O[..., 2] - c[1]; a = D[..., 0] ** 2 + D[..., 2] ** 2; b = 2 * (ox * D[..., 0] + oz * D[..., 2]); cc = ox ** 2 + oz ** 2 - r * r
    disc = b * b - 4 * a * cc; ok = disc > 0; t = np.where(ok, (-b - np.sqrt(np.where(ok, disc, 0))) / (2 * a + 1e-12), np.inf)
    y = O[..., 1] + t * D[..., 1]; return np.where(ok & (t > 1e-4) & (y >= y0) & (y <= y1), t, np.inf)

def hit_ell(O, D, c, ax):
    o = (O - c) / ax; d = D / ax; a = (d * d).sum(-1); b = 2 * (o * d).sum(-1); cc = (o * o).sum(-1) - 1
    disc = b * b - 4 * a * cc; ok = disc > 0; t = np.where(ok, (-b - np.sqrt(np.where(ok, disc, 0))) / (2 * a), np.inf)
    return np.where(ok & (t > 1e-4), t, np.inf)

def project(P, cam, roll, pitch):
    v = np.asarray(P, float) - cam; t = math.radians(pitch); ct, st = math.cos(t), math.sin(t)
    vy = v[1] * ct + v[2] * st; vz = -v[1] * st + v[2] * ct; xr = v[0] / vz * F; yr = -vy / vz * F
    r = math.radians(roll); dx = xr * math.cos(r) - yr * math.sin(r); dy = xr * math.sin(r) + yr * math.cos(r)
    return CX + dx, CY + dy, vz

def scene(frame, amp, rng):
    h, grad = terrain(amp, rng); el = rng.uniform(8, 25); az = math.radians(rng.uniform(60, 120)) * rng.choice([-1, 1])
    roll = rng.uniform(-3, 3); pitch = rng.uniform(7, 12); e = math.radians(el)
    s = np.array([math.cos(e) * math.sin(az), math.sin(e), math.cos(e) * math.cos(az)]); cam = np.array([0, CAM + h(0.0, 0.0), 0.0])
    objs = []
    def inside(p): return 2200 < p[0] < 12000 and 2900 < p[1] < 13100 and p[2] > 0
    def place(kind):
        for _ in range(4000):
            if kind == 'pole': z = rng.uniform(4, 10); x = rng.uniform(-0.4, 0.4) * z; H = rng.uniform(0.6, 1.6)
            else: z = rng.uniform(2.5, 8); x = rng.uniform(-0.4, 0.4) * z; cy = rng.uniform(0.04, 0.13); H = None
            g = h(x, z)
            if kind == 'pole': top = np.array([x, g + H, z]); o = {'kind': 'pole', 'c': [x, z], 'r': 0.025, 'y0': g, 'y1': g + H, 'top': top.tolist(), 'base': [x, g, z]}
            else:
                axx = [cy * rng.uniform(1.0, 2.2), cy, cy * rng.uniform(1.0, 2.2)]; c = np.array([x, g + 0.55 * cy, z]); top = c + [0, cy, 0]
                o = {'kind': 'rock', 'c3': c.tolist(), 'ax': axx, 'top': top.tolist(), 'base': [x, g, z]}
            tip = top - s * (top[1] - g) / s[1]; tip[1] = h(tip[0], tip[2]); o['tip'] = tip.tolist()
            pr = [project(p, cam, roll, pitch) for p in (top, o['base'], tip)]
            if not all(inside(p) for p in pr): continue
            if any(math.hypot(pr[1][0] - q['px'][1][0], pr[1][1] - q['px'][1][1]) < 900 or math.hypot(pr[2][0] - q['px'][1][0], pr[2][1] - q['px'][1][1]) < 500
                   or math.hypot(pr[1][0] - q['px'][2][0], pr[1][1] - q['px'][2][1]) < 500 for q in objs): continue
            o['px'] = [[float(p[0]), float(p[1])] for p in pr]; objs.append(o); return
        raise SystemExit('could not place objects')
    for _ in range(3): place('pole')
    for _ in range(5): place('rock')
    # rays
    yy, xx = np.mgrid[0:H8, 0:W8]; dx = xx * 8.0 + 4 - CX; dy = yy * 8.0 + 4 - CY; r = math.radians(roll)
    xr = dx * math.cos(r) + dy * math.sin(r); yr = -dx * math.sin(r) + dy * math.cos(r); n = np.sqrt(xr ** 2 + yr ** 2 + F * F)
    vx, vy, vz = xr / n, -yr / n, F / n; t = math.radians(pitch); ct, st = math.cos(t), math.sin(t)
    D = np.stack([vx, vy * ct - vz * st, vy * st + vz * ct], -1).astype(np.float64); O = np.broadcast_to(cam, D.shape)
    tg = np.where(D[..., 1] < -1e-5, -cam[1] / np.minimum(D[..., 1], -1e-5), np.inf)
    for _ in range(8):
        tt = np.where(np.isfinite(tg), tg, 0); P = cam + tt[..., None] * D
        tg = np.where(np.isfinite(tg), np.clip((h(P[..., 0], P[..., 2]) - cam[1]) / np.minimum(D[..., 1], -1e-5), 0.2, 3000), np.inf)
    def allhits(O, D):
        best = np.full(O.shape[:-1], np.inf); idx = np.full(O.shape[:-1], -1)
        for i, o in enumerate(objs):
            ti = hit_cyl(O, D, o['c'], o['r'], o['y0'], o['y1']) if o['kind'] == 'pole' else hit_ell(O, D, np.array(o['c3']), np.array(o['ax']))
            m = ti < best; best = np.where(m, ti, best); idx = np.where(m, i, idx)
        return best, idx
    to, io = allhits(O, D); img = np.full((H8, W8), 150.0); noise = np.random.default_rng(frame)
    g = np.isfinite(tg) & (tg < to); P = cam + np.where(g, tg, 0)[..., None] * D; gx, gz = grad(P[..., 0], P[..., 2]); N = np.stack([-gx, np.ones_like(gx), -gz], -1); N /= np.linalg.norm(N, axis=-1)[..., None]
    lit = np.clip((N * s).sum(-1), 0, None) / math.sin(e); Sd = np.broadcast_to(s, D.shape); ts, _ = allhits(P + 0.002 * N, Sd)
    tex = 1 + 0.18 * np.sin(P[..., 0] * 37.1 + 1.3 * np.sin(P[..., 2] * 23.7)) * np.sin(P[..., 2] * 41.3 + P[..., 0] * 7.9)
    img = np.where(g, np.where(np.isfinite(ts), 500.0, 9000.0 * lit * tex), img)
    hobj = np.isfinite(to) & ~g
    for i, o in enumerate(objs):
        m = hobj & (io == i)
        if not m.any(): continue
        Pm = cam + to[m][:, None] * D[m]
        if o['kind'] == 'pole': Nn = np.stack([Pm[:, 0] - o['c'][0], np.zeros(len(Pm)), Pm[:, 2] - o['c'][1]], -1)
        else: Nn = (Pm - np.array(o['c3'])) / np.array(o['ax']) ** 2
        Nn /= np.linalg.norm(Nn, axis=-1)[:, None]; img[m] = (32000 if o['kind'] == 'pole' else 16000) * np.clip((Nn * s).sum(-1), 0, None) + 900
    img *= 1 + 0.03 * noise.standard_normal(img.shape)
    os.makedirs('raw%d' % frame, exist_ok=True); np.save('raw%d/q.npy' % frame, np.repeat(np.repeat(img, 2, 0), 2, 1).astype(np.float32)); np.save('raw%d/r8.npy' % frame, img.astype(np.float32))
    return {'frame': frame, 'sun_height': el, 'sun_az_deg': math.degrees(az), 'roll': roll, 'pitch': pitch, 'amp': amp,
            'objects': [{'kind': o['kind'], 'top_px': o['px'][0], 'base_px': o['px'][1], 'tip_px': o['px'][2], 'height_m': float(o['top'][1] - o['base'][1]), 'range_m': float(math.hypot(o['base'][0], o['base'][2]))} for o in objs]}

def crop(frame, out, x0, y0, x1, y1, grid=500, up=1):
    """Gridded view of a region (raw coordinates) of a drawn scene."""
    im = np.load('raw%d/r8.npy' % frame); c = im[y0 // 8:y1 // 8, x0 // 8:x1 // 8]; c = np.repeat(np.repeat(c, up, 0), up, 1); p = (c / 34000).clip(0, 1) ** 0.5 * 255; p = np.stack([p] * 3, -1)
    for g in range((x0 // grid + 1) * grid, x1, grid): p[:, int((g - x0) / 8 * up)] = [255, 0, 0]
    for g in range((y0 // grid + 1) * grid, y1, grid): p[int((g - y0) / 8 * up), :] = [255, 0, 0]
    save_png(p, out); return p.shape

if __name__ == '__main__':
    rng = np.random.default_rng(int.from_bytes(os.urandom(8), 'little')); os.makedirs('results/synth', exist_ok=True)
    truth = [scene(9001, 0.0, rng), scene(9002, 0.03, rng)]; json.dump(truth, open('results/synth/truth.json', 'w'), indent=1)
    for f in (9001, 9002): crop(f, 'work/s%d.png' % f, 0, 0, 14208, 16016, grid=1000)
    print('drawn; truth written to results/synth/truth.json (not shown)')
