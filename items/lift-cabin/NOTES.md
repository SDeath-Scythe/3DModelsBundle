# Lift cabin

The inside of a lift: wood panels, a mirror, a hand rail, floor buttons and a lit ceiling. It is 1.60 m wide and 1.40 m deep inside.

- **Size:** 1.66 m wide, 1.46 m deep, 2.37 m high.
- **Origin:** on the floor in the middle of the doorway; the cabin goes back from y = 0. With `lift-doors` in the same wall, put it 0.115 m behind them.
- **Files:** `lift-cabin.glb`, `lift-cabin.html` (viewer), `lift-cabin.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arrow`, `button_*` (10), `button_low_*` (2), `button_number_*` (10), `button_ring_*` (10), `digit_bar_*` (5), `floor`, `floor_plate`, `front_head`, `front_left`, `front_right`, `front`, `hand_rail_back`, `hand_rail_left`, `mirror_back`, `panel_back`, `panel_display`, `panel_left_*` (2), `panel_plate`, `panel_right_*` (2), `rail_bracket_back_*` (2), `rail_bracket_left_*` (2), `rail_rose_back_*` (2), `rail_rose_left_*` (2), `skirting_back`, `skirting_left`, `skirting_right`, `speaker_slot_*` (5), `ceiling`, `ceiling_light`, `light_frame_back`, `light_frame_front`, `light_frame_left`, `light_frame_right`, `roof`, `top`, `wall_back`, `wall_left`, `wall_right`.

**To recolor:** wood is `wood_walnut`. All materials: `light_red`, `metal_chrome`, `glass_black`, `light_ring`, `granite_dark`, `steel_brushed`, `mirror`, `wood_walnut`, `paint_white`, `light_panel`.

**Guessed:** the whole cabin. No photo showed the lifts.

**Checks:** `check_item.py` passes (79 parts, 7,924 triangles, 0.88 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The hand rail sits fully on the wood, and the floor buttons have numbers.
