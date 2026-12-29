# Could a landmark test work? (Dec 28, 2026)

Pass rule: `predictions/landmark-power.md`, pushed in `9c1e928` before the made-up cases were run. Code: `lmk.py`. Numbers: `power.json`. No photograph was marked.

## Result

**No. The landmark test is not worth running.** With 10 landmarks, the true world beat chance in 4% of made-up cases. The rule asked for 80%. A fairer rerun reached 9% to 18%.

Chance does as well as the truth because the analysis has to be free to adjust each pan's compass zero and each station, and with that freedom some adjustment always puts about half the landmarks on a listed feature.

## As planned

Score = the most landmarks that land within 2 m of a listed feature, over every compass zero and station tried.

| Feature list | Landmarks | Sighting error | Median score, true world | Median score, chance | True world beats 95% of chance in |
|---|---|---|---|---|---|
| Bright spots | 6 | 0.15° | 4 | 4 | 4% |
| Bright spots | 10 | 0.15° | 5 | 5 | 4% |
| Bright spots | 15 | 0.15° | 5 | 5 | 4% |
| Bright spots | 10 | 0.30° | 5 | 4 | 3% |
| Dark blobs | 10 | 0.15° | 9 | 8 | 4% |

## The planned run was unfair to the true world, so I reran it

The true world scored no better than chance at all, which should not happen. The cause: my search moved the stations in steps of 5 m and 8 m, against a 2 m tolerance, so it could not find the right answer even when there was one.

Rerun, added after seeing the first result: both stations taken as known to about 1 m and searched in 1 m steps. That is more than is really known.

| Feature list | Landmarks | Sighting error | Median score, true world | Median score, chance | True world beats 95% of chance in |
|---|---|---|---|---|---|
| Bright spots | 10 | 0.15° | 5 | 4 | 9% |
| Bright spots | 15 | 0.15° | 6 | 5 | 16% |
| Bright spots | 10 | 0.05° | 5 | 4 | 18% |
| Dark blobs | 10 | 0.15° | 8 | 8 | 4% |

Still far short of 80%, even with sightings three times sharper than I expect.

## Why it cannot work from these two pans

- **The baseline is short.** The stations are about 55 m apart. A quarter of a degree of error in the angle between two sightings moves a landmark 150 m away by about 2 m in range, and one 250 m away by about 5 m.
- **The compass zeros are loose.** Each is known to about 1.5°, so the analysis must try a range of them. Each trial moves every landmark by meters.
- **The feature list is dense.** 6% of the map is within 2 m of a listed bright spot and 23% within 2 m of a dark blob.
- **Half the shared view is nearly useless.** Looking west from either station is looking along the line between them.

## What I had predicted

That it would fail, well under 80%. It did. I did not predict that my own planned run would be unable to find a true answer; that was a flaw in the check, caught because the result looked wrong.

## Settled on the way

The first terrain-match test had fitted the Little West station at 59 m east and 10 m south of the lander, with 5961's axis at 285.8° (`pan/station.json`). The photographer's shadow in 5961 gives 54 m east, 10 m south, and 287.5°. Those agree. The position guessed for the height map check (55 m east, 4 m north, 272.5°) was about 14 m too far north. Its Little West figures have not been recomputed.

## What this means for the size question

By this route it has gone as far as these photographs allow. What is shown: the far ground is not a flat backdrop. What is not shown: how far away the skyline is. A longer baseline would change that. The moonwalk has no pair of pans much farther apart than these two, so it would have to come from another mission's photographs.

## Departures

- The rerun is not in `lmk.py` or `power.json`. It was `lmk.py` with the station search set to ±2 m in 1 m steps and the station errors to 1 m, 100 cases per row. Its numbers are only in the table above.
- "A longer baseline from another mission" is a suggestion, not something checked.
