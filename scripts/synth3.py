"""Draw the scenes for synthetic test 3 with hidden truth. Usage: synth3.py  (prints nothing about the truth)
9011 to 9016: rolling ground, sunlight, ONE object per scene: a thin staff with two short arms. The matched points are the arms' free ends.
Same camera model as pl.rays. Drawn at 1/4 scale: raw = 4 * px + 2."""
import numpy as np, json, os, math, sys
sys.path.insert(0, 'scripts')
from synth import terrain, project, CX, CY, F, CAM
from synth2 import hit_pole, view, S, W, H
R = 0.012

def scene(frame, amp, rng):
    h, grad = terrain(amp, rng); el0 = rng.uniform(10, 22); az = math.radians(rng.uniform(60, 120)) * rng.choice([-1, 1]); e = math.radians(el0)
    roll = rng.uniform(-3, 3); pitch = rng.uniform(7, 12); cam = np.array([0, CAM + h(0.0, 0.0), 0.0])
    s = np.array([math.cos(e) * math.sin(az), math.sin(e), math.cos(e) * math.cos(az)])
    def shadow(p):
        ks = np.linspace(0, (p[1] + 3 * amp + 1e-3) / s[1], 2001); f = p[1] - s[1] * ks - h(p[0] - s[0] * ks, p[2] - s[2] * ks); j = int(np.argmax(f <= 0)); lo, hi = ks[j - 1], ks[j]
        for _ in range(40):
            k = (lo + hi) / 2; P = p - s * k
            if P[1] - h(P[0], P[2]) <= 0: hi = k
            else: lo = k
        return p - s * hi
    def inside(p): return 2200 < p[0] < 12000 and 2900 < p[1] < 13100 and p[2] > 0
    for _ in range(20000):
        z = rng.uniform(5, 14); x = rng.uniform(-0.4, 0.4) * z; L = rng.uniform(1.0, 1.4); th = math.radians(rng.uniform(0, 6)); ph = rng.uniform(0, 2 * math.pi)
        a = np.array([math.sin(th) * math.sin(ph), math.cos(th), math.sin(th) * math.cos(ph)]); B = np.array([x, h(x, z), z]); top = B + L * a
        p1 = rng.uniform(0, 2 * math.pi); p2 = p1 + rng.uniform(math.pi / 3, 5 * math.pi / 3); l1, l2 = rng.uniform(0.25, 0.40, 2); frac = rng.uniform(0.40, 0.65)
        u1 = np.array([math.sin(p1), 0, math.cos(p1)]); u2 = np.array([math.sin(p2), 0, math.cos(p2)]); mid = B + frac * L * a; A1 = top + l1 * u1; A2 = mid + l2 * u2
        S1, S2 = shadow(A1), shadow(A2); pr = [project(p, cam, roll, pitch) for p in (A1, S1, A2, S2, B, top)]
        if all(inside(p) for p in pr): break
    else: raise SystemExit('could not place the object')
    parts = [(B, a, L), (top, u1, l1), (mid, u2, l2)]
    def hits(O, D):
        best = np.full(O.shape[:-1], np.inf); idx = np.full(O.shape[:-1], -1)
        for i, (b, ax, ln) in enumerate(parts):
            ti = hit_pole(O, D, b, ax, ln, R); m = ti < best; best = np.where(m, ti, best); idx = np.where(m, i, idx)
        return best, idx
    img = np.zeros((H, W), np.float32); r = math.radians(roll); t = math.radians(pitch); ct, st = math.cos(t), math.sin(t)
    for y0 in range(0, H, 200):
        yy, xx = np.mgrid[y0:min(H, y0 + 200), 0:W]; dx = xx * float(S) + S / 2 - CX; dy = yy * float(S) + S / 2 - CY
        xr = dx * math.cos(r) + dy * math.sin(r); yr = -dx * math.sin(r) + dy * math.cos(r); n = np.sqrt(xr ** 2 + yr ** 2 + F * F); vx, vy, vz = xr / n, -yr / n, F / n
        D = np.stack([vx, vy * ct - vz * st, vy * st + vz * ct], -1); O = np.broadcast_to(cam, D.shape)
        tg = np.full(D.shape[:-1], np.inf); v = D[..., 1] < -1e-5; Dv = D[v]; hm = 3 * amp + 1e-3; t0 = np.maximum((cam[1] - hm) / -Dv[:, 1], 0.2); t1 = (cam[1] + hm) / -Dv[:, 1]
        f = lambda tt: cam[1] + tt * Dv[:, 1] - h(cam[0] + tt * Dv[:, 0], cam[2] + tt * Dv[:, 2])
        lo = t0.copy(); hi = t1.copy(); found = np.zeros(len(t0), bool)
        for i in range(1, 49):
            tt = t0 + (t1 - t0) * i / 48; new = (f(tt) <= 0) & ~found; hi = np.where(new, tt, hi); lo = np.where(new, t0 + (t1 - t0) * (i - 1) / 48, lo); found |= new
        for _ in range(14):
            mid_ = (lo + hi) / 2; b = f(mid_) <= 0; hi = np.where(b, mid_, hi); lo = np.where(b, lo, mid_)
        tg[v] = hi
        to, io = hits(O, D); out = np.full(tg.shape, 150.0); g = np.isfinite(tg) & (tg < to)
        P = cam + np.where(g, tg, 0)[..., None] * D; gx, gz = grad(P[..., 0], P[..., 2]); N = np.stack([-gx, np.ones_like(gx), -gz], -1); N /= np.linalg.norm(N, axis=-1)[..., None]
        sd = np.broadcast_to(s, P.shape); lit = np.clip((N * sd).sum(-1), 0, None) / s[1]; ts, _ = hits(P + 0.002 * N, sd)
        tex = 1 + 0.18 * np.sin(P[..., 0] * 37.1 + 1.3 * np.sin(P[..., 2] * 23.7)) * np.sin(P[..., 2] * 41.3 + P[..., 0] * 7.9)
        out = np.where(g, np.where(np.isfinite(ts), 500.0, 9000.0 * np.clip(lit, 0, 2.5) * tex), out); ho = np.isfinite(to) & ~g
        for i, (b, ax, ln) in enumerate(parts):
            m = ho & (io == i)
            if not m.any(): continue
            Pm = cam + to[m][:, None] * D[m]; w = Pm - b; Nn = w - (w @ ax)[:, None] * ax; Nn /= np.linalg.norm(Nn, axis=-1)[:, None]; out[m] = 26000 * np.clip(Nn @ s, 0, None) + 6000
        img[y0:y0 + out.shape[0]] = out
    img *= 1 + 0.03 * np.random.default_rng(frame).standard_normal(img.shape).astype(np.float32)
    os.makedirs('raw%d' % frame, exist_ok=True); np.save('raw%d/q.npy' % frame, img)
    px = lambda i: [float(pr[i][0]), float(pr[i][1])]
    return {'frame': frame, 'light_height': el0, 'light_az_deg': math.degrees(az), 'roll': roll, 'pitch': pitch, 'amp': amp, 'range': float(math.hypot(x, z)), 'staff_len': float(L), 'lean': float(math.degrees(th)),
            'arm1_end_px': px(0), 'arm1_shadow_px': px(1), 'arm2_end_px': px(2), 'arm2_shadow_px': px(3), 'base_px': px(4), 'top_px': px(5), 'arm2_height_frac': float(frac)}

if __name__ == '__main__':
    rng = np.random.default_rng(int.from_bytes(os.urandom(8), 'little')); os.makedirs('results/synth3', exist_ok=True)
    truth = [scene(f, 0.03, rng) for f in range(9011, 9017)]; json.dump(truth, open('results/synth3/truth.json', 'w'), indent=1)
    for f in range(9011, 9017): view(f, 'work/t%d.png' % f, 2000, 2800, 12200, 13200, grid=1000, down=2)
    print('drawn; truth written to results/synth3/truth.json (not shown)')
