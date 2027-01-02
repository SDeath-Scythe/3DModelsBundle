# Hanging ivy

Ivy that grows along a thin wire between two ceiling hooks and hangs down from it in long and short green strands.

- **Size:** 1.64 m wide, 0.21 m deep, 1.49 m high.
- **Origin:** on the ceiling, middle of the wire; z = 0 is the ceiling and the strands hang down.
- **Files:** `hanging-ivy.glb`, `hanging-ivy.html` (viewer), `hanging-ivy.blend`, `scripts/build.py`, `renders/`.

**Parts:** `hook_left`, `hook_plate_left`, `hook_plate_right`, `hook_right`, `leaves_dark`, `leaves_light`, `stems`, `wire`, `wire_loop_left`, `wire_loop_right`.

**To recolor:** leaves is `leaf_green`. All materials: `metal_black`, `leaf_green`, `leaf_light`, `stem_green`.

**Guessed:** how the wire is held.

**Checks:** `check_item.py` passes (10 parts, 16,568 triangles, 0.83 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** long and short strands of uneven spacing, and the wire ends in loops round its hooks.
