# Camera tilt audit on 5931: predictions (Dec 28, 2026)

Written and pushed before anything is computed or traced.

## Why

5931 reads a repeatable 16.7° to 17.7° (median 17.1°) from four independent sets of marks. The Sun was at 14.1° to 15.1°. I said the main suspect was the camera's pitch, read off the horizon, on which I have allowed ±2° without ever checking that figure.

## A correction before starting

I asked for a "pitch audit" and wrote that a pitch error passes almost straight into Sun height. Thinking it through before computing, I now expect that to be wrong for this frame. The light in 5931 comes from the side. Pitch turns the camera about its left-right axis, and a direction that lies along that axis is not changed by the turn. Roll (the camera leaning left or right) is the tilt that should pass into Sun height here. So this audit covers both pitch and roll, and prediction 1 tests which one matters.

## What will be done

1. **Sensitivity.** Recompute the Sun height from the median marks with pitch moved ±1° and roll moved ±1°, one at a time.
2. **Tilt error needed.** Find the pitch error alone, and the roll error alone, that brings 17.1° down to 15.1° (the top of the Sun's range).
3. **How well the horizon is known.**
   - Refit the automatic skyline on separate stretches (left half, right half, thirds).
   - Three fresh agents trace the horizon blind from the same kind of kit as the re-marking test: points where distant ground meets black sky, away from equipment. Fit a line to each tracer's points.
4. **Terrain.** I said I would compare with terrain data on disk. What is on disk is an orbiter photograph, not heights, so I cannot do that. Instead: work out how much the skyline would have to slope across the frame to give the roll error needed, and what real ground that would take.

## Predictions

1. **Roll matters, pitch does not.** A 1° change in pitch moves the Sun height by less than 0.5°. A 1° change in roll moves it by more than 0.7°.
2. **Tilt error needed.** By roll alone, between 1.5° and 4°. By pitch alone, more than 4° or not reachable within ±10°.
3. **Automatic refits agree.** Roll from the separate stretches stays within 0.5° of the full fit, and pitch within 0.3°.
4. **Blind tracers agree.** Each tracer's line is within 0.3° of the automatic fit in roll and in pitch.
5. **So tilt does not explain it.** The roll error needed (prediction 2) is at least three times the largest disagreement found in predictions 3 and 4.

## How I will read it

- If prediction 5 holds, a mis-measured horizon does not explain 5931. What is left is a horizon that is itself sloped (step 4 says how much ground that takes), a shared misreading of a shadow point, an error in the camera model, or a light that was not where the Sun was. I will say that plainly and not pick one without evidence.
- If the horizon readings disagree by as much as the tilt needed, 5931 is explained by tilt uncertainty and says nothing either way.
- If prediction 1 fails and pitch matters after all, my correction above was wrong and I will say so.

## Known weak point, stated now

Earlier sensitivity work on my own marks showed that moving one shadow mark by 40 px swings 5931 between 15.1° and 19.4°. The four markers' readings of the loop's shadow span 67 px. So a shared misreading of that one point is a live explanation whatever this audit finds. I will report how far, and in which direction, the loop's shadow point would have to move to give 15.1°, and compare it with where the four markers put it.
