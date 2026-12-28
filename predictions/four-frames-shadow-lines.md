# Four real frames, shadow-lines method: protocol and predictions

Written Dec 28, 2026, before any of the four full scans is downloaded or opened. Committed and pushed before measuring. I have seen these frames only as the archive's small previews (1100 × 1240 px), during frame selection.

## Frames

AS11-40-5931, 5948, 5950, 5920. Picked in `predictions/frame-selection.md` because each shows two or more tall man-made objects with shadows in frame. No frame is added or swapped after this.

## Expected value for sunlight

JPL Horizons, at the landing site, July 21, 1969, 03:00 to 05:00 UT: the Sun's height is 14.1° to 15.1°. I am not looking up each frame's time.

## Method

1. **Geometry.** Cross marks found automatically give the frame's centre, scale, and rotation. If fewer than four are found, use the nominal centre (7104, 8008) and spacing (2020.8 px) and say so. Focal length 61.1 mm.
2. **Camera tilt.** Straight-line fit to the skyline, as in the pilot. If there is no skyline fit, the frame gives no height.
3. **Marks.** For each object, one point on the object and the point where that same point's shadow falls. For a pole that is its top and the shadow's end. For a shaped object (camera on a stand, flag, antenna) it is a corner or tip that can be matched to the same corner or tip in the shadow. Each pair is flagged sure or unsure before anything is measured.
4. **Light direction.** `pl.sun_lines`: each pair, with the camera, spans a plane, and the light direction is the line the planes share. No ground points, so uneven ground does not enter. Leaning objects are fine.
5. **Error bar.** Marks moved at random by up to 15 px, camera roll and pitch by up to 2° each, 2,000 times; middle 68%. (The drawn scenes used 0.5° of tilt. Real skylines follow terrain, so I am using 2°, as the pilot did.)
6. **Headline number per frame.** Pairs flagged sure. If a frame has fewer than two sure pairs, all pairs, and it is labelled as such.
7. **No stable answer.** If the error bar is wider than 6° end to end, the frame is reported as giving no stable answer. Two objects close together in the frame give nearly the same plane, and then the method has nothing to work with.

Marks are made once. Nothing is re-marked after a number has been seen. A pair is dropped only for a reason written down before measuring.

## What the drawn scenes say to expect

On clean drawn poles the method was within 0.7° in five of five scenes. Real objects are not poles, the shadow of a far, thin object may not be visible, and the skyline is terrain. I expect real frames to be three or four times worse.

## Predictions

**If the photographs were taken in sunlight at the site:**

1. At least three of the four frames give a stable answer.
2. Every stable frame's height is between 11.6° and 17.6° (14.6° ± 3°), and its error bar overlaps 14.1° to 15.1°.
3. The median over the stable frames is between 13.1° and 16.1°.
4. The stable frames agree with each other: highest minus lowest is 3° or less.
5. In frames with three or more pairs, the planes miss the shared line by less than 1.5° (root mean square).

**If lit by a lamp:**

- The height is whatever the line from the camera to the lamp happens to be. It would match 14.1° to 15.1° only if the lamp were hung at that height as seen from the camera.
- It changes when the camera moves toward or away from the lamp. For a lamp seen at 14.6°, a camera step of 10 m toward it raises the reading by 3.4° if the lamp is 50 m away, 1.5° at 100 m, and 0.7° at 200 m. A step sideways changes it very little.

## What this test can and cannot show

- The four frames were shot from three spots within about 25 m of each other, and I do not know how those spots line up with the light. So agreement between frames rules out a lamp closer than very roughly 50 to 100 m, and only if the camera moved partly toward or away from it.
- It cannot rule out a lamp several hundred metres away at the right height. That would need the light's width (0.53° for the Sun), which is a different measurement.
- Agreement with 14.1° to 15.1° is what sunlight predicts. It is not proof of sunlight.

**What would make me say the result does not fit sunlight:** a median outside 12° to 17.5°, or two stable frames whose error bars do not overlap each other.

## What I expect to go wrong, stated now

- The far objects in 5948 and 5950 (flag, TV camera stand) will have shadows too thin or too broken to mark. Those frames may come down to two or three near objects.
- In 5920 the staff's shadow end may be hidden by the lander leg, leaving the frame with one pair and no answer.
- In 5931 matching a point on the lander to its shadow point may not be possible, leaving the close-up camera and perhaps the staff.
- Shadows in these frames run mostly sideways, so an error in the camera's roll goes almost straight into the height. If the skyline is tilted terrain, a frame can be off by a degree or two for that reason alone.
- The cross-mark finder found none in two of the ten pilot frames.
