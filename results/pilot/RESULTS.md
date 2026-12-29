# Ten-frame pilot: results

Run Dec 28, 2026. Protocol and predictions: `predictions/pilot-10-frames.md`, committed before any of the ten scans was downloaded. Nothing was re-marked after seeing a result.

## Verdict

The pilot's job was to find out how many frames give usable numbers and how wide the error bars are. Answer: half the frames, and the error bars I designed are too narrow by more than a factor of two. Two of my predictions for sunlight failed by the letter. The failures look like the method's, since the same scatter appears on a solid edge and on centimetre-high rocks, but as measured these numbers can't tell sunlight from a lamp.

## Coverage

| Frame | Shows | Cross marks found | Skyline | Sun's height |
|---|---|---|---|---|
| 5850 | Footpad, probe, jettison bag | 7 | yes | 2 objects |
| 5862 | Looking up at the hatch | 16 | no | none: no ground |
| 5874 | Aldrin saluting the flag | 0 | yes | none: shadow tips leave the frame |
| 5886 | Armstrong at the lander, flag | 6 | yes | none: shadow tips leave the frame |
| 5898 | Plaque close-up | 22 | no | none: no ground |
| 5910 | Open ground | 10 | yes | 3 rocks |
| 5922 | Close view up at the lander | 0 | no | none: no ground |
| 5934 | Open ground | 4 | yes | 5 rocks |
| 5946 | Aldrin and the seismometer | 19 | yes | 1 object |
| 5958 | Crater, rock | 22 | yes | 1 rock |

Usable for the Sun's height: 5 of 10. I predicted fewer than half.

## Sun's height

Expected from JPL Horizons: 14.1° to 15.1°.

| Frame | Object | Height (camera heights) | Sun's height | Middle 68% |
|---|---|---|---|---|
| 5850 | probe under the footpad | 0.36 | 12.2° | 11.7 to 12.7 |
| 5850 | small rock | 0.01 | 7.5° | 5.6 to 9.6 |
| 5910 | rock A | 0.11 | 22.8° | 20.8 to 24.5 |
| 5910 | rock B | 0.16 | 22.9° | 20.6 to 24.7 |
| 5910 | rock C | 0.03 | 17.5° | 15.2 to 19.7 |
| 5934 | rock A | 0.02 | 12.8° | 11.5 to 14.1 |
| 5934 | rock B | 0.03 | 19.9° | 17.7 to 22.1 |
| 5934 | rock C | 0.02 | 12.9° | 10.8 to 15.0 |
| 5934 | rock D | 0.04 | 16.8° | 15.2 to 18.5 |
| 5934 | rock E | 0.03 | 17.5° | 14.5 to 20.5 |
| 5946 | reflector array | 0.38 | 13.9° | 13.2 to 14.6 |
| 5958 | rock by the crater | 0.08 | 18.6° | 18.1 to 19.3 |

- Median 17.1°. Range 7.5° to 22.9°. Spread between objects 4.4° (standard deviation). Typical error bar ±1.9°.
- **Prediction "every value overlaps 14.1° to 15.1°": failed.** 3 of 12 overlap.
- **Prediction "median between 13° and 16.5°": failed.** 17.1°.
- **Prediction "near and far objects in one frame agree": failed** in 5850, 5910, and 5934.
- I wrote beforehand that if error bars came out wider than about 4° the measurement would be too weak. The designed bars are ±1.9°, but the real spread is 4.4°, so the true uncertainty is past that line.

What I think is wrong with the measurement, said after seeing the numbers:
- Ten of the twelve objects are rocks 2 to 16 hundredths of a camera height tall. "The ground point under the top" can't be seen on a rock and I guessed it.
- The error bars only move my marks and tilt the ground. They don't cover a wrong base point, a rock that isn't a point, or ground that slopes locally.
- The two tall man-made objects give 12.2° and 13.9°. Two objects is not a result.
- In 5910 the camera looks toward the Sun, so shadows point at the camera and are foreshortened.

## Width of the light

Expected: 0.53°.

| Frame | Edge | Soft band (10% to 90%) | Width of the light | Middle 68% |
|---|---|---|---|---|
| 5874 | big rock's shadow | 61 px | 4.5° | 4.0 to 5.1 |
| 5958 | crater rock's shadow | 16 px | 2.6° | 2.4 to 3.7 |

- **Prediction "no frame above 1.5° with an error bar that excludes 0.53°": failed** on both.
- These are upper limits, and poor ones. In 5874 the soft band varies from 9 to 122 px along the same edge, and the solid edge of the rock itself measures 13 to 124 px (median 35 to 39). The expected soft band from the Sun there is about 3 px. Lens blur, focus, and rough ground set the number.
- The blur taken out (6.3 px) comes from the cross marks, which are on a plate at the film. It covers the scanner and film only, not the lens.
- Usable: 2 of 10, and neither resolves the question.

## Grain

Share of flat tiles more than 25% off the frame's own grain curve, limit 10%:

5850 0.04%, 5862 0.26%, 5874 0.15%, 5886 0.15%, 5898 0.19%, 5910 0.00%, 5934 0.00%, 5946 0.00%, 5958 0.01%. 5922 not measured (no cross marks found, so no frame position).

- **Prediction "under 10%": held** on all nine measured.
- Limit: only the flattest tiles qualify, 1,500 to 18,000 per frame out of roughly 100,000. This covers smooth areas, not textured ground.

## Cross marks

Found automatically on 0 to 22 of 25. They only show where the film was exposed. Two frames gave none (5874, 5922) and needed an assumed frame position. Where 16 or more were found, the scanner's scale (2020.8 px per 10 mm) and rotation (−0.3°) agree within 2 px.

## What I'd change before running more frames

1. Drop rocks. Use only objects of known shape: the flagpole, the staff, the lander's legs, the astronauts. Then get the Sun's height from where lines through each top and its shadow tip meet, which needs no base point and no flat ground.
2. Choose frames by content for this measurement, not by rule. Half a rule-chosen sample has no ground.
3. Put the ground slope and the base point into the error bars.
4. Don't measure the width of the light on foreground ground shadows. Use shadows cast by straight man-made edges onto flat man-made surfaces, if any exist.
5. Measure blur on a solid scene edge at the same distance, not on the cross marks.

## Recheck, December 28: the cross-mark finder fault

While measuring four more frames I found the cross-mark finder had been starting from one fixed centre, although the picture sits at a different height on each scan. Where the start was too far off it locked onto ground texture and reported marks that were not there. `pilot_recheck.py` reruns it from centres confirmed against each picture's bottom edge (for 5850, against the long-armed centre cross seen by eye), then recomputes the skyline and the Sun's height from the original marks. No mark was changed. Numbers: `results/pilot/recheck.json`.

| Frame | Marks found, before | Marks found, after | Centre moved by |
|---|---|---|---|
| 5850 | 7 | 7 | 470 px |
| 5874 | 0 | 9 | about 600 px from the assumed centre |
| 5886 | 6 | 25 | 1,255 px |
| 5910 | 10 | 22 | 944 px |
| 5934 | 4 | 25 | 593 px |
| 5946 | 19 | 19 | none |
| 5958 | 22 | 22 | none |

**The Sun's-height numbers do not change.** The largest move in any of the twelve objects is 0.2°, and every error bar is the same to within 0.1°. The median is still 17.1°. A wrong centre shifts the fitted camera pitch by the same amount (2° to 5° here), and the two cancel almost exactly.

What does change:

- The cross-mark counts in the Coverage table for 5874, 5886, 5910, and 5934 were wrong. The right counts are in the table above. The "Cross marks" section's conclusion that the finder often fails on these scans was the finder's fault, not the film's.
- The light-width and grain numbers were not recomputed. They depend on the centre only weakly, but I have not checked.

The pilot's verdict stands as written.
