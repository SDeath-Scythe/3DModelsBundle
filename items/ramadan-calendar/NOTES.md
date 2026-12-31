# Ramadan calendar

A small mosque front with thirty numbered drawers for sweets, one for every day of Ramadan.

- **Size:** 0.67 m wide, 0.17 m deep, 0.77 m high.
- **Origin:** on the floor in the middle.
- **Files:** `ramadan-calendar.glb`, `ramadan-calendar.html` (viewer), `ramadan-calendar.blend`, `scripts/build.py`, `renders/`. Shared parts are in `_shared/ramadan.py`.
- **Moving parts:** `drawer_1` to `drawer_30` slide out to the front. The viewer has a button for `drawer_1`.

**To recolor:** the dome and half of the drawers are `paint_navy`, the other half `paint_cream`. The numbers are `gold_light` on blue and `paint_navy` on cream.

**Guessed:** the whole piece. No photo was used.

**Lettering:** the words come from `_shared/arabic.json`, made by `_shared/tools/make_arabic.py`. They are in the Thmanyah font (Serif Display Black, © thmanyah Publishing and Distribution). Its licence allows design work, but not sharing the font file, so the file is not in the repo. Get it from https://font.thmanyah.com.

**Left as it is:** Only drawer 1 has sweets in it. The numbers run from right to left.

**Checks:** `check_item.py` passes (154 parts, 29,232 triangles, 1.35 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
