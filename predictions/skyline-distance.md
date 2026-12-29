# The distance to the skyline, from two stations: predictions (Dec 28, 2026)

Written and pushed before the two pans' skylines are compared with each other.

## Why

The scene-size test showed the far ground is not a flat backdrop. It could not say how far away the skyline is, so it could not rule out a built set whose floor ends at a real rim. This test goes for the distance itself.

## The idea

The pan beside the lander (5906 to 5911) and the pan at Little West crater (5956 to 5961) were taken about 55 m apart. Both show the skyline from west through north to northeast. A bump on the skyline that is 4 km away sits at nearly the same compass bearing from both stations: under 1° apart. A bump on a rim 100 m away would sit about 30° apart, and would look about twice as wide from the nearer station.

So: line the two photographed skylines up by compass bearing, and see how far one has to be slid to match the other.

## What I have already seen, stated now

- **Each pan's compass zero.** Two frames show the photographer's own shadow, which points directly away from the Sun: 5906 (shadow 2.0° right of the frame's axis) and 5961 (17.5° left). Taking down-Sun as 270° in both puts 5906's axis at 268.0° and 5961's at 287.5°.
- **That disagrees with the height map check.** There I placed the Little West station by guess at 55 m east and 4 m north of the lander, which put 5961's axis at 272.5°. The shadow says 287.5°, which moves the station to about 54 m east and 10 m south. I saw this 15° difference before writing these predictions. I am using the shadow for both pans because it does not depend on where the station is. If the shadow reading of 5961 is wrong, every slide below is off by the same amount, and prediction 4 is there to catch that.
- **I have not compared the two photographed skylines in any way.**

## What the height map says to expect

Terrain skyline from the lander and from the shadow-placed Little West station (`dtm.skyline`, camera 1.4 m up). "Slide" is the Little West bearing minus the lander bearing for the same piece of skyline. It is negative because Little West is to the east.

| Bearing from the lander | Skyline distance from the lander | From Little West | Slide expected |
|---|---|---|---|
| 4° to 20° | 3.0 km to 5.0 km | 2.9 km to 5.0 km | −0.6° to −1.0° |
| 36° to 52° | 390 m to 450 m | 360 m to 410 m | −6° to −8° |
| 340° to 352° | 480 m to 700 m | 170 m to 180 m (different ground) | No match expected |
| 250° to 310° | 60 m to 220 m | 100 m to 250 m (different ground) | No match expected |

A built set no more than about 150 m across would give slides of 20° or more everywhere, and no sector where the same bump sits at the same bearing.

## What will be done

1. **Profiles.** Each pan's skyline as height against compass bearing, from the linked frames already in the repo (`hm.photo`), zeros from the shadows as above. Each frame's own straight-line trend is removed first, so link errors between frames do not pass for bumps. Sampled every 0.05°.
2. **Matching.** For each 10° window of the lander pan's skyline, stepped by 2°, slide the Little West skyline from −30° to +30° and take the correlation at each slide.
3. **A clear match** is a peak correlation of 0.7 or more that beats every rival peak 3° or more away by at least 0.15. I set this bar because in the height map check, wrong bearings matched as well as right ones.
4. **Distance.** For a clear match, distance = the baseline's length across the line of sight, divided by the slide. Each compass zero is good to about 1.5°, so slides are good to about 2°. With a baseline near 50 m that means the test can tell "nearer than about 1 km" from "farther," and cannot tell 2 km from 5 km.

## Predictions

1. **A clear match exists in the far sector.** At least one window centered between 5° and 15° gives a clear match.
2. **Its slide is small.** Between −3° and +1.5°. That puts the skyline there farther than about 1 km.
3. **The middle sector slides more.** If any window centered between 36° and 50° gives a clear match, its slide is between −4° and −11°. I am not confident there will be a clear match there; the two pans only just overlap.
4. **The west does not match at a small slide.** No window centered between 250° and 310° gives a clear match with a slide inside ±1.5°. The terrain says the two stations see different nearby ground there. This is also the check on the compass zeros: a wrong zero cannot make the far sector match at a small slide and the near sector not.
5. **Most windows give no clear match.** Fewer than a third of all windows.

## How I will read it

- **Clear match in the far sector, slide inside ±3°:** the skyline there is more than about 1 km away. No built set does that. I will state the lower bound on distance and not a distance.
- **Clear matches, all with slides of 10° or more, or matched bumps clearly wider from one station:** the skyline is near. I will say so.
- **No clear match anywhere:** the test says nothing. I will not fall back to weaker matches.
- **A clear match in the far sector but also clear small-slide matches in the west:** suspicious, since the terrain says the west should not match. I would treat it as the method matching something other than terrain (lens or linking pattern shared by both pans) and call the test inconclusive.

## Limits, stated now

- The stations are placed from the lander's apparent size and the shadows. The lander pan's own station is only known to be "beside the lander"; I take it as the lander's position, good to perhaps 15 m. That changes distances by up to a third and does not change near against far.
- The frame that would cover 15° to 33° from the lander station (5910) has no skyline in the linked set. The far sector is covered only from 2° to 15°.
- A match shows the same shape at the same bearing. It does not by itself show what the shape is made of.
- The lunar mare is very flat. The skyline's bumps are a few hundredths of a degree to a few tenths, close to the size of the errors in linking frames.
