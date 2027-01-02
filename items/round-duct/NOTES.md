# Round air duct

White round air duct section, 2.4 m long, hanging from the ceiling on two straps.

- **Size:** 2.43 m wide, 0.52 m deep, 0.71 m high.
- **Origin:** on the ceiling above the middle of the duct (z = 0); the duct hangs down from it, its middle line at z = -0.45. Sections join end to end every 2.40 m.
- **Files:** `round-duct.glb`, `round-duct.html` (viewer), `round-duct.blend`, `scripts/build.py`, `renders/`.

**Parts:** `ceiling_cup_*` (2), `drop_rod_*` (2), `duct`, `joint`, `seam`, `strap_*` (2), `strap_bolt_*` (2), `strap_tab_*` (2).

**To recolor:** duct is `paint_white`. All materials: `steel_brushed`, `paint_white`.

**Guessed:** the straps and the distance from the ceiling.

**Checks:** `check_item.py` passes (13 parts, 3,768 triangles, 0.14 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the joint sits in the middle of the end, so two lengths meet.
