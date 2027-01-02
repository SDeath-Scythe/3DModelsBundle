# Card payment machine

A card payment machine with a small lit screen, rubber keys and a slot, on a slanted steel stand. It carries no brand and lifts off.

- **Size:** 0.09 m wide, 0.17 m deep, 0.13 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `card-reader.glb`, `card-reader.html` (viewer), `card-reader.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `machine` lifts off its stand.

**Parts:** `cable`, `foot`, `body`, `key_*` (12), `key_enter`, `light_*` (4), `screen`, `screen_glass`, `slot`, `machine`, `post`.

**To recolor:** All materials: `plastic_black`, `metal_light`, `plastic_dark`, `rubber_keys`, `key_red`, `key_yellow`, `key_green`, `light_on`, `screen_pay`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (24 parts, 5,216 triangles, 0.17 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The post now ends at the machine's own slant, so no gap shows under it, and the slot no longer sticks out.
