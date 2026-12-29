# How far the photographed ground extends: predictions (Dec 28, 2026)

Written and pushed before anything is computed.

## Why

Every test so far has been about the light. None has measured how big the scene is. A soundstage has walls: far ground would have to be a backdrop, painted or projected, at one distance from the camera. Open ground has features at every distance out to the skyline.

## The idea

Armstrong's camera moved a little between the frames of each pan. When a camera moves sideways, a feature slides against the background by an amount that goes as one over its distance. On open, roughly flat ground, a feature's distance is the camera's height divided by how far it sits below the skyline. So the slide should shrink steadily to zero as features get closer to the skyline.

A backdrop breaks that. Everything on it is at one distance, so everything on it slides by the same amount, however far below the skyline it is drawn. In the pictures that shows as a slide that stops shrinking, and stays level, over the band nearest the skyline. Where the levelling-off starts gives the distance to the wall.

The fit for each pair of frames cannot see a slide that is the same for every feature, because turning the camera does the same thing. It sees only how the slide changes with depth below the skyline. That is enough: open ground gives a steady slope right up to the skyline, and a backdrop gives no slope across the part that is backdrop.

## What is already fixed

The matched features are in the repo from the scale checks and the horizon audit (`results/panscale/matches.json`, `results/panscale2/matches.json`, `results/horizon/extra_matches.json`). All of them lie 9 to 94 px below the skyline, which on flat ground with a camera 1.4 m up is roughly 70 m to 700 m away. I will not add or remove matches.

## What will be done

1. **The fit.** For each pair of linked frames: a rotation, plus a sideways slide in proportion to depth below the skyline, but only for the part of the depth beyond a cutoff. The cutoff is where the wall would start. One cutoff is shared by all pairs in a pan; each pair has its own slide size. Cutoff zero is open ground.
2. **Made-up scenes first.** Features at the real matches' positions, camera moved by the amount the real pairs suggest, noise as large as the real misfit. Run with no wall, and with a wall at 60 m, 100 m, 200 m, and 400 m.
3. **The real pans.** Little West (5956 to 5961) and beside the lander (5906 to 5911). Report the best cutoff, its resampled range, and the wall distance each end of the range corresponds to.
4. **A plain look.** The slide in bins of depth below the skyline, pair by pair, so the shape can be seen without the model.

## Predictions

1. **The method can see a wall at 100 m.** On made-up scenes it tells a wall at 100 m from open ground in at least 90% of runs. I expect it to fail at 400 m.
2. **The slide grows with depth in the real pairs.** In at least 4 pairs, adding the slide term cuts the misfit by 20% or more.
3. **No wall within reach.** The best cutoff is zero or close to it at both pans, and the resampled range excludes a wall nearer than 150 m.
4. **The camera movement makes sense.** The slide sizes correspond to the camera moving between 2 cm and 60 cm between frames. A larger figure would mean the model is wrong.

## How I will read it

- **Cutoff consistent with zero, and a wall at 100 m ruled out in the made-up runs:** the far ground has depth out to at least the distance the method reaches. I will state that distance and nothing beyond it.
- **A clear cutoff above zero at both pans, at about the same distance:** the far ground behaves like a backdrop at that distance. I will say so.
- **A cutoff at one pan only, or one the made-up runs also produce without a wall:** inconclusive.
- **Prediction 1 fails:** the method has no power and the real result means nothing either way.

## Limits, stated now

- This can only rule out walls nearer than the method's reach. A set several hundred meters across would pass.
- "Flat ground" is an approximation. The height map shows the site tilts and has craters. A real dip or rise changes the distance at a given depth below the skyline and can bend the slide. A dip could look a little like a cutoff.
- Depth below the skyline is measured from each frame's straight-line skyline fit, which wanders by about 0.2°.
- The matches were chosen by an automatic matcher that favours strong, distinct features. If it favoured near ones, the far band is thin.
- A backdrop that was itself a huge model with real depth is not a backdrop in this test's sense. The test measures depth, not what the ground is made of.
