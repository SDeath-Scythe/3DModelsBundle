# Wall hairdryer

A white hairdryer that hangs on its wall unit, with a coiled black cord and a flat black nozzle.

- **Size:** 0.19 m wide, 0.13 m deep, 0.40 m high.
- **Origin:** on the wall, middle of the holder; the back is on y = 0 and it comes forward into the room.
- **Files:** `hairdryer.glb`, `hairdryer.html` (viewer), `hairdryer.blend`, `scripts/build.py`, `renders/`.

**Parts:** `cord`, `cord_relief_unit`, `cord_relief_handle`, `dryer_barrel`, `dryer_handle`, `dryer_intake`, `dryer_intake_grid`, `dryer_mouth_grid`, `dryer_nozzle`, `dryer_switch_*` (2), `dryer_switch_*_grip` (2), `dryer_switch_panel`, `dryer_trim`, `dryer`, `fork`, `light`, `rating_plate`, `wall_plate`, `wall_unit`.

**To recolor:** All materials: `plastic_dark`, `plastic_white`, `plastic_grey`, `plastic_black`, `metal_silver`, `light_green`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (20 parts, 20,534 triangles, 0.82 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The dryer rests on the holder's fork, and the nozzle sits inside the barrel.
