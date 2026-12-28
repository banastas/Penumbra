# Camera tilt audit on 5931 (Dec 28, 2026)

Predictions: `predictions/tilt-audit-5931.md`, pushed in `52280ed` before anything was computed or traced. Code: `tilt_audit.py`. Numbers: `audit.json`. The three blind tracers' files are kept as returned in `tracer1.json` to `tracer3.json`.

Starting point: the median of the four markers' points gives a Sun height of 16.8° with the fitted tilt (roll 0.33°, pitch 10.00°). The Sun was at 14.1° to 15.1°.

## Result

**Tilt does not explain 5931.** The horizon is known about ten times better than it would need to be wrong.

| | Needed to reach 15.1° | Largest disagreement found |
|---|---|---|
| Pitch error alone | 2.1° | 0.20° |
| Roll error alone | 3.1° | 0.87° |

**One shadow point does.** Moving the loop's shadow mark by 35 px gives 15.1°.

## Predictions scored

1. **Roll matters, pitch does not: missed.** A 1° pitch change moves the Sun height 0.82°. A 1° roll change moves it 0.56°. My "correction" in the predictions file was wrong. I assumed the light came from the side. It comes from behind the camera's right shoulder, 145° from the view direction, so pitch matters most. My original statement was closer.
2. **Tilt error needed: missed.** Roll alone 3.1°, inside my 1.5° to 4°. Pitch alone 2.1°; I said more than 4° or unreachable.
3. **Automatic refits agree: missed.** Pitch agreed within 0.16°. Roll did not: the left stretch read 0.87° one way and the right stretch 0.78° the other. I said within 0.5°.
4. **Blind tracers agree: held.** All three lines are within 0.05° of the automatic fit in roll and 0.20° in pitch.
5. **Tilt does not explain it: held.** The roll error needed is 3.6 times the largest roll disagreement. The pitch error needed is about 10 times the largest pitch disagreement.

Two of five held. The three misses are about how tilt acts on this frame and how straight the skyline is. The conclusion I was testing held.

## The horizon

- All three tracers describe the same skyline without seeing each other's work: sharp, open on the left (x 1,850 to 4,400) and right (x 8,450 to 12,300), hidden in the middle by the lander and the astronaut.
- It is not straight. It wanders by about ±40 px, which is ±0.2° of view, and is about 100 px (0.5°) lower at the right end than at its highest point on the left. That is why the left and right stretches give different rolls when fitted separately.
- All three flagged the same hump at x 10,450 to 11,100 as a nearer rise or rim. Leaving those points out moves the pitch by 0.2° and the Sun height by 0.15°.
- With each tracer's own line, the Sun height is 16.7°. With the automatic fit, 16.8°.

## Could the ground be lifting the whole horizon?

For pitch to be 2.1° off, the visible skyline on both sides of the lander would have to sit 2.1° above true level. That takes ground about 3.7 m higher than the camera for every 100 m of distance, in every visible direction: 37 m at 1 km. The skyline's own bumps are a tenth of that size. I have no height data on disk to test this directly (the orbiter file is a photograph), so this is an argument from size, not a measurement.

## What does explain the gap

Moving the loop's shadow point 35 px (about 20 px left and 29 px up on the scan) brings the Sun height to 15.1°, with nothing else changed. That is 0.05° per pixel.

The four markers put that point at x 7,493 to 7,560 and y 8,922 to 8,936. So they span 67 px in x but only 14 px in y, and the move needed is mostly in y. The markers' spread does not cover it. A shared misreading would: the shadow of a loop is an outline, and "the shadow of the top of the loop" is a judgment about which part of that outline to take. One marker described two readings of it 75 px apart.

I have not shown the markers made that mistake. I have shown the frame cannot tell 15° from 17° unless that one fuzzy point is known to better than about 30 px, and it is not.

## Where this leaves 5931

- The 2° gap is not from camera tilt. That explanation is ruled out.
- The gap is the size produced by a 35 px shift in one shadow point whose identification is a judgment call.
- So 5931 neither supports nor contradicts sunlight at this precision. It also does not point to a lamp: a lamp would give the direction from camera to lamp, which could be any angle, and 17° is not evidence of one.
- This is the same lesson as the drawn scenes, from the real side: one object with two nearby points is too fragile. The shadow-lines method needs objects spread across the frame.

## Departures and limits

- The request was a pitch audit. I widened it to pitch and roll before starting, for a reason that turned out to be wrong, and said so above.
- Step 4 was planned as a comparison with terrain data. There is none on disk, which the predictions file noted before I started.
- The camera model (focal length, frame centre) was not audited. An error there is a further candidate I have not tested.
- Lens distortion was not modelled. A bowed skyline can come from the lens as well as from the ground.
- The tracers are the same model as I am, as in the re-marking test.
