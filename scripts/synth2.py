"""Draw the scenes for synthetic test 2 with hidden truth. Usage: synth2.py  (prints nothing about the truth)
9003: flat ground, Sun, leaning poles. 9004 to 9007: rolling ground, vertical poles 3 to 25 m away, two lit by the Sun and two by a lamp, order hidden.
Same camera model as pl.rays. World axes: X right, Y up, Z forward, metres. Drawn at 1/4 scale: raw = 4 * px + 2."""
import numpy as np, json, os, math, sys
sys.path.insert(0, 'scripts')
from load import save_png
from synth import terrain, project, CX, CY, F, CAM
S = 4; W, H = 14208 // S, 16016 // S

def hit_pole(O, D, B, a, L, r):
    w = O - B; dp = D - (D @ a)[..., None] * a; wp = w - (w @ a)[..., None] * a
    A = (dp * dp).sum(-1); Bq = 2 * (dp * wp).sum(-1); C = (wp * wp).sum(-1) - r * r
    disc = Bq * Bq - 4 * A * C; ok = (disc > 0) & (A > 1e-12); t = np.where(ok, (-Bq - np.sqrt(np.where(ok, disc, 0))) / (2 * A + 1e-30), np.inf)
    ax = (w + np.where(np.isfinite(t), t, 0)[..., None] * D) @ a
    return np.where(ok & (t > 1e-4) & (ax >= 0) & (ax <= L), t, np.inf)

def scene(frame, amp, rng, mode, leaning):
    h, grad = terrain(amp, rng); el0 = rng.uniform(10, 22); az = math.radians(rng.uniform(60, 120)) * rng.choice([-1, 1]); e = math.radians(el0)
    roll = rng.uniform(-3, 3); pitch = rng.uniform(7, 12); cam = np.array([0, CAM + h(0.0, 0.0), 0.0]); lamp = None
    if mode == 'lamp':
        dist = rng.uniform(20, 50); lamp = np.array([dist * math.sin(az), dist * math.tan(e), 12 + dist * math.cos(az)])
    s0 = np.array([math.cos(e) * math.sin(az), math.sin(e), math.cos(e) * math.cos(az)])
    def light(P):
        if lamp is None: return np.broadcast_to(s0, P.shape), np.full(P.shape[:-1], np.inf)
        v = lamp - P; d = np.linalg.norm(v, axis=-1); return v / d[..., None], d
    objs = []
    def inside(p): return 2200 < p[0] < 12000 and 2900 < p[1] < 13100 and p[2] > 0
    bands = [(4, 5.5), (5.5, 7), (7, 8.5), (8.5, 10), (10, 11), (11, 12)] if leaning else [(3, 5), (5, 8), (8, 12), (12, 16), (16, 20), (20, 25)]
    leans = list(rng.permutation([0, 0] + [rng.uniform(8, 30) for _ in range(4)])) if leaning else [0] * 6
    for (z0, z1), lean in zip(bands, leans):
        for _ in range(20000):
            z = rng.uniform(z0, z1); x = rng.uniform(-0.4, 0.4) * z; L = rng.uniform(0.6, 1.4) if leaning else min(1.8, rng.uniform(0.05, 0.12) * z)
            r = 0.03 if (leaning or z >= 12) else 0.0025 * z; th = math.radians(lean); ph = rng.uniform(0, 2 * math.pi)
            a = np.array([math.sin(th) * math.sin(ph), math.cos(th), math.sin(th) * math.cos(ph)]); g = h(x, z); B = np.array([x, g, z]); top = B + L * a
            s = light(top[None])[0][0]; ks = np.linspace(0, (top[1] + 3 * amp + 1e-3) / s[1], 2001); f = top[1] - s[1] * ks - h(top[0] - s[0] * ks, top[2] - s[2] * ks)
            j = int(np.argmax(f <= 0)); lo, hi = ks[j - 1], ks[j]
            for _ in range(40):
                k = (lo + hi) / 2; P = top - s * k
                if P[1] - h(P[0], P[2]) <= 0: hi = k
                else: lo = k
            tip = top - s * hi; pr = [project(p, cam, roll, pitch) for p in (top, B, tip)]
            if not all(inside(p) for p in pr): continue
            if any(math.hypot(pr[i][0] - q['px'][j][0], pr[i][1] - q['px'][j][1]) < 500 for q in objs for i in range(3) for j in range(3)): continue
            u = np.array([-x, -z]) / math.hypot(x, z); ah = np.array([a[0], a[2]])
            objs.append({'B': B, 'a': a, 'L': L, 'r': r, 'px': [[float(p[0]), float(p[1])] for p in pr], 'lean': float(lean),
                         'lean_toward_cam': float(math.degrees(math.atan2(ah @ u, a[1]))), 'lean_sideways': float(math.degrees(math.atan2(ah @ np.array([-u[1], u[0]]), a[1]))),
                         'range': float(math.hypot(x, z)), 'len': float(L), 'light_el_at_top': float(math.degrees(math.asin(s[1])))}); break
        else: raise SystemExit('could not place objects')
    def hits(O, D, tmax=None):
        best = np.full(O.shape[:-1], np.inf); idx = np.full(O.shape[:-1], -1)
        for i, o in enumerate(objs):
            ti = hit_pole(O, D, o['B'], o['a'], o['L'], o['r'])
            if tmax is not None: ti = np.where(ti < tmax, ti, np.inf)
            m = ti < best; best = np.where(m, ti, best); idx = np.where(m, i, idx)
        return best, idx
    img = np.zeros((H, W), np.float32); r = math.radians(roll); t = math.radians(pitch); ct, st = math.cos(t), math.sin(t)
    for y0 in range(0, H, 200):
        yy, xx = np.mgrid[y0:min(H, y0 + 200), 0:W]; dx = xx * float(S) + S / 2 - CX; dy = yy * float(S) + S / 2 - CY
        xr = dx * math.cos(r) + dy * math.sin(r); yr = -dx * math.sin(r) + dy * math.cos(r); n = np.sqrt(xr ** 2 + yr ** 2 + F * F); vx, vy, vz = xr / n, -yr / n, F / n
        D = np.stack([vx, vy * ct - vz * st, vy * st + vz * ct], -1); O = np.broadcast_to(cam, D.shape)
        tg = np.where(D[..., 1] < -1e-5, -cam[1] / np.minimum(D[..., 1], -1e-5), np.inf)
        if amp > 0:                       # first crossing of the bumpy ground: march through the slab that holds it, then bisect
            v = D[..., 1] < -1e-5; Dv = D[v]; hm = 3 * amp + 1e-3; t0 = np.maximum((cam[1] - hm) / -Dv[:, 1], 0.2); t1 = (cam[1] + hm) / -Dv[:, 1]
            f = lambda tt: cam[1] + tt * Dv[:, 1] - h(cam[0] + tt * Dv[:, 0], cam[2] + tt * Dv[:, 2])
            lo = t0.copy(); hi = t1.copy(); found = np.zeros(len(t0), bool)
            for i in range(1, 49):
                tt = t0 + (t1 - t0) * i / 48; new = (f(tt) <= 0) & ~found; hi = np.where(new, tt, hi); lo = np.where(new, t0 + (t1 - t0) * (i - 1) / 48, lo); found |= new
            for _ in range(14):
                mid = (lo + hi) / 2; b = f(mid) <= 0; hi = np.where(b, mid, hi); lo = np.where(b, lo, mid)
            tg[v] = hi
        to, io = hits(O, D); out = np.full(tg.shape, 150.0); g = np.isfinite(tg) & (tg < to)
        P = cam + np.where(g, tg, 0)[..., None] * D; gx, gz = grad(P[..., 0], P[..., 2]); N = np.stack([-gx, np.ones_like(gx), -gz], -1); N /= np.linalg.norm(N, axis=-1)[..., None]
        sd, dl = light(P); lit = np.clip((N * sd).sum(-1), 0, None) / np.maximum(sd[..., 1], 1e-3); ts, _ = hits(P + 0.002 * N, sd, dl)
        tex = 1 + 0.18 * np.sin(P[..., 0] * 37.1 + 1.3 * np.sin(P[..., 2] * 23.7)) * np.sin(P[..., 2] * 41.3 + P[..., 0] * 7.9)
        out = np.where(g, np.where(np.isfinite(ts), 500.0, 9000.0 * np.clip(lit, 0, 2.5) * tex), out); ho = np.isfinite(to) & ~g
        for i, o in enumerate(objs):
            m = ho & (io == i)
            if not m.any(): continue
            Pm = cam + to[m][:, None] * D[m]; w = Pm - o['B']; Nn = w - (w @ o['a'])[:, None] * o['a']; Nn /= np.linalg.norm(Nn, axis=-1)[:, None]
            out[m] = 32000 * np.clip((Nn * light(Pm)[0]).sum(-1), 0, None) + 900
        img[y0:y0 + out.shape[0]] = out
    img *= 1 + 0.03 * np.random.default_rng(frame).standard_normal(img.shape).astype(np.float32)
    os.makedirs('raw%d' % frame, exist_ok=True); np.save('raw%d/q.npy' % frame, img)
    T = {'frame': frame, 'mode': mode, 'leaning': leaning, 'light_height_at_centre': el0, 'light_az_deg': math.degrees(az), 'roll': roll, 'pitch': pitch, 'amp': amp,
         'objects': [{'top_px': o['px'][0], 'base_px': o['px'][1], 'tip_px': o['px'][2], **{k: o[k] for k in ('lean', 'lean_toward_cam', 'lean_sideways', 'range', 'len', 'light_el_at_top')}} for o in objs]}
    if lamp is not None:
        v = lamp - cam; T['lamp_distance_m'] = float(dist); T['lamp_from_camera_el'] = float(math.degrees(math.atan2(v[1], math.hypot(v[0], v[2])))); T['lamp_from_camera_az'] = float(math.degrees(math.atan2(v[0], v[2])))
    return T

def view(frame, out, x0, y0, x1, y1, grid=200, down=1, up=1):
    """Gridded view of a region (raw coordinates). Thin lines every `grid` raw px, bright lines every 1000."""
    im = np.load('raw%d/q.npy' % frame, mmap_mode='r'); c = np.array(im[y0 // S:y1 // S:down, x0 // S:x1 // S:down]); c = np.repeat(np.repeat(c, up, 0), up, 1)
    p = (c / 34000).clip(0, 1) ** 0.5 * 255; p = np.stack([p] * 3, -1); k = up / (S * down)
    for gx in range((x0 // grid + 1) * grid, x1, grid): p[:, min(p.shape[1] - 1, int((gx - x0) * k))] = [255, 0, 0] if gx % 1000 == 0 else [60, 110, 200]
    for gy in range((y0 // grid + 1) * grid, y1, grid): p[min(p.shape[0] - 1, int((gy - y0) * k)), :] = [255, 0, 0] if gy % 1000 == 0 else [60, 110, 200]
    save_png(p, out); return p.shape

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] != '--blind-only': print(view(int(sys.argv[1]), sys.argv[2], *[int(v) for v in sys.argv[3:7]], **dict(zip(('grid', 'down', 'up'), [int(v) for v in sys.argv[7:]])))); sys.exit()
    rng = np.random.default_rng(int.from_bytes(os.urandom(8), 'little')); os.makedirs('results/synth2', exist_ok=True)
    modes = list(rng.permutation(['sun', 'sun', 'lamp', 'lamp'])); keep = os.path.exists('results/synth2/truth.json') and '--blind-only' in sys.argv
    first = [json.load(open('results/synth2/truth.json'))[0]] if keep else [scene(9003, 0.0, rng, 'sun', True)]
    truth = first + [scene(9004 + i, 0.03, rng, str(m), False) for i, m in enumerate(modes)]
    json.dump(truth, open('results/synth2/truth.json', 'w'), indent=1)
    for f in range(9004 if keep else 9003, 9008): view(f, 'work/t%d.png' % f, 2000, 2800, 12200, 13200, grid=1000, down=2)
    print('drawn; truth written to results/synth2/truth.json (not shown)')
