# Photographer's-shadow test: results (Dec 28, 2026)

Predictions: `predictions/photographer-shadow.md`, pushed as `99f0f61` before any scene was drawn or anything was measured.

## Short version

The test did not confirm the Sun's height, and it did not show anything that contradicts sunlight by the rules written beforehand. **2 of 8 predictions held.**

- The automatic glow fit **failed its validation** on drawn scenes (errors up to 4°). By the rule set in advance, its numbers on the real frames are reported but not used.
- The head-top method **passed** on drawn sunlit scenes (all six within 0.12°). On the real frames it reads **15.9° to 18.3°, median 17.0°**. The Sun was at 14.1° to 15.1°. The band I set in advance for the body measurements does not cover that gap on four of five frames.
- No position dependence showed up at the threshold I set (2.5°) between the frame taken about 65 m from the lander and the frames taken next to it.

## Drawn scenes (validation)

Nine scenes, truth hidden until both methods' numbers were saved. Light height in degrees.

| Scene | Light | True | Glow fit | Error | Head-top | Error |
|---|---|---|---|---|---|---|
| 9101 | Sun | 17.82 | 17.40 | −0.42 | 17.93 | +0.11 |
| 9102 | Sun | 21.20 | 23.75 | +2.55 | 21.28 | +0.08 |
| 9104 | Sun | 19.95 | 20.50 | +0.55 | 20.07 | +0.12 |
| 9107 | Sun | 12.16 | 9.35 | −2.81 | 12.25 | +0.09 |
| 9108 | Sun | 10.19 | 14.30 | +4.11 | 10.31 | +0.11 |
| 9109 | Sun | 10.21 | 10.60 | +0.39 | 10.33 | +0.12 |
| 9106 | Lamp, 30 m | 19.46 | 18.00 | −1.46 | 17.33 | −2.13 |
| 9103 | Lamp, 45 m | 13.25 | 14.90 | +1.65 | 11.80 | −1.46 |
| 9105 | Lamp, 90 m | 6.72 | 7.80 | +1.08 | 6.04 | −0.67 |

- **Glow fit:** 3 of 6 sunlit scenes within 0.7°, median error 1.55°. Not validated.
- **Head-top:** 6 of 6 within 0.7°, median error 0.11°. The three blind markers placed the head top within 0.5 to 2.1 px of the true point. The drawn body uses the same measurements the formula assumes, so this checks the marking and the geometry, not the measurements.
- **Lamp:** both methods show the lamp plainly as a spread across positions (head-top 11.3°, glow 10.2°, true 12.7°). Neither recovered each lamp scene within 1°. Under the lamp the far ground is dim and the skyline finder put the horizon up to 1.2° off.
- Frame centre from the picture edges: within 0.4 px on all nine. Against the cross-mark centres of eleven full scans: within 1.4 px on seven; the finder failed on four (5850, 5934, 5948, 5950, which have dark or cluttered edges). Three of those four failures show up as a wrong picture width. All seven real frames here measured 817.2 to 818.2 px wide, matching the good cases. I checked the bottom edge by eye on 5961 only, so a vertical centre error on another frame is not ruled out.

The glow fit was changed twice before the truth was opened, because the first two versions ran to the edge of their search range on most scenes (saved as `drawn_fit_v1_failed.json` and `drawn_fit_v2_failed.json`). The third version is the one scored.

## Real frames

1100 × 1240 px previews. Head-top is the median of three blind marks; the three agreed within 1.3 px on every frame.

| Frame | Glow fit (not validated) | Head-top | Band from body measurements | Sideways gap between the two |
|---|---|---|---|---|
| 5882 | 13.65 | 16.92 | 15.6 to 18.5 | 1.3° |
| 5906 | 15.80 | 15.89 | 14.6 to 17.3 | 0.5° |
| 5930 | 14.60 | 17.00 | 15.6 to 18.5 | 0.5° |
| 5941 | 14.70 | 17.08 | 15.7 to 18.6 | 2.6° |
| 5961 | 14.30 | 18.28 | 16.8 to 19.9 | 4.7° |
| 5928 (head only) | 13.85 | 17.17 | 15.8 to 18.7 | 4.6° |
| 5962 (head only) | 14.15 | 17.89 | 16.4 to 19.5 | 6.5° |

- Head-top, five full frames: median 17.0°, spread 2.4°.
- Glow fit, five full frames: median 14.6°, spread 2.15°. This sits on the Sun's height, but the method missed by up to 4° on drawn scenes, and on three frames its centre lands 2.6° to 4.7° to the side of the shadow. I am not counting it as support.

## Predictions

| # | Prediction | Result |
|---|---|---|
| 1 | Glow fit within 0.7° on 5 of 6 drawn scenes, median ≤ 0.4° | **Missed** (3 of 6, median 1.55°) |
| 2 | Head-top within 0.7° on 5 of 6 | Held (6 of 6) |
| 3 | Each lamp scene within 1°, spread > 5° | **Missed** (spread yes, accuracy no) |
| 4 | Glow fit usable on 4 of 5 full frames | **Missed** (3 of 5) |
| 5 | Glow median 13.5° to 15.7°, each 12.5° to 16.7° | Held (14.6°; 13.65° to 15.8°), method not validated |
| 6 | Glow spread ≤ 2° | **Missed** (2.15°) |
| 7 | Head-top median 13.0° to 16.2°, spread ≤ 2.5° | **Missed** (median 17.0°; spread 2.4° is inside) |
| 8 | Methods agree within 1.5° on 4 frames | **Missed** (1 of 5) |

## The "does not fit sunlight" rules, set in advance

- Glow median outside 12.5° to 16.7°: no (14.6°).
- Spread over 4° with both methods ordering the frames the same way: no (2.4° and 2.15°).
- 5961 differing from the near-lander frames by more than 2.5° in both methods: no (head-top +1.3°, glow −0.35°).

None triggered. That is not the same as confirming sunlight.

## What the 17° does and does not mean

The head-top number rests on three body measurements I fixed in advance: head top 1.90 m, camera 1.40 m, camera 0.20 m forward. To read 14.6° from these marks, the head top would have to be about 0.22 m above the camera instead of 0.50 m, or the ground would have to rise away from the Sun by about 2.4° under every frame. I have not checked either. Things I can see or know but did not measure:

- In 5961 the shadow's outline suggests the camera is raised near the head, not on the chest. If so, the formula's camera height is wrong for that frame.
- In 5961 the skyline visibly rises to the right. The ground there is not level.
- A suited astronaut stands stooped. I do not have a sourced figure for the stooped head and camera heights.
- 1° of ground slope along the shadow moves the reading by about 1°.

One more thing to state plainly: this is the second method to read about 17°. The shadow-lines method gave 16.8° on 5931. The two share the horizon fit and the focal length, and nothing else. That makes those two the next things to audit.

## Position dependence

5961 was taken about 65 m from the lander (the lander is 100 px tall in the preview, 6.0°, for a 7.0 m vehicle), with its shadow pointing toward the lander. The other full frames were taken beside the lander. A lamp gives a higher reading nearer the lamp. Head-top reads 1.3° higher at 5961; the glow fit reads 0.35° lower. Neither reaches the 2.5° threshold, and 5961 is the frame with the sloping ground and the odd pose.

If the difference is under 2.5°, a lamp would have to be more than about 250 m away and 75 m up. That bound is rough: it holds only if the lander in the picture is full size, and it rests on one far frame.

## Where this leaves the question

Nothing measured so far contradicts sunlight. Nothing measured so far has confirmed it to better than about 3° either. This test adds: the opposition-glow idea needs a better fit before it can be used, and the head-top method is precise (marks repeat to a pixel) but not yet accurate, because it depends on body measurements and ground slope I have not pinned down.

## Files

`ps.py` (shared code), `synth4.py` (drawn scenes), `ps_drawn.py`, `ps_real.py`, `ps_score.py`, `results/ps/truth.json`, `results/ps/drawn_fit.json`, `results/ps/real_geo.json`, `results/ps/real_fit.json`, `results/ps/marker1.json` to `marker3.json`, `results/ps/kit_names.json`, `results/ps/scored.json`.
