# Synthetic test 2: results

Run December 28, 2026. Predictions are in `predictions/synthetic-test-2.md`, pushed before any scene was drawn (`dff1dca`). Marks were made by eye on gridded crops, measured, and saved to `measured.json` before `truth.json` was opened. Full numbers are in `scored.json`.

## Score against the predictions

| # | Prediction | Result |
|---|---|---|
| 1 | Leaning scene, old method: vertical poles within 1°; a pole leaning 10° or more toward or away from the camera is off by more than 1° | **Half tested, and the tested half I got wrong.** Vertical poles: −0.08° and −0.04°. No pole in the drawn scene leaned 10° toward or away (the most was 8.8°), so the prediction as written was not tested. The poles that leaned 4° to 9° toward or away were off by 0.2° to 0.3°, far less than I expected, and in the opposite direction to the one I predicted. Sideways leans up to 18° stayed within 0.3°. |
| 2 | Shadow lines on the leaning scene within 1.5°, truth inside the error bar | **Pass.** 17.55° (17.13 to 17.93) against 17.33°. Azimuth was off by 1.9°. |
| 3 | Shadow lines on the two Sun scenes within 2° | **Pass.** +0.47° and +0.27°. In scene 9004 the truth (11.51°) sat just below the error bar (11.65 to 12.32), so the bar is a little too narrow. |
| 4 | Lamp rule (old-method spread over six poles above 3.0° means lamp) calls all four scenes correctly | **Miss.** Three of four, and one of the three was right by accident. See below. |
| 5 | Shadow lines on a lamp scene returns the camera-to-lamp direction within 2°, with a fit no worse than a Sun scene | **Pass.** −0.17° and −0.13°. |

## The lamp rule does not work on rolling ground

| Scene | Truth | Old-method spread, all six poles | Call | Spread, clear shadow ends only |
|---|---|---|---|---|
| 9004 | Sun | 2.70° | Sun (right) | 2.70° |
| 9005 | Lamp at 48 m | 9.77° | Lamp (right, by accident) | 2.49° |
| 9006 | Lamp at 21 m | 5.19° | Lamp (right) | 3.29° |
| 9007 | Sun | 5.72° | Lamp (**wrong**) | 3.42° |

- The 9005 call was right only because I marked the wrong shadow fragment for one pole (1,050 px off), which produced a false 23.5°. With that pole left out the spread is 2.49° and the rule would have said Sun.
- Using only the shadow ends I was sure of, the rule gets two of four. That is chance.
- The cause is the ground. The old method assumes flat ground. In every blind scene the nearest pole (3 to 5 m) was off by 2.0° to 2.5° even though my marks were within 20 px of the true points. That error is as large as the real pole-to-pole change a lamp produces (1.8° for the lamp at 48 m, 4.5° for the lamp at 21 m).

## Shadow lines held up everywhere

Across all five scenes, on flat and rolling ground, with leaning poles and with three badly marked shadow ends, the shadow-lines answer stayed within 0.66° of the true direction. But on the lamp scenes that direction is the line from the camera to the lamp (12.2° and 12.9°), not the light's height at the scene (15.4° and 18.1°). One frame alone still cannot tell a lamp from the Sun.

## What this means for the real frames

- Drop the old per-object method as a lamp test on the real frames. The lunar ground is not flat and the test cannot see through that.
- Use shadow lines per frame. The Sun must give the same height from every camera position, and that height must match the JPL figure for the site (14.1° to 15.1°). A lamp gives a different height from each camera position unless it is very far away.
- Expect the real frames to be worse than 0.7°. These were clean drawn poles, and real objects are not poles.

## Things to know about how this was run

- **Redraw.** The first drawing of scenes 9004 to 9007 had a fault in how far ground and far shadows were drawn. I fixed it and redrew those four with new hidden truth. Marks made on the faulty first 9004 were thrown away. Scene 9003 (flat ground) was not affected.
- **Pole thickness.** The predictions file says poles are 6 cm thick. That is true for the leaning scene and for poles 12 m or farther. Nearer poles in the blind scenes were drawn thinner (radius 0.0025 × distance) so they would not look like pillars.
- **Broken far shadows.** Beyond about 12 m the shadows are cut into dashes by bumps in the ground. Where several poles' shadows overlapped I assigned fragments to poles by comparing shadow length to pole height. Seven shadow ends were flagged unsure before measuring; three of those turned out to be badly wrong (374, 1,050, and 1,130 px; the last one I had not flagged).
- **Scoring fix.** My first scoring pass paired some marks with the wrong truth rows. I fixed the pairing (nearest base) and rescored. `measured.json` is byte-identical before and after.
- **Not blind to the eye.** Converging shadows made the 21 m lamp scene easy to guess by looking. The rule's calls were made by the number alone.
- **Skyline.** Camera pitch from the skyline read 0.15° to 0.20° high in every scene.
