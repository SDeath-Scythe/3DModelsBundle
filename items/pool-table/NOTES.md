# Pool table

A pool table with green cloth, black sides, metal corners, fifteen balls in a triangle, a white ball and two cues.

- **Size:** 2.45 m wide, 1.34 m deep, 0.84 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `pool-table.glb`, `pool-table.html` (viewer), `pool-table.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** every ball and cue is its own part.

**Parts:** `apron`, `ball_*` (15), `ball_cue`, `body_floor`, `cloth_bed`, `corner_back_left`, `corner_back_right`, `corner_front_left`, `corner_front_right`, `cue_back`, `cue_front`, `cushion_back_left`, `cushion_back_right`, `cushion_front_left`, `cushion_front_right`, `cushion_left`, `cushion_right`, `leg_back_left`, `leg_back_right`, `leg_front_left`, `leg_front_right`, `leg_panel_left`, `leg_panel_right`, `leveller_back_left`, `leveller_back_right`, `leveller_front_left`, `leveller_front_right`, `pocket_back_left`, `pocket_back_middle`, `pocket_back_right`, `pocket_front_left`, `pocket_front_middle`, `pocket_front_right`, `rail_left`, `rail_right`, `sight_*` (18), `stretcher`, `triangle`.

**To recolor:** cloth is `cloth_green`. All materials: `wood_black`, `ball_white`, `ball_1`, `ball_2`, `ball_3`, `ball_4`, `ball_5`, `ball_6`, `ball_7`, `ball_8`, `cloth_green`, `metal_silver`, `cue_tip`, `cue_white`, `cue_maple`, `cue_black`, `cue_brown`, `rubber_black`, `sight_white`.

**Guessed:** the inside of the pockets and the underside. No brand.

**Checks:** `check_item.py` passes (69 parts, 32,524 triangles, 1.15 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The middle pockets no longer stick out of the sides, and the cues rest on the rail clear of the white ball.
