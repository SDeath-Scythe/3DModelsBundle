# Entrance wall with a HOTEL sign

The wall over an entrance with white boards and a sign that says HOTEL. Change the letters to any name.

- **Size:** 6.49 m wide, 1.05 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-sign-band.glb`, `facade-sign-band.html` (viewer), `facade-sign-band.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board_*` (10), `letters`, `side_board_*_*` (20), `sign_edge`, `sign_fixing_*_*` (6), `sign_panel`, `wall`.

**To recolor:** boards is `render_white`. sign is `sign_dark`. letters is `letters_gold`. All materials: `render_white`, `letters_gold`, `metal_silver`, `sign_dark`, `render_taupe`.

**Guessed:** fixings of the panel.

**Checks:** `check_item.py` passes (40 parts, 2,664 triangles, 0.19 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The boards go round the sides too, and the sign has a frame and gold letters that say HOTEL.
