"""Body measurements: score the three blind markers' points and recompute the head-top readings. Usage: body_score.py  -> results/body/scored.json
Reads results/body/marker1..3.json (copies of the markers' files, as returned), results/body/kit_names.json, results/ps/scored.json, results/heightmap/frames.json."""
import sys, json, math; sys.path.insert(0, 'scripts')
import numpy as np, ps
names = json.load(open('results/body/kit_names.json')); M = [json.load(open('results/body/marker%d.json' % i)) for i in (1, 2, 3)]; S = json.load(open('results/ps/scored.json'))['real']; T = json.load(open('results/heightmap/frames.json'))['frames']
def frac(m):
    """Heights as fractions of the figure (mean boot sole to helmet top) for one marker on one frame. None where a point is missing."""
    try: foot = (m['boot_left_sole'][1] + m['boot_right_sole'][1]) / 2; top = m['helmet_top'][1]
    except (TypeError, KeyError): return None
    H = foot - top; r = {'height_px': H}
    for k, key in (('top', 'chest_unit_top'), ('bottom', 'chest_unit_bottom'), ('backpack', 'backpack_top')): r[k] = (foot - m[key][1]) / H if m.get(key) else None
    if m.get('chest_unit_front') and m.get('view') == 'side': r['front'] = abs(m['chest_unit_front'][0] - m['helmet_top'][0]) / H
    return r
def true_height(dmeas, eps, tau, h, c, f):
    lo, hi = 3.0, 40.0
    for _ in range(60):
        e = (lo + hi) / 2; x = h / (math.tan(math.radians(e)) + math.tan(math.radians(tau))); d = math.degrees(math.atan((c - x * math.tan(math.radians(tau))) / (x - f))) + eps
        if d < dmeas: lo = e
        else: hi = e
    return (lo + hi) / 2
out = {'frames': {}}; tops, bots = [], []
print('frame | view | height px | chest unit top, each marker (spread) | bottom, each marker | backpack top | unit front, as fraction of height in front of helmet top')
for k, n in sorted(names.items(), key=lambda kv: kv[1]):
    F = [frac(m[k]) for m in M]; ok = [f for f in F if f and f['top'] is not None and f['bottom'] is not None]; views = [m[k].get('view') for m in M]
    def col(key): v = [f[key] for f in F if f and f.get(key) is not None]; return v
    t, b, bp, fr = col('top'), col('bottom'), col('backpack'), col('front'); r = {'view': views, 'height_px': col('height_px'), 'top': t, 'bottom': b, 'backpack': bp, 'front': fr, 'notes': [m[k].get('note') for m in M], 'confident_top': [m[k]['chest_unit_top'][2] if m[k].get('chest_unit_top') else None for m in M]}
    if len(t) >= 2: r['top_med'] = float(np.median(t)); r['top_spread'] = float(max(t) - min(t)); r['bottom_med'] = float(np.median(b)) if b else None; tops.append(r['top_med']); bots.append(r['bottom_med'])
    out['frames'][n] = r; f3 = lambda v: '[' + ', '.join('%.3f' % x for x in v) + ']'
    print('%d | %s | %s | %s (%.3f) | %s | %s | %s' % (n, '/'.join(str(v) for v in views), ' '.join('%.0f' % h for h in r['height_px']), f3(t), r.get('top_spread', float('nan')), f3(b), f3(bp), f3(fr)))
bots = [b for b in bots if b is not None]; top, bot = float(np.median(tops)), float(np.median(bots)); mid = (top + bot) / 2; out.update({'top': top, 'bottom': bot, 'middle': mid, 'top_range_over_frames': [min(tops), max(tops)], 'bottom_range_over_frames': [min(bots), max(bots)], 'assumed': ps.C_CAM / ps.H_HEAD})
print('chest unit over frames: top %.3f (%.3f to %.3f), bottom %.3f (%.3f to %.3f), middle %.3f | assumed camera/helmet ratio %.3f' % (top, min(tops), max(tops), bot, min(bots), max(bots), mid, ps.C_CAM / ps.H_HEAD))
h = ps.H_HEAD; cases = {'as assumed (1.40 m)': ps.C_CAM, 'unit bottom': bot * h, 'unit middle': mid * h, 'unit top': top * h, '5 cm above top': top * h + 0.05}; out['readings'] = {}
print('camera at | height m | corrected median, level ground under the shadow (range) | ground rising under the shadow (range) | uncorrected median')
for name, c in cases.items():
    lv = [true_height(S[n]['head']['depression'], T[n]['eps'], 0.0, h, c, ps.F_FWD) for n in T]; sl = [true_height(S[n]['head']['depression'], T[n]['eps'], T[n]['tau'], h, c, ps.F_FWD) for n in T]; raw = [true_height(S[n]['head']['depression'], 0.0, 0.0, h, c, ps.F_FWD) for n in T]
    out['readings'][name] = {'camera_m': c, 'level': lv, 'sloped': sl, 'raw': raw, 'level_median': float(np.median(lv)), 'sloped_median': float(np.median(sl)), 'raw_median': float(np.median(raw))}
    print('%-20s | %.2f | %.2f (%.2f to %.2f) | %.2f (%.2f to %.2f) | %.2f' % (name, c, np.median(lv), min(lv), max(lv), np.median(sl), min(sl), max(sl), np.median(raw)))
json.dump(out, open('results/body/scored.json', 'w'), indent=1, default=float)
