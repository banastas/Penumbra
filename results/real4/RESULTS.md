# Four real frames, shadow-lines method: results

Run December 28, 2026. Protocol and predictions: `predictions/four-frames-shadow-lines.md`, pushed (`936dd54`) before any of the four scans was downloaded. Numbers: `measured.json`. After-the-fact checks: `sensitivity.json`.

## Verdict

Every prediction I made for sunlight failed, and both of the conditions I wrote down in advance for "this does not fit sunlight" were met. I am reporting that as it stands.

I also do not think these two numbers can carry that conclusion, or any conclusion. Each comes from two points on a single object, three of the four pairs were flagged unsure before measuring, and moving one shadow mark by 40 px moves the answer by 2° to 4°. The test was too weak to tell 14.6° from 20°. That weakness is mine: I set the "stable" rule too loosely and never tried the method on a single object in the drawn scenes.

## What was measured

Expected for sunlight (JPL Horizons): 14.1° to 15.1°.

| Frame | Cross marks | Pairs | Light's height | Middle 68% | Stable by my rule |
|---|---|---|---|---|---|
| 5931 | 23 | 2, both on the close-up camera (1 sure, 1 unsure) | 17.3° | 15.9 to 18.8 | yes |
| 5920 | 24 | 2, both on the flag (both unsure) | 21.7° | 19.7 to 23.9 | yes |
| 5948 | 19 | 0 | none | | |
| 5950 | 18 | 0 | none | | |

## Score against the predictions

| # | Prediction for sunlight | Result |
|---|---|---|
| 1 | At least three of four frames give a stable answer | **Miss.** Two of four. |
| 2 | Every stable frame is between 11.6° and 17.6° and its error bar overlaps 14.1° to 15.1° | **Miss.** 5931 is inside the range but its bar stops at 15.9°. 5920 is outside the range. |
| 3 | Median between 13.1° and 16.1° | **Miss.** 19.5°. |
| 4 | Highest minus lowest is 3° or less | **Miss.** 4.4°. |
| 5 | With three or more pairs, planes miss the shared line by under 1.5° | Not tested. No frame had three pairs. |

Pre-stated conditions for "does not fit sunlight": a median outside 12° to 17.5° (met: 19.5°), or two stable frames whose error bars do not overlap (met: 15.9 to 18.8 against 19.7 to 23.9).

## Why I do not trust either number

These points were all visible before measuring. I should have built them into the rule and did not.

- **One object per frame.** The method finds the line that two or more planes share. Two points on the same object give two planes only 4.5° (5931) and 3.4° (5920) apart. The drawn scenes that passed used six poles spread across the frame. I never tested one object.
- **Unsure matches.** Three of four pairs were flagged unsure. On the flag I matched the top of the cloth to the far end of the shadow, and the cloth's lower outer corner to a bulge on the shadow's edge. Either match could be off by far more than 15 px.
- **Sensitivity, checked after the fact.** Moving one shadow mark 40 px up or down:
  - 5931: 15.1° to 19.4° (a range of 4.3°)
  - 5920: 17.9° to 26.2° (a range of 8.3°)
- **Error bars with wider mark errors, also after the fact.** With marks allowed to be off by 40 px the bars become 15.1 to 19.1 (5931) and 17.6 to 26.8 (5920). At 80 px they are 13.0 to 18.9 and 14.6 to 32.4. Only at 80 px do both reach the sunlight range.
- **The "stable" rule was too loose.** It passed both frames because the 15 px mark error I assumed was too small for these marks.

A wider error bar chosen after seeing the answer is not a rescue. The honest statement is that this run cannot distinguish sunlight from a light at 17° to 22°, and that as scored against what I wrote beforehand, it went against sunlight.

## Why two frames gave nothing

Reasons recorded with the marks, before measuring:

- **5948.** The seismometer, its antenna, and its panels throw one merged shadow that runs into Aldrin's, and the ends leave the frame. The flag's shadow is visible as a band but its end fades out. The far objects are out of focus.
- **5950.** The near solar panel throws a clean four-sided shadow, but the panel is seen almost edge-on and I could not say which panel corner casts which shadow corner. The far objects are out of focus with no visible shadow ends.
- In 5931 and 5920 the collector staff's shadow end is hidden by the lander leg, as predicted.

## Departures from the written protocol

- **Cross-mark finder.** The protocol said to fall back on a nominal centre if fewer than four marks were found. On the first pass the finder returned zero marks for 5931 and nine for 5948, and the nine were not on cross marks: the picture sits at a different height on each scan, and the finder was starting from the wrong place. I gave it a rough centre read off each overview and it then found 18 to 24 marks per frame. This was fixed before any object was marked.
- **This affects the pilot.** Four pilot frames (5850, 5886, 5910, 5934) reported only 4 to 10 marks and may have the same fault. Rechecked the same day (`pilot_recheck.py`, write-up at the end of `results/pilot/RESULTS.md`): the four centres were wrong by 470 to 1,255 px, but the pilot's Sun's-height numbers move by 0.2° at most, because a wrong centre shifts the fitted camera pitch by the same amount.
- **A rough hand estimate.** While checking whether 5931's two pairs were too close to use, I worked out a rough height in my head (about 17°) before the script ran. I did not change any mark afterward. The 5931 marks are the ones first read off the crops.
- **A tempting shortcut I stopped.** On 5948 I started to work out where the flag's shadow should end if the Sun were at 14.6°. That is circular, so I dropped the flag instead of marking it.

## What would be a real test

- Two or more objects, well apart in the frame, each with a sharp point and that point's shadow both in view. None of the 121 moonwalk frames clearly offers that; these four were the best candidates.
- Or a different measurement: the Sun's direction against known surface features, or the light's width from shadow-edge softness (0.53° for the Sun), which the pilot attempted and found blur-limited.
- Before any more real frames: a drawn scene with one shaped object and two matched points, to find out how wide the error bar is in that case.
