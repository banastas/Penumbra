# Independent re-marking (Dec 28, 2026)

Predictions: `predictions/independent-remarking.md`, pushed in `59b93dc` before any marker was started. Scoring: `remark_measure.py`. Each marker's file is kept as returned in `marker1.json` to `marker6.json` (1 to 3 marked the drawn scenes, 4 to 6 the photographs).

Six fresh agents marked the frames from a kit outside this repo. They had the pictures under neutral names, a viewing tool, and a description of which points to mark. They had no marks, no truth, no results, and no mention of Sun heights.

## Result

Sun height from each set of marks. "Me" is my original marking.

| Frame | Me | Marker a | Marker b | Marker c | Spread | Median | True | Flagged (spread over 2°) |
|---|---|---|---|---|---|---|---|---|
| 9011 | 16.9° | 16.8° | 12.5° | 11.3° | 5.6° | 14.6° | 20.5° | yes |
| 9012 | 13.9° | 13.9° | 14.0° | 13.9° | 0.1° | 13.9° | 13.8° | no |
| 9013 | 11.3° | 17.2° | 16.1° | 17.0° | 5.9° | 16.5° | 15.4° | yes |
| 9014 | 21.8° | 21.1° | 20.8° | 21.1° | 1.0° | 21.1° | 21.6° | no |
| 9015 | 18.0° | 17.7° | 17.9° | 17.7° | 0.3° | 17.8° | 17.8° | no |
| 9016 | 17.4° | 17.7° | 18.0° | 17.3° | 0.7° | 17.6° | 17.8° | no |
| 5931 | 17.3° | 16.9° | 17.7° | 16.7° | 1.0° | 17.1° | (Sun 14.1° to 15.1°) | no |
| 5920 | 21.7° | 17.4° | 18.7° | 17.1° | 4.6° | 18.0° | (Sun 14.1° to 15.1°) | yes |

## Predictions scored

1. **The warning catches both failures: held.** Spread 5.6° in 9011 and 5.9° in 9013.
2. **Quiet on good scenes: held.** All four good scenes had a spread of 1.0° or less.
3. **Median within 1.5° in five of six: held, exactly five.** The miss is 9011, where the median is 5.8° low.
4. **Shadow ends hard for everyone: missed.** 24 of the fresh markers' 36 shadow ends were within 20 px. I predicted fewer than 18. They marked shadow ends better than I did (I had 1 of 12). Arm ends: 33 of 36, as predicted.
5. **5931: held.** All three gave a number, spread 1.0°, median 17.1°.
6. **5920 flagged: held.** Spread 4.6°.

Five of six held.

## What the drawn scenes show

- **Disagreement is a working warning.** It flagged both bad scenes and none of the good ones. Six scenes is a small sample.
- **The warning does not fix the answer.** In 9013 the three fresh markers were right and I was the one who was wrong; the median landed 1.1° from the truth. In 9011 nobody was right. The top arm's shadow end is hidden behind a ridge. All three fresh markers said so and flagged that point unsure; two guessed where it should be and were 225 to 231 px off. Every set came out 3.6° to 9.2° low.
- **So a flagged frame should be dropped, not averaged.**
- **The markers' own "unsure" flags were informative.** Every drawn-scene mark more than 50 px off was flagged unsure by the marker, except one (54 px, cost 0.5°).

## The two real frames

By the rules I wrote in advance:

- **5920 is flagged.** Its 21.7° is dropped. That number was my marking, not the frame.
- **5931 is not flagged.** Four independent readings fall between 16.7° and 17.7°. The median, 17.1°, is inside the 12° to 17.5° range I set, so the rule that would have ruled out marking error is not triggered.

What I see beyond those rules, noted after the fact:

- **On 5920 the disagreement is between me and the three fresh markers, not among them.** They gave 17.1°, 17.4°, and 18.7°. My mark for the shadow of the cloth's top edge was about 60 px to the left of theirs, and that alone moved the answer about 4°. A frame where 60 px moves the answer 4° is fragile whoever marks it.
- **Both frames now read about 17° to 18°, roughly 2° to 3.5° above the Sun's computed height.** On 5931 that is repeatable across four markers, so random marking error does not explain it there.
- **Repeatable is not the same as right.** In 9011 every marker was wrong in the same direction. A shared mistake passes this test. On 5931 the candidates for a shared error are the skyline (the camera's pitch is read off the horizon, I allow ±2° on it, and pitch error passes almost straight into Sun height), a shared misreading of the loop's shadow (two of three markers flagged it unsure), or a light that is not where the Sun was.
- **The gap is not large against the bar.** 5931's original 68% bar, which includes the ±2° skyline allowance, was 15.9° to 18.8°. The top of the Sun's range is 15.1°.

I do not think this settles 5931 either way. It narrows the question to the camera's pitch.

## Departures and limits

- The fresh markers are the same model as I am. They are independent of this conversation and of my marks, not of my habits. A different kind of marker (a person) would be a stronger check.
- Blindness depended on the kit holding nothing to peek at and on instructions not to look elsewhere. All six reported staying inside their own folders. I did not audit their transcripts.
- I told the photograph markers roughly where each object is and that shadows fall to the left. I did not tell them where any shadow point is.
- The photograph kit was stored at half resolution (2 px per sample). The drawn scenes are stored at quarter resolution, as drawn.
- The warning threshold (2°) was fixed in advance. I did not tune it.
