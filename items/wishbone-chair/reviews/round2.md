# Review round 2: wishbone-chair

Looked at: all seven pictures (01 to 07); joints also measured in the model.

## Earlier problems
- back legs do not reach the top rail: fixed. Both now end in the underside of the rail (03, 05, 07).

## Problems
1. (low) The grain on the top rail jumps at a hard, stepped line between the left leg and the Y: cross stripes on the arm, long grain in the middle (03, also 07). Change: line `from_bm("top_rail", ...)` and the bm_tube before it: draw the rail with sweep("top_rail", P, lambda t: [((.0125 + .0045 * math.sin(math.pi * t)) * math.cos(2 * math.pi * j / 16), (.0125 + .0045 * math.sin(math.pi * t)) * math.sin(2 * math.pi * j / 16)) for j in range(16)], root, m, smooth=60, uv=.7), so that the grain follows the bend.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The grain of the top rail follows the bend without a jump. Seen in the new final pictures.

Verdict: PASS
