# Bathroom toiletries on a walnut tray

Shampoo, conditioner and body lotion, a wrapped soap, a shower cap, a sewing kit and a jar of cotton pads on a walnut tray.

- **Size:** 0.30 m wide, 0.14 m deep, 0.10 m high.
- **Origin:** under the tray, middle.
- **Files:** `toiletries.glb`, `toiletries.html` (viewer), `toiletries.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The jar's lid and every bottle are separate parts.

**Parts:** `bottle_*_body` (3), `bottle_*_cap` (3), `bottle_*_label` (3), `bottle_*_lines` (3), `bottle_*_words` (3), `bottle_*` (3), `cotton_*` (9), `jar`, `jar_knob`, `jar_lid`, `sewing_kit_band`, `sewing_kit_box`, `sewing_kit_words_*` (2), `sewing_kit`, `shower_cap_band`, `shower_cap_box`, `shower_cap_words_*` (2), `shower_cap`, `soap`, `soap_sticker`, `soap_words`, `tray`.

**To recolor:** All materials: `bottle_amber`, `plastic_black`, `paper_white`, `ink_dark`, `bottle_green_clear`, `bottle_cream`, `cotton_white`, `glass_clear`, `metal_silver`, `paper_kraft`, `wood_walnut`.

**Guessed:** the whole set. No brand.

**Checks:** `check_item.py` passes (39 parts, 12,752 triangles, 0.79 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The jar's glass is clearer, the small box is a sewing kit, and all the labels use one text size.
