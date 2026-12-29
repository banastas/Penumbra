"""Match distant features between neighboring pan frames automatically. Usage: pan_match.py
Candidates: textured spots within 100 px below the skyline of the first frame. Each is looked for in the second frame by patch correlation in a +-60 px window around where the earlier by-eye tie points suggest,
then looked for back in the first frame from the second; kept only if the round trip returns within 1.5 px and the correlation is at least 0.6. Nothing is dropped for disagreeing with a focal length. Saves pan/matches.json."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from load import load, lin
import pan_scale as ps
sky = json.load(open('pan/sky.json')); T = 20; W = 60
seeds = {(5961, 5960): [((2460, 1629), (330, 1584)), ((3440, 2169), (1280, 2084)), ((3700, 1835), (1600, 1774))],
         (5960, 5959): [((3220, 1544), (600, 1400)), ((3320, 1904), (780, 1740)), ((3690, 1914), (1080, 1750))],
         (5959, 5958): [((2440, 1380), (1480, 1288)), ((2390, 1270), (1450, 1184)), ((2130, 1490), (1220, 1414)), ((3470, 1226), (2500, 1098))],
         (5958, 5957): [((2500, 1098), (910, 1082)), ((3820, 1034), (2180, 1052)), ((3880, 1174), (2250, 1192)), ((3300, 1770), (1920, 1770))],
         (5957, 5956): [((2180, 1052), (650, 1272)), ((2850, 992), (1320, 1212)), ((2770, 1282), (1260, 1512))]}
def blur(a, s):
    fy = np.fft.fftfreq(a.shape[0])[:, None]; fx = np.fft.fftfreq(a.shape[1])[None, :]; return np.real(np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * np.pi ** 2 * s ** 2 * (fx ** 2 + fy ** 2))))
img = {}
for n in sky:
    g = lin(load('work/panbmp/%s.bmp' % n)).mean(2)[:2600]; g = np.log(np.maximum(g, 1e-3)); img[int(n)] = blur(g, 1.5) - blur(g, 8.0)
def find(A, B, pa, guess):
    """Best position in B for the patch around pa in A, searched +-W around guess. Returns (x, y, ncc) or None."""
    ax, ay = int(round(pa[0])), int(round(pa[1])); gx, gy = int(round(guess[0])), int(round(guess[1]))
    if not (T < ax < A.shape[1] - T and T < ay < A.shape[0] - T and T + W < gx < B.shape[1] - T - W and T + W < gy < B.shape[0] - T - W): return None
    t = A[ay - T:ay + T + 1, ax - T:ax + T + 1]; t = t - t.mean(); tn = math.sqrt((t * t).sum())
    R = B[gy - W - T:gy + W + T + 1, gx - W - T:gx + W + T + 1]; w = swv(R, t.shape); m = w.mean((2, 3)); num = np.einsum('ijkl,kl->ij', w, t); den = np.sqrt(np.maximum((w * w).sum((2, 3)) - m * m * t.size, 1e-12)) * tn
    c = num / den; i, j = np.unravel_index(np.argmax(c), c.shape)
    if not (0 < i < c.shape[0] - 1 and 0 < j < c.shape[1] - 1): return None
    def sub(l, m0, r): d = l - 2 * m0 + r; return 0.5 * (l - r) / d if d != 0 else 0.0
    return gx - W + j + sub(c[i, j - 1], c[i, j], c[i, j + 1]) + (pa[0] - ax), gy - W + i + sub(c[i - 1, j], c[i, j], c[i + 1, j]) + (pa[1] - ay), float(c[i, j])
out = {'pairs': []}
for (a, b), sd in seeds.items():
    A, B = img[a], img[b]; sa, sb = sky[str(a)], sky[str(b)]; ca, cb = (sa['cx'], sa['cy']), (sb['cx'], sb['cy'])
    R = ps.kabsch(ps.dirs([s[0] for s in sd], ps.F0, ca), ps.dirs([s[1] for s in sd], ps.F0, cb))
    def predict(p, R=R, ca=ca, cb=cb): v = ps.dirs([p], ps.F0, ca)[0] @ R; return (cb[0] + ps.F0 * v[0] / v[2], cb[1] - ps.F0 * v[1] / v[2]) if v[2] > 0 else None
    # candidates: strongest texture within 100 px below the skyline of A, at least 45 px apart
    e = blur(A * A, 6.0); cand = []
    for x in range(150, 4250, 6):
        ys = sa['a'] + sa['b'] * x
        for y in range(int(ys) + 10, int(ys) + 100, 6): cand.append((e[y, x], x, y))
    cand.sort(reverse=True); pick = []
    for s, x, y in cand:
        if all(abs(x - q[0]) > 45 or abs(y - q[1]) > 45 for q in pick):
            g = predict((x, y))
            if g and 150 < g[0] < 4250 and 100 < g[1] < 2450: pick.append((x, y))
        if len(pick) >= 90: break
    for rnd in (1, 2):
      PA, PB, NC = [], [], []
      for p in pick:
        g = predict(p, R); f = find(A, B, p, g) if g else None
        if not f or f[2] < 0.6: continue
        r = find(B, A, f[:2], p)
        if not r or math.hypot(r[0] - p[0], r[1] - p[1]) > 1.5: continue
        PA.append([float(p[0]), float(p[1])]); PB.append([f[0], f[1]]); NC.append(f[2])
      if rnd == 1 and len(PA) >= 6: R0 = R; R = ps.kabsch(ps.dirs(PA, ps.F0, ca), ps.dirs(PB, ps.F0, cb))   # second round: re-aim the window from the first round's matches (window stays +-60 px)
    d = np.array(PB) - np.array([predict(p, R) for p in PA]) if PA else np.zeros((0, 2))
    print(a, '->', b, 'candidates', len(pick), 'two-way matches', len(PA), '| offset from the re-aimed window centre: median %+.1f %+.1f px, spread %.1f %.1f' % (*np.median(d, 0), *d.std(0)) if len(PA) else '', flush=True)
    out['pairs'].append({'frames': [a, b], 'a': PA, 'b': PB, 'ca': ca, 'cb': cb, 'ncc': NC})
json.dump(out, open('pan/matches.json', 'w'))
