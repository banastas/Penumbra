# Body measurements for the head-top method (Dec 28, 2026)

Predictions: `predictions/body-measurements.md`, pushed in `fce9e3b` before any marks were made. Code: `body_score.py`. Numbers: `scored.json`. The three blind markers' files are kept as returned in `marker1.json` to `marker3.json`; `kit_names.json` maps their picture names to frames.

## Result

**The body measurements do not close what is left of the gap, and they cannot be pinned down well enough to say much more.**

- My assumed camera height (0.737 of helmet-top height) turns out to sit almost exactly at the top edge of the chest unit (0.745). So the assumption was reasonable, and moving the camera to the top of the unit changes the corrected median by less than 0.2°.
- The chest unit's position differs between frames by far more than the markers differ from each other: its top edge is at 0.695 of the figure's height in one frame and 0.781 in another. That spread alone is worth about ±0.8° in the reading.

| Camera at | Height | Corrected median, level ground under the shadow | Corrected median, ground rising under the shadow |
|---|---|---|---|
| As assumed | 1.40 m | 15.8° | 16.3° |
| Bottom of the chest unit | 1.27 m | 17.3° | 18.0° |
| Middle of the chest unit | 1.34 m | 16.4° | 17.0° |
| Top of the chest unit | 1.42 m | 15.6° | 16.1° |
| 5 cm above the top | 1.47 m | 15.1° | 15.6° |

The Sun was at 14.1° to 15.1°. "Corrected" means corrected for the terrain's western skyline, as in `results/heightmap/RESULTS.md`.

## What the markers found

Chest unit edges as a fraction of the figure's height, boot sole to helmet top. Three markers each.

| Frame | View | Top edge (spread between markers) | Bottom edge | Backpack top |
|---|---|---|---|---|
| 5873 | Front | 0.720 (0.008) | 0.632 | 1.070 |
| 5874 | Side | 0.771 (0.005) | 0.689 | 1.022 |
| 5875 | Side | 0.781 (0.001) | 0.688 | 1.027 |
| 5902 | Three-quarter | 0.745 (0.001) | 0.667 | 1.007 |
| 5903 | Front | 0.695 (0.009) | 0.605 | 1.010 |
| Median | | 0.745 | 0.667 | |

The markers agree with each other to within 0.009 on every frame. The frames disagree with each other by 0.086. So the spread is in the pictures, not in the marking: the figure stands differently, leans differently, and is seen from a different height in each one. In 5873 the backpack's top is 7% above the helmet's, which means he is leaning well forward.

On the two side views, the front of the chest unit is 0.06 to 0.07 of the figure's height in front of the helmet top, about 12 cm. A lens another 8 cm or so in front of that matches the 0.20 m I assumed.

## Predictions scored

1. **Markers agree: held.** 5 of 5 frames within 0.02; I asked for 4.
2. **Chest unit position: held on the medians, not on every frame.** Median top 0.745 (I said 0.72 to 0.80), median bottom 0.667 (I said 0.58 to 0.68). One frame's top (5903, 0.695) and two frames' bottoms (the side views, 0.69) fall outside.
3. **My 0.737 is on the chest unit: missed.** True on 3 of 5 frames. On 5873 and 5903 it is above the unit's top edge.
4. **Frames agree: missed.** The top edge differs by 0.086 between frames. I said no more than 0.04.
5. **The body does not close the gap alone: held.** Camera at the unit's middle: 16.4°, above 15.1°. Camera at the top edge: 15.6°, inside my 15.0° to 15.8°.

Three held (one of them only on the medians), two missed. Both misses are about how steady the figure's proportions are from one picture to the next.

## Reading it by the rules I set

- With the lens 5 cm above the chest unit's top, the corrected median is 15.13° on level ground and 15.55° on rising ground. My rule was: above 15.1° even there means the body measurements do not explain what is left. It is above, by 0.03° in the better case. I count that as the rule being met, narrowly: **the body measurements do not explain the remainder.**
- That verdict is weaker than it sounds, because of the spread between frames. Taking the top edge from the frame where it is highest (5875, 0.781) puts the camera at 1.48 m and the median at about 15.0°. Taking it from the lowest (5903, 0.695) gives 1.32 m and about 16.6°. Which pose is closest to a man taking a photograph, I cannot say.

## Where this leaves the head-top readings

- As first read: 17.1°.
- After the terrain correction: 15.8° to 16.3°.
- The body measurements move that by about 0.2° if the camera is at the top of the chest unit, and leave an uncertainty of roughly ±0.8° from pose alone.
- So the remainder (0.7° to 1.2° above the Sun's range) is about the size of what the method cannot resolve. It is not explained, and it is not a conflict.

The head-top method has now given what it can. Getting below ±1° would need the camera's real height in the frames themselves, not proportions borrowed from other pictures.

## Not measured

- **Where the lens sits on the chest unit.** No source found. The table gives the range.
- **Armstrong.** Every figure marked is Aldrin. Most of the head-top frames are Armstrong's shadow.
- **A man taking a picture.** None of the five frames shows one.
- **What casts the top of the shadow.** The backpack's top is 1% to 3% higher than the helmet's in the upright poses and sits behind it. With the Sun behind the photographer the helmet's shadow should still reach a little farther, but it is close, and the shadow markers in the earlier test reported two bumps on the shadow's outline on at least two frames.

## Departures

- 5902 was listed as a front view in the predictions. Two of the three markers called it a side view and gave a chest-unit front point for it. I left their marks as they were.
- No frame was dropped.
- The per-frame extremes in "Reading it by the rules" (15.0° and 16.6°) are read off the table by proportion, not recomputed.
- The lookup for published dimensions found nothing usable, as the predictions file says.
