# Tray of key cards

A walnut tray with a stack of room key cards and a stack of paper sleeves. One loose card lies in front and lifts.

- **Size:** 0.23 m wide, 0.20 m deep, 0.03 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `key-card-tray.glb`, `key-card-tray.html` (viewer), `key-card-tray.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `card_out` lifts out, and every card is its own part.

**Parts:** `bottom`, `card_in_sleeve_band`, `card_in_sleeve_mark`, `card_in_sleeve_plastic`, `card_in_sleeve`, `card_l*_band` (14), `card_l*_mark` (14), `card_l*_plastic` (14), `card_l*` (14), `card_out_band`, `card_out_mark`, `card_out_plastic`, `card_out`, `divider`, `felt`, `side_back`, `side_front`, `side_left`, `side_right`, `sleeves`.

**To recolor:** band is `card_band`. All materials: `wood_walnut`, `card_band`, `brass_brushed`, `card_white`, `felt_dark`, `paper_sleeve`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (56 parts, 7,168 triangles, 0.51 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The text now says what is on it: cards and paper sleeves in two stacks.
