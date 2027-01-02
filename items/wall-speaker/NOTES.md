# Wall speaker

Small pale grey loudspeaker for outside, on a bent metal bracket that is screwed to the wall.

- **Size:** 0.23 m wide, 0.21 m deep, 0.20 m high.
- **Origin:** on the wall: the wall is y = 0 and the speaker stands out to the front; z = 0 is the middle of the wall plate.
- **Files:** `wall-speaker.glb`, `wall-speaker.html` (viewer), `wall-speaker.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Turn to the side.

**Parts:** `arm`, `bolt_bottom`, `bolt_top`, `box`, `bracket`, `grille_plate`, `grille_rib_*` (21), `knob_bottom`, `knob_top`, `screw_*` (2), `speaker`, `wall_plate`.

**To recolor:** box is `plastic_grey`, grille is `metal_grille`. All materials: `steel_painted`, `steel_brushed`, `plastic_grey`, `metal_grille`, `metal_black`.

**Guessed:** the back of the box and the bracket.

**Checks:** `check_item.py` passes (32 parts, 4,316 triangles, 0.15 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the bracket is one bent strip and the bolts reach the box.
