# Sliding window

A grey aluminium window with a fixed pane and a pane that slides open. It fits the opening of `wall-window`.

- **Size:** 1.80 m wide, 0.09 m deep, 1.68 m high.
- **Origin:** middle of the lower edge of the opening. It fits `wall-window` at 0.60 m above the floor.
- **Files:** `window.glb`, `window.html` (viewer), `window.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `sash_sliding` slides sideways.

**Parts:** `frame_bottom`, `frame_left`, `frame_right`, `frame_top`, `sash_fixed_bottom`, `sash_fixed_glass`, `sash_fixed_left`, `sash_fixed_right`, `sash_fixed_seal_in`, `sash_fixed_seal_out`, `sash_fixed_top`, `sash_fixed`, `lock_body`, `lock_lever`, `pull_grip`, `pull_plate`, `sash_sliding_bottom`, `sash_sliding_glass`, `sash_sliding_left`, `sash_sliding_right`, `sash_sliding_seal_in`, `sash_sliding_seal_out`, `sash_sliding_top`, `sash_sliding`, `track_bottom_*` (3), `track_top_*` (3).

**To recolor:** All materials: `metal_window_frame`, `glass_window`, `rubber_seal`, `metal_silver`.

**Guessed:** profile depth and handle.

**Checks:** `check_item.py` passes (28 parts, 3,248 triangles, 0.12 MB) and the viewer test passes. Reviews are in `reviews/`.
