# AS11-40-5868, original-film scan: predictions

Written Dec 27, 2026, before opening the scan. Committed before measuring.

The frame: Aldrin on the ladder, on the side of the lander facing away from the Sun. The question is what lights him.

## A correction first

The scan's numbers are proportional to how much light the film lets through. They are not proportional to scene brightness, because film has its own response curve and I don't have it. So this scan gives orderings (which surface is brighter) and exact shapes and sizes. It does not give true brightness ratios in stops.

## Test 1: glints in the shadow

A shiny surface reflecting a matte sunlit surface can't be brighter than that surface. A shiny surface reflecting a lamp shows the lamp itself, which is far brighter than anything matte.

Region: the shadowed face of the lander and Aldrin, away from edges that could catch direct sunlight.

- **If lit by sunlight bounced off the ground:** no compact spot in the region is brighter than the brightest matte sunlit surface in the frame. Count of such spots: 0.
- **If lit by a lamp:** crinkled gold foil has thousands of facets at all angles, so at least a few compact spots (under 40 pixels across) sit above that level, and many reach the scan's ceiling.
- **Pass limit for sunlight:** 2 or fewer such spots, and any found get looked at one by one for a direct line to the Sun.

## Test 2: which way the fill comes from

- **Bounce from the ground:** on Aldrin's suit and backpack, surfaces tilted down or toward open sunlit ground are brighter than surfaces tilted up. The top of the backpack and the top of the helmet are the darkest parts of him.
- **Lamp near the camera:** brightness follows how squarely a surface faces the camera. Tops are not darker than undersides at the same facing.
- **Measure:** median scan value on the backpack's top face against its back face, and the helmet's upper half against its lower half.
- **Call it for bounce if:** both tops are darker than their lower or outward partners by 15% or more in scan value. For a lamp if both are equal within 15% or brighter. Mixed is a miss for both.

The JPEG version of this test came out "not confirmed": helmet lower 0.277, upper 0.215, suit nearly even.

## What I am not testing here

Shadow-edge width. Frame 5961 already covers it, and in this frame I don't know the distance from the edge to whatever casts it.
