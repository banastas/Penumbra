# Clean rerun of the pan scale check: results (Dec 28, 2026)

Predictions: `predictions/pan-scale-rerun.md`, pushed as `61f2ff3` before the frames were downloaded.

## Short version

**The focal length is cleared.** Two pairs passed the usable-pair rule set in advance, and together they give **1.020 × 61.1 mm (62.3 mm)**, with a resampled 68% range of 1.014 to 1.025. At 1.16, the ratio that would be needed to turn the 17° readings into 14.6°, the misfit is 2.2 times worse. All 5 predictions held.

A 2% longer focal length would lower a 17.0° reading to about 16.7°. It does not explain the gap to the Sun's 14.1° to 15.1°.

## What was run

- Armstrong's pan beside the lander, AS11-40-5905 to 5914: 10 frames, 9 neighboring pairs. The plan was 5905 to 5915; Wikimedia rate-limited the eleventh file three times and I ran without it.
- Everything automatic: frame centre and scale from the cross marks, skyline fit, feature matching in both directions, and the search aim. No by-eye tie points. No match dropped for disagreeing with a focal length.
- Each pair fitted with a rotation plus one camera-movement number, at trial ratios 0.80 to 1.30.

## Cross marks

Ten frames, 8 to 20 crosses found on each. Spacing across averages 751.48 px and up-down 751.98 px. The largest departure from 752.25 px is 0.18%, and the largest difference between the two directions on any frame is 0.14%. The copies are not stretched.

## Pairs

| Pair | Two-way matches | Span (px) | Best ratio | Misfit at best | At 1.00 | At 1.16 | Usable |
|---|---|---|---|---|---|---|---|
| 5905 → 5906 | 21 | 3,072 | 0.815 | 36.5 | 37.9 | 39.8 | No (misfit) |
| 5906 → 5907 | none | | | | | | No (search could not be aimed) |
| 5907 → 5908 | 49 | 1,734 | 0.995 | 4.20 | 4.20 | 6.44 | No (misfit) |
| 5908 → 5909 | 49 | 1,650 | 0.985 | 6.17 | 6.21 | 8.73 | No (misfit) |
| 5909 → 5910 | 28 | 828 | 1.065 | 2.83 | 2.88 | 3.02 | No (span, misfit) |
| 5910 → 5911 | 43 | 1,554 | 1.020 | 2.35 | 2.44 | 4.60 | **Yes** |
| 5911 → 5912 | none | | | | | | No (search could not be aimed) |
| 5912 → 5913 | none | | | | | | No (search could not be aimed) |
| 5913 → 5914 | 48 | 1,806 | 1.020 | 2.01 | 2.17 | 4.86 | **Yes** |

Misfit in px rms. Joint over the two usable pairs (91 matches): ratio **1.020**, misfit 2.18 px at best, 2.30 px at 1.00, 4.74 px at 1.16.

The pairs that failed the rule were not used. For what it is worth, the two with enough matches to say anything (5907 → 5908 and 5908 → 5909) also sit near 1.00 and are worse at 1.16. 5905 → 5906 is a mismatch: 5905 is the flag frame and the automatic aim there was weak (6 coarse matches agreeing).

## Predictions

| # | Prediction | Result |
|---|---|---|
| 1 | Cross spacing agrees within 0.3% between directions and within 0.5% of 752.25 px | Held (0.14%, 0.18%) |
| 2 | At least 2 of the pairs usable | Held (2 of 9) |
| 3 | Joint ratio 0.97 to 1.04 | Held (1.020) |
| 4 | Misfit at 1.16 at least twice the best | Held (2.2 times) |
| 5 | Resampled 68% range narrower than ±2% | Held (about ±0.6%) |

## Limits

- Two usable pairs is the minimum I asked for. Both give the same number, but it is a thin base.
- The resampled range covers matching noise only. It does not cover a shared bias in the method. On made-up points the method came back within 2% of the truth at this ratio, so I would put the real uncertainty at about ±2%, not ±0.6%.
- The misfit at 1.00 (2.30 px) is barely worse than at 1.02 (2.18 px). The test separates 1.02 from 1.16 clearly. It does not separate 1.02 from 1.00.
- Three frames have little or no sky (5910, 5912, and the pairs around them), so the "below the skyline" rule had to take the skyline from the other frame of the pair, or the pair was skipped.
- Lens distortion and the exact frame-centre position are still not covered.
- The first check's clean pair (1.01, after the fact) agrees with this, for what an after-the-fact number is worth.

## What this means for the 17° readings

The focal length is off the suspect list. What is left that the shadow-lines reading on 5931 (16.8°) and the head-top readings (median 17.0°) could share: the horizon fit. What could affect each separately: ground slope under the shadows, a fuzzy shadow mark on 5931, and the body measurements for head-top.

## Files

`pan_clean.py` (fit, usable-pair rule, made-up-points run), `pan_clean_geo.py` (centres, cross spacing, skylines), `pan_clean_real.py` (matching and solve), `results/panscale2/geo.json`, `results/panscale2/matches.json`, `results/panscale2/result.json`. The JPEGs are in the ignored `pan2/` folder.
