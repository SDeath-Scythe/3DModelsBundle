FIX

Overall: good idea and good proportions, opening 1.31 x 2.605 m. Frame stops 5 mm inside the bay. The pictures show errors.

1. MUST. Black squares where the outer strip crosses the strip over the door, left and right (02_frame, also seen in 01 and 04). `line_out_*` and `line_over_low` have their front in the same plane (y -.034, x .869 to .895, z 2.609 to 2.635).
   Fix: `line_over_low` width 2 * x1 -> 2 * (x1 - .026).
2. MUST. A thin black line down the inside of the opening (01, 07) and one on the outer side: `frame_*` ends in the same plane as `line_in_*` (x .655) and `line_out_*` (x .895), about 600 cm2 each.
   Fix: make the frame boxes 2 mm smaller there: left and right from x0 + .002 to x1 - .002, top z1 - .002.
3. SHOULD. A 5 mm slit stays open all round the door in the room: the door is 1.300 x 2.600 and nothing covers the joint (`line_in_*` starts at .655, the door ends at .650).
   Fix: let the plaster lap over the door frame: `line_in_*` 38 mm wide from x .643 to .681 and only up to z 2.593 (so it doesn't share a plane with the next one), and `line_over_low` from z 2.593 to 2.635 (42 mm). The leaves open away from it (jamb inner edge x .580), so it stays clear.
4. NICE. The side strips show a small star in the middle and half of the big stars at each edge. Shift them by half a repeat (u + .5): one row of whole big stars.
5. See courtyard-wall 1: smoother plaster.
