FIX

Overall: a good match for the washing machine, right size (0.596 x 0.580 cabinet x 0.850 m), clear panel text ("1:10", "DRY COTTON", "READY"), and the moves clear everything. Same fault as the washing machine: the drum is walled off. The repo check prints PASS.

## Must
1. The door opens onto a flat white wall, not onto the drum. The part `cabinet` still has a front wall: it is a closed rounded box in x and y, with a solid wall at y -0.270 to -0.260 over z 0.022 to 0.826. A ray through the middle of the door hole hits `cabinet` at y -0.270; the drum back is at y 0.150. So the drum, holes and paddles are never seen.
   Fix (`_shared/appliance.py`, for both machines): make `cabinet` a U with no front wall: left side, back, right side, 0.010 thick, both ends stopping at y F + 0.0185 (-0.2715), just behind the `front` plate (ends at -0.272), and close the two cut ends. Tried in a copy: the drum, holes and paddles then show well, both with the door open and through the glass, and the door touches nothing but its own hinge from 0 to -110 degrees.

## Should
1. It is two kinds of dryer at once: a water drawer (the kind that collects the water) and an `air_outlet` pipe 0.104 wide on the back (the kind that blows the damp air out). A real one has one or the other.
   Fix: drop `air_outlet`, since the button says "Pull the water drawer". Then the back plate can stay as it is.
2. `power_cord` ends in mid-air at z 0.239 with a cut end.
   Fix: the same plug as on the washing machine: box 0.024 x 0.020 x 0.036 with two pins of radius 0.0022, length 0.019.

## Could
1. With the dark cabinet colour (#2b2e31) the black mark on the dial can't be seen. Give the knob `plastic_grey`.
2. When both machines stand side by side, a real pair opens away from each other: hinge the dryer on the right (mirror the x of `door` parts, turn +110).
