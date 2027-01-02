# Help cord

A red cord to call for help, from a box high on a bathroom wall, with a small red lamp and two handles. The low one can be reached by someone who has fallen.

- **Size:** 0.09 m wide, 0.03 m deep, 2.02 m high.
- **Origin:** on the wall at y = 0 and the floor at z = 0; the box ends at 2.10 m.
- **Files:** `help-cord.glb`, `help-cord.html` (viewer), `help-cord.blend`, `scripts/build.py`, `renders/`.

**Parts:** `box`, `cord`, `cord_exit`, `handle_high`, `handle_low`, `lamp`.

**To recolor:** cord and handles are `plastic_red`, box is `plastic_white`. All materials: `plastic_white`, `plastic_red`, `lamp_red`.

**Guessed:** the box.

**Checks:** `check_item.py` passes (6 parts, 1,536 triangles, 0.05 MB) and the viewer test passes. Reviews are in `reviews/`.
