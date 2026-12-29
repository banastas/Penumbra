# Height map check on the raised skyline (Dec 28, 2026)

Predictions: `predictions/height-map.md`, pushed in `6679982` before the height map was downloaded. Code: `dtm.py` (reads the map), `hm.py` (the pre-set comparison), `hm_frames.py` (what it does to the seven frames, added after the fact). Numbers: `result.json`, `profiles.json`, `frames.json`.

Height map: `NAC_DTM_APOLLO11.TIF`, 2 m per pixel, LRO camera team, made from orbit in 2011. Kept in `lro/dtm/`, not in Git.

## Result

**The ground at the site tilts. Seen from the lander, the terrain's skyline is about 1° above level to the west and about 0.8° below level to the east.** Every frame that read 17° looks west. That is the one-way slope the horizon audit could not see, and I predicted it would not be there.

**The audit's own finding, a skyline raised all round, is mostly not confirmed.** The terrain gives 0.2° beside the lander where the photographs gave 1.2°.

Corrected for the terrain's western skyline, the seven head-top readings have a median of 15.8° to 16.3°, against 17.1° as first read. The Sun was at 14.1° to 15.1°. So the terrain accounts for about 0.8° to 1.3° of a gap of about 2°.

## The terrain's skyline, by direction

Height of the skyline above level, averaged over 30° sectors, camera 1.4 m above the ground:

| Looking | From the lander | From Little West rim |
|---|---|---|
| North to NNE (0° to 30°) | −0.43° | −0.40° |
| NE (30° to 60°) | −0.75° | −0.71° |
| ENE (60° to 90°) | −0.80° | −0.76° |
| ESE (90° to 120°) | −0.31° | −0.23° |
| SE (120° to 150°) | −0.02° | +0.01° |
| SSE (150° to 180°) | +0.51° | +0.53° |
| SSW (180° to 210°) | +0.77° | +0.78° |
| SW (210° to 240°) | +1.10° | +1.13° |
| WSW (240° to 270°) | +1.14° | +1.20° |
| WNW (270° to 300°) | +0.90° | +0.96° |
| NW (300° to 330°) | +0.24° | +0.35° |
| NNW (330° to 360°) | −0.24° | −0.08° |

Due west (255° to 285°): +1.05° from the lander, formed by ground about 125 m away, and +1.14° from the rim. Moving the lander station 20 m to 40 m in any direction gives +0.8° to +1.7°. It is positive everywhere I tried.

## Predictions scored

1. **Terrain raise beside the lander 0.3° to 0.9°: missed.** 0.23°.
2. **Terrain raise at Little West 0.3° to 0.9°: held.** 0.52°.
3. **Agreement: half held.** At Little West the terrain (0.52°) is within 0.4° of the photographs (0.82°). Beside the lander it falls short by 0.97°; I said 0.3° to 0.9°.
4. **No real slope to the west: missed.** Over 10 m to 300 m the ground rises to the west by 0.43° at the lander and 1.31° at the rim. I said under 1° at both. Over 10 m to 100 m it is steeper: 1.7° and 2.2°.
5. **Bumps match weakly, near zero slide: missed.** The best matches (0.42 and 0.53) were at the far ends of the allowed slide, 15° and 13.5° off, and no better than matches at wrong bearings (which reach 0.66 to 0.69). At zero slide the correlation is 0.10 at both stations.
6. **Station position does not matter much: missed.** Moving the lander station 20 m changes the terrain raise by up to 0.36°. At Little West, 15 m east puts the camera inside the crater.

One held, one half, four missed.

## Reading it by the rules I set

- **Beside the lander** the terrain raise is more than 0.4° below the photographs'. By my rule, part of the photographs' raise there is something else, most likely the lens, and the audit's corrections should be cut to the terrain's figure. I have done that below.
- **At Little West** the two agree within 0.4°, so the raise there is confirmed, at about 0.5°.
- **Neither is near zero at both stations**, so the audit is not simply wrong. But its lander figure was about five times too large.
- **The westward rise over 10 m to 300 m is under 1.5°** at both stations, so my rule for "a slope alone explains most of it" is not met.
- **The bumps mean nothing either way.** I said in advance a weak match would not count against the photographs, and it does not count for them either. I have not shown that the photographed skyline has the shape of the real ground.

## What the terrain does to the head-top readings

This part was not in the predictions. The head-top method measures how far the shadow of the photographer's head sits below the skyline. If the skyline to the west is above level, the reading comes out too high.

There is a second effect that works the other way. If the ground under the shadow also rises to the west, the shadow tip sits higher in the frame, which makes the reading too low. The map cannot show the slope 5 m to 8 m from the photographer, so I give both ends: level ground under the shadow, and ground rising as steeply as the map's 10 m to 100 m fit.

| Frame | As read | Western skyline corrected, level ground under the shadow | Same, ground rising under the shadow |
|---|---|---|---|
| 5882 | 16.9° | 15.6° | 16.1° |
| 5906 | 15.9° | 14.6° | 15.1° |
| 5928 | 17.2° | 15.9° | 16.4° |
| 5930 | 17.0° | 15.7° | 16.2° |
| 5941 | 17.1° | 15.8° | 16.3° |
| 5961 | 18.3° | 16.9° | 17.5° |
| 5962 | 17.9° | 16.6° | 17.1° |
| Median | 17.1° | 15.8° | 16.3° |

The Sun was at 14.1° to 15.1°. What is left is 0.7° to 1.2° above the top of that range. The head-top method's own uncertainty from the photographer's body measurements is about ±1.5°, so the corrected readings and the Sun's range now overlap. Before, they did not for six of the seven frames.

The audit's correction for 5906 (14.4°, from the photographs alone) lands close to the terrain's (14.6° to 15.1°), but partly for the wrong reason: it treated a tilt as an all-round raise.

## The lander in 5961, against the terrain

The audit found the skyline crossing the lander about 3.0 m above the footpads, where level ground gives 1.4 m. From the west rim the map puts the lander 55 m away, not the 65 m I had assumed, which makes the photographed crossing 2.4 m to 3.0 m depending on the lander's true roof height. The terrain says the crossing should be at 1.5 m to 1.9 m. Same direction as the photograph, about a meter short. A height error of a meter in the map would cover that, so this neither confirms nor contradicts.

## Where this leaves the 17° readings

- **About half of the gap is the ground.** The site tilts up to the west by roughly 1°, and all the high readings look west. This comes from an orbiter's measurements and does not depend on the lens or on anything in the photographs.
- **The rest is within the method's own uncertainty**, but it is all on the high side, so I do not call it explained. The photographer's body measurements are the main thing left.
- **5961 is still the highest**, at 16.9° to 17.5° after correction.
- **This still does not show the light was the Sun.** It shows the readings are no longer in conflict with the Sun. A light placed where the Sun was would give the same numbers.

## Departures and limits

- **Little West station.** My rule (65 m from the lander toward the crater's centre) puts the camera inside the crater, which is wrong: 5961 shows no crater between the camera and the lander. I used the west rim, 55 m east and 4 m north of the lander. The rule's position is reported in `result.json` and gives nonsense (a raise of 2.7° from the crater's own wall).
- **The lander's position** (0.67416° N, 23.47314° E) is from memory. The map shows a bump about a meter high within 8 m of it, which is what a lander would leave in a height map made from stereo photographs. I did not confirm it another way.
- **Where the five other frames were taken** is not known. I used the lander's position for all of them, including 5962, which follows the Little West pan and may have been taken elsewhere.
- **Bearings.** 5906 is taken to look 268°, from its own shadow. An error of a few degrees does not matter to the west-facing numbers but would matter to the bump comparison.
- **The map's height error** is probably about a meter. The western skyline from the lander is formed 125 m away, where a meter is 0.46°. The pattern across all directions is smooth and the same from both stations, which is why I trust the tilt more than any single figure.
- **Ground under the shadows** is not resolved. That is the 0.5° spread between the last two columns of the table.
- **5931** (the shadow-lines frame, 16.8°) also looks roughly west. I did not recompute it. On that frame 1° of pitch moved the reading 0.82°, so the same skyline would bring it to about 15.9°. That is an estimate, not a measurement.
- `hm_frames.py` and everything under "What the terrain does" were added after seeing the tilt.

## Little West redone with the corrected station (added Dec 28, later)

The check above placed the Little West station by guess at 55 m east and 4 m north of the lander. Two independent readings now agree it was about 10 m south instead: the photographer's own shadow in 5961 (54 m east, 10 m south, frame axis 287.5°) and the first terrain-match fit (59 m east, 10 m south, 285.8°). Code: `hm_lw.py`. Numbers: `little_west_redo.json`.

| | As used above | Shadow station | Terrain-match station |
|---|---|---|---|
| Terrain raise over the pan | 0.52° | 0.37° | 0.35° |
| Skyline due west | +1.14° | +1.11° | +1.05° |
| Rise to the west, 10 m to 300 m | 1.31° | 1.34° | 1.36° |
| Rise to the west, 10 m to 100 m | 2.20° | 1.89° | 1.61° |
| 5961 corrected, level ground under the shadow | 16.89° | 16.93° | 17.01° |
| 5961 corrected, rising ground | 17.52° | 17.47° | 17.47° |
| Skyline crosses the lander at | 1.8 m | 1.9 m | 2.1 m |

- **The head-top result does not change.** 5961 stays at 16.9° to 17.5°, and the seven-frame median stays at 15.8° to 16.3°.
- **One score changes.** The terrain raise at Little West is now 0.35° to 0.37°, against the photographs' 0.82°. That is 0.45° to 0.47° apart, just outside the 0.4° I called agreement. So prediction 3 moves from half held to missed, and "the raise at Little West is confirmed" above is too strong. Prediction 2 (0.3° to 0.9°) still holds.
- The skyline's crossing of the lander moves a little toward the photograph's 2.4 m to 3.0 m and still falls short.
