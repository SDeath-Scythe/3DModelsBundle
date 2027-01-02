# Studded double door

A double cedar door with stars of brass studs, two ring knockers and long hinges. Both leaves swing open.

- **Size:** 1.30 m wide, 0.20 m deep, 2.60 m high.
- **Origin:** on the floor in the middle of the opening. It fits `courtyard-wall-door`.
- **Files:** `studded-door.glb`, `studded-door.html` (viewer), `studded-door.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `leaf_left` and `leaf_right` turn on their hinges.

**Parts:** `frame_head`, `frame_jamb_left`, `frame_jamb_right`, `hinge_left_*` (2), `hinge_pin_left_*` (2), `knocker_plate_left`, `knocker_ring_left`, `plank_left_*` (4), `pull_left`, `rail_left_*_back` (4), `rail_left_*_front` (4), `rail_studs_left_*` (4), `star_middle_left`, `star_studs_left`, `leaf_left`, `closing_strip`, `hinge_pin_right_*` (2), `hinge_right_*` (2), `knocker_plate_right`, `knocker_ring_right`, `plank_right_*` (4), `pull_right`, `rail_right_*_back` (4), `rail_right_*_front` (4), `rail_studs_right_*` (4), `star_middle_right`, `star_studs_right`, `leaf_right`, `threshold`.

**To recolor:** brass is `brass`. All materials: `wood_walnut`, `brass`, `wood_cedar`, `marble_cream`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (55 parts, 25,144 triangles, 1.34 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The stars have twice as many studs in their outline, so they read as stars, and the knockers hang clear of them.
