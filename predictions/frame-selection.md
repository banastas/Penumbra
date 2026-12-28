# Frame selection for the Sun's-height rerun

Written 2026-12-28, before any of these frames is measured.

## Why

The ten-frame pilot picked frames by a counting rule and ended up measuring rocks. The synthetic test showed rocks read about 2.6° high with a 3.5° spread, while poles read within 0.3°. This pass picks frames by what is in them.

## How

All 121 frames of magazine 40 (AS11-40-5850 to 5970) were viewed as the archive's small previews (1100 × 1240 px), first twelve to a sheet, then 32 of them at full preview size. `sheets.py` builds the sheets.

A frame qualifies when it shows two or more tall man-made objects on the ground, each with its top, its base, and its full shadow inside the frame.

## Result

121 viewed, 0 not viewed. 4 qualify, 7 are borderline, 110 are out.

Most frames fail for one of three reasons: no standing object (terrain, close-ups, the lander from below), one object only, or the shadow leaving the frame. The last is the common one. Shadows are about four times as long as the object is tall, so any object near the frame edge on the down-Sun side loses its shadow tip.

### Qualify

| Frame | Camera position | Objects | Shadows run | Doubt |
|---|---|---|---|---|
| 5931 | North of the lander, about 10 m back | Close-up camera on its stand (top, base, tip all clear); the lander itself; collector staff | Left | Lander shadow tip is in frame, but matching a point on the lander to its shadow point needs the full scan. Staff shadow passes behind a leg. |
| 5948 | Experiment site, south of the lander | Seismometer antenna (leaning); close-up camera by the lander; flag; TV camera stand; Aldrin | Left | Aldrin's shadow leaves the frame. The far objects' shadows are too thin to confirm on the preview. |
| 5950 | Experiment site, a few steps from 5948 | Seismometer antenna; close-up camera; flag; TV camera stand | Left | Same as 5948: thin far shadows not confirmed. |
| 5920 | At the lander's footpad, looking west | Collector staff with a long clear shadow; TV camera stand; flag | Left | Staff shadow tip may be hidden behind the lander leg. Flag top partly hidden by a strut. |

5948 and 5950 are the most useful. Each holds objects from about 3 m to about 25 m from the camera in one frame.

### Borderline

| Frame | Why borderline |
|---|---|
| 5905 | Flag with full shadow, tip close to the left edge. One object. |
| 5916 | Collector staff, shadow reaches the right edge. One object. |
| 5886 | Flag and collector staff. Flag shadow probably leaves the frame. |
| 5946 | Aldrin and seismometer, close-up camera behind. Aldrin's shadow leaves the frame. |
| 5949 | Aldrin, flag, lander. Aldrin's shadow reaches the left edge. |
| 5952 | Laser reflector (low) and close-up camera. Lander legs cut off. |
| 5967 | Collector staff, leaning, and TV camera stand. Shot through the lander window. 5968 to 5970 are the same view. |

### Out, with reason, for frames that look promising

- 5872, 5873: Aldrin and the collector, both shadows leave the right edge.
- 5874, 5875: flag and Aldrin, both shadows leave the right edge.
- 5902, 5903: Aldrin alone, shadow leaves the frame.
- 5927, 5929: lander with Aldrin inside its shadow.
- 5943 to 5945: Aldrin carrying the packages, shadow leaves the right edge.
- 5963, 5964: Aldrin with the core tube, shadow leaves the left edge and hides the tube's.
- 5961, 5962: the lander from the east crater, about 60 m away. Shadows fall straight away from the camera and hide behind the objects.

## Positions

The usable frames come from three spots: north of the lander (5931), the footpad (5920, 5905, 5916), and the experiment site to the south (5946 to 5952). They are within roughly 25 m of each other. The one distant viewpoint, the east crater, has the wrong geometry.

So the between-position comparison has a short baseline. The better test of a nearby lamp is inside 5948 and 5950, where objects sit at very different distances in the same frame.

## Limits

- Chosen from previews. Thin shadows of far objects can't be confirmed until the full scans are open, so a "qualify" frame can still drop out.
- I chose the frames and I will mark them. The list is fixed here so it can't change after measuring.
- Positions and distances are my estimates from the pictures, not from a site map.
