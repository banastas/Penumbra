"""Horizon audit, checks on the seven head-top frames (previews, 1100 x 1240). Usage: hz_frames.py  -> results/horizon/frames.json
A: refit the skyline on separate stretches. Then: how far above level the skyline would have to be for the head-top reading to come down to 15.1 deg,
and the head-top reading recomputed with the pan-wide horizon for the frames that are in a pan (5961 Little West, 5906 beside the lander)."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, ps
from load import load, lin
G = json.load(open('results/ps/real_geo.json')); S = json.load(open('results/ps/scored.json'))['real']; PANS = json.load(open('results/horizon/pans.json')); FR = (5882, 5906, 5928, 5930, 5941, 5961, 5962); TOP = 15.1
def points(img, cx, cy):
    """Same boundary search as ps.skyline, returning the points."""
    x0, x1 = int(cx - ps.HALF + 8), int(cx + ps.HALF - 8); y0 = int(cy - ps.HALF + 6); y1 = int(cy + ps.HALF - 6); pts = []; g = np.median(img[int(cy):y1, x0:x1])
    for x in range(x0, x1, 2):
        col = img[max(0, y0):y1, x - 1:x + 2].mean(1); sky = np.median(col[:25])
        if sky > 0.25 * g: continue
        thr = sky + 0.3 * (g - sky); run = np.convolve((col > thr).astype(float), np.ones(8) / 8, 'valid'); k = np.where(run > 0.9)[0]
        if len(k) and k[0] > 3:
            j = k[0]; a, b = col[j - 1], col[j]; pts.append((x, max(0, y0) + j - 1 + (thr - a) / (b - a) if b > a else max(0, y0) + j))
    return np.array(pts, float)
def rp(m, c, cx, cy): yc = m * cx + c; return math.degrees(math.atan(m)), math.degrees(math.atan((cy - yc) * math.cos(math.atan(m)) / ps.F))
def head(mark, g, roll, pitch): return ps.head_top_height(mark, g['cx'], g['cy'], {'roll': roll, 'pitch': pitch})[0]
out = {}
for n in FR:
    g = G[str(n)]; sk = g['skyline']; img = lin(load('work/pv/%d.bmp' % n)).mean(2); P = points(img, g['cx'], g['cy']); P = P[np.abs(P[:, 1] - (sk['m'] * P[:, 0] + sk['c'])) < 3]
    lo, hi = P[:, 0].min(), P[:, 0].max(); st = {}
    for name, a, b in (('left half', 0, .5), ('right half', .5, 1), ('left third', 0, 1 / 3), ('middle third', 1 / 3, 2 / 3), ('right third', 2 / 3, 1)):
        q = P[(P[:, 0] >= lo + a * (hi - lo)) & (P[:, 0] <= lo + b * (hi - lo))]
        if len(q) < 25 or np.ptp(q[:, 0]) < 0.2 * (hi - lo): st[name] = None; continue
        m, c = np.polyfit(q[:, 0], q[:, 1], 1); r, p = rp(m, c, g['cx'], g['cy']); st[name] = {'roll': r - sk['roll'], 'pitch': p - sk['pitch'], 'points': len(q)}
    mark = S[str(n)]['head']['mark']; h0 = head(mark, g, sk['roll'], sk['pitch']); a, b = 0.0, 6.0
    for _ in range(40):
        mid = (a + b) / 2
        if head(mark, g, sk['roll'], sk['pitch'] - mid) > TOP: a = mid
        else: b = mid
    need = (a + b) / 2 if h0 > TOP else 0.0
    r = {'head': h0, 'skyline_above_level_needed': need, 'stretches': st, 'points': len(P), 'covered_from': float(lo), 'covered_to': float(hi), 'per_degree': head(mark, g, sk['roll'], sk['pitch']) - head(mark, g, sk['roll'], sk['pitch'] - 1.0)}
    for pan, raise_ in (('little_west', PANS['little_west']['raise']), ('lander', PANS['lander']['raise'])): r['if_raised_like_' + pan] = head(mark, g, sk['roll'], sk['pitch'] - raise_)
    for pan in ('little_west', 'lander'):
        pf = PANS[pan]['per_frame'].get(str(n))
        if pf:
            r['pan'] = pan; r['own_vs_plane'] = [pf['plane_roll'] - pf['own_roll'], pf['plane_pitch'] - pf['own_pitch']]; r['own_vs_cone_level'] = [pf['cone_roll'] - pf['own_roll'], pf['cone_level_pitch'] - pf['own_pitch']]
            r['head_with_pan_plane'] = head(mark, g, sk['roll'] + r['own_vs_plane'][0], sk['pitch'] + r['own_vs_plane'][1]); r['head_with_cone_level'] = head(mark, g, sk['roll'] + r['own_vs_cone_level'][0], sk['pitch'] + r['own_vs_cone_level'][1])
    out[n] = r
    def f(s): return 'none' if s is None else 'roll %+.2f pitch %+.2f' % (s['roll'], s['pitch'])
    print('%d head-top %.2f | needs skyline %.2f deg above level for 15.1 (%.2f per deg) | L half %s | R half %s | thirds %s ; %s ; %s' % (n, h0, need, r['per_degree'], f(st['left half']), f(st['right half']), f(st['left third']), f(st['middle third']), f(st['right third'])))
    print('      what-if raise as Little West: %.2f | as lander pan: %.2f' % (r['if_raised_like_little_west'], r['if_raised_like_lander']) + (' | IN PAN %s: own fit vs pan plane roll %+.2f pitch %+.2f -> head-top %.2f; vs cone level roll %+.2f pitch %+.2f -> head-top %.2f' % (r['pan'], *r['own_vs_plane'], r['head_with_pan_plane'], *r['own_vs_cone_level'], r['head_with_cone_level']) if 'pan' in r else ''), flush=True)
for k in ('head', 'if_raised_like_little_west', 'if_raised_like_lander', 'skyline_above_level_needed'): v = [out[n][k] for n in FR]; print(k, 'median %.2f, range %.2f to %.2f' % (np.median(v), min(v), max(v)))
json.dump(out, open('results/horizon/frames.json', 'w'), indent=1)
