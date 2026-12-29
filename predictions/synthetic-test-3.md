# Synthetic test 3: one object, two matched points

Written Dec 28, 2026, before any scene is drawn. Committed and pushed before drawing.

## Why

On the real frames the shadow-lines method had only one object per frame to work with: two points on the close-up camera in 5931, two on the flag in 5920. It returned 17.3° and 21.7° against an expected 14.1° to 15.1°. The drawn scenes that had passed used six poles spread across the frame. I never tested one object. This test does.

## Setup

- Six scenes, `raw9011` to `raw9016`, drawn by `synth3.py` at 1/4 scale with the same camera model as before. Truth goes to `results/synth3/truth.json` and is not opened until the marks are measured and saved.
- Each scene has **one** object: a thin staff 1.0 to 1.4 m tall, leaning up to 6°, with two short straight arms. One arm is at the top, the other at 40% to 65% of the height, pointing in a different direction. Each arm is 0.25 to 0.40 m long.
- The two matched points are the free ends of the two arms and the ends of their shadows.
- Object 5 to 14 m from the camera. Rolling ground as in test 2. Sunlight only, height 10° to 22°, coming from the side (60° to 120° off the view direction), all hidden.
- Marks by eye on gridded crops. Error bar as in test 2: marks ±15 px, tilt ±0.5°, 2,000 draws, middle 68%. A scene is "stable" if the bar is 6° or less end to end, the rule I used on the real frames.

This is an easier case than the real frames in one respect: thin straight arms make it clear which shadow end belongs to which arm. On the flag and the camera body that matching was itself in doubt. So this test measures the cost of having one object, not the cost of unsure matching.

## Predictions

1. **Marks.** All 24 of my marked points fall within 20 px of the true points.
2. **Accuracy.** The middle (median) error over the six scenes is between 1° and 3°. That is several times worse than the 0.3° the six-pole scenes gave.
3. **At least one bad scene.** At least one of the six is off by more than 3°.
4. **Error bars.** The true height falls inside the error bar in four or more of the six scenes. (A 68% bar should catch about four.)
5. **The stable rule is too loose.** At least one scene that passes the stable rule is off by more than 3°.
6. **Geometry predicts error.** The scenes where the two planes are less than 4° apart have a larger average error than the scenes where they are more than 4° apart. If all six fall on one side of 4°, this is not tested.

## What each outcome would mean for the real frames

- If errors here are 2° to 4° with clean matching, then 17.3° in 5931 is inside what the method does on one object under sunlight, and that frame says nothing either way. 21.7° in 5920 would still be about 7° high, and would need unsure matching or something else to explain it.
- If errors here are under 1°, the one-object excuse is gone, and the real-frame numbers need a different explanation: wrong matches, a tilted skyline, or a light that is not at 14.6°.
- If the truth falls outside the error bar in three or more scenes, the bar is too narrow even with clean marks, and the real-frame bars were too narrow for the same reason.

I am not predicting which of these it will be beyond what is in the list above.
