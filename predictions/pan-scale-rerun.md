# Clean rerun of the pan scale check: predictions (Dec 28, 2026)

Written and pushed before the frames are downloaded or anything in them is matched.

## Why

The first scale check (`results/panscale/RESULTS.md`) did not clear the focal length. Its pre-registered fit had no grip, because the camera moved between frames. One pair looked sharp after the fact and said 1.01 × 61.1 mm, but I chose that pair and added a camera-movement term after seeing the data. This rerun fixes both choices in advance and uses frames I have not matched.

## Frames

Armstrong's pan beside the lander, **AS11-40-5905 to 5915** (11 frames, 10 neighboring pairs), picked from the preview contact sheets as the longest run of ground-and-horizon frames. Files: the 4400 × 4600 JPEGs from Wikimedia Commons, the same kind used in the first check.

What I have already seen of these frames: thumbnails of all of them; 5906 as a shadow frame in the last test (its head-top and glow, not its terrain); 5910 as a full scan in the earlier pilot. I have matched no features in any of them.

## Method (fixed now; code in `pan_clean.py`)

- Frame centre and scale from the cross marks. Spacing is measured across and up-down separately on every frame.
- Skyline by straight-line fit. Features: textured spots within 100 px below the skyline, matched automatically by patch correlation, kept only if the match returns within 1.5 px when run backward and the correlation is at least 0.6. The search is aimed automatically; no by-eye tie points.
- For each pair and each trial focal length (0.80 to 1.30 × 61.1 mm): best rotation plus **one** camera-movement number, a sideways shift in proportion to how far below the skyline a feature sits.
- **Usable pair:** at least 20 two-way matches, spanning at least 1,200 px across the first frame, with best misfit under 2.5 px rms. (The clean pair in the first check was 1.3 px; the others were 6 px or more.)
- **The answer** is the joint best focal length over the usable pairs, with a resampled 68% range.
- No match is dropped for disagreeing with a focal length.

## What the made-up-points run showed (done before writing this)

Ten pairs, 40 features each, 1 px matching noise, camera stepping 0.05 to 0.5 m, features as near as 20 m, uneven ground:

- True ratio 1.00: whenever at least one pair was usable, the answer was 0.98 to 1.015.
- True ratio 1.16: whenever at least one pair was usable, the answer was 1.125 to 1.205.
- **The rule is not even-handed.** At a true 1.16, most runs had no usable pair; at 1.00 with a steady camera, most pairs were usable. So "no usable pair" is not a neutral outcome. It leans slightly toward a wrong focal length or a badly moving camera, and I cannot tell which.

## Predictions

1. **Cross marks.** Spacing across and up-down agree within 0.3% on every frame, and both are within 0.5% of 752.25 px.
2. **Usable pairs.** At least 2 of the 10 pairs are usable.
3. **Answer.** Joint ratio between 0.97 and 1.04 (59.3 to 63.5 mm).
4. **Grip.** On the usable pairs, misfit at 1.16 is at least twice the misfit at the best ratio.
5. **Range.** Resampled 68% range narrower than ±2%.

## What each outcome means

- **Usable pairs exist and the ratio is 1.06 or below:** focal length cleared. The 17° readings must come from the horizon, the ground, or the body measurements.
- **Usable pairs exist and the ratio is 1.12 or above:** the focal length is the problem, and both 17° readings should be recomputed.
- **Between 1.06 and 1.12:** inconclusive.
- **No usable pair:** no result, with the lean noted above. I will not pick a pair by hand.
- **Prediction 1 fails:** the copies are stretched and the whole check, including the first one, needs redoing on the full scans.

## Not covered

Lens distortion and the exact frame-centre position.
