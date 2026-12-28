# Synthetic test: predictions

Written Dec 28, 2026, before drawing or measuring anything.

## Why

The ten-frame pilot gave Sun heights from 7.5° to 22.9° against an expected 14.6°. Afterward I said the cause was rocks: the ground point under a rock's top can't be seen. That explanation was made after seeing the numbers. This tests it where the answer is known.

## Setup

Two drawn scenes, same camera model as the film scans (61.1 mm lens, same pixel scale), camera 1.5 m up.

- Scene 1: flat ground.
- Scene 2: gently rolling ground, bumps of a few centimetres over a few metres.

Each has 3 vertical poles (0.6 to 1.6 m tall, 4 to 10 m away) and 5 rocks (rounded, 5 to 20 cm tall, part buried, 2.5 to 8 m away). Hard shadows.

**Blind:** the script picks the Sun's height at random between 8° and 25°, separately for each scene, and writes it to a file. It prints nothing. I mark the picture by eye from crops, the same way as the real frames, run the same code (`pl.sun_height`, `pl.mc_sun`, `pl.skyline`), save the results, and only then open the truth file. Camera tilt and the Sun's direction are random too.

## Predictions

1. **Poles, flat ground:** all three within 1.5° of the truth, and the truth inside each pole's error bar or within 0.5° of it.
2. **Poles, rolling ground:** within 2.5° of the truth. Worse than flat, because the shadow tip lands on ground that isn't level with the base.
3. **Rocks, either scene:** spread between rocks of 3° or more (standard deviation of the errors), and fewer than half with the truth inside their error bar.
4. **Bias:** I don't predict a direction for the rock errors.

## What each outcome means

- 1 and 3 both hold: the pilot's explanation stands. Poles can be trusted on flat ground; rocks can't.
- 1 fails: there is a fault in the geometry code or in how I mark, and the pilot's numbers are wrong for a reason I haven't found. Find it before anything else.
- 3 fails (rocks come out fine): rocks weren't the problem. Then the pilot's scatter came from something a drawing doesn't have: real ground slope, lens distortion, or the light.
- 2 fails badly (poles off by 5° or more on rolling ground): no single-object measurement on the real surface can be trusted, and only the shadow-lines method is worth pursuing.

## Limits

A drawing has no lens distortion, no blur, no film, and perfectly vertical poles. Passing here shows the method can work, not that it did.
