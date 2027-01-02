# Qibla sign

A dark sign that shows the direction of prayer, with a brass arrow in a ring and the word qibla in Arabic and in English.

- **Size:** 0.36 m wide, 0.01 m deep, 0.16 m high.
- **Origin:** in the middle of the plate, on the wall at y = 0. The arrow points to x -.
- **Files:** `qibla-sign.glb`, `qibla-sign.html` (viewer), `qibla-sign.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arrow`, `back_box`, `plate`, `ring`, `word`, `word_arabic`.

**To recolor:** brass is `brass_brushed`, plate is `plate_dark`. All materials: `brass_brushed`, `plate_dark`.

**Guessed:** the style. The arrow has to point to the true qibla where it hangs.

**Checks:** `check_item.py` passes (6 parts, 1,988 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.
