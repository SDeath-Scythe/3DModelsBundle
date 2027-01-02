# Duct outlet

White duct branch that bends down to a round ringed air outlet under an open ceiling.

- **Size:** 1.16 m wide, 0.46 m deep, 0.78 m high.
- **Origin:** on the ceiling above the middle of the outlet (z = 0); the branch runs to the right and into the side of the round air duct, whose middle line is at x = 1.09.
- **Files:** `duct-outlet.glb`, `duct-outlet.html` (viewer), `duct-outlet.blend`, `scripts/build.py`, `renders/`.

**Parts:** `branch`, `ceiling_cup`, `drop_rod`, `joint_1`, `outlet`, `outlet_dark`, `ring_*` (4), `ring_bar_*` (2), `ring_middle`, `saddle`, `strap`, `strap_bolt`, `strap_tab`.

**To recolor:** duct is `paint_white`. All materials: `paint_white`, `steel_brushed`, `inside_dark`.

**Guessed:** the size of the branch and the number of rings.

**Checks:** `check_item.py` passes (17 parts, 6,912 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** a curved saddle, a branch that reaches into the duct and a strap with a bolt.
