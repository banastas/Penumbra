"""Four real frames, shadow-lines method. Usage: real4_measure.py
Protocol: predictions/four-frames-shadow-lines.md. Marks are raw scan pixels read by eye off gridded crops (pl.preview).
Each pair: name, point on the object, the point where that same point's shadow falls, sure."""
import sys, json; sys.path.insert(0, 'scripts')
import numpy as np, pl
picks = {
 5931: {'pairs': [('close-up camera: middle of the hand grip', (8710, 7912), (6468, 8630), True),
                  ('close-up camera: top of the loop on the body', (8910, 8579), (7500, 8936), False)],
        'dropped': ['collector staff: shadow runs behind the lander leg into the lander shadows, end not identifiable',
                    'TV camera stand: no shadow visible', 'lander: no point on it can be matched to a point in its shadow']},
 5920: {'pairs': [('flag: top of the cloth', (5190, 3640), (2430, 5555), False),
                  ('flag: lower outer corner of the cloth', (5420, 4200), (2890, 5785), False)],
        'dropped': ['collector staff: shadow end hidden behind the lander leg, as expected', 'TV camera stand: no shadow visible']},
 5948: {'pairs': [], 'dropped': ['seismometer, antenna, and panels: shadows merge into one mass and with Aldrin\'s shadow; the ends leave the frame or are hidden',
                                 'flag: shadow visible as a band but its end fades out, far ground out of focus',
                                 'close-up camera: shadow blends into rock shadows, grip is against the dark lander', 'TV camera stand, collector staff: no shadow end visible']},
 5950: {'pairs': [], 'dropped': ['near solar panel: shadow is a clear four-sided shape, but the panel is seen almost edge-on and I cannot say which panel corner casts which shadow corner',
                                 'antenna: its shadow cannot be picked out', 'flag, TV camera stand, close-up camera: out of focus, no shadow end visible']}}
res = {}
for n, p in picks.items():
    auto = json.load(open('results/real4/auto_%d.json' % n)); geo, sky = auto['geo'], auto['skyline']
    R = {'crosses_found': geo['found'], 'centre': [geo['cx'], geo['cy']], 'skyline': sky and {k: sky[k] for k in ('roll', 'pitch', 'rms')}, 'dropped': p['dropped'], 'pairs': [[q[0], q[1], q[2], q[3]] for q in p['pairs']]}
    sure = [q for q in p['pairs'] if q[3]]; use = sure if len(sure) >= 2 else p['pairs']; R['used'] = 'sure pairs' if len(sure) >= 2 else 'all pairs'
    if len(use) < 2 or not sky: R['answer'] = None; R['why'] = 'fewer than two pairs' if len(use) < 2 else 'no skyline'
    else:
        T = [q[1] for q in use]; S = [q[2] for q in use]; el, az, rms = pl.sun_lines(T, S, geo, sky['roll'], sky['pitch']); mc = pl.mc_lines(T, S, geo, sky, tilt=2.0, seed=n)
        v = pl.vecs(T + S, geo, sky['roll'], sky['pitch']); nn = np.cross(v[:len(T)], v[len(T):]); nn /= np.linalg.norm(nn, axis=1)[:, None]
        R.update({'el': el, 'az': az, 'rms': rms, 'lo': mc['lo'], 'hi': mc['hi'], 'median': mc['el'], 'stable': bool(mc['hi'] - mc['lo'] <= 6.0),
                  'angle_between_planes': float(np.degrees(np.arccos(abs(nn[0] @ nn[1])))) if len(T) == 2 else None})
    res[n] = R
    print(n, 'cross marks %d, skyline roll %.2f pitch %.2f' % (geo['found'], sky['roll'], sky['pitch']) if sky else 'no skyline', '|', len(p['pairs']), 'pairs |',
          ('height %.1f, middle 68%%: %.1f to %.1f, angle between the two planes %.1f, %s' % (R['el'], R['lo'], R['hi'], R['angle_between_planes'] or 0, 'stable' if R['stable'] else 'NO STABLE ANSWER')) if 'el' in R else 'no answer: ' + R['why'])
json.dump(res, open('results/real4/measured.json', 'w'), indent=1)
