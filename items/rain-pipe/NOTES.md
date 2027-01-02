# Red wall pipe

Red painted water pipe for an outside wall, one floor high, with three brackets, a coupling and a valve.

- **Size:** 0.13 m wide, 0.28 m deep, 4.20 m high.
- **Origin:** on the ground, on the wall (y = 0); the pipe stands in front of it. Pipes stack every 4.20 m.
- **Files:** `rain-pipe.glb`, `rain-pipe.html` (viewer), `rain-pipe.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bracket_high`, `bracket_low`, `bracket_middle`, `clamp_high`, `clamp_low`, `clamp_middle`, `coupling_high`, `coupling_low`, `pipe`, `valve_body`, `valve_spoke_*` (4), `valve_stem`, `valve_wheel`, `wall_plate_high`, `wall_plate_low`, `wall_plate_middle`.

**To recolor:** paint is `paint_red`. All materials: `steel_brushed`, `paint_red`, `metal_black`.

**Guessed:** the valve and the brackets.

**Checks:** `check_item.py` passes (19 parts, 3,296 triangles, 0.13 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the valve wheel sits closer to the wall.
