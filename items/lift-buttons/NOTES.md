# Lift call buttons

A steel plate for the wall beside a lift, with an up and a down button. The up button is lit.

- **Size:** 0.09 m wide, 0.01 m deep, 0.22 m high.
- **Origin:** middle of the lower edge; the back is on y = 0.
- **Files:** `lift-buttons.glb`, `lift-buttons.html` (viewer), `lift-buttons.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arrow_down`, `arrow_up`, `back_box`, `button_down`, `button_ring_down`, `button_ring_up`, `button_up`, `plate`, `screw_high`, `screw_low`.

**To recolor:** plate is `steel_brushed`. All materials: `glass_black`, `metal_chrome`, `light_ring`, `steel_brushed`.

**Guessed:** the whole piece. No photo showed the lifts.

**Checks:** `check_item.py` passes (10 parts, 1,560 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The arrows and the back plate no longer flicker.
