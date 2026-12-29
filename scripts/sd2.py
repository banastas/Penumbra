"""Skyline distance, second attempt: the skyline found in every pixel column, bumps under 2 deg only, bar set by controls. Usage: sd2.py  -> results/skyline2/result2.json
Rule (predictions/skyline-distance.md): a window is a match only if its lead over its best rival beats the largest lead in either control (Little West mirrored, upside down) and its correlation beats the highest in either control."""
import sys, json, math, os, io, contextlib; sys.path.insert(0, 'scripts'); sys.argv = sys.argv[:1]
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from load import load, lin
import pan_scale as ps, hz_real as hr, hm, sd
STEP = 0.0125; WIN = 6.0; SL = 30.0; SSTEP = 0.025; MED = 2.0
def fine(Y, cx, cy):
    """Ground/sky boundary in every column, to a fraction of a pixel, within 40 px of the coarse straight line."""
    r = hr.sky_points(Y, cx, cy)
    if r is None: return None
    P, m, c = r[0], r[1], r[2]; out = []
    for x in range(int(P[:, 0].min()), int(P[:, 0].max()) + 1):
        yl = m * x + c; y0 = int(yl) - 40
        if y0 < 5: continue
        col = Y[y0:y0 + 81, x - 1:x + 2].mean(1); sky = np.median(col[:15]); g = np.median(col[-15:])
        if g - sky < 0.02 or sky > 0.5 * g: continue
        thr = sky + 0.5 * (g - sky); up = col > thr; k = np.where(up[:-6] & (swv(up, 6).mean(1)[:len(up) - 6] > 0.8))[0]
        if not len(k) or k[0] == 0: continue
        i = k[0]; out.append((x, y0 + i - 1 + (thr - col[i - 1]) / max(col[i] - col[i - 1], 1e-9)))
    return np.array(out)
def pan_profile(which, zero, ref):
    with contextlib.redirect_stdout(io.StringIO()): ph = hm.photo(which)
    K = hr.KEEP; u = K['fit']['up']; z = np.array([0, 0, 1.0]) @ K['R'][ref]; fwd = z - (z @ u) * u; fwd /= np.linalg.norm(fwd); right = np.cross(u, fwd); bmp = 'work/panbmp/%d.bmp' if which == 'little_west' else 'work/pan2bmp/%d.bmp'; segs = {}
    for n in sorted(set(K['tag'].tolist())):
        n = int(n); Y = lin(load(bmp % n)).mean(2); P = fine(Y, *K['centre'][n])
        if P is None or len(P) < 500: continue
        d = ps.dirs(P, hr.F, K['centre'][n]) @ K['R'][n]; az = np.degrees(np.arctan2(d @ right, d @ fwd)) - ph['axis'][ref] + zero; el = np.degrees(np.arcsin(np.clip(d @ u, -1, 1))); o = np.argsort(az); az, el = az[o], el[o]
        g = np.arange(math.ceil(az[0] / STEP), math.floor(az[-1] / STEP) + 1) * STEP; v = np.interp(g, az, el); gap = np.interp(g, az[:-1], np.diff(az)) > 0.1; w = int(MED / STEP) | 1; pad = np.pad(v, w // 2, mode='edge'); hp = v - np.median(swv(pad, w), axis=1); hp[gap] = np.nan; segs[n] = (g, hp)
        print('%s %d: %d columns, bearing %.1f to %.1f, bump rms %.4f deg (%.2f px)' % (which, n, len(P), g[0] % 360, g[-1] % 360, np.nanstd(hp), np.nanstd(hp) / math.degrees(1 / hr.F)), flush=True)
    lo = min(g[0] for g, _ in segs.values()); hi = max(g[-1] for g, _ in segs.values()); n = int(round((hi - lo) / STEP)) + 1; acc = np.zeros(n); cnt = np.zeros(n)
    for g, hp in segs.values(): i = np.round((g - lo) / STEP).astype(int); ok = ~np.isnan(hp); acc[i[ok]] += hp[ok]; cnt[i[ok]] += 1
    return lo, np.where(cnt > 0, acc / np.maximum(cnt, 1), np.nan)
def compare(L, l0, W, w0):
    nw = int(WIN / STEP); slides = np.arange(-SL, SL + 1e-9, SSTEP); rows = []
    for c in np.arange(l0 + WIN / 2, l0 + len(L) * STEP - WIN / 2, 2.0):
        i0 = int(round((c - WIN / 2 - l0) / STEP)); a = L[i0:i0 + nw]
        if len(a) < nw or np.isnan(a).mean() > 0.2: continue
        cs = np.full(len(slides), np.nan)
        for k, s in enumerate(slides):
            for wrap in (-360, 0, 360):
                j0 = int(round((c - WIN / 2 + s + wrap - w0) / STEP))
                if j0 >= 0 and j0 + nw <= len(W): cs[k] = sd.corr(a, W[j0:j0 + nw]); break
        if np.isnan(cs).all(): continue
        pk = sd.peaks(slides, cs); rows.append({'centre': float(c % 360), 'slide': pk[0][0], 'corr': pk[0][1], 'rival_slide': pk[1][0] if len(pk) > 1 else None, 'lead': pk[0][1] - pk[1][1] if len(pk) > 1 else None, 'covered': float((~np.isnan(cs)).mean())})
    return rows
if __name__ == '__main__':
    os.makedirs('results/skyline2', exist_ok=True); l0, L = pan_profile('lander', sd.ZL, 5906); w0, W = pan_profile('little_west', sd.ZW, 5961); np.save('work/sd2_L.npy', np.concatenate([[l0], L])); np.save('work/sd2_W.npy', np.concatenate([[w0], W]))
    real = compare(L, l0, W, w0); ctl = {'mirrored': compare(L, l0, W[::-1], w0), 'upside down': compare(L, l0, -W, w0)}
    lead = lambda R: [r['lead'] for r in R if r['lead'] is not None]; bar_lead = max(max(lead(c)) for c in ctl.values()); bar_corr = max(max(r['corr'] for r in c) for c in ctl.values())
    for nm, c in ctl.items(): print('control, Little West %s: %d windows, highest correlation %.2f, largest lead over a rival %.2f, median best %.2f' % (nm, len(c), max(r['corr'] for r in c), max(lead(c)), np.median([r['corr'] for r in c])))
    print('bar: correlation above %.2f and lead above %.2f' % (bar_corr, bar_lead)); print('window centre | best slide, corr | lead over rival | passes?')
    for r in real:
        r['match'] = bool(r['lead'] is not None and r['corr'] > bar_corr and r['lead'] > bar_lead); print('%5.0f | %+7.2f, %.2f | %s | %s' % (r['centre'], r['slide'], r['corr'], '%.2f' % r['lead'] if r['lead'] is not None else '-', 'YES' if r['match'] else 'no'))
    print('real: %d windows, %d pass | median best corr %.2f (controls %.2f, %.2f)' % (len(real), sum(r['match'] for r in real), np.median([r['corr'] for r in real]), *[np.median([r['corr'] for r in c]) for c in ctl.values()]))
    json.dump({'bar_corr': bar_corr, 'bar_lead': bar_lead, 'real': real, 'controls': ctl}, open('results/skyline2/result2.json', 'w'), indent=1, default=float)
