# Lattice window box

A cedar window box that hangs on a wall, closed with a star lattice (mashrabiya). Its two small shutters open.

- **Size:** 1.22 m wide, 0.31 m deep, 1.68 m high.
- **Origin:** middle of the lower edge; the back is on y = 0 and it comes forward into the room.
- **Files:** `lattice-screen.glb`, `lattice-screen.html` (viewer), `lattice-screen.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `shutter_left` and `shutter_right` turn on their hinges.

**Parts:** `back`, `bracket_*` (2), `lattice_high`, `lattice_low`, `post_back_left`, `post_back_right`, `post_front_left`, `post_front_right`, `rail_high`, `rail_low`, `hinge_left_*` (2), `knob_left`, `shutter_left_high`, `shutter_left_hinge`, `shutter_left_lattice`, `shutter_left_low`, `shutter_left_meet`, `shutter_left`, `hinge_right_*` (2), `knob_right`, `shutter_right_high`, `shutter_right_hinge`, `shutter_right_lattice`, `shutter_right_low`, `shutter_right_meet`, `shutter_right`, `side_bar_left_*` (24), `side_bar_right_*` (24), `sill`, `sill_step`, `top`, `top_step`.

**To recolor:** knobs and hinges is `brass`. All materials: `shade`, `wood_cedar`, `wood_walnut`, `brass`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (79 parts, 11,980 triangles, 1.10 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The joints of the lattice are closed and clean, and the sides have more bars.
