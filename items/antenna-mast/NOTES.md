# Antenna mast

A thin steel mast with two antennas and a red lamp on top, held by three wires to blocks on the roof.

- **Size:** 2.01 m wide, 2.04 m deep, 4.09 m high.
- **Origin:** on the floor, in the middle.
- **Files:** `antenna-mast.glb`, `antenna-mast.html` (viewer), `antenna-mast.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The upper antenna turns.

**Parts:** `anchor_*` (3), `antenna_high_boom`, `antenna_high_box`, `antenna_high_clamp`, `antenna_high_rods`, `antenna_high`, `antenna_low_boom`, `antenna_low_box`, `antenna_low_clamp`, `antenna_low_rods`, `antenna_low`, `cable`, `foot`, `foot_bolts`, `lamp`, `lamp_foot`, `mast_high`, `mast_joint`, `mast_low`, `strainer_*` (3), `wire_*` (3).

**To recolor:** lamp is `glow_red`. All materials: `concrete`, `aluminium`, `rubber_black`, `steel_dark`, `zinc`, `glow_red`.

**Guessed:** everything.

**Checks:** `check_item.py` passes (25 parts, 2,904 triangles, 0.14 MB) and the viewer test passes. Reviews are in `reviews/`.
