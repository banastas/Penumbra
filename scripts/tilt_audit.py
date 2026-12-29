"""Camera tilt audit on 5931. Usage: tilt_audit.py [KIT_DIR]
Protocol: predictions/tilt-audit-5931.md. Steps 1 to 3a need nothing new. With KIT_DIR, also fits each blind tracer's horizon points (step 3b)."""
import sys, json, math, os, shutil; sys.path.insert(0, 'scripts')
import numpy as np, pl
n = 5931; auto = json.load(open('results/real4/auto_%d.json' % n)); geo, sky = auto['geo'], auto['skyline']; R0, P0 = sky['roll'], sky['pitch']; F = 61.1 * geo['spacing'] / 10.0
sc = json.load(open('results/remark/scored.json'))[str(n)]['sets']; pts = np.median([s['pts'] for s in sc.values()], 0)   # median of the four markers' points
T = [pts[0], pts[2]]; S = [pts[1], pts[3]]; h = lambda r, p, T=T, S=S: pl.sun_lines(T, S, geo, r, p)
el0, az0, _ = h(R0, P0); out = {'median_points': pts.tolist(), 'el': el0, 'az_from_view': az0, 'roll': R0, 'pitch': P0}
print('median marks: height %.2f, light %.1f deg from the view direction; fitted roll %.2f pitch %.2f' % (el0, az0, R0, P0))
# 1. sensitivity
s = {'pitch+1': h(R0, P0 + 1)[0] - el0, 'pitch-1': h(R0, P0 - 1)[0] - el0, 'roll+1': h(R0 + 1, P0)[0] - el0, 'roll-1': h(R0 - 1, P0)[0] - el0}; out['sensitivity'] = s
print('1. change in height per degree:', ', '.join('%s %+.2f' % kv for kv in s.items()))
# 2. tilt error needed to reach 15.1 and 14.6
def need(target, which):
    g = np.arange(-10, 10.001, 0.01); v = np.array([(h(R0 + d, P0) if which == 'roll' else h(R0, P0 + d))[0] for d in g]); k = np.where(np.diff(np.sign(v - target)))[0]
    return [float(g[i]) for i in k]
out['needed'] = {'%s_to_%.1f' % (w, t): need(t, w) for w in ('roll', 'pitch') for t in (15.1, 14.6)}
print('2. tilt error needed:', out['needed'])
# 3a. automatic skyline refit on separate stretches (same detector as pl.skyline, then a line through the stretch's inliers)
q = np.asarray(pl.quarter(n)); x0, x1 = int((geo['cx'] - 5300) / 4), int((geo['cx'] + 5300) / 4); y0, y1 = int((geo['cy'] - 5300) / 4), int((geo['cy'] + 5300) / 4); sm = pl.boxmean(q, 3); P = []
for x in range(x0 + 20, x1 - 20, 8):
    col = sm[y0 + 20:y1 - 20, x]; skyv = np.median(col[:60])
    if skyv > 1500: continue
    thr = max(2.5 * skyv, skyv + 300.0); run = np.convolve((col > thr).astype(np.float32), np.ones(24) / 24, 'valid'); k = np.where(run > 0.9)[0]
    if len(k): P.append((4.0 * x + 2, 4.0 * (y0 + 20 + k[0]) + 2))
P = np.array(P); inl = np.abs(P[:, 1] - (sky['m'] * P[:, 0] + sky['c'])) < 40; Q = P[inl]
def fit(A):
    m, c = np.polyfit(A[:, 0], A[:, 1], 1); yc = m * geo['cx'] + c
    return {'roll': math.degrees(math.atan(m)), 'pitch': math.degrees(math.atan((geo['cy'] - yc) * math.cos(math.atan(m)) / F)), 'n': len(A), 'x_from': float(A[:, 0].min()), 'x_to': float(A[:, 0].max()),
            'rms_px': float(np.sqrt(((A[:, 1] - (m * A[:, 0] + c)) ** 2).mean()))}
xa, xb = Q[:, 0].min(), Q[:, 0].max(); cut = lambda a, b: Q[(Q[:, 0] >= xa + a * (xb - xa)) & (Q[:, 0] <= xa + b * (xb - xa))]
st = {'all': fit(Q), 'left half': fit(cut(0, .5)), 'right half': fit(cut(.5, 1)), 'left third': fit(cut(0, 1 / 3)), 'middle third': fit(cut(1 / 3, 2 / 3)), 'right third': fit(cut(2 / 3, 1))}; out['stretches'] = st
out['columns'] = {'all': len(P), 'inliers': int(inl.sum()), 'outlier_x': [float(v) for v in P[~inl, 0]], 'outlier_dy': [float(v) for v in (P[~inl, 1] - (sky['m'] * P[~inl, 0] + sky['c']))]}
print('3a. automatic skyline: %d columns, %d on the line, from x %.0f to %.0f' % (len(P), inl.sum(), xa, xb))
for k, v in st.items(): print('    %-13s roll %+.2f (%+.2f)  pitch %.2f (%+.2f)  n %d  x %.0f to %.0f  rms %.0f px' % (k, v['roll'], v['roll'] - R0, v['pitch'], v['pitch'] - P0, v['n'], v['x_from'], v['x_to'], v['rms_px']))
# 3b. blind tracers
if len(sys.argv) > 1:
    out['tracers'] = {}
    for i in (1, 2, 3):
        src = '%s/t%d/horizon.json' % (sys.argv[1], i)
        if not os.path.exists(src): print('tracer', i, 'gave no file'); continue
        os.makedirs('results/tilt', exist_ok=True); shutil.copy(src, 'results/tilt/tracer%d.json' % i); d = json.load(open(src))
        A = np.array([(p['x'], p['y']) for p in d['points'] if not p.get('near')], float); B = np.array([(p['x'], p['y']) for p in d['points'] if not p.get('near') and p.get('sure', True)], float)
        f = fit(A); f['sure_only'] = fit(B) if len(B) >= 4 else None; f['n_near'] = sum(bool(p.get('near')) for p in d['points']); f['el'] = h(f['roll'], f['pitch'])[0]; out['tracers'][i] = f
        print('3b. tracer %d: roll %+.2f (%+.2f)  pitch %.2f (%+.2f)  n %d (near %d)  x %.0f to %.0f  rms %.0f px  -> height %.2f' % (i, f['roll'], f['roll'] - R0, f['pitch'], f['pitch'] - P0, f['n'], f['n_near'], f['x_from'], f['x_to'], f['rms_px'], f['el']))
# 4. what a sloped skyline takes, and 5. how far the loop's shadow point must move
w = xb - xa; out['field_deg'] = math.degrees(2 * math.atan(w / 2 / F)); print('4. skyline used spans %.0f px = %.1f deg of view' % (w, out['field_deg']))
best = None
for ang in range(0, 360, 5):
    for d in range(0, 401, 5):
        S2 = [S[0], (S[1][0] + d * math.cos(math.radians(ang)), S[1][1] + d * math.sin(math.radians(ang)))]; e = pl.sun_lines(T, S2, geo, R0, P0)[0]
        if e <= 15.1: best = (d, ang, e) if best is None or d < best[0] else best; break
out['loop_shadow_move_to_15.1'] = best; print('5. smallest move of the loop shadow point that gives 15.1:', best, '(px, direction deg clockwise from +x on screen, height)')
print('   markers put the loop shadow at', [s['pts'][3] for s in sc.values()], 'median', pts[3].tolist())
os.makedirs('results/tilt', exist_ok=True); json.dump(out, open('results/tilt/audit.json', 'w'), indent=1)
