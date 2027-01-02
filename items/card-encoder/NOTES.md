# Key card writer

The small dark machine on a reception desk that writes a room's key card, with a card halfway in its slot and a green light.

- **Size:** 0.12 m wide, 0.25 m deep, 0.04 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `card-encoder.glb`, `card-encoder.html` (viewer), `card-encoder.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `card` slides out toward the front.

**Parts:** `body`, `cable`, `card_band`, `card_plastic`, `card`, `foot_*` (4), `light_*` (3), `lip`, `plate`, `slot`.

**To recolor:** All materials: `plastic_dark`, `rubber`, `card_band`, `card_white`, `light_on`, `plastic_grey`, `slot_black`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (14 parts, 2,688 triangles, 0.09 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The card in the slot was only half a card. It is full size now and really sits in the slot.
