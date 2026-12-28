# Synthetic test: results

Run Dec 28, 2026. Predictions: `predictions/synthetic-test.md`, committed before drawing. The Sun's height was chosen at random by the script and stayed in `truth.json`, unopened, until my measurements were saved to `measured.json`. Marks were made by eye from the 1/8-scale picture and not changed afterward.

## Verdict

The geometry code and my marking are sound on poles: worst error 0.3°. Rocks are the problem: errors up to 11°, and biased high. The pilot's explanation stands, with one loose end.

## Numbers

True Sun height: 19.84° (flat scene), 19.95° (rolling scene). Both drawn at random between 8° and 25°; landing 0.1° apart is chance.

| Scene | Objects | Mean error | Spread | Worst | Truth inside error bar |
|---|---|---|---|---|---|
| Flat | 3 poles | −0.1° | 0.0° | 0.2° | 2 of 3 (the third missed by 0.04°) |
| Flat | 5 rocks | +4.7° | 3.5° | 11.3° | 1 of 5 |
| Rolling | 3 poles | −0.2° | 0.1° | 0.3° | 3 of 3 |
| Rolling | 5 rocks | +0.5° | 1.9° | 3.4° | 2 of 5 |

The skyline fit recovered the camera's tilt within 0.2° in both scenes.

## Against the predictions

1. **Poles on flat ground within 1.5°: held.** Worst 0.2°.
2. **Poles on rolling ground within 2.5°: held.** Worst 0.3°.
3. **Rocks spread 3° or more, fewer than half inside their bar:** held on flat ground (3.5°, 1 of 5). On rolling ground the bars failed as predicted (2 of 5) but the spread was 1.9°, under my 3°. Taken together, the ten rocks have a mean error of +2.6° and a spread of 3.5°.
4. No direction predicted for the rock errors. They came out high: 7 of 10 positive.

## What it says about the pilot

- The pilot's rocks gave a median of 17.1° against 14.6° expected, about 2.5° high. The drawn rocks came out 2.6° high on average. Same direction, same size. I did not predict the direction, so this is an observation, not a passed test.
- The pilot's error bars were too narrow for the same reason they are here: they move the marks but assume the base point is right.
- **Loose end:** the pilot's two tall objects read 12.2° and 13.9°, which is 2.4° and 0.7° low. Drawn poles are within 0.3°. So the method does not explain the probe's 2.4°. The probe is bent and leans, and the method assumes a vertical object. I haven't tested that.

## Limits

- Bumps in the rolling scene are 3 cm high over a few metres. The real surface is rougher, with craters.
- Drawn rocks are smooth ellipsoids. Real rocks are irregular, which should make things worse, not better.
- No lens distortion, blur, or film. Poles are exactly vertical.
- Two scenes, one Sun height in effect.
