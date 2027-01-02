# Activity board

A white board on the wall for small hands, with a clock to set, three gears to turn and beads on a wire.

- **Size:** 1.03 m wide, 0.07 m deep, 0.63 m high.
- **Origin:** on the wall: the back is on y = 0, the foot of the board on z = 0, in the middle.
- **Files:** `activity-board.glb`, `activity-board.html` (viewer), `activity-board.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The gears turn together and the clock hands move.

**Parts:** `bead_*` (7), `board`, `clock`, `clock_face`, `clock_pin`, `frame`, `gear_big_grip`, `gear_big_pin`, `gear_big_wheel`, `gear_big`, `gear_mid_grip`, `gear_mid_pin`, `gear_mid_wheel`, `gear_mid`, `gear_small_grip`, `gear_small_pin`, `gear_small_wheel`, `gear_small`, `hand_hour_bar`, `hand_hour`, `hand_minute_bar`, `hand_minute`, `hour_*` (12), `track`.

**To recolor:** board is `paint_cream`. All materials: `paint_coral`, `paint_mustard`, `paint_sage`, `paint_rose`, `paint_sky`, `paint_cream`, `wood_birch`, `ink_brown`.

**Guessed:** what is on the board.

**Checks:** `check_item.py` passes (36 parts, 8,876 triangles, 0.44 MB) and the viewer test passes. Reviews are in `reviews/`.
