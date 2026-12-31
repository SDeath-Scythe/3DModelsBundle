# Roof cornice with brackets

A deep white cornice on curved brackets for the top edge of a wall. It repeats side by side.

- **Size:** 2.40 m wide, 0.53 m deep, 0.67 m high.
- **Origin:** the back is on y = 0 and it comes forward.
- **Files:** `facade-cornice.glb`, `facade-cornice.html` (viewer), `facade-cornice.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board`, `bracket_*` (6), `foot`, `top`.

**To recolor:** stone is `render_white`. shadow board is `render_taupe`. All materials: `render_taupe`, `render_white`.

**Guessed:** the profile and the brackets.

**Checks:** `check_item.py` passes (9 parts, 304 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The brackets have a smoother curve, and the dark board behind them no longer shows at the foot.
