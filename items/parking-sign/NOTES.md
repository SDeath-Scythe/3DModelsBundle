# Guest parking sign

A blue sign with a white P on a steel post, with a smaller panel and an arrow for guests.

- **Size:** 0.50 m wide, 0.30 m deep, 2.44 m high.
- **Origin:** on the ground, under the post. The sign faces the front.
- **Files:** `parking-sign.glb`, `parking-sign.html` (viewer), `parking-sign.blend`, `scripts/build.py`, `renders/`.

**Parts:** `footing`, `guest_arrow`, `guest_panel_border`, `guest_panel_clip_*` (2), `guest_panel_face`, `guest_panel_plate`, `guest_panel_rail_*` (2), `guest_text`, `post`, `post_cap`, `post_foot`, `sign_border`, `sign_clip_*` (2), `sign_face`, `sign_letter`, `sign_plate`, `sign_rail_*` (2).

**To recolor:** sign is `sign_blue`. All materials: `concrete_light`, `sign_white`, `metal_galvanised`, `sign_blue`, `plastic_black`.

**Guessed:** the whole piece.

**Checks:** `check_item.py` passes (21 parts, 6,461 triangles, 0.20 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The big P is round and in the middle, and the word fits its panel.
