# Stepped ceiling with hidden light

A 3.6 m square of stepped ceiling for a lobby, with beams, round downlights and a strip of warm light hidden in the step.

- **Size:** 3.60 m wide, 3.60 m deep, 0.30 m high.
- **Origin:** middle; the lowest face is z = 0 and it goes up from there.
- **Files:** `ceiling-tray.glb`, `ceiling-tray.html` (viewer), `ceiling-tray.blend`, `scripts/build.py`, `renders/`.

**Parts:** `beam_*` (5), `beam_*_side_left` (5), `beam_*_side_right` (5), `cove_glow`, `cove_light`, `cove_side`, `cove_wash_*` (8), `downlight_*_*_lens` (15), `downlight_*_*_ring` (15), `frame_low`, `frame_low_lip`, `frame_middle`, `outer_side`, `upper_ceiling`, `upper_side`.

**To recolor:** beam sides is `paint_taupe`. All materials: `paint_ceiling`, `paint_taupe`, `light_cove_wash`, `light_cove`, `light_wash_1`, `light_wash_2`, `light_wash_3`, `light_wash_4`, `light_wash_5`, `light_wash_6`, `light_wash_7`, `light_wash_8`, `light_lens`, `metal_white`.

**Guessed:** step heights and beam spacing.

**Checks:** `check_item.py` passes (62 parts, 8,864 triangles, 0.39 MB) and the viewer test passes. Reviews are in `reviews/`.
