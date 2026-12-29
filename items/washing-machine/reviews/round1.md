FIX

Overall: size is right (0.596 x 0.580 cabinet x 0.850 m), the panel text is clear ("0:45", "COTTON 40", "READY", no overlap) and door and drawer turn and slide the right way. But the drum is walled off. Checked by eye, in the mesh and with a moves sweep. The repo check prints PASS.

## Must
1. The door opens onto a flat white wall, not onto the drum. The part `cabinet` still has a front wall: it is a closed rounded box in x and y, with a solid wall at y -0.270 to -0.260 over z 0.022 to 0.826. A ray through the middle of the door hole hits `cabinet` at y -0.270; the drum back is at y 0.150. So the drum, holes and paddles are never seen, and behind the glass there is only a pale disc. The door glass also cuts 22 mm into that wall when closed (glass reaches y -0.248).
   Fix (`_shared/appliance.py`, for both machines): make `cabinet` a U with no front wall: left side, back, right side, 0.010 thick, both ends stopping at y F + 0.0185 (-0.2715), just behind the `front` plate (ends at -0.272), and close the two cut ends. Tried in a copy: the drum, holes and paddles then show well, both with the door open and through the glass, and the door touches nothing but its own hinge from 0 to -110 degrees.

## Should
1. Hose and cord end in mid-air behind the machine: `water_hose` stops at z 0.198 and `power_cord` at z 0.239, both plain cut ends. Clear in the back view.
   Fix: put a plug on the cord end like the iron's (box 0.024 x 0.020 x 0.036 with two pins of radius 0.0022, length 0.019), and a grey screw nut on the hose end (radius 0.014, length 0.024, centred on the last hose point).
2. `drain_hose` cuts through the lower corner of `back_plate` (36 face pairs; the hose starts at x 0.190, z 0.110, the plate begins at z 0.120 and is 0.440 wide).
   Fix: plate 0.340 wide in place of 0.440, screws at x +-0.155 in place of +-0.205; it then ends at x 0.170, the hose begins at 0.178.

## Could
1. With the dark cabinet colour (#2b2e31) the black mark on the dial can't be seen, since the knob uses `paint_white` too. Give the knob `plastic_grey`.
2. The panel has no hole: the tray slides through it (`drawer_tray` x `panel`). It looks fine when open, because the tray is still 0.05 deep inside.
