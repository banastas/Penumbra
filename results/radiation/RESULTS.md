# Radiation on the way to the Moon: results (Dec 28, 2026)

Predictions: `predictions/van-allen.md`, pushed before any source was read. Arithmetic: `van_allen.py`, numbers in `results/radiation/result.json`.

## Short version

On published figures and on measurements from later flights, the belts were not a barrier to a crew in the command module, and the dose was far too low to destroy film. The worst path I could construct, straight through the thickest part of both belts and back, gives about 10 rad behind the command module wall. The path Apollo 11 is reported to have flown gives 0.2 to 0.4 rad, against a published 0.18. Black-and-white film of comparable speed needs about 3 rad of proton dose to reach the fog level NASA's film studies called seriously degrading. I found no sourced fog figure for the color film, so that part stays open.

This is arithmetic on published numbers. It shows the trip was survivable as described. It cannot show the trip was flown.

## Sources and what each gave

| Source | Who | What it gave |
|---|---|---|
| NASA SP-368, ch. 3 (Bailey, 1975) | NASA | Crew skin dose per mission: Apollo 11 0.18 rad; lowest 0.16 (Apollo 7, 8); highest 1.14 (Apollo 14). Cosmic rays: 1.0 millirad per hour between Earth and Moon, 0.6 on the surface. No major solar event during any Apollo flight. The August 1972 event, which fell between flights, would have given 360 rad to skin and 35 rad to blood-forming organs in the command module. Limits were 400 rad skin, 50 rad blood-forming organs. |
| Märki, "Radiation Analysis for Moon and Mars Missions" (2020) | Independent Swiss engineer, skeptical in tone | His own integration of the Apollo 11 path from the mission report, with ESA's SPENVIS tool and the standard belt models. Peak rates behind 4 mm of aluminum: 465 mSv/h in the proton belt, 355 mSv/h in the electron belt. The path stayed 30° to 42° off the belts' plane outbound and passed the proton belt's edge. Belt dose along the path: 39.6 mSv behind 4 mm, 2.1 mSv behind 7 mm, 0.2 mSv behind 10 mm. |
| Vadawale et al., RADOM on Chandrayaan-1 (2010) | India and Bulgaria | Measured in 2008 on repeated passes: peak about 130,000 µGy/h (13 rad/h) in the proton belt, 40,000 µGy/h (4 rad/h) in the electron belt, about 12 µGy/h on the way to the Moon, 10 to 11 in lunar orbit. The paper's body text prints the proton figure once as 1.3×10⁴; its own sentence and summary require 1.3×10⁵, which I used. Shielding of the detector is not stated in the text I read. |
| George et al., Artemis I, Nature (2024) | NASA, with DLR (Germany), ESA, and others; the M-42 detectors are DLR's | Measured in 2022 inside Orion: inner belt 0.61 to 1.96 mGy total on detectors in a body phantom; outer belt 0.06 to 0.11 mGy; peak 69 to 287 µGy/min by location; whole 25-day mission up to 13.47 mGy. Orion is far thicker than Apollo (median 25 to 45 g/cm²). |
| Lockheed-Georgia, NASA CR-61281 (1969) | NASA contractor; film developed and read at Kodak | Proton fog curves by film. Behind 5 g/cm², Plus-X reaches fog density 0.2 at about 3 rad, Panatomic-X at about 10 rad (my reading of Figure C-3). 0.2 was taken as the level that "will seriously degrade" data. |
| NASA TM X-53666 (1967) | NASA Marshall | One solar-astronomy user could tolerate only 0.1 fog density. Fast films were dropped from long orbital flights for this reason. |

Not obtained: NASA TN D-7080 (the link is dead), and three film reports that were too large or had no readable text.

## Crew

| Case | Dose |
|---|---|
| Worst case, model peak rates, only 4 mm of aluminum | 94 rad |
| Worst case, measured peak rates (RADOM), thin shielding | 14.5 rad |
| Worst case behind the command module wall | about 10 rad |
| Apollo 11 path, belts only, 7 mm wall (Märki) | 0.21 rad |
| Apollo 11 path, belts only, 20 mm wall (Märki) | 0.01 rad |
| Cosmic rays over the 195-hour mission | 0.20 rad |
| Realistic total | 0.2 to 0.4 rad |
| Published | 0.18 rad |

Worst case means 15 minutes at the peak proton rate and 60 minutes at the peak electron rate, each way. Both times are set long on purpose. Radiation sickness starts near 100 rad delivered quickly.

Two things I did not expect:

- **Cosmic rays alone account for the published dose.** 1.0 millirad per hour for eight days is 0.2 rad. On these figures the belts added little on Apollo 11, which fits a path that skirted them.
- **Wall thickness matters more than I assumed.** Behind 4 mm of aluminum the worst case is 94 rad, close to the sickness threshold. A thin-walled craft flown through the middle of the belts would have been dangerous. The claim that the belts are harmless is wrong; the claim that this craft on this path got through is what the figures support.

## Film

Film rode in the command module for the transit, so its dose is close to the crew's.

| Film dose | Plus-X fog | Panatomic-X fog |
|---|---|---|
| 0.18 rad (the crew's) | 0.012 | 0.004 |
| 1 rad (five times that, for thin spots) | 0.07 | 0.02 |
| 5.7 rad (five times the highest Apollo crew dose) | 0.38 | 0.11 |

Against a limit of 0.2, the film on Apollo 11 was 3 to 17 times under on the faster film. Fog of 0.01 to 0.07 is measurable with instruments and not visible damage. An earlier search result said radiation "was found to register on flight film during the early Apollo flights"; that fits measurable, small fog. I could not read that report.

## Predictions scored

1. Published dose 0.1 to 0.5 rad: **held** (0.18).
2. Worst case under 50 rad: **held behind the command module wall** (about 10). It would have missed with a 4 mm wall (94).
3. Realistic case within a factor of 5 of published: **held** (1.1 to 2.3 times).
4. A later instrumented flight under 5 rad in the belts: **held**, with a caveat. Artemis I measured 0.06 to 0.2 rad, behind much heavier shielding than Apollo's. RADOM's thin-shield peak rates give about 3 rad for a 15-minute pass through the proton belt's peak.
5. Film below visible fog by a factor of 2 or more: **held for black-and-white film; open for color.**

## Limits

- **Command module wall thickness is not sourced.** I remembered 7 to 8 g/cm². Märki cites about 2 g/cm² (7.4 mm of aluminum). The results above are given for both, and the conclusion is the same for both.
- **No fog figure for color film.** The lunar-surface color film was a fast Ektachrome, as I remember it. Color film is generally more sensitive to fog than black-and-white of the same speed. With a margin of 3 to 17 on Plus-X, I expect it to pass, and I have not shown it.
- **The films in the Lockheed report are not the Apollo 11 stocks.** They are Kodak films of similar kind and speed. Fog was measured with protons, which is the right radiation for behind-the-wall dose.
- **The belt models and most belt measurements come from space agencies.** The two cross-checks that do not rest on 1969 NASA figures are RADOM (India and Bulgaria) and the German and European detectors on Artemis I.
- **My fog readings are taken off a printed graph,** good to perhaps 20%.
- **The belts vary.** The outer belt changes by large factors with solar activity. A factor of 3 either way on the belt part does not change the conclusion; a factor of 10 at a 4 mm wall would.
- **A large solar flare was the real danger,** and none occurred during a flight. That is luck, and the sources say so.
- **The lunar module and suits were thin.** On the surface the only source is cosmic rays at 0.6 millirad per hour, so thin walls did not matter there without a flare.

## What this does to the three ideas

- **The crew could not have survived the belts:** not supported. Worst case behind the wall is about 10 rad.
- **The film was destroyed by radiation, so the official pictures are substitutes:** not supported for black-and-white film; expected and not shown for color.
- **The landing happened without people:** this test says nothing about it.
