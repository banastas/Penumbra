# Penumbra

Measuring the light in the Apollo 11 surface photographs.

The question: do the photographs behave like pictures taken in sunlight on the Moon, or like pictures lit by a lamp on a set, or like composites? Each test writes down what each answer predicts before anything is measured, then reports what came out, misses included.

Started Dec 27, 2026. Notes and the running log are in the vault at `Ideas/Moonshots.md`.

## Results so far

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
| `prep.sh` | Rebuilds the BMP working copies from the downloaded files |
| `dl/`, `dl2/`, `pan/`, `ppl/` | 4400-pixel JPEGs from Wikimedia Commons (ignored) |
| `lro/` | Orbiter image M175124932R (ignored) |
| `raw5875/`, `raw5868/` | Original-film scans (ignored) |

No installs. NumPy comes from the Ghost project's environment, run with `-I`. Image conversion uses `sips`.

## Sources

- 4400-pixel JPEGs: Project Apollo Archive scans on Wikimedia Commons. NASA, public domain.
- Original-film scans: Arizona State's March to the Moon archive, `tothemoon.im-ldi.com/data_a70/AS11/raw/`. 14,213 by 16,022 pixels, 16-bit, 200 pixels per mm. Credit NASA/JSC/ASU. I haven't read the archive's terms of use.
- Orbiter image: Lunar Reconnaissance Orbiter Camera, M175124932R, 25 cm per pixel, from the camera team's gallery at Arizona State.

## Known limits

- Feature picks in the pan frames and the map were by eye.
- The orbiter map is NASA's. India's Chandrayaan-2 imaged the site in 2021; I haven't confirmed that data is public.
- Nobody here has checked what lamps existed in 1969.
- The grain check used one frame and the green channel only.
