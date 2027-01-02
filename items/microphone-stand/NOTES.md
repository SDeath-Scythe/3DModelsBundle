# Microphone stand

Black microphone stand with a heavy round foot and a tilting arm that holds a microphone with a steel grille and a long cable.

- **Size:** 1.01 m wide, 0.40 m deep, 1.50 m high.
- **Origin:** on the floor, middle of the round foot; the arm points to the right.
- **Files:** `microphone-stand.glb`, `microphone-stand.html` (viewer), `microphone-stand.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Lower the arm.

**Parts:** `arm`, `arm_plate`, `arm_tube`, `arm_weight`, `cable_arm`, `cable_stand`, `clip`, `clip_neck`, `clutch`, `foot`, `foot_rubber`, `joint`, `joint_knob`, `joint_neck`, `lower_tube`, `microphone_body`, `microphone_core`, `microphone_grille`, `microphone_ring`, `plug`, `upper_tube`.

**To recolor:** stand is `metal_black`, grille is `steel_brushed`. All materials: `metal_black`, `chrome_tube`, `rubber_black`, `grille_dark`, `steel_brushed`.

**Guessed:** the make of the microphone.

**Checks:** `check_item.py` passes (20 parts, 15,724 triangles, 0.63 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** a round steel grille, a softer bend in the cable, and the cable lies on top of the foot.
