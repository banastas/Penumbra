"""Could a landmark test work? Made-up cases only; no photograph is marked. Usage: lmk.py  -> results/landmark/power.json
Rule (predictions/landmark-power.md): worth running if, with 10 landmarks, the true world's score beats 95% of the chance world's scores in at least 80% of cases."""
import sys, json, math, os; sys.path.insert(0, 'scripts')
import numpy as np
rng = np.random.default_rng(3); MPP = 0.25; st = json.load(open('pan/station.json')); LM = np.array(st['LM']); A0 = np.array([0.0, 0.0]); B0 = np.array([55 * math.sin(math.radians(100.3)), 55 * math.cos(math.radians(100.3))]); TOL = 2.0; CELL = 0.5
def to_m(P): return np.stack([(P[:, 0] - LM[0]) * MPP, -(P[:, 1] - LM[1]) * MPP], 1)
def bearing(P, S): d = P - S; return np.degrees(np.arctan2(d[..., 0], d[..., 1])) % 360
def in_a(b): return (b >= 246) | (b <= 15) | ((b >= 33) & (b <= 77))
def in_b(b): return (b >= 267) | (b <= 55)
class Mask:
    def __init__(s, P):
        s.lo = P.min(0) - 5; n = np.ceil((P.max(0) + 5 - s.lo) / CELL).astype(int); s.m = np.zeros(n, bool); r = int(TOL / CELL); ij = np.round((P - s.lo) / CELL).astype(int)
        for dx in range(-r, r + 1):
            for dy in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r: s.m[np.clip(ij[:, 0] + dx, 0, n[0] - 1), np.clip(ij[:, 1] + dy, 0, n[1] - 1)] = True
        s.n = n; s.fill = float(s.m.mean())
    def hit(s, X):
        ij = np.round((X - s.lo) / CELL).astype(int); ok = (ij[..., 0] >= 0) & (ij[..., 0] < s.n[0]) & (ij[..., 1] >= 0) & (ij[..., 1] < s.n[1]) & np.isfinite(X).all(-1); out = np.zeros(X.shape[:-1], bool); out[ok] = s.m[ij[ok][:, 0], ij[ok][:, 1]]; return out
dz = np.arange(-3, 3.01, 0.25); da = np.array([(x, y) for x in (-16, -8, 0, 8, 16) for y in (-16, -8, 0, 8, 16)], float); db = np.array([(x, y) for x in (-10, -5, 0, 5, 10) for y in (-10, -5, 0, 5, 10)], float)
def score(bA, bB, mask):
    """Most landmarks within TOL of a listed feature, over every compass zero and station on the grid."""
    best = 0
    for oa in da:
        for ob in db:
            A = A0 + oa; B = B0 + ob; ta = np.radians(bA[None, :] + dz[:, None]); tb = np.radians(bB[None, :] + dz[:, None]); ua = np.stack([np.sin(ta), np.cos(ta)], -1)[:, None]; ub = np.stack([np.sin(tb), np.cos(tb)], -1)[None, :]   # [za,1,N,2], [1,zb,N,2]
            cr = ua[..., 0] * ub[..., 1] - ua[..., 1] * ub[..., 0]; d = B - A; t = (d[0] * ub[..., 1] - d[1] * ub[..., 0]) / np.where(abs(cr) < 0.02, np.nan, cr); s2 = (d[0] * ua[..., 1] - d[1] * ua[..., 0]) / np.where(abs(cr) < 0.02, np.nan, cr)
            X = A + t[..., None] * ua; X[(t <= 5) | (s2 <= 5) | (t > 400)] = np.nan; best = max(best, int(mask.hit(X).sum(-1).max()))
    return best
def case(pool, n, true, sig):
    ea = rng.normal(0, 8, 2); eb = rng.normal(0, 5, 2); A = A0 + ea; B = B0 + eb; zA, zB = rng.normal(0, 1.5, 2); P = []
    while len(P) < n:
        if true and rng.random() >= 0.3: p = pool[rng.integers(len(pool))]
        else: b = rng.uniform(0, 360); r = rng.uniform(20, 250); p = A + r * np.array([math.sin(math.radians(b)), math.cos(math.radians(b))])
        r = np.hypot(*(p - A))
        if 20 <= r <= 250 and in_a(bearing(p, A)) and in_b(bearing(p, B)): P.append(p)
    P = np.array(P); return bearing(P, A) + zA + rng.normal(0, sig, n), bearing(P, B) + zB + rng.normal(0, sig, n)
def power(pool, mask, n, sig, runs):
    T = [score(*case(pool, n, True, sig), mask) for _ in range(runs)]; C = [score(*case(pool, n, False, sig), mask) for _ in range(runs)]; th = np.percentile(C, 95); return {'n': n, 'sighting_deg': sig, 'true_median': float(np.median(T)), 'chance_median': float(np.median(C)), 'chance_95': float(th), 'power': float(np.mean(np.array(T) > th))}
if __name__ == '__main__':
    os.makedirs('results/landmark', exist_ok=True); out = {}; bright = to_m(np.load('lro/bright.npy').astype(float)); dark = to_m(np.load('lro/dark.npy').astype(float))
    for nm, pts in (('bright spots', bright), ('dark blobs', dark)):
        r = np.hypot(*(pts - A0).T); ok = (r >= 20) & (r <= 250) & in_a(bearing(pts, A0)) & in_b(bearing(pts, B0)); print('%s: %d on the list, %d in both pans\' view 20 m to 250 m out' % (nm, len(pts), ok.sum()))
    mb = Mask(bright); md = Mask(dark); print('share of the map within %.0f m of a listed feature: bright %.0f%%, dark %.0f%%' % (TOL, 100 * mb.fill, 100 * md.fill))
    print('list | landmarks | sighting error | median score: true world, chance world | chance 95% | true world beats it in')
    for nm, pts, mask, n, sig, runs in (('bright', bright, mb, 6, 0.15, 200), ('bright', bright, mb, 10, 0.15, 200), ('bright', bright, mb, 15, 0.15, 200), ('bright', bright, mb, 10, 0.30, 100), ('dark', dark, md, 10, 0.15, 100)):
        r = power(pts, mask, n, sig, runs); out['%s %d %.2f' % (nm, n, sig)] = r; print('%s | %d | %.2f deg | %.0f, %.0f | %.0f | %.0f%% of cases' % (nm, n, sig, r['true_median'], r['chance_median'], r['chance_95'], 100 * r['power']), flush=True)
    json.dump(out, open('results/landmark/power.json', 'w'), indent=1)
