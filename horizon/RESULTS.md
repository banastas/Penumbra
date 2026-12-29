# Horizon audit on the head-top frames (Dec 28, 2026)

Predictions: `predictions/horizon-audit.md`, pushed in `6812936` before anything was computed. Code: `hz.py` (cone fit and the made-up-skyline test), `hz_real.py` (the two pans), `hz_link.py` (linking 5906), `hz_frames.py` (the seven frames), `hz_dist.py` (lens distortion, added after the fact). Numbers: `sim.json`, `pans.json`, `pans_1.02.json`, `extra_matches.json`, `frames.json`, `distortion.json`.

## Result

**The skyline sits above level at both pan stations, which I predicted it would not.** Fitted raise: 0.8° at Little West crater and 1.2° beside the lander. The head-top readings need the skyline to be 0.6° to 2.7° above level (median 1.6°) to come down to the top of the Sun's range. So a raised skyline accounts for roughly half to three quarters of the gap, not all of it, and the result depends on the lens having little distortion, which I have not been able to confirm.

| Check | Result |
|---|---|
| A. Skyline measured consistently | Yes. On all 7 frames the left and right halves agree with the full fit within 0.20° in pitch and 0.81° in roll |
| Skyline raise needed for 15.1° | 0.64° to 2.72°, median 1.61° |
| B. Raise at Little West (5956 to 5961, 6 frames) | 0.82° (resampled 0.68° to 0.96°; leaving one frame out 0.77° to 0.99°) |
| B. Raise beside the lander (5907, 5908, 5909, 5911) | 1.42° (resampled 1.31° to 1.53°; leaving one frame out 0.42° to 1.81°) |
| B. Same, with 5906 linked in (5 frames) | 1.20° (resampled 1.13° to 1.26°; leaving one frame out 0.66° to 1.42°) |
| C. Where the skyline crosses the lander in 5961 | About 3.0 m above the footpads, give or take 0.4 m |

## Predictions scored

1. **Stretches agree: held.** 7 of 7 frames, against the 5 I asked for.
2. **Pitch error needed: held.** 0.64° to 2.72°, median 1.61°. I said 0.5° to 3.0°, median about 1.5°.
3. **The cone fit works on made-up skylines: held.** With linking errors of 0.15° per link it recovered 0° and 2° to within 0.5° in 99% of runs, for both pan layouts. At 0.30° per link, 84% to 91%.
4. **No raise at Little West: missed.** 0.82°, outside my 0.75°. The resampled range (0.68° to 0.96°) straddles the line.
5. **No raise beside the lander: missed.** 1.42° on the four frames named in the predictions, 1.20° with 5906 added.
6. **5961's own fit matches its pan: half held.** Its own skyline is 0.31° from the pan's best flat plane in pitch (I said within 0.5°). The head-top reading moved by 0.65° with the flat plane and by 1.05° with the cone's level (I said less than 0.5°).
7. **The lander cut: at the edge.** About 3.0 m. I said 1.0 m to 3.0 m. With my measuring error of about 0.4 m I cannot call it either way.

Three held, two missed, two partly. Both clear misses are the same thing: I expected a level skyline and did not find one.

## What the pans show

Each pan frame's skyline is a straight line. If the skyline were at true level, all those lines would lie on one flat plane through the camera once the frames are linked. They do not. They fit a shallow cone much better:

| Pan | Misfit to a flat plane | Misfit to a cone |
|---|---|---|
| Little West | 0.225° rms | 0.127° rms |
| Beside the lander (5 frames) | 0.583° rms | 0.160° rms |

The frames were linked only by matching distant features near the skyline. Those matches were made for the scale check and assume nothing about level. Using a focal length 2% longer (the scale rerun's value) changes the raise by 0.03° or less.

The Little West result is stable: no single frame moves it by more than 0.17°. The lander result leans on 5911, which is linked through 5910, a frame with no sky. Without 5911 the raise is 0.42° (four frames) or 0.66° (five).

## Head-top readings with the pan-wide level

Two of the seven frames are in a pan, so their readings can be redone against the pan's level in place of the frame's own skyline.

| Frame | Original | With the pan's flat plane | With the cone's level |
|---|---|---|---|
| 5906 (beside the lander) | 15.89° | 15.05° | 14.43° |
| 5961 (Little West) | 18.28° | 17.63° | 17.23° |

The Sun was at 14.1° to 15.1°. 5906 comes inside that range. 5961 stays about 2° high. 5961 was already the odd frame: it was taken from a crater rim, and its shadow falls on sloping ground.

The other five frames are not in a pan, so this is a what-if, not a measurement. If their skylines were raised by the same 1.2° found beside the lander, the seven readings would have a median of 15.6° (14.4° to 16.9°), against 17.1° as first read. With Little West's 0.8°, the median would be 16.1°.

## The lander cut (check C)

In 5961 the lander is about 475 px tall on the 4400 px file, footpads to roof, which is 7.0 m. The skyline crosses it about 203 px above the footpads: 3.0 m. I marked these by eye, not blind.

A camera 1.4 m above flat ground would see the skyline cross at 1.4 m. The extra 1.6 m means one of two things, or a mix:

- the camera stood about 1.6 m higher than the lander's footpads (it was on a crater rim), or
- the skyline behind the lander is about 1.35° above the line of the local ground.

I said in advance that a cut above 2.4 m would be ambiguous, and it is. The second reading is the same size as the raise the cone fit finds, but this check cannot tell the two apart.

## The weak point: lens distortion

After seeing the raise I tested whether the lens could fake it. A lens that pushes points outward near the picture's edge (pincushion) bends every skyline up at its ends, which is what a raised skyline looks like.

- The raise moves 0.15° for every 0.1% of displacement at the picture's side edge.
- Pincushion of 0.5% would erase the Little West raise. 0.8% would erase the lander raise. Distortion the other way (barrel) would make both larger.
- The matches themselves hardly constrain it. At Little West they fit slightly best with no distortion. Beside the lander they fit slightly best with a little barrel, which would make the raise larger, not smaller.
- I looked for the lens's measured distortion and did not find a figure. Zeiss calibrated each lens with its camera, and a USGS report (Borgeson and Batson, 1969) covers the calibration of these cameras. I have not read its tables.

So the raise is real only if this lens has well under 0.5% distortion. That is what I would expect of a lens built for measurement, but I have not shown it.

## Where this leaves the 17° readings

- **Not a mis-measured skyline.** The skyline is found consistently on every frame.
- **A raised skyline explains part of the gap, and maybe most of it.** It brings 5906 into the Sun's range. It is 0.8° to 1.2° at the two stations where I could measure it, against a median of 1.6° needed.
- **5961 is not explained.** It stays 2° high with every version of the horizon.
- **This does not show the light was the Sun.** It shows that one reason I gave for doubting the 17° readings has measurable support. A lamp is not ruled out by this audit.
- The finding goes the way I expected the whole question to go, so it deserves more suspicion from me, not less. The two things that could overturn it are the lens distortion and the lander result's dependence on one frame.

## Not tested

- **A one-way slope.** If the whole area rises to the west, the skyline is still a flat plane and none of these checks see it. All seven frames and 5931 look roughly west.
- **Whether the ground really is raised around the site.** A height map would settle both this and the slope. NASA's LRO team publishes one for this site at 2 m per pixel. It is not on disk.
- **The five frames not in a pan.** Their skylines were not checked against a pan-wide level.

## Departures

- I proposed three ways of finding the horizon. Two did not work as I described. The predictions file says so and lists what replaced them.
- Linking 5906 used a new aiming step (`hz_link.py`): it lines up a thin band along each frame's skyline to find the overlap, then matches features freely. On 5907 to 5908, where the scale check already had a link, it found the same turn (24.2° against 23.9°). 5905 to 5906 gave only 4 matches and was not used.
- The 5906 to 5907 link rests on 21 matches across 702 px, with a misfit of 0.245°. That is the weakest link in the chain.
- The lens distortion test was not in the predictions. I added it because the result surprised me.
- The made-up skylines did not include lens distortion.
- No blind tracers, as stated in the predictions. I looked at 5905, 5906, 5907, and 5961 myself; in each the skyline is a clean edge between ground and sky. I did not look at the others, and I did not draw the fitted lines over the pictures.
