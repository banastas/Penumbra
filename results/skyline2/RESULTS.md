# The distance to the skyline, from two stations (Dec 28, 2026)

Predictions: `predictions/skyline-distance.md`, pushed in `afb3aeb` before the two pans' skylines were compared, and amended in `9c31a97` before the second attempt. Code: `sd.py` (first attempt), `sd2.py` (second). Numbers: `result.json`, `result2.json`.

## Result

**Inconclusive. The test says nothing about how far away the skyline is.**

The skyline in these two pans carries too little detail to recognize the same piece of it from two places. No match between the lander pan and the Little West pan did better than a match against the Little West skyline mirrored or turned upside down.

This is a failure of the method, not evidence for a near skyline or a far one.

## First attempt

Skyline sampled every 0.1°, each frame's straight-line trend removed, 10° windows, slides of ±30°. A "clear match" was a correlation of 0.7 or more that led every rival by 0.15.

- 4 clear matches in 79 windows, at slides of −15° to −22°. One was in the far sector (window at 8°, slide −15.0°).
- By the rule I had written, clear matches all at slides over 10° read as **a near skyline**, about 60 m to 200 m.
- **The rule fires at chance.** Run against controls, it finds:

| Comparison | Windows | Clear matches |
|---|---|---|
| Lander pan against Little West (real) | 79 | 4 |
| Against Little West mirrored left to right | 79 | 5 |
| Against Little West upside down | 79 | 2 |
| Lander pan against itself, 5° or more off | 79 | 6 |
| Little West against itself, 5° or more off | 70 | 6 |

So the 4 mean nothing. I set that bar without a control, after saying the height map check had failed for exactly this reason. That was the mistake.

Part of the cause: each frame's skyline has its own gentle bow, up to 0.4° from edge to centre, and it repeats from frame to frame. Broad curves like that correlate with each other at many slides.

## Second attempt

The rule was written and pushed before the run. Skyline found in every pixel column (0.0125° apart), a 2° running median removed so only narrow bumps remain, 6° windows, and the bar set by the controls: a window passes only if both its correlation and its lead over its best rival beat the highest seen in either control.

| | Windows | Highest correlation | Largest lead | Median best correlation |
|---|---|---|---|---|
| Real | 82 | 0.89 | 0.55 | 0.53 |
| Control: mirrored | 82 | 0.77 | 0.31 | 0.49 |
| Control: upside down | 82 | 0.87 | 0.33 | 0.51 |

- **No window passes.** The bar was 0.87 and 0.33 together.
- In the far sector (windows centered 5° to 13°): correlations 0.40 to 0.65, leads 0.02 to 0.04. Nothing.
- Two windows came closest, neither passing. At 293° to 295°: correlation 0.88 to 0.89 at a slide of +0.65°, lead 0.07 to 0.22. At 253° to 255°: lead 0.43 to 0.55, correlation 0.71 to 0.76, slide +19° to +23°. They point opposite ways, and the real median is no better than the controls'.

**Why it failed.** With the broad curves removed, what is left of the skyline is smaller than the image can resolve:

| Pan | Bumps narrower than 2°, per frame |
|---|---|
| Beside the lander | 1.5 px to 3.3 px |
| Little West | 0.3 px to 1.4 px |

The mare is flat. Its skyline has no hills or rims large enough to recognize from two places in these scans.

## Predictions scored

1. **A clear match in the far sector: missed.** None under the controlled bar. The one under the first bar was chance.
2. **Its slide is small: not testable.**
3. **The middle sector slides more: not testable.** No match there in either attempt.
4. **The west does not match at a small slide: held, but only because nothing matched anywhere.**
5. **Most windows give no clear match: held, for the same reason.**

One missed, two not testable, two held for no good reason. By my own reading rule ("no clear match anywhere: the test says nothing"), it says nothing.

## One thing learned on the way

The two ways of fixing the Little West pan's compass zero disagree by 15°.

- From the lander's position, with the station I guessed for the height map check (55 m east, 4 m north): 5961's axis points 272.5°.
- From the photographer's own shadow in 5961: 287.5°. That puts the station about 54 m east and 10 m south.

I have not resolved this. If the shadow is right, the height map check's Little West station was about 14 m too far north. Its Little West numbers should be treated as approximate until this is settled. The terrain skyline heights from the two positions differ by under 0.1° in most directions, so I do not expect its conclusions to change.

## What would work instead

The skyline has no usable detail, so distance has to come from things that can be recognized: individual boulders and crater rims on the ground between the camera and the skyline. Each can be sighted from both stations and then looked for on the orbiter's photographs of the site, which show boulders down to about a meter. The orbiter image is already in `lro/` (it was used in the first terrain-match test). It would need marks made by eye, and a check first that the test can tell real positions from chance.

## Departures

- The second attempt was not in the original predictions. It was added, with its rule, after the first attempt failed its control and before the finer profiles were compared.
- The controls for the first attempt were run after seeing its result.
- The frame covering 15° to 33° from the lander station (5910) has no skyline in the linked set, as stated in the predictions.
