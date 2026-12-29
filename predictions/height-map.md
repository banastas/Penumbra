# Height map check on the raised skyline: predictions (Dec 28, 2026)

Written and pushed before the height map is downloaded or opened.

## Why

The horizon audit found, from the photographs alone, a skyline 0.8° above level at Little West crater and 1.2° beside the lander. It could not see a one-way slope at all, and its result rests on the lens having little distortion. NASA's LRO team publishes terrain heights for the site at 2 m per pixel, made from orbit 40 years later. That map knows nothing about the photographs.

File: `NAC_DTM_APOLLO11.TIF` (112.67 MB) with its label `NAC_DTM_APOLLO11.LBL`, from `pds.lroc.im-ldi.com`. Kept in `lro/`, which Git ignores.

## What is already fixed

The photograph side of every comparison is in the repo as of `0b610cf`: the raises (`results/horizon/pans.json`) and the matches and skylines they came from. Nothing on that side will be changed.

## What will be done

1. **Place the stations.**
   - Lander: 0.67416° N, 23.47314° E. That is the LRO team's published position as I remember it, not looked up today. Armstrong's pan was taken within a few tens of meters of the lander; I will use the lander's position and repeat everything with the station moved 20 m north, south, east, and west.
   - Little West: find the crater in the height data east of the lander, and put the station 65 m from the lander on the line toward the crater's centre (65 m is the distance the lander's size in 5961 gave). Repeat with the station moved 15 m each way.
   - Camera 1.4 m above the ground at the station.
2. **Compute the terrain's skyline.** For every bearing, the highest angle the ground reaches above level as seen from the camera, allowing for the Moon's curve. Ground closer than 30 m is left out, because at 2 m per pixel the map cannot be trusted for small nearby rises; I will also report 60 m and 100 m.
3. **Fit the same cone to it** over the same spread of bearings each pan covered, so the terrain's raise and the photographs' raise are the same kind of number.
   - Bearings: 5906 looks straight down-Sun (its own shadow is centred), which I take as due west, give or take 3°. The pan's links give the other frames from there. At Little West, the lander's bearing from the station fixes 5961, and the links give the rest.
4. **Slope to the west.** Fit a flat plane to the ground from 10 m to 300 m out, in the quarter facing west, from each station.
5. **Do the bumps match?** Compare the shape of the photographed skyline (height against bearing, after taking out the fit) with the terrain's. Slide one along the other by up to 15° and see whether the best match is near zero and stands out from the matches at wrong bearings.

## Predictions

1. **The terrain's skyline is raised beside the lander, but by less than the photographs say.** Terrain raise between 0.3° and 0.9°.
2. **Same at Little West.** Terrain raise between 0.3° and 0.9°.
3. **Agreement.** At Little West the terrain raise is within 0.4° of the photographs' 0.82°. Beside the lander it falls short of the photographs' 1.20° by 0.3° to 0.9°.
4. **No real slope to the west.** The ground within 300 m to the west rises or falls by less than 1° at both stations.
5. **The bumps match only weakly.** I expect the map to be too coarse for the fine shape of the skyline. Correlation at the best slide between 0.2 and 0.7 at Little West, with the best slide within 5° of zero.
6. **Station position does not matter much.** Moving a station by the amounts above changes its terrain raise by less than 0.3°.

## How I will read it

- **Terrain raise within 0.4° of the photographs' at a station:** the raised skyline is confirmed there by a source that has nothing to do with the photographs or the lens.
- **Terrain raise more than 0.4° below the photographs':** part of the photographs' raise is something else, most likely the lens, and the head-top corrections from the audit should be cut to the terrain's figure.
- **Terrain raise near zero (under 0.2°) at both stations:** the audit's finding is wrong, and I will say so.
- **A westward rise of 1.5° or more:** that alone would explain most of the 17° readings.
- **Bumps:** a clear match (correlation above 0.6, best slide near zero, well above the wrong-bearing matches) would mean the photographed skyline has the shape of the real ground at that spot, which was not mapped at this detail in 1969. A weak or absent match means nothing either way, because the map may simply be too coarse. I will not read a weak match as evidence against the photographs.

## Known limits, stated now

- The shadows in the head-top frames fall 5 m to 8 m from the photographer. The map cannot show the slope of ground that close.
- The map's height error is probably around a meter. At 100 m that is 0.6°; at 500 m, 0.1°. A skyline formed by ground closer than about 100 m is poorly tested.
- The skyline of a bumpy surface is always a little above level, because it is the highest thing in each direction. A small positive raise is expected of any terrain and is not by itself a confirmation. The size is what matters.
- If the file is compressed in a way my reader cannot handle, I will write a reader. I will not install anything.
