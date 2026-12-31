# Lit reception sign

The word RECEPTION in lit brass letters for the wall behind the desk.

- **Size:** 1.45 m wide, 0.06 m deep, 0.24 m high.
- **Origin:** at the back, middle of the lower edge; the back is on y = 0.
- **Files:** `reception-sign.glb`, `reception-sign.html` (viewer), `reception-sign.blend`, `scripts/build.py`, `renders/`.

**Parts:** `letter_*_body` (9), `letter_*_face` (9), `line`, `line_glow`, `line_stud_*` (2), `rail_high`, `rail_low`, `stud_*` (4).

**To recolor:** letters is `letters_lit`. All materials: `brass_brushed`, `letters_lit`, `metal_dark`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (28 parts, 2,184 triangles, 0.12 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The letters floated 3 mm in front of their rails. The rails now reach them.
