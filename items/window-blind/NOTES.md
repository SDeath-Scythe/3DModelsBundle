# Slatted blind

A tall narrow blind with grey and cream slats in turn, for a narrow window. The slats tilt shut.

- **Size:** 0.60 m wide, 0.09 m deep, 2.25 m high.
- **Origin:** at the bottom bar, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `window-blind.glb`, `window-blind.html` (viewer), `window-blind.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Each slat turns on its own pivot, `slat_01` to the top one. A turn of 42 degrees shuts them. `ladder_front` and `ladder_back` are the strings, and they slide in as the slats shut.

**Parts:** `bottom_bar`, `cord_drop`, `head_cap_left`, `head_cap_right`, `head_rail`, `ladder_back_*` (3), `ladder_back`, `ladder_front_*` (3), `ladder_front`, `pull_cord_*` (2), `rod`, `rod_grip`, `rod_hook`, `slat_*_board` (63), `slat_*_strings` (63), `slat_*` (63), `wall_bracket_left`, `wall_bracket_right`.

**To recolor:** slats is `slat_grey`. All materials: `metal_cream`, `cord_cream`, `plastic_clear`, `metal_silver`, `slat_grey`, `slat_cream`.

**Guessed:** the top rail and the side of the cords.

**Checks:** `check_item.py` passes (144 parts, 8,680 triangles, 0.31 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The slats no longer cut into the rails when shut, the strings move with them, and the colours take turns like in the photo.
