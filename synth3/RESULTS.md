# Synthetic test 3: one object, two matched points (Dec 28, 2026)

Predictions: `predictions/synthetic-test-3.md`, pushed in `7a5441f` before any scene was drawn. Scenes: `synth3.py`. Measurement and scoring: `synth3_measure.py`. Marks were measured and saved to `measured.json` before `truth.json` was opened.

## Result

| Scene | Distance | Planes apart | Measured (68% bar) | True | Error | In bar | Mark errors, px (arm 1, its shadow, arm 2, its shadow) |
|---|---|---|---|---|---|---|---|
| 9011 | 12.8 m | 2.0° | 16.9° (14.6 to 19.0) | 20.5° | −3.6° | no | 5, 88, 10, 21 |
| 9012 | 11.9 m | 2.2° | 13.9° (13.3 to 14.2) | 13.8° | 0.0° | yes | 9, 43, 6, 15 |
| 9013 | 10.9 m | 3.1° | 11.3° (10.3 to 12.4) | 15.4° | −4.1° | no | 9, 259, 9, 36 |
| 9014 | 10.3 m | 2.4° | 21.8° (20.9 to 22.2) | 21.6° | +0.3° | yes | 13, 23, 18, 33 |
| 9015 | 9.7 m | 2.3° | 18.0° (17.2 to 18.6) | 17.8° | +0.2° | yes | 12, 47, 11, 40 |
| 9016 | 9.8 m | 5.0° | 17.4° (16.4 to 18.5) | 17.8° | −0.4° | yes | 11, 64, 6, 21 |

Median error 0.33°. Worst 4.1°. All six scenes passed the stable rule.

Fed the true points, the method returns the true height to two decimals in all six scenes. Every error above comes from my marks.

## Predictions scored

1. **Marks all within 20 px: missed.** 13 of 24. All 12 marks on the arms were within 18 px. Only 1 of 12 shadow ends was within 20 px. Ten were 21 to 88 px off and one was 259 px off.
2. **Median error 1° to 3°: missed.** It was 0.33°, better than I predicted.
3. **At least one scene off by more than 3°: held.** Two were (3.6° and 4.1°).
4. **Truth inside the bar in four or more: held.** Exactly four.
5. **A stable scene off by more than 3°: held.** Both bad scenes passed the stable rule, with bars 4.3° and 2.1° wide.
6. **Close planes give larger errors: held, weakly.** Five scenes under 4° apart averaged 1.6° error. The one scene over 4° had 0.4°. One scene on one side is thin support.

## What happened

The errors are not spread evenly. Four scenes are within 0.4°. Two are off by about 4°. In both bad scenes the mark that failed is the shadow end of the top arm: 88 px off in 9011 and 259 px off in 9013. In 9013 I took the far end of the staff's shadow line for the arm's shadow end. They are different points.

Shadow ends are the weak marks. The arms are bright, sharp, and easy to mark. Their shadows fall on rolling ground 10 m away, seen at a shallow angle, and the end smears along the ground.

Mark error alone does not predict the result. Shadow marks 40 to 64 px off in 9012, 9015, and 9016 cost 0.4° or less. An 88 px miss in 9011 cost 3.6°. 9011 had the two planes closest together (2.0°).

The error bar assumes marks are good to ±15 px. My shadow marks were not, so the bar is too narrow whenever a shadow end is misplaced. It caught none of the two failures.

## What this means for the two real frames

The outcome falls between the cases I wrote down in advance.

- **One object is not the problem by itself.** With correct points the answer is exact, and with ordinary marks four of six scenes came within 0.4°. I predicted 1° to 3° and was wrong.
- **One misplaced shadow end is enough for a 4° error, and nothing in the method flags it.** This happened in two of six scenes with thin, clean arms, which is the easy case.
- **5931 (17.3°, Sun at 14.1° to 15.1°):** 2.2° to 3.2° high. That is inside what one misplaced shadow end did here. This frame says nothing either way.
- **5920 (21.7°):** about 7° high. That is larger than either failure here. Both of its shadow marks were flagged unsure before measuring, on a flag whose cloth shadow is much harder to match than a thin arm. A matching error larger than 259 px is plausible there but I have not shown it. This test does not explain 5920.
- **The real-frame bars were too narrow** for the same reason as here. The stable rule (bar 6° or less) passed both failures and should not be used as a quality test.

The scoring of the four-frames test stands as written: the predictions missed. What this test adds is that the miss is the size this method produces from marking error on sunlit scenes, for 5931 at least.

## Departures and limits

- Six scenes is a small sample. Two failures in six is not a rate.
- The light always came from the side (60° to 120° off the view direction). Other directions are untested.
- Drawn shadows are hard-edged. Real shadow ends on film are softer, which should make marks worse, not better.
- I marked each scene once. I did not go back and re-mark after seeing the truth.
