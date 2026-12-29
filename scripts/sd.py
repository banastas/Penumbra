"""Skyline distance from two stations: slide the Little West pan's skyline against the lander pan's, by compass bearing. Usage: sd.py  -> results/skyline2/result.json
Compass zeros from the photographers' own shadows (down-Sun = 270): 5906 axis 268.0, 5961 axis 287.5. Each frame's straight-line trend is removed before frames are merged."""
import sys, json, math, os; sys.path.insert(0, 'scripts'); sys.argv = sys.argv[:1]
import numpy as np, hm
STEP = 0.05; WIN = 10.0; SL = 30.0; ZL = 270.0 - 2.0235; ZW = 270.0 + 17.5144; B = (55 * math.sin(math.radians(100.3)), 55 * math.cos(math.radians(100.3)))
def profile(ph, zero, ref_axis):
    """Merged, per-frame detrended skyline on a 0.05 deg grid of unwrapped bearing (deg, may exceed 360). Returns grid start, values (nan where empty), per-frame spans."""
    az = ph['off'] - ph['axis'][ref_axis] + zero; lo = math.floor(az.min()); n = int((az.max() - lo) / STEP) + 2; acc = [[] for _ in range(n)]; spans = {}
    for f in sorted(set(ph['tag'].tolist())):
        m = ph['tag'] == f; a, e = az[m], ph['el'][m]; e = e - np.polyval(np.polyfit(a, e, 1), a); spans[int(f)] = (float(a.min()), float(a.max())); o = np.argsort(a); g = np.arange(math.ceil(a.min() / STEP), math.floor(a.max() / STEP) + 1) * STEP; v = np.interp(g, a[o], e[o])
        for x, y in zip(g, v): acc[int(round((x - lo) / STEP))].append(y)
    return lo, np.array([np.mean(c) if c else np.nan for c in acc]), spans
def corr(a, b):
    ok = ~np.isnan(a) & ~np.isnan(b)
    if ok.sum() < 0.8 * len(a): return np.nan
    a, b = a[ok], b[ok]; t = np.arange(len(a)); a = a - np.polyval(np.polyfit(t, a, 1), t); b = b - np.polyval(np.polyfit(t, b, 1), t); d = math.sqrt((a @ a) * (b @ b)); return float(a @ b / d) if d > 0 else np.nan
def peaks(sl, c):
    """Local maxima of correlation over slide, best first, each at least 3 deg from any better one."""
    out = []; idx = np.argsort(-np.nan_to_num(c, nan=-9))
    for i in idx:
        if np.isnan(c[i]): break
        if all(abs(sl[i] - s) >= 3.0 for s, _ in out): out.append((float(sl[i]), float(c[i])))
        if len(out) == 3: break
    return out
if __name__ == '__main__':
    os.makedirs('results/skyline2', exist_ok=True); pl = hm.photo('lander'); pw = hm.photo('little_west'); l0, L, sl_ = profile(pl, ZL, 5906); w0, W, sw_ = profile(pw, ZW, 5961)
    print('lander pan frames (bearing span):', {k: '%.0f-%.0f' % (a % 360, b % 360) for k, (a, b) in sl_.items()}); print('Little West frames:', {k: '%.0f-%.0f' % (a % 360, b % 360) for k, (a, b) in sw_.items()})
    print('bump size (rms of detrended skyline, deg): lander %.3f, Little West %.3f' % (np.nanstd(L), np.nanstd(W)))
    nw = int(WIN / STEP); slides = np.arange(-SL, SL + 1e-9, STEP); rows = []
    print('window centre (bearing from lander) | best slide deg, corr | rival slide, corr | clear match? | distance if clear')
    for c in np.arange(l0 + WIN / 2, l0 + len(L) * STEP - WIN / 2, 2.0):
        i0 = int(round((c - WIN / 2 - l0) / STEP)); a = L[i0:i0 + nw]
        if np.isnan(a).mean() > 0.2: continue
        cs = []
        for s in slides:
            cc = np.nan
            for wrap in (-360, 0, 360):          # the Little West grid is unwrapped; try the bearing as is and a turn either way
                j0 = int(round((c - WIN / 2 + s + wrap - w0) / STEP))
                if j0 >= 0 and j0 + nw <= len(W): cc = corr(a, W[j0:j0 + nw]); break
            cs.append(cc)
        cs = np.array(cs)
        if np.isnan(cs).all(): continue
        pk = peaks(slides, cs); best = pk[0]; rival = pk[1] if len(pk) > 1 else (float('nan'), float('nan')); clear = best[1] >= 0.7 and (len(pk) < 2 or best[1] - rival[1] >= 0.15)
        u = (math.sin(math.radians(c)), math.cos(math.radians(c))); bperp = abs(B[0] * u[1] - B[1] * u[0]); dist = bperp / math.tan(math.radians(abs(best[0]))) if abs(best[0]) > 0.05 else float('inf')
        near = bperp / math.tan(math.radians(abs(best[0]) + 2.0)); cov = float((~np.isnan(cs)).mean())
        rows.append({'centre': float(c % 360), 'slide': best[0], 'corr': best[1], 'rival_slide': rival[0], 'rival_corr': rival[1], 'clear': bool(clear), 'baseline_across': bperp, 'distance': dist, 'distance_at_least': near, 'slides_covered': cov})
        print('%5.0f | %+6.2f, %.2f | %+6.2f, %.2f | %s | %s  (slides testable: %.0f%%)' % (c % 360, best[0], best[1], rival[0], rival[1], 'YES' if clear else 'no', ('%.0f m, at least %.0f m' % (dist, near)) if clear else '-', 100 * cov))
    n = len(rows); k = sum(r['clear'] for r in rows); print('%d windows, %d clear matches' % (n, k)); json.dump({'zero_lander': ZL, 'zero_lw': ZW, 'station_lw': B, 'windows': rows}, open('results/skyline2/result.json', 'w'), indent=1, default=float)
    np.save('work/sd_L.npy', np.concatenate([[l0], L])); np.save('work/sd_W.npy', np.concatenate([[w0], W]))
