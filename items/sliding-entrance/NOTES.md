# Automatic sliding entrance

A glass entrance in a silver frame with two doors that slide apart, a motor box with a sensor, a cream panel and a strip of blue glass on top.

- **Size:** 2.40 m wide, 0.27 m deep, 3.40 m high.
- **Origin:** on the floor, middle; the outer face is on y = 0.
- **Files:** `sliding-entrance.glb`, `sliding-entrance.html` (viewer), `sliding-entrance.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_left` and `door_right` slide sideways.

**Parts:** `door_left_frame`, `door_left_glass`, `door_left_handle`, `door_left`, `door_right_frame`, `door_right_glass`, `door_right_handle`, `door_right`, `glass_top`, `head`, `jamb_left`, `jamb_right`, `motor_box`, `panel`, `rail_upper`, `sensor`, `side_left_frame`, `side_left_glass`, `side_right_frame`, `side_right_glass`, `threshold`.

**To recolor:** frame is `metal_silver`. panel is `render_cream`. All materials: `metal_silver`, `glass_tint`, `metal_dark`, `glass_blue`, `render_cream`.

**Guessed:** the door layout. The reference shows it only from far away.

**Checks:** `check_item.py` passes (19 parts, 2,504 triangles, 0.15 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The side panes now sit in the frame. The top strip is blue glass, so nobody looks over the lobby ceiling.
