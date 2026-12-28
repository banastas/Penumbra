# Ten-frame pilot: protocol and predictions

Written Dec 28, 2026, before downloading or opening any of the ten scans. Committed before measuring.

The pilot's job is to find out how many frames give usable numbers and how wide the error bars are. It is not sized to settle anything.

## Frames

Every twelfth frame of the moonwalk magazine, starting at the first: AS11-40-5850, 5862, 5874, 5886, 5898, 5910, 5922, 5934, 5946, 5958. Chosen by rule so I can't pick the ones that suit me. I have not looked at what most of them show. The two scans already measured (5868, 5875) are not in the pilot.

## Expected values for sunlight

From JPL's Horizons ephemeris, for an observer at the landing site (0.674 N, 23.473 E), July 21, 1969:

| Time (UT) | Sun's height | Sun's direction | Sun's width |
|---|---|---|---|
| 03:00 | 14.12° | 88.84° | 0.525° |
| 04:00 | 14.63° | 88.84° | 0.525° |
| 05:00 | 15.14° | 88.84° | 0.525° |

I am not looking up each frame's time. The expected height for every frame is 14.1° to 15.1°.

## Measurements, same on every frame

1. **Geometry.** Find the cross marks automatically. They give the scale, the rotation, and the frame's centre. Fit the skyline where there is one, which gives the camera's tilt. Focal length 60 mm.
2. **Sun's height.** For each object standing on the ground with a visible shadow tip, mark three points: top, base, and the tip of its shadow. Project base and tip onto the ground plane. Height of the Sun = angle whose tangent is object height over shadow length. This doesn't depend on how high the camera was. Where the photographer's own shadow is in frame, the angle from the skyline down to the shadow of the camera is a second, independent value.
3. **Width of the light.** Across the side edge of a shadow near its tip, measure how wide the soft band is, at right angles to the shadow. Width of the light = soft band over shadow length, times the cosine of the Sun's height. The frame's own blur is measured on a cross mark and taken out.
4. **Grain.** Split the frame into tiles. Fit one curve of grain against brightness for the whole frame. Report the share of tiles more than 25% off the curve.
5. **Cross marks.** Count how many of the 25 are found.

## Error bars

Every marked point is moved at random by up to 15 scan pixels (about 6 pixels in the 4400-pixel files) and the ground plane is tilted at random by up to 2° in each direction, 2,000 times. The error bar is the middle 68% of the results. Frames with several objects also report the spread between objects.

## Predictions

**If the photographs were taken in sunlight at the site:**
- Sun's height: every frame's value, within its own error bar, overlaps 14.1° to 15.1°. The median across frames is between 13° and 16.5°.
- No trend of the Sun's height with distance from the camera: objects near and far in one frame agree within their error bars.
- Width of the light: 0.53°, or an upper limit above 0.53° where the blur dominates. No frame gives a width above 1.5° with an error bar that excludes 0.53°.
- Grain: under 10% of tiles off the curve, and the off tiles sit on scene texture (rocks, foil), not on one object's outline.

**If lit by a lamp at a finite distance:**
- The light's height differs between near and far objects, or between frames taken at different spots, by more than the error bars.
- A lamp small enough to match the shadow softness would have to be far away, so this is the measurement most likely to show it.

**What I expect to go wrong, stated now so it isn't an excuse later:**
- Fewer than half the frames will have an object with a markable top, base, and shadow tip.
- Ground that isn't flat will put errors of several degrees on single objects. If the error bars come out wider than about 4°, the Sun's-height measurement is too weak to tell 14.6° from anything a lamp would give, and I'll say so.
- The cross marks are faint on dark sky. Finding all 25 automatically may fail.

## Scoring

A frame is "usable" for a measurement if it yields a number with an error bar. The pilot reports, for each measurement, how many of the ten are usable and the typical error bar. A prediction fails if any frame breaks it, and I'll list the frame.

## Not in the pilot

Brightness ratios (the film's response curve isn't in hand), glint counts and outline grain (they need regions marked per frame), and frame times.
