# Prayer times board

A dark board in a walnut frame with the times of the five daily prayers in Arabic and in English, and a clock at the top. The times are only examples.

- **Size:** 0.60 m wide, 0.04 m deep, 0.86 m high.
- **Origin:** in the middle of the board, on the wall at y = 0.
- **Files:** `prayer-clock.glb`, `prayer-clock.html` (viewer), `prayer-clock.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board`, `clock_digits`, `clock_screen`, `frame_end_*` (2), `frame_side_*` (2), `line_*` (5), `name_*` (5), `name_arabic_*` (5), `time_*` (5), `time_screen_*` (5), `title`, `title_arabic`.

**To recolor:** lettering is `letters_gold`, digits are `digits_lit`, frame is `wood_walnut`. All materials: `plate_dark`, `digits_lit`, `screen_black`, `wood_walnut`, `brass_brushed`, `letters_gold`.

**Guessed:** the times, which are only examples.

**Checks:** `check_item.py` passes (34 parts, 5,873 triangles, 0.49 MB) and the viewer test passes. Reviews are in `reviews/`.
