# Photographer's-shadow test: predictions (Dec 28, 2026)

Written and pushed before any drawn scene is made and before anything is measured on the real frames.

## Why

The shadow-lines method cannot resolve 2° on the frames we have. This is a different measurement. When the photographer faces away from the light, the camera's own shadow falls at the point directly opposite the light. The angle of that point below the horizon is the light's height. Several frames taken from different places can then tell a distant Sun from a nearby lamp: the Sun gives the same height everywhere (14.1° to 15.1° over the moonwalk, from JPL Horizons), and a lamp gives a different height from each position.

## Frames

Chosen from the preview contact sheets, by one rule: the photographer's shadow and the horizon are both in the picture. I looked at the sheets only to apply that rule.

- Full head and shoulders in frame: **5882, 5906, 5930, 5941, 5961**.
- Head partly cut off by the frame edge: 5928, 5962. Included only if the measurement can be made; otherwise recorded as dropped.

Files: the 1100 × 1240 px previews already on disk (about 13 scan pixels per preview pixel, 0.06° per pixel). No downloads.

## What I already know (disclosed)

In the earlier pan work I picked "the point opposite the Sun" by eye in 5961, to get a compass bearing. As a by-product that pick sits 15.5° below the horizon. So I have one rough prior number for one of the five frames. I have measured nothing on the other four. The marks in this test come from blind markers and an automatic fit, not from me.

## Two methods

The camera's shadow is hidden inside the shadow of the body, so the point cannot be marked directly. Two independent ways to find it:

**A. Glow fit (automatic, no marks).** Lunar soil is brightest looking straight away from the light, and the brightness falls off evenly in all directions around that point. Fit the centre of that glow from the ground brightness around the shadow. Shadow pixels, sky, and the frame border are masked. The model is brightness = (a term for how obliquely the ground is seen) × (a free curve of angle from the centre). The centre is the fitted quantity.

**B. Head-top (one blind mark per frame).** Three fresh markers mark the top of the head in the shadow. On level ground the head-top shadow, the camera height, and the body height fix the light's height: tan(height) = h / (c / tan(d) + f), where d is the angle of the head-top shadow below the horizon. Constants fixed now: head top h = 1.90 m, camera lens c = 1.40 m, camera f = 0.20 m in front of the body. I will report the band from h ± 0.05, c ± 0.07, f ± 0.10. This method assumes level ground for 7 m in front of the photographer, an upright stance, and a chest-mounted camera. Method A assumes none of those.

Frame centre: from the picture's edges, calibrated against the cross-mark centres of the full scans already on disk. Horizon: a straight-line fit to the skyline, as before.

## Validation on drawn scenes first

- Six drawn scenes under sunlight at preview scale, light height hidden (10° to 22°), random camera tilt, uneven soil brightness, grain, and a body-shaped shadow covering the centre of the glow.
- Three drawn scenes under a lamp 12 m up, with the camera 30 m, 45 m, and 90 m from it. For a lamp the method should return the lamp's height as seen from each spot, and the spread across the three is what gives the lamp away. This part is mostly arithmetic; it checks the pipeline end to end.
- Both methods run on all nine. Fits and marks are saved before the truth is opened.

## Predictions

Drawn scenes:

1. **Glow fit accuracy.** Within 0.7° of the truth in at least five of the six sunlit scenes. Median error 0.4° or less.
2. **Head-top accuracy.** Within 0.7° in at least five of six (the drawn body uses the same constants, so this tests marking and geometry, not the constants).
3. **Lamp is caught.** Each lamp scene is recovered within 1°, and the spread across the three is more than 5°.

Real frames:

4. **Usable frames.** The glow fit gives an answer on at least four of the five full-shadow frames. "Gives an answer" means the fitted centre lands within 1.5° sideways of the head-top mark; a centre that wanders off the body's line is a failed fit.
5. **Glow fit result.** Median between 13.5° and 15.7°. Every usable frame between 12.5° and 16.7°.
6. **Glow fit spread.** Highest minus lowest is 2° or less.
7. **Head-top result.** Median between 13.0° and 16.2°. Spread 2.5° or less.
8. **The two methods agree.** Within 1.5° of each other on at least four frames.

## What would count as not fitting sunlight

Any one of these, stated now:

- The glow-fit median is outside 12.5° to 16.7°.
- Spread across frames is more than 4° **and** both methods put the frames in the same order.
- 5961, taken far from the lander, differs from the median of the frames taken near it by more than 2.5° in both methods.

If the drawn-scene predictions 1 to 3 fail, the method is not validated and I will not draw conclusions from the real frames.

## What agreement would and would not show

A single frame cannot tell the Sun from a lamp, with either method. Agreement across positions can. If the frames agree, I will work out how far away a lamp would have to be to produce that agreement, using the distance between camera positions. That distance comes from the pictures themselves (the lander's apparent size in 5961), so the bound holds only if the lander in the picture is full size.

A height near 14.6° at every position fits the Sun. It also fits a very distant lamp at that height. The bound says how distant.
