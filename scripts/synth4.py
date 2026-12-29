"""Draw the validation scenes for the photographer's-shadow test. Usage: synth4.py  (prints nothing about the truth)
Nine scenes at preview scale, numbered 9101 to 9109 in shuffled order: six under sunlight (height 10 to 22 deg, hidden) and three under a lamp 12 m up, 30, 45, and 90 m behind the camera.
Level ground. Soil brightness = (obliqueness term) x (glow around the point opposite the light) x uneven texture. A body-shaped shadow covers the glow's centre.
Writes raw91xx/p.npy (linear brightness, 1240 x 1100), results/ps/truth.json (not to be opened before measuring), and work/u91xx.png to look at."""
import sys, os, json, math; sys.path.insert(0, 'scripts')
import numpy as np, pl, ps
from load import save_png
rng = np.random.default_rng(20261228); W, H = 1100, 1240
kinds = [('sun', None)] * 6 + [('lamp', 30.0), ('lamp', 45.0), ('lamp', 90.0)]; order = rng.permutation(9); truth = []
def blur(a, s):
    fy = np.fft.fftfreq(a.shape[0])[:, None]; fx = np.fft.fftfreq(a.shape[1])[None, :]; return np.real(np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * np.pi ** 2 * s ** 2 * (fx ** 2 + fy ** 2))))
for slot, ki in enumerate(order):
    kind, D = kinds[ki]; n = 9101 + slot; cx = 551 + rng.uniform(-6, 6); cy = 640 + rng.uniform(-70, 70); roll = rng.uniform(-3, 3); c = ps.C_CAM
    e = math.radians(rng.uniform(10, 22)) if kind == 'sun' else math.atan((12.0 - c) / D); pitch = float(np.clip(math.degrees(e) + rng.uniform(-9, -1), 5, 15)); a = math.radians(180 + rng.uniform(-10, 10))
    B0 = rng.uniform(0.8, 1.4); hh = rng.uniform(0.04, 0.09); G = ps.geo(cx, cy)
    yy, xx = np.mgrid[0:H, 0:W]; az, el = pl.rays(np.stack([xx.ravel(), yy.ravel()], 1), G, roll, pitch); d = np.stack([np.cos(el) * np.sin(az), np.sin(el), np.cos(el) * np.cos(az)], 1)
    grd = d[:, 1] < -1e-4; t = np.where(grd, c / np.maximum(-d[:, 1], 1e-6), 0); P = d * t[:, None] + np.array([0, c, 0.0])                    # ground points
    if kind == 'sun': L = np.tile(np.array([math.cos(e) * math.sin(a), math.sin(e), math.cos(e) * math.cos(a)]), (len(d), 1)); fall = 1.0
    else:
        lamp = np.array([D * math.sin(a), 12.0, D * math.cos(a)]); v = lamp - P; r = np.linalg.norm(v, axis=1); L = v / r[:, None]; fall = (np.hypot(D, 12.0) / r) ** 2
    mu0 = L[:, 1]; mu = -d[:, 1]; g = np.arccos(np.clip(-(L * d).sum(1), -1, 1)); I = mu0 / (mu0 + mu + 1e-9) * (1 + B0 / (1 + np.tan(g / 2) / hh)) * (1 - 0.3 * g) * fall
    # uneven soil: broad patches and small spots laid out on the ground
    tex = np.ones(len(d))
    for _ in range(5): kx, kz, ph = rng.uniform(0.3, 2.0) * rng.choice([-1, 1]), rng.uniform(0.3, 2.0), rng.uniform(0, 6.28); tex += 0.03 * np.sin(kx * P[:, 0] + kz * P[:, 2] + ph)
    for _ in range(70):
        sx, sz, sr, sa = rng.uniform(-8, 8), rng.uniform(2, 30), rng.uniform(0.08, 0.5), rng.uniform(-0.25, 0.2); tex += sa * np.exp(-((P[:, 0] - sx) ** 2 + (P[:, 2] - sz) ** 2) / (2 * sr * sr))
    I *= tex
    # body shadow: a flat cut-out standing on the body axis, facing the light
    A = np.array([0, 0, -ps.F_FWD]); nh = np.stack([L[:, 0], 0 * L[:, 0], L[:, 2]], 1); nh /= np.linalg.norm(nh, axis=1)[:, None]; tt = ((A - P) * nh).sum(1) / np.maximum((L * nh).sum(1), 1e-9)
    Q = P + L * tt[:, None]; u = (Q - A)[:, 0] * nh[:, 2] - (Q - A)[:, 2] * nh[:, 0]; hgt = Q[:, 1]; au = np.abs(u)
    body = (np.hypot(u, hgt - (ps.H_HEAD - 0.19)) < 0.19) | ((au < 0.30) & (hgt > 0.80) & (hgt < 1.55)) | ((au > 0.30) & (au < 0.42) & (hgt > 1.0) & (hgt < 1.5)) | ((au > 0.05) & (au < 0.25) & (hgt >= 0) & (hgt <= 0.8))
    I = np.where(body & (tt > 0), 0.03 * I, I); I = np.where(grd, I, 0.004); img = I.reshape(H, W)
    r2 = ((xx - cx) ** 2 + (yy - cy) ** 2) / ps.HALF ** 2; img = img * (1 - 0.10 * r2); img = blur(img, 0.8); img *= 1 + 0.03 * rng.standard_normal(img.shape)
    inside = (np.abs(xx - cx) < ps.HALF) & (np.abs(yy - cy) < ps.HALF); img = np.where(inside, np.maximum(img, 1e-4), 1e-4)
    os.makedirs('raw%d' % n, exist_ok=True); np.save('raw%d/p.npy' % n, img.astype(np.float32))
    # where the true points fall, for scoring
    anti = -(L[0] if kind == 'sun' else (lamp - np.array([0, c, 0.0])) / np.linalg.norm(lamp - np.array([0, c, 0.0]))); centre = ps.unproject(anti, G, roll, pitch)
    Lh = L[0] if kind == 'sun' else None
    if kind == 'sun': top = np.array([0, ps.H_HEAD, -ps.F_FWD]); gp = top - Lh * (ps.H_HEAD / Lh[1])
    else: top = np.array([0, ps.H_HEAD, -ps.F_FWD]); dv = top - lamp; gp = top + dv * (ps.H_HEAD / -dv[1])
    vh = gp - np.array([0, c, 0.0]); head = ps.unproject(vh / np.linalg.norm(vh), G, roll, pitch)
    truth.append({'frame': n, 'kind': kind, 'lamp_distance': D, 'light_height': math.degrees(e), 'cx': cx, 'cy': cy, 'roll': roll, 'pitch': pitch, 'light_az': math.degrees(a), 'B0': B0, 'h': hh, 'centre_px': centre, 'head_top_px': head})
    p8 = (img / np.percentile(img[inside], 99.5)).clip(0, 1) ** (1 / 2.2) * 255; save_png(np.stack([p8] * 3, -1), 'work/u%d.png' % n)
os.makedirs('results/ps', exist_ok=True); json.dump(truth, open('results/ps/truth.json', 'w'), indent=1); print('drawn 9 scenes; truth written to results/ps/truth.json (not shown)')
