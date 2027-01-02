# Orange juice

Tall glass of orange juice with an orange slice on the rim and a striped paper straw.

- **Size:** 9.5 cm wide, 6.8 cm deep, 20.1 cm high.
- **Origin:** on the table, middle of the glass.
- **Files:** `orange-juice.glb`, `orange-juice.html` (viewer), `orange-juice.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Lift the straw.

**Parts:** `foam`, `glass`, `juice`, `slice_flesh`, `slice_peel`, `slice_pith`, `straw`, `straw_lift`, `stripe`.

**To recolor:** juice is `juice_orange`, stripes is `stripe_teal`. All materials: `juice_foam`, `glass_thin`, `glass_edge`, `juice_orange`, `orange_flesh`, `orange_peel`, `orange_pith`, `paper_straw`, `stripe_teal`.

**Guessed:** the slice and the stripes.

**Checks:** `check_item.py` passes (8 parts, 4,864 triangles, 0.19 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** a clean cut in the slice where it sits on the rim.
