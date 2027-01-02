# Roof floodlight

A black floodlight on a short pole for the edge of a roof, to light the front of the building. The lamp head tilts.

- **Size:** 0.40 m wide, 0.23 m deep, 0.93 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `roof-floodlight.glb`, `roof-floodlight.html` (viewer), `roof-floodlight.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `lamp_head` tilts down by 34 degrees.

**Parts:** `bolt_*` (4), `foot`, `lamp_body`, `lamp_fin_*` (9), `lamp_glass`, `lamp_knob_left`, `lamp_knob_right`, `lamp_rim`, `lamp_head`, `pole`, `yoke`.

**To recolor:** metal is `metal_dark`. All materials: `metal_silver`, `metal_dark`, `lamp_glass`.

**Guessed:** the whole lamp model.

**Checks:** `check_item.py` passes (21 parts, 2,724 triangles, 0.12 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The head now tilts far enough to light the front of the building.
