# Ramadan sign

A standing sign with the words Ramadan Kareem in raised gold letters, under a cedar arch with small lights.

- **Size:** 0.79 m wide, 0.19 m deep, 1.03 m high.
- **Origin:** on the floor in the middle.
- **Files:** `ramadan-sign.glb`, `ramadan-sign.html` (viewer), `ramadan-sign.blend`, `scripts/build.py`, `renders/`. Shared parts are in `_shared/ramadan.py`.

**To recolor:** the field is `paint_navy`, the letters `gold_light`, the lights `light_warm`.

**Guessed:** the whole piece. No photo was used.

**Lettering:** the words come from `_shared/arabic.json`, made by `_shared/tools/make_arabic.py`. They are in Aref Ruqaa Bold (SIL Open Font License) for now. To change the font, run that script with another font file and build this item again.

**Left as it is:** The words are on the front only. The lit parts glow by themselves, but the model holds no lamp. A room has to add its own light.

**Checks:** `check_item.py` passes (11 parts, 12,588 triangles, 0.54 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
