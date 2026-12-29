# Scale check from the pan frames: results (Dec 28, 2026)

Predictions: `predictions/pan-scale.md`, pushed as `8a90b64` before any real feature was matched.

## Short version

**By the rule I set in advance, the focal length is not cleared.** The pre-registered fit gave 1.14 times 61.1 mm (69.7 mm), which is on the "could be a wrong focal length or near features, cannot tell" side of the line. 1 of 4 predictions held.

The fit has almost no grip: the misfit is nearly the same at 61.1 mm (11.0 px) as at the best value (10.3 px). The misfit is almost all sideways, which is what a moving camera does and not what a wrong focal length does.

After the fact, one pair of frames turned out clean enough to give a sharp answer, and it says **1.01** (61.7 mm). That was not a pre-registered test, so I am reporting it as a strong hint, not a result.

## What was measured

Frames 5956 to 5961, five neighboring pairs. Features within 100 px below the skyline, matched automatically, each match confirmed in both directions. 268 matches in all. Nothing was dropped for disagreeing with a focal length.

| Pair | Two-way matches | Sideways misfit at 61.1 mm | Up-down misfit | Best ratio, pair alone |
|---|---|---|---|---|
| 5961 → 5960 | 35 | 9.7 px | 0.6 px | 1.030 |
| 5960 → 5959 | 29 | 10.7 px | 1.8 px | 1.085 |
| 5959 → 5958 | 80 | 6.8 px | 0.8 px | 1.040 |
| 5958 → 5957 | 50 | 22.5 px | 5.2 px | 1.015 |
| 5957 → 5956 | 74 | 2.9 px | 0.7 px | 1.010 |

Pre-registered joint fit: best ratio **1.140**, resampled 68% range 1.095 to 1.195. Misfit: 13.2 px at 0.90, 11.0 px at 1.00, 10.4 px at 1.08, 10.3 px at 1.16.

The joint answer (1.14) is higher than every pair's own answer (1.01 to 1.085). The two were scored slightly differently (angle versus pixels), and with a curve this flat that is enough to move the minimum. That is itself a sign the joint fit has no grip.

## Predictions

| # | Prediction | Result |
|---|---|---|
| 1 | At least 8 two-way matches on 4 of 5 pairs | Held (26 to 80 on all five) |
| 2 | Best ratio 0.97 to 1.05 | **Missed** (1.14) |
| 3 | Misfit under 6 px at 61.1 mm; 71 mm at least 1.5 times worse than best | **Missed** (11.0 px; 71 mm is the best) |
| 4 | Resampled 68% range narrower than ±3% | **Missed** (about −4% / +5%) |

## Why I think the fit failed (after the fact)

- The sideways misfit is 4 to 16 times the up-down misfit on every pair. A camera that steps sideways between frames shifts near features sideways and leaves up-down alone. A wrong focal length would not be so one-sided.
- The run on made-up points, done before the predictions, showed near features bias this method **high** by 6% to 10%. The result is high.
- My rule for picking distant features (within 100 px below the skyline) assumed level ground. Around this spot the skyline is partly a nearby crater rim, so "just below the skyline" does not mean "far away."

## The one clean pair (after the fact, not pre-registered)

5957 → 5956 has 74 matches spread across more than half the frame, and its sideways misfit ties almost perfectly to how far below the skyline each feature sits (r = +0.91). With one extra number for camera movement, its misfit is:

| Trial ratio | 0.92 | 1.00 | 1.04 | 1.08 | 1.16 |
|---|---|---|---|---|---|
| Misfit (px rms) | 4.47 | 1.27 | 2.03 | 3.44 | 6.13 |

That is a sharp minimum at about 1.00 to 1.01. At 1.16 the misfit is nearly five times worse. The other four pairs stay flat (6 to 15 px at every ratio) even with the extra term.

I chose to look at this pair after seeing the data, and I added the camera-movement term after seeing the data. Both choices could flatter the answer I expected. Treat it as a hint.

## What this means for the 17° readings

- Formally: the focal length is still a suspect.
- Informally: the cleanest data says the focal length is right to about 2%, which would leave the horizon, the ground slope, and the body measurements.

## Not done

- I said I would check the cross-mark spacing in both directions on these JPEGs. I did not. The 752.25 px per 10 mm figure comes from the earlier pan work.
- Lens distortion and the frame-centre position are not covered.

## A cleaner version of this test

Pre-register the camera-movement term and the rule for a usable pair (for example, misfit under 2 px rms), then run it on overlapping frames I have not looked at, such as Aldrin's pans later on the roll.

## Files

`pan_scale.py` (solver and made-up-points run), `pan_match.py` (matching), `pan_explore.py` (after-the-fact checks), `results/panscale/matches.json`, `results/panscale/scale_result.json`, `results/panscale/sky.json` (copies; the scripts read them from the ignored `pan/` folder).
