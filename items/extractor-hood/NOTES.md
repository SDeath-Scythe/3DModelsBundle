# Kitchen hood

The long steel hood that hangs over `gas-range`, with three grease filters that come out and two lamps underneath.

- **Size:** 1.60 m wide, 0.96 m deep, 0.42 m high.
- **Origin:** at the back, in the middle; the back is on y = 0 and the lower edge on z = 0.
- **Files:** `extractor-hood.glb`, `extractor-hood.html` (viewer), `extractor-hood.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The three filters come out.

**Parts:** `back_baffle`, `filter_*_back` (3), `filter_*_frame` (3), `filter_*_grip` (3), `filter_*` (3), `front_baffle`, `gutter_front`, `gutter_left`, `gutter_right`, `lamp_*_body` (2), `lamp_*_glass` (2), `lamp_tray`, `lid`, `shell`, `switch_*` (2), `switch_plate`.

**To recolor:** All materials: `steel_brushed`, `metal_dark`, `lamp_glass`, `plastic_black`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (24 parts, 2,996 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** There was an open gap behind the filters, now closed, and a filter comes out all the way.
