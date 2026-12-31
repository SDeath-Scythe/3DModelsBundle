# Rooftop water tank

A white plastic water tank on a steel stand, as you see on flat roofs, with pipes and a red valve.

- **Size:** 1.97 m wide, 1.50 m deep, 2.08 m high.
- **Origin:** on the ground in the middle of the item.
- **Files:** `water-tank.glb`, `water-tank.html` (viewer), `water-tank.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `lid` lifts off.

**Parts:** `beam_*` (2), `cross_a`, `cross_b`, `foot_*` (4), `leg_*` (4), `lid`, `pipe_down`, `pipe_in`, `tank`, `valve`.

**To recolor:** tank is `plastic_white`. stand is `metal_galvanised`. All materials: `metal_galvanised`, `metal_dark`, `pipe_grey`, `plastic_white`, `valve_red`.

**Guessed:** the size.

**Checks:** `check_item.py` passes (17 parts, 1,416 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.
