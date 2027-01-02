# Flip chart

A white board with a paper pad on three metal legs, with a pen tray, three pens and one sheet partly turned.

- **Size:** 0.87 m wide, 0.82 m deep, 1.83 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `flip-chart.glb`, `flip-chart.html` (viewer), `flip-chart.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board_face`, `clamp_bar`, `clamp_knob_left`, `clamp_knob_right`, `frame_bottom`, `frame_left`, `frame_right`, `frame_top`, `front_sheet`, `pad`, `pen_*` (3), `pen_cap_*` (3), `tray`, `tray_lip`, `board`, `foot_back`, `foot_left`, `foot_right`, `leg_back_lock`, `leg_back_lower`, `leg_back_upper`, `leg_head`, `leg_left_lock`, `leg_left_lower`, `leg_left_upper`, `leg_right_lock`, `leg_right_lower`, `leg_right_upper`.

**To recolor:** All materials: `board_white`, `metal_silver`, `rubber_black`, `paper_white`, `pen_1`, `pen_2`, `pen_3`, `plastic_grey`.

**Guessed:** the leg joints and the pen tray.

**Checks:** `check_item.py` passes (31 parts, 5,128 triangles, 0.20 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The front legs no longer go through the board.
