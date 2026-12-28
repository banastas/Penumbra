# Synthetic test 2: leaning poles, shadow lines, and a lamp

Written Dec 28, 2026, before drawing or measuring anything.

## Why

Three things have to be settled before the four chosen frames (5931, 5948, 5950, 5920) are measured.

1. The pilot's bent probe read 2.4° low. Drawn vertical poles don't do that. Does a lean?
2. The shadow-lines method needs no ground point under the object. It has never been run. Does it work?
3. What does a nearby lamp look like in these numbers, and can a fixed rule tell it from the Sun?

## The two methods

- **Old (one object):** mark top, base, and shadow tip. Height over shadow length gives the light's height at that object.
- **Shadow lines (whole frame):** mark top and shadow tip of each object. Each pair, with the camera, defines a plane. The light's direction is the one line all the planes share. Camera tilt still comes from the skyline.

One thing follows from the geometry before any test. With a lamp, every top-to-tip line passes through the lamp, so the planes still share one line: the direction from the camera to the lamp. Shadow lines will fit a lamp as neatly as the Sun. Alone, it cannot tell them apart inside one frame. The old method can, because it reads the light's height separately at each object, and a lamp's height changes with distance.

## Setup

Same camera model as before, camera 1.5 m up. Poles are 6 cm thick so far shadows can be seen, and the scenes are drawn at 1/4 scale.

- **Scene 9003, leaning:** flat ground, Sun. Six poles 4 to 12 m away: two vertical, four leaning 8° to 30° in random directions.
- **Scenes 9004 to 9007, blind light:** rolling ground. Six vertical poles each, one in each distance band from 3 m to 25 m. Two scenes are lit by the Sun and two by a lamp 20 to 50 m from the middle of the scene, off to one side. Which is which is shuffled and hidden.

Light height is random between 10° and 22° (for a lamp, as seen from the middle of the scene).

**Blind:** the script writes the truth to a file and prints nothing. I mark by eye from crops, save the measurements and the lamp-or-Sun calls, and only then open the truth. I will probably be able to guess lamp scenes by eye, since their shadows fan out. The call is made by the rule below, not by my impression.

Error bars for shadow lines: marks moved ±15 px, camera tilt ±0.5°, 2,000 draws, middle 68%. The tilt range is narrower than the old ±2° because the first synthetic test recovered tilt within 0.2°.

## The lamp rule, fixed now

Take the old-method height at each of the six vertical poles. If the largest minus the smallest is more than 3.0°, call the scene "lamp". Otherwise call it "Sun".

## Predictions

1. **Leaning poles, old method:** the two vertical poles within 1° of the truth. A pole leaning 10° or more toward or away from the camera is off by more than 1°, reading high when it leans toward the camera and low when it leans away. A pole leaning sideways across the picture stays within 1°.
2. **Shadow lines, leaning scene:** within 1.5° of the truth, and the truth inside the error bar or within 0.5° of it.
3. **Shadow lines, the two Sun scenes:** within 2° of the truth.
4. **Lamp rule:** all four scenes called correctly.
5. **Shadow lines on the lamp scenes:** returns the direction from the camera to the lamp within 2°, with a fit no worse than in the Sun scenes.

## What each outcome means

- 1 holds: the probe's low reading is explained if the probe leans away from the camera. Check that on the real frame.
- 1 fails: the lean isn't the cause, and the probe is still unexplained.
- 2 or 3 fails: shadow lines isn't ready for film. Use the old method on vertical objects only.
- 4 holds: the rule goes into the predictions for the real frames as written.
- 4 fails on a Sun scene: the old method scatters too much at long range for a 3° threshold. Raise it and say what lamp distance that gives up.
- 4 fails on a lamp scene: record the lamp's distance. That is how far away a lamp can be and go unnoticed.
- 5 fails: my reasoning about the geometry is wrong somewhere. Find out where before going on.

## Limits

Drawn scenes have no lens distortion, no blur, no film. The lamp is a single point. A set lit by several lamps, or by one very large distant one, is not tested. Ground brightness is evened out in the lamp scenes, so only the shadow geometry carries the signal.
