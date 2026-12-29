# Penumbra

Measuring the light in the Apollo 11 surface photographs.

The question: do the photographs behave like pictures taken in sunlight on the Moon, or like pictures lit by a lamp on a set, or like composites? Each test writes down what each answer predicts before anything is measured, then reports what came out, misses included.

Started Dec 27, 2026. Last updated Dec 28, 2026. Notes and the running log are in the vault at `Ideas/Moonshots.md`.

## Where it stands

**Consistent with sunlight on the Moon, not confirmed by these measurements.**

- The tests that gave a clear answer fit one distant light. None has pointed to a second light, a nearby lamp, or a composite. Several tests were inconclusive.
- No test has met a "does not fit sunlight" rule that was written in advance and that the test had the power to judge. One test met its rules on paper (four frames, shadow lines) and turned out too weak to carry any conclusion.
- The Sun stood 14.1° to 15.1° above the site during the moonwalk (JPL Horizons). Two unrelated methods read the light at about 17°.
- About half of that gap is the ground. NASA's orbiter height map shows the site tilts: seen from the lander, the skyline is about 1° above level to the west, and every frame that read 17° looks west. Corrected for that, the head-top readings have a median of 15.8° to 16.3°.
- The rest (0.7° to 1.2°) is about the size of what the method cannot resolve, and all on the high side, so it is not called explained. The body measurements were checked and do not close it: the assumed camera height was about right, and pose alone is worth about ±0.8°.
- The readings no longer conflict with the Sun. That is not the same as showing the light was the Sun: a light placed where the Sun was would give the same numbers.
- On the size of the scene: the far ground is not a flat backdrop. Features at the skyline slide between pan frames the way ground that continues to the skyline should. How far away the skyline is has not been measured, and a check on made-up cases says these two pans cannot measure it, so a built set whose floor ends at a real rim is not ruled out by anything here.
- The focal length has been checked from the pictures and is right to about 2%.
- Many of my own predictions missed. Nearly all the misses were about how precise the methods would be.

## Results

### Light quality and compositing

| Test | Frame | Result |
|---|---|---|
| Fill light on the shadow side | AS11-40-5868 (Aldrin on the ladder) | Light is large and soft. No second shadow, no hard shadow on the suit. Can't separate ground bounce from a very large soft source. Two of my own predictions missed. Measured on an 8-bit JPEG. |
| Width of the light | AS11-40-5961 (Armstrong's shadow) | Shadow edges give a light no wider than about 0.55°. The Sun is 0.53°. |
| Falloff with distance | AS11-40-5961 | Ground 60 m away is as bright as ground 6 m away. A lamp would have to be at least 400 m off. |
| Terrain match | AS11-40-5954 to 5961 against the 2011 orbiter image | Inconclusive. 6 of 11 features matched; random spots on the map average 5.7. The test as built has no power. |
| Same light on person and ground | AS11-40-5875 (Aldrin and the flag) | Nothing points to a composite, but only one of five measures was clean on a 2 MB file. |
| Film grain | AS11-40-5875, original-film scan | Passed. Aldrin's grain matches the flag within 7% and the ground within 13%, across 13 brightness steps. No seam along his outline. |
| Glints in the shadow | AS11-40-5868, original-film scan | Sunlight prediction held, narrowly. No spot at the scan's ceiling on the lander's shadowed face or on Aldrin. Three places beat the brightest sunlit ground, by 11% at most. Not checked whether direct sunlight reaches them. |
| Direction of the fill | AS11-40-5868, original-film scan | A miss for both by the rule as written. Helmet top 28% darker than its lower half (bounce); backpack flag-patch face 19% brighter than its back face (counted for a lamp). The pair was badly chosen: Aldrin is bent forward. Predictions in `predictions/5868-original-film.md`. |


### The Sun's height from shadows

| Test | Frames | Result | Write-up |
|---|---|---|---|
| Ten-frame pilot | Ten original-film scans | Half the frames gave usable numbers. Median 17.1°, with scatter more than twice what my error bars allowed. As measured, cannot tell sunlight from a lamp. | `pilot/RESULTS.md` |
| Pilot recheck | Four of the ten | Four frame centres were wrong by 470 to 1,255 px. Fixing them moved the numbers by 0.2° at most. Verdict unchanged. | `pilot/recheck.json` |
| Frame selection | All 121 moonwalk previews | Four frames have two or more tall objects with whole shadows (5931, 5948, 5950, 5920). 110 are out. | `predictions/frame-selection.md` |
| Four frames, shadow lines | 5931, 5948, 5950, 5920 | Two frames gave numbers (about 17° and 21.7°). Both pre-set "does not fit sunlight" conditions were met, but each number rests on two points on one object, and a 40 px shift in one mark moves it 2° to 4°. Too weak to conclude anything. | `real4/RESULTS.md` |
| Independent re-marking | 5931, 5920, six drawn scenes | Three fresh blind markers per frame. 5931 repeats (16.7° to 17.7°). 5920 does not (17.1° to 21.7°), so its 21.7° is dropped. | `remark/RESULTS.md` |
| Tilt audit | 5931 | Camera tilt does not explain the gap: it would take a pitch error of 2.1°, and four independent horizon fits agree to 0.2°. A 35 px shift in one fuzzy shadow mark does close it. | `tilt/RESULTS.md` |
| Photographer's shadow | 5882, 5906, 5930, 5941, 5961 | Head-top method reads 15.9° to 18.3°, median 17.0°. It depends on body measurements and level ground, neither pinned down. An automatic fit to the glow around the shadow read 14.6° but failed its validation, so it is not counted. No difference at the 2.5° threshold between a frame 65 m from the lander and frames beside it. | `ps/RESULTS.md` |
| Horizon audit | The seven head-top frames, and two pans (5956 to 5961, 5906 to 5911) | Each frame's skyline is measured consistently. Fitting the pans' skylines together gave a skyline raised all round, by 0.8° at Little West crater and 1.2° beside the lander. I had predicted none. The height map below did not confirm the lander figure. | `horizon/RESULTS.md` |
| Height map check | The same, against the LRO height map (2 m per pixel) | The site tilts: skyline about 1° above level to the west, about 0.8° below level to the east. The all-round raise is 0.2° beside the lander (not the photographs' 1.2°) and about 0.4° at Little West (0.5° before the station there was corrected). Corrected for the western skyline, the head-top median is 15.8° to 16.3°, was 17.1°. The skyline's bumps did not match the terrain's, which at this resolution shows nothing either way. | `heightmap/RESULTS.md` |
| Body measurements | 5873, 5874, 5875, 5902, 5903 (Aldrin standing) | Three blind markers. The assumed camera height (0.737 of helmet-top height) sits at the chest unit's top edge (0.745), so the corrected median barely moves: 15.6°, or 15.1° with the lens 5 cm higher. Markers agree within 0.009; frames differ by 0.086 from pose, about ±0.8° in the reading. Does not close the remainder. No published lens height found. | `body/RESULTS.md` |

### The size of the scene

| Test | Frames | Result | Write-up |
|---|---|---|---|
| Scene size | Two pans (5956 to 5961, 5906 to 5914), 506 matched features | The far ground is not a flat backdrop. A painted or projected surface at 100 m, 150 m, or 200 m is ruled out in every variant tried; 400 m at the lander pan only. Cannot show how far the skyline is, or rule out a floor that ends at a real rim against black. Camera movement came out over my 60 cm bound in 2 of 11 pairs, so the meters are soft. | `scene/RESULTS.md` |
| Skyline distance from two stations | The same two pans, about 55 m apart | Inconclusive. No match between the two skylines beat a match against one of them mirrored or upside down. The first attempt's 4 "clear matches" were chance; its bar had no control. The mare's skyline has no detail: bumps under 2° wide are 0.3 px to 3.3 px. | `skyline2/RESULTS.md` |
| Landmark power check | Made-up cases only | A landmark test (boulders triangulated from both pans, looked up on the orbiter's feature list) is not worth running. With 10 landmarks the true world beat chance in 4% of cases, 9% to 18% in a fairer rerun; the bar was 80%. The stations are too close together and the feature list too dense. | `landmark/RESULTS.md` |

### Radiation

| Test | Frames | Result | Write-up |
|---|---|---|---|
| Van Allen belts and film | None (published figures) | Worst path behind the command module wall gives about 10 rad; Apollo 11's reported path gives 0.2 to 0.4 rad against a published 0.18. Black-and-white film of similar speed needs about 3 rad to fog seriously. Color film not sourced. Shows the trip was survivable as described, not that it was flown. | `radiation/RESULTS.md` |

### Checks on the method

| Test | Result | Write-up |
|---|---|---|
| Drawn scenes 1 | Geometry and marking are sound on poles (worst error 0.3°). Rocks are off by up to 11°, biased high. | `synth/RESULTS.md` |
| Drawn scenes 2 | Shadow-lines method within 0.5° on Sun scenes and recovers a lamp's direction within 0.2°. My rule for spotting a lamp from spread missed one of four. | `synth2/RESULTS.md` |
| Drawn scenes 3, one object | Exact when given true points. With my marks, four of six within 0.5° and two off by about 4°, both from one shadow-end mark. The error bar does not catch this. | `synth3/RESULTS.md` |
| Scale from a pan, first try | Not cleared by its pre-set rule. The fit had no grip because the camera moved between frames. The frames I had called a 360° pan cover about 150°. | `panscale/RESULTS.md` |
| Scale from a pan, clean rerun | Focal length cleared: 1.020 × 61.1 mm from two usable pairs, and a 16% error fits 2.2 times worse. Cross marks show the copies are not stretched (within 0.18%). | `panscale2/RESULTS.md` |

Every test's predictions are in `predictions/`, each pushed before its measurement.

What none of this can show: that the people in the photographs travelled there in the spacecraft. A scene staged and shot straight onto the film would pass the grain check. The light, terrain, and scene-size tests are the ones that speak to where the exposure was made.

## Layout

Scripts sit at the top level and are run from here. The scan folders are ignored by Git.

| Path | What |
|---|---|
| `load.py` | BMP loader, sRGB to linear, PNG writer |
| `rawload.py` | Opens the 1.37 GB original-film TIFFs without reading them into memory |
| `m1.py`, `m2.py`, `crops.py` | Ladder frame, JPEG version |
| `m3.py`, `m4.py`, `c2.py` | Armstrong's shadow frame |
| `sheet.py`, `geom.py`, `sky*.py`, `stack.py`, `angles.py` | Pan frames: skyline fits, feature bearings, frame chaining |
| `catalog.py`, `solve.py`, `final.py`, `mapcrop*.py` | Orbiter map: crater list, camera position, chance baseline |
| `pplsheet.py`, `pgeom.py`, `shad.py`, `crosses.py`, `outline.py` | Flag frame: shadows, cross marks, outline sharpness |
| `prev68.py`, `glint68.py`, `fill68.py` | Ladder frame, original-film scan: preview, glint count, fill direction |
| `grain.py`, `grain2.py` | Film grain against brightness, and in bands along an outline |
| `pl.py` | Shared geometry: pixel to direction, skyline fit, shadow-lines solver, previews |
| `pilot_*.py`, `real4_measure.py` | Ten-frame pilot and the four-frame shadow-lines run |
| `synth.py` to `synth4.py`, `synth*_measure.py`, `sview.py` | Drawn test scenes with hidden answers, and their scoring |
| `remark_measure.py`, `tilt_audit.py` | Independent re-marking and the tilt audit |
| `ps.py`, `ps_drawn.py`, `ps_real.py`, `ps_score.py` | Photographer's-shadow test |
| `pan_scale.py`, `pan_match.py`, `pan_explore.py` | Scale from a pan, first try |
| `pan_clean.py`, `pan_clean_geo.py`, `pan_clean_real.py` | Scale from a pan, clean rerun |
| `hz.py`, `hz_real.py`, `hz_link.py`, `hz_frames.py`, `hz_dist.py` | Horizon audit: cone fit, the two pans, linking 5906, the seven frames, lens distortion |
| `dtm.py`, `hm.py`, `hm_frames.py` | Height map check: map reader, terrain skyline against the photographs, the seven frames |
| `body_score.py` | Body measurements: scores the blind markers and recomputes the head-top readings |
| `scene.py`, `scene_check.py` | Scene size: slide against depth below the skyline, and the checks added afterward |
| `sd.py`, `sd2.py` | Skyline distance from two stations: first attempt, and the finer second one with controls |
| `lmk.py` | Landmark power check on made-up cases |
| `van_allen.py` | Crew and film radiation dose from published figures |
| `hm_lw.py` | Height map check at Little West, redone with the corrected station |
| `predictions/` | What each test expected, written before measuring |
| `pilot/`, `real4/`, `synth/` to `synth3/`, `remark/`, `tilt/`, `ps/`, `panscale/`, `panscale2/`, `horizon/`, `heightmap/`, `body/`, `scene/`, `skyline2/`, `landmark/`, `radiation/` | Results, marks, and scored numbers for each test |
| `prep.sh` | Rebuilds the BMP working copies from the downloaded files |
| `dl/`, `dl2/`, `pan/`, `pan2/`, `ppl/` | 4400-pixel JPEGs from Wikimedia Commons (ignored) |
| `lro/` | Orbiter image M175124932R, and the height map in `lro/dtm/` (ignored) |
| `rawNNNN/` | Original-film scans, 16 frames, 1.37 GB each (ignored). Folders numbered 9000 and up are drawn scenes. |
| `previews/` | Small previews of all 121 moonwalk frames (ignored) |

No installs. NumPy comes from the Ghost project's environment, run with `-I`. Image conversion uses `sips`.

## Sources

- 4400-pixel JPEGs: Project Apollo Archive scans on Wikimedia Commons. NASA, public domain.
- Original-film scans: Arizona State's March to the Moon archive, `tothemoon.im-ldi.com/data_a70/AS11/raw/`. 14,213 by 16,022 pixels, 16-bit, 200 pixels per mm. Credit NASA/JSC/ASU. I haven't read the archive's terms of use.
- Orbiter image: Lunar Reconnaissance Orbiter Camera, M175124932R, 25 cm per pixel, from the camera team's gallery at Arizona State.
- Height map: `NAC_DTM_APOLLO11`, 2 m per pixel, made by the same camera team from 2011 stereo images, from `pds.lroc.im-ldi.com`.

## Known limits

- After the terrain correction the head-top readings are still 0.7° to 1.2° above the top of the Sun's range. That remainder is unexplained, and about the size of what the method cannot resolve. 5961 is the highest, at 16.9° to 17.5°.
- The distance to the skyline is not measured. The scene-size test rules out a flat backdrop, not a physical set with a real rim. Such a set would have to be terrain to its edge, with a rim above eye level all round.
- The shadow-lines reading on 5931 (16.8°) has not been recomputed against the height map. It also looks west; the estimate is about 15.9°.
- The shadow methods are precise to about 3° at best. One fuzzy shadow mark can move a reading by several degrees.
- The head-top method's camera height was measured only as a proportion, on Aldrin, standing for a photograph. Most head-top frames are Armstrong's shadow, taken while shooting. Where the lens sits on the chest unit has no source.
- The height map cannot show the slope of the ground 5 m to 8 m from the photographer, where the shadows fall. That is the spread in the corrected median.
- The Little West station is about 54 m to 59 m east and 10 m south of the lander: the photographer's shadow in 5961 and the first terrain-match fit agree. The height map check first used a guess 14 m north of that; its Little West figures have been redone, and the head-top result did not change.
- The scene-size distances assume flat ground and a camera 1.4 m up. The shape result does not.
- The lander's coordinates on the height map are from memory, and where five of the seven head-top frames were taken is not known. The lander pan's own station is only known to be beside the lander. All were treated as taken at the lander.
- The height map's own error is about a meter, which is 0.5° for ground 125 m away.
- The photographed skyline's shape has not been shown to match the real terrain's. Three attempts (orbiter image, height map, one pan against the other) had no power.
- The focal-length check rests on two pairs of frames. The lens's measured distortion was not found, and the horizon audit's all-round raise was probably part lens. The exact frame centre is unchecked.
- The lamp-distance bounds (400 m from falloff, 250 m from position) each rest on one frame.
- Feature picks in the first pan work and the orbiter map were by eye. Later tests use automatic matching or fresh blind markers.
- The orbiter map is NASA's. India's Chandrayaan-2 imaged the site in 2021; I haven't confirmed that data is public.
- Nobody here has checked what lamps existed in 1969.
- The grain check used one frame and the green channel only.
