# Could a landmark test work? The pass rule (Dec 28, 2026)

Written and pushed before the made-up cases are run. No photograph is marked in this check.

## The test being checked

Boulders and crater rims are sighted from both pan stations (beside the lander, and at Little West crater about 55 m away). Each is triangulated, and its position is looked up on the orbiter image's feature list (`lro/bright.npy`, 2,798 bright spots; `lro/dark.npy`, 12,095 dark blobs; 0.25 m per pixel). If the photographs show the real site, the triangulated spots should land on listed features more often than chance.

The first terrain-match test failed this way: 6 of 11 matched, and random spots averaged 5.7.

## The made-up cases

- **True world.** Landmarks are drawn from the bright-spot list, 20 m to 250 m from the lander, inside both pans' fields of view. 30% of them are replaced by spots not on the list, to stand for things seen in a photograph that the list missed.
- **Chance world.** The same bearings from the lander station, but each landmark's distance is random, so its true position is not a listed feature. This also stands for a built set, whose rocks would not be on the orbiter's list.
- **What is not known, in both worlds.** Each pan's compass zero (1.5° either way), the lander pan's station (8 m either way, east and north), the Little West station (5 m either way), and each sighting (0.15° either way).
- **The analysis, as it would really be run.** Try every combination of compass zeros and station positions on a grid, and keep the one that puts the most landmarks within 2 m of a listed bright spot. The score is that count. Giving the analysis this freedom is what gives chance its opening.
- 6, 10, and 15 landmarks. 200 cases of each world for each.

## Pass rule

**The landmark test is worth running if, with 10 landmarks, the true world's score beats 95% of the chance world's scores in at least 80% of cases.**

I will also report 6 and 15 landmarks, sightings twice as loose (0.3°), and the dark-blob list in place of the bright one. Those do not change the verdict.

## What I expect

I think it fails, with the true world beating chance in well under 80% of cases at 10 landmarks. The feature list is dense, the two stations are close together, and the western half of the shared view looks nearly along the line between them, where triangulation is weakest.

If it fails, I will not run the landmark test, and I will say the size question has gone as far as these photographs allow by this route.
