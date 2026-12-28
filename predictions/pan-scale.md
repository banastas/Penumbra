# Scale check from the pan frames: predictions (Dec 28, 2026)

Written and pushed before any real feature is matched.

## Why

Two unrelated methods read the light at about 17° (shadow lines on 5931: 16.8°; head-top on five frames: median 17.0°). The Sun was at 14.1° to 15.1°. The two methods share the focal length (61.1 mm, from the published lens calibration) and the horizon fit. If the true angular scale were about 16% longer (about 71 mm), both would read about 14.6°. This test checks the scale from the pictures alone.

## Correction to what I proposed

I proposed closing a 360° circle with frames 5954 to 5961. They are not a full circle. They cover about 150° with heavy overlap. So the closure test cannot be run. This replaces it.

## Method

A camera that only rotates sees the same angle between two distant features in every frame, wherever they fall in the picture, but only when the right focal length is used to turn pixels into angles. For each trial focal length I find the best rotation between each pair of neighboring frames and total the leftover misfit. The focal length with the least misfit is the estimate. Code: `pan_scale.py`.

- Frames: 5956 to 5961 (4400 × 4600 JPEGs on disk, 752.25 px per 10 mm from the cross marks). 5954 and 5955 look into the Sun and are left out.
- Features: found and matched automatically by patch correlation, each match checked in both directions. Only features within 100 px below the skyline are used (on level ground that is farther than about 60 m). My earlier by-eye tie points are used only to aim the search, with a window wide enough (±40 px) to admit either 61.1 mm or 71 mm.
- No match is dropped for disagreeing with 61.1 mm. Any trimming is done separately at each trial focal length.

## What the made-up-points run showed (done before writing this)

Six frames at the real yaws, 2 px matching noise, camera swinging on a 0.25 m arm and stepping between frames:

- Features beyond 60 m, steps up to 0.15 m: recovered within about 1.5%, with a bias of about +1%. A true 16% error came back as 17% to 20%.
- Features as near as 30 m with 0.3 m steps: biased **high** by 6% to 10%, and a true 16% error ran off the top of the range.

So near features can only push the answer up. A result near 1.00 is therefore safe. A high result is ambiguous: it could be a wrong focal length or near features.

## Predictions

1. **Enough matches.** At least 8 two-way matches on at least 4 of the 5 neighboring pairs.
2. **Result.** Best focal length between 0.97 and 1.05 times 61.1 mm (59.3 to 64.2 mm).
3. **Misfit.** At 61.1 mm the misfit is under 6 px rms, and at 71 mm it is at least 1.5 times the misfit at the best value.
4. **Spread.** The resampled 68% range is narrower than ±3%.

## What each outcome would mean

- **1.06 or below:** the focal length is cleared as the cause of the 17° readings. The gap would then come from the horizon, the ground, or the body measurements.
- **1.12 or above:** not cleared. I could not tell a wrong focal length from near features without knowing how far away the features are.
- **Between:** inconclusive.
- **Fewer than 8 matches on most pairs, or a 68% range wider than ±6%:** the test has no power and says nothing.

## Not covered

Lens distortion, and the position of the frame centre. A scale check on JPEG copies also assumes the copies were not stretched unevenly; the cross marks would show that, and I will check their spacing in both directions.
