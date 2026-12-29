"""Horizon audit: shared code and the made-up-skyline test. Usage: hz.py sim
Directions are unit vectors (x right, y up, z forward), as in pan_scale.dirs. Rotations act on row vectors: v_b = v_a @ R."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np
import pan_scale as ps

def cone_fit(S):
    """Least-squares cone through directions S: unit `up` and raise angle eps with up . s = sin(eps). Also the best flat plane (eps = 0). Residuals in degrees."""
    S = np.asarray(S, float); M = np.hstack([S, -np.ones((len(S), 1))]); w = np.linalg.svd(M, full_matrices=False)[2][-1]; n = np.linalg.norm(w[:3]); u, k = w[:3] / n, w[3] / n
    if u[1] < 0: u, k = -u, -k
    p = np.linalg.svd(S, full_matrices=False)[2][-1]
    if p[1] < 0: p = -p
    rc = np.degrees(np.arcsin(np.clip(S @ u, -1, 1)) - math.asin(max(-1, min(1, k)))); rp = np.degrees(np.arcsin(np.clip(S @ p, -1, 1)))
    return {'up': u, 'eps': math.degrees(math.asin(max(-1, min(1, k)))), 'rms_cone': float(np.sqrt((rc ** 2).mean())), 'plane_up': p, 'rms_plane': float(np.sqrt((rp ** 2).mean()))}

def rot(axis, deg):
    a = np.asarray(axis, float); a = a / np.linalg.norm(a); t = math.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K

def cam(yaw, pitch, roll):
    """World (level) directions -> camera directions, as a row-vector rotation: v_cam = v_world @ R."""
    return rot([0, 1, 0], -yaw) @ rot([1, 0, 0], -pitch) @ rot([0, 0, 1], roll)

def simulate(rng, eps, yaws, link_err, bump=0.2, hump=0.5, half=21.0, sky=None):
    """Skyline at raise `eps` with correlated bumps (deg), seen in frames at `yaws`; frames are linked with a random rotation error of `link_err` deg per link.
    sky: which frames have a skyline (default all). Returns the fitted raise."""
    ph = rng.uniform(0, 2 * math.pi, 6); per = rng.uniform(6, 40, 6); amp = rng.normal(0, bump / math.sqrt(3), 6); hc, hw = rng.uniform(min(yaws) - 20, max(yaws) + 20), rng.uniform(3, 8); hh = rng.uniform(0, hump)
    def el(a): return eps + sum(amp[i] * np.sin(2 * math.pi * a / per[i] + ph[i]) for i in range(6)) + hh * np.exp(-0.5 * ((a - hc) / hw) ** 2)
    Rs = [cam(y, rng.uniform(4, 11), rng.uniform(-4, 4)) for y in yaws]; est = [np.eye(3)]                       # est[i]: frame i -> frame 0
    for i in range(1, len(yaws)):
        true = Rs[i].T @ Rs[i - 1]; err = rot(rng.normal(size=3), abs(rng.normal(0, link_err))); est.append(true @ err @ est[i - 1])
    S = []
    for i, y in enumerate(yaws):
        if sky is not None and not sky[i]: continue
        a = np.arange(y - half, y + half, 0.25); a = a[rng.random(len(a)) > 0.15]; e = np.radians(el(a)); ar = np.radians(a)
        w = np.stack([np.cos(e) * np.sin(ar), np.sin(e), np.cos(e) * np.cos(ar)], 1); S.append(w @ Rs[i] @ est[i])
    return cone_fit(np.vstack(S))['eps']

if __name__ == '__main__' and sys.argv[1] == 'sim':
    rng = np.random.default_rng(11); out = {}
    cases = {'little_west_6': ([0, 25, 56, 67, 86, 105], None), 'lander_5_one_blind': ([0, 28, 56, 84, 112], [1, 1, 1, 0, 1])}
    for name, (yaws, sky) in cases.items():
        for le in (0.05, 0.15, 0.30):
            for eps in (0.0, 2.0):
                r = np.array([simulate(rng, eps, yaws, le, sky=sky) for _ in range(300)]); lo, med, hi = np.percentile(r, [16, 50, 84]); w = float((np.abs(r - eps) < 0.5).mean())
                out['%s link %.2f true %.0f' % (name, le, eps)] = {'median': med, 'lo': lo, 'hi': hi, 'within_half_deg': w}
                print('%-20s link error %.2f deg  true raise %.0f: fitted %.2f (%.2f to %.2f), within 0.5 deg in %.0f%% of runs' % (name, le, eps, med, lo, hi, 100 * w), flush=True)
    import os; os.makedirs('results/horizon', exist_ok=True); json.dump(out, open('results/horizon/sim.json', 'w'), indent=1)
