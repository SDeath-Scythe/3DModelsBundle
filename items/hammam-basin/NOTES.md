# Hammam basin

A marble basin for washing in a hammam, with a ribbed bowl on a foot, an arch of blue star tiles behind it and a brass tap.

- **Size:** 0.70 m wide, 0.62 m deep, 1.34 m high.
- **Origin:** on the floor, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `hammam-basin.glb`, `hammam-basin.html` (viewer), `hammam-basin.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `tap_handle` turns.

**Parts:** `arch_edge`, `back`, `bowl`, `bridge`, `drain`, `foot`, `tap_body`, `handle_balls`, `handle_bar_*` (2), `handle_hub`, `tap_handle`, `tap_plate`, `tap_spout`, `tiles`, `water`.

**To recolor:** brass is `brass_polished`. All materials: `marble_grey`, `brass_polished`, `zellige_wall`, `water_clear`.

**Guessed:** the ribs, the arch and the tap.

**Checks:** `check_item.py` passes (15 parts, 8,904 triangles, 0.59 MB) and the viewer test passes. Reviews are in `reviews/`.
