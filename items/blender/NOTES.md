# Blender

Bar blender with a black base, a turning dial, a clear jug with handle and scale, steel blades and a soft black lid.

- **Size:** 0.22 m wide, 0.23 m deep, 0.47 m high.
- **Origin:** on the counter, middle of the base; the dial faces the front.
- **Files:** `blender.glb`, `blender.html` (viewer), `blender.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Lift the jug. Turn the dial.

**Parts:** `base`, `blade_*` (4), `blade_nut`, `blade_post`, `button_*` (2), `coupling`, `coupling_gear`, `dial`, `dial_knob`, `dial_mark`, `dial_ring`, `feet`, `handle_plate_high`, `handle_plate_low`, `jug`, `jug_collar`, `jug_glass`, `jug_handle`, `lid`, `lid_cap`, `lid_top`, `scale_*` (6), `scale_number_*` (3).

**To recolor:** base is `body_black`, jug is `glass_thin`. All materials: `body_black`, `button_red`, `steel_brushed`, `rubber_black`, `print_white`, `glass_thin`, `print_dark`.

**Guessed:** its whole look: the photos show it only from far away.

**Checks:** `check_item.py` passes (32 parts, 12,510 triangles, 0.44 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the handle sits on plates outside the jug, and the jug has a pouring lip and a scale that can be read.
