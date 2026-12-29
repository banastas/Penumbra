# Horizon audit on the head-top frames: predictions (Dec 28, 2026)

Written and pushed before anything is computed.

## Why

Two unrelated methods read a light about 17° up: shadow lines on 5931 (16.8°) and the photographer's head-top shadow on seven frames (median 17.0°). The Sun was at 14.1° to 15.1°. Both methods measure angles from the skyline, and the skyline has only been audited on 5931. If the skyline in these frames sits above true level, both readings come out too high together.

The seven frames: 5882, 5906, 5928, 5930, 5941, 5961, 5962.

## A correction before starting

When I proposed this I said I would find the horizon three independent ways: the skyline, the cross marks, and distant features of known size. Two of those do not work as I described.

- The cross marks are on a glass plate inside the camera. They show where the picture's centre is. They say nothing about where level is.
- A feature of known size gives its distance, not the horizon.

What I can actually do with the files on disk is below. One of the three checks does use the lander's known size, but in a different way from what I said.

## What will be done

**A. Is the skyline measured consistently?** Refit the automatic skyline on separate stretches of each frame (left half, right half, thirds). Work out, for each frame, how far the skyline would have to be wrong in pitch to bring the head-top reading down to 15.1°.

**B. Is the skyline raised all round?** True level is a flat plane through the camera, so across a wide pan its points fall on one plane. A skyline that sits above level in every direction (the camera in a shallow bowl) falls on a cone instead, and over a wide pan the difference is large: about 2.9 times the raise at 75° either side of the middle. Two pans are on disk:

- Little West crater, 5956 to 5961 (about 150° wide). 5961 is one of the seven frames.
- Beside the lander, 5907 to 5911 (5910 has no sky). 5906, one of the seven, is next to this run but did not link automatically in the scale check. I will try to link it by lining up the skylines first.

Steps: link the frames by matching distant features near the skyline (rotation only, no assumption about level), put every skyline point into one shared set of directions, and fit a cone: an "up" direction and a raise angle. Before the real pans, run the same fit on made-up skylines with a known raise of 0° and 2°, with realistic bumps and linking errors.

**C. Does the skyline cut the lander where level ground says it should?** On ground that is one flat plane, the skyline crosses every upright object at the camera's own height above the ground, whatever the distance. In 5961 the lander is about 65 m away and 7.0 m tall. A camera 1.4 m up should see the skyline cross it 1.4 m above the footpads. A skyline 2° too high would cross it at about 3.7 m.

For the frames that are in a pan (5961, and 5906 if it links), I will also recompute the head-top reading using the pan-wide horizon in place of that frame's own skyline fit.

## What this audit cannot test, stated now

If the whole area slopes one way (ground rising to the west, away from the Sun, by about 2°), the skyline is still a flat plane, check B sees nothing, and check C sees nothing either because the lander stands on the same slope. All seven frames and 5931 look roughly west. So a one-way slope is not tested here. It needs terrain heights, which are not on disk.

## Predictions

1. **Stretches agree.** On at least 5 of the 7 frames, pitch from the left half and from the right half is within 0.4° of the full fit, and roll within 1.0°.
2. **Pitch error needed.** For each frame, the skyline would have to sit between 0.5° and 3.0° above level to bring the head-top reading to 15.1°. Median about 1.5°.
3. **The cone fit works on made-up skylines.** It recovers a raise of 0° and of 2° to within 0.5° each. If it does not, check B is not usable and I will say so.
4. **No raise at Little West.** The fitted raise is within 0.75° of zero.
5. **No raise beside the lander.** The fitted raise is within 0.75° of zero.
6. **5961's own fit matches its pan.** The single-frame skyline fit for 5961 is within 0.5° in pitch of the pan-wide horizon, and the head-top reading moves by less than 0.5° when the pan-wide horizon is used.
7. **The lander cut.** The skyline crosses the lander between 1.0 m and 3.0 m above the footpads. I expect above 1.4 m because the photograph was taken from a crater rim, which is raised.

## How I will read it

- If predictions 4 and 5 hold and the stretches agree, a skyline raised all round does not explain the 17° readings, and neither does a badly measured skyline. The one-way slope stays open.
- If either pan gives a raise of 1.4° or more, the horizon explains most of the gap at that station and I will say so.
- Between 0.75° and 1.4°, check B is inconclusive.
- Check C on its own cannot separate a raised skyline from a camera standing on a raised rim. A cut at or below 2.4 m would mean the skyline is within about 0.9° of the ground's own vanishing line. A higher cut is ambiguous.
- No blind tracers this time. On 5931 three tracers matched the automatic fit to within 0.2° in pitch, and the question here is where level is, not where the edge is. I will look at each fitted skyline myself and say if any looks wrong.
