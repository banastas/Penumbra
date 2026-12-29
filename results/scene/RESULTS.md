# How far the photographed ground extends (Dec 28, 2026)

Predictions: `predictions/scene-size.md`, pushed in `dabff62` before anything was computed. Code: `scene.py` (the planned run), `scene_check.py` (checks added afterward). Numbers: `result.json`, `checks.json`.

## Result

**The far ground is not a flat backdrop. Features at the skyline slide between frames the way ground that continues to the skyline should, and not the way a painted or projected surface at one distance would. This holds at both pans.**

**It does not show how far away the skyline is, and it does not rule out a built set.** A set whose floor runs to a real rim against a black background would pass this test at any size. I missed that when I wrote the predictions. See "What this cannot show."

| | Little West (5956 to 5961) | Beside the lander (5906 to 5914) |
|---|---|---|
| Matches, pairs of frames | 268 in 5 | 238 in 6 |
| Pairs where the slide term cuts the misfit by 20% or more | 2 | 6 |
| Best cutoff | None (open ground) | None (open ground) |
| Backdrop at 100 m | Ruled out in every variant | Ruled out in every variant |
| Backdrop at 150 m | Ruled out in every variant | Ruled out in every variant |
| Backdrop at 200 m | Ruled out in every variant | Ruled out in every variant |
| Backdrop at 400 m | Ruled out only with all pairs in | Ruled out in every variant |

"Every variant" means: all matches; matches trimmed on up-down misfit; each pair left out in turn; only pairs with camera movement under 60 cm; and focal lengths 3% short, 3% long, and 8% long. "Ruled out" means the backdrop fits worse than open ground by more than the usual 95% line (3.84 in units of each pair's own noise). The smallest margins: 19 for 200 m at Little West, 18 for 400 m beside the lander, 3 for 400 m at Little West with pair 5958-5957 left out.

## What was measured, in plain terms

The camera moved between frames. Near ground slid sideways against far ground. On ground that continues to the skyline, the slide shrinks in a straight line with depth below the skyline and reaches zero at the skyline. With a backdrop, everything on the backdrop slides by one amount, so the line goes flat before the skyline.

The matches turned out to fall in two groups, with little between:

- **At the skyline edge** (9 to 12 px below it): 207 matches.
- **Ground 48 to 94 px below it**, which is 70 m to 135 m away if the ground is flat: 254 matches.
- **Between:** 45 matches.

So the test is really a comparison of two groups. The deeper group shows how much the camera moved. The skyline group then either sits where that line says ground at the skyline should, or slides too much, as a backdrop would. It sits on the line.

Sideways misfit after rotation only, by depth, for the cleanest pairs (px):

| Pair | Skyline edge | Upper middle | Lower middle | Deepest |
|---|---|---|---|---|
| 5957-5956 | +3.0 | +1.7 | −1.5 | −3.2 |
| 5907-5908 | +11.6 | +9.5 | −4.3 | −15.9 |
| 5908-5909 | +11.0 | +11.5 | −5.0 | −15.3 |
| 5909-5910 | +7.5 | +5.8 | −4.5 | −8.8 |

## Predictions scored

1. **The method can see a wall at 100 m: held.** On made-up scenes a wall at 100 m was flagged in 100% of runs at both pans. At 400 m it was flagged in 11% (Little West) and 52% (lander), so it fails there, as I expected.
2. **The slide grows with depth in at least 4 pairs: held.** 8 of 11 pairs.
3. **No wall within reach, and none nearer than 150 m: held.** Best cutoff zero at both pans. 150 m is ruled out in every variant.
4. **Camera movement between 2 cm and 60 cm: missed.** Four of 11 pairs fall outside: −2 cm and +1 cm (too small to measure), +68 cm (5958-5957), and −87 cm (5906-5907). Beside the lander, five of six are between 8 cm and 51 cm and all six go the same way round once the one pair matched in reverse order is turned about, which is what turning on the spot does.

Three held, one missed.

## The miss matters for the distances

I wrote that movement over 60 cm "would mean the model is wrong." Two pairs exceed it. I can't tell whether he stepped between those frames or whether my conversion from depth to distance (camera 1.4 m up, flat ground) is off there.

That does not touch the main result, which is about the shape of the line and is in pixels. It does touch the distances. The table's "100 m" and "400 m" are cutoffs of 64 px and 16 px turned into meters by assuming flat ground and a 1.4 m camera. If that conversion is off by some factor, the distances are off by the same factor.

## What this cannot show

- **A floor that ends at a real rim.** The lunar sky is black. A set would not need a painted horizon: its floor could simply end at a raised edge in front of black. Then every feature in the picture is on real ground at a real distance, the line stays straight, and this test reads "open ground." The test cannot see the difference, because a constant extra slide for everything in the frame looks exactly like the camera turning a little more.
- **The distance to the skyline.** For the same reason. Nothing in the frame is known to be at infinity (no stars), and the camera's movement is not known in meters.
- **Anything between about 135 m and 540 m in detail.** Only 45 matches fall there.

What it does add: a set would have to be physical terrain all the way to its edge. The horizon audit already found the skyline is raised 0.8° to 1.4° all round, not depressed. A flat floor with a rim 50 m away would put the skyline 1.6° below level. So such a set would also have to be a bowl whose rim stands above eye level in every direction. That is a constraint, not a disproof.

## Departures and corrections

- **The first run overstated one thing.** `scene.py` pooled raw squared misfit, so the two noisiest pairs carried the totals, and its made-up scenes assumed bell-curve noise. It said a backdrop at 400 m was ruled out at both pans. With each pair weighed by its own noise, that survives at the lander pan and not at Little West when 5958-5957 is left out. The table uses the weighed version.
- **The checks in `scene_check.py` were added after seeing the first result.** They were to find out whether it was fragile. None of them changed the reading.
- **One pair alone leans the other way.** 5913-5914 on its own prefers a cutoff of 36 px over none, by a margin of 4. Its slide is small (8 cm of movement), so it says little either way, and one pair in 11 at that level is about what chance gives.
- **Trimming rule.** Matches dropped only for up-down misfit over 2.5 times the pair's median, which the sideways slide does not affect. 11 to 25 matches per pan, depending on the focal length used. No matches were added.
- **The slide was fitted sideways only,** as planned. Up-down slide from the camera rising or dropping was not fitted.
- **Skyline-edge matches** sit on an edge, where sideways position can be loose. Each had to match back to within 1.5 px to be kept when the matches were made, before this test existed.
