# Penumbra

Measuring the light in the Apollo 11 surface photographs.

The question: do the photographs behave like pictures taken in sunlight on the Moon, or like pictures lit by a lamp on a set, or like composites? Each test writes down what each answer predicts before anything is measured, then reports what came out, misses included.

Started Dec 27, 2026. Last updated Dec 28, 2026. Notes and the running log are in the vault at `Ideas/Moonshots.md`.

## Where it stands

**Consistent with sunlight on the Moon, not confirmed by these measurements.**

- The tests that gave a clear answer fit one distant light. None has pointed to a second light, a nearby lamp, or a composite. Several tests were inconclusive.
- No test has met a "does not fit sunlight" rule that was written in advance and that the test had the power to judge. One test met its rules on paper (four frames, shadow lines) and turned out too weak to carry any conclusion.
- The Sun stood 14.1° to 15.1° above the site during the moonwalk (JPL Horizons). Two unrelated methods read the light at about 17°. The error on those readings is about 3°, and the 2° to 3° gap is not explained.
- The focal length has been checked from the pictures and is right to about 2%. The remaining suspects for the gap are the horizon fit, ground slope under the shadows, and the body measurements used by one method.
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

### Checks on the method

| Test | Result | Write-up |
|---|---|---|
| Drawn scenes 1 | Geometry and marking are sound on poles (worst error 0.3°). Rocks are off by up to 11°, biased high. | `synth/RESULTS.md` |
| Drawn scenes 2 | Shadow-lines method within 0.5° on Sun scenes and recovers a lamp's direction within 0.2°. My rule for spotting a lamp from spread missed one of four. | `synth2/RESULTS.md` |
| Drawn scenes 3, one object | Exact when given true points. With my marks, four of six within 0.5° and two off by about 4°, both from one shadow-end mark. The error bar does not catch this. | `synth3/RESULTS.md` |
| Scale from a pan, first try | Not cleared by its pre-set rule. The fit had no grip because the camera moved between frames. The frames I had called a 360° pan cover about 150°. | `panscale/RESULTS.md` |
| Scale from a pan, clean rerun | Focal length cleared: 1.020 × 61.1 mm from two usable pairs, and a 16% error fits 2.2 times worse. Cross marks show the copies are not stretched (within 0.18%). | `panscale2/RESULTS.md` |

Every test's predictions are in `predictions/`, each pushed before its measurement.

What none of this can show: that the people in the photographs travelled there in the spacecraft. A scene staged and shot straight onto the film would pass the grain check. The light and terrain tests are the ones that speak to where the exposure was made.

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
| `predictions/` | What each test expected, written before measuring |
| `pilot/`, `real4/`, `synth/` to `synth3/`, `remark/`, `tilt/`, `ps/`, `panscale/`, `panscale2/` | Results, marks, and scored numbers for each test |
| `prep.sh` | Rebuilds the BMP working copies from the downloaded files |
| `dl/`, `dl2/`, `pan/`, `pan2/`, `ppl/` | 4400-pixel JPEGs from Wikimedia Commons (ignored) |
| `lro/` | Orbiter image M175124932R (ignored) |
| `rawNNNN/` | Original-film scans, 16 frames, 1.37 GB each (ignored). Folders numbered 9000 and up are drawn scenes. |
| `previews/` | Small previews of all 121 moonwalk frames (ignored) |

No installs. NumPy comes from the Ghost project's environment, run with `-I`. Image conversion uses `sips`.

## Sources

- 4400-pixel JPEGs: Project Apollo Archive scans on Wikimedia Commons. NASA, public domain.
- Original-film scans: Arizona State's March to the Moon archive, `tothemoon.im-ldi.com/data_a70/AS11/raw/`. 14,213 by 16,022 pixels, 16-bit, 200 pixels per mm. Credit NASA/JSC/ASU. I haven't read the archive's terms of use.
- Orbiter image: Lunar Reconnaissance Orbiter Camera, M175124932R, 25 cm per pixel, from the camera team's gallery at Arizona State.

## Known limits

- The 2° to 3° gap between the readings (about 17°) and the Sun (14.1° to 15.1°) is unexplained.
- The shadow methods are precise to about 3° at best. One fuzzy shadow mark can move a reading by several degrees.
- The head-top method assumes a head 0.50 m above a chest-mounted camera and level ground. Neither is sourced or measured.
- The horizon fit is shared by both methods that read 17° and has only been audited on one frame.
- The focal-length check rests on two pairs of frames. Lens distortion and the exact frame centre are unchecked.
- The lamp-distance bounds (400 m from falloff, 250 m from position) each rest on one frame.
- Feature picks in the first pan work and the orbiter map were by eye. Later tests use automatic matching or fresh blind markers.
- The orbiter map is NASA's. India's Chandrayaan-2 imaged the site in 2021; I haven't confirmed that data is public.
- Nobody here has checked what lamps existed in 1969.
- The grain check used one frame and the green channel only.
