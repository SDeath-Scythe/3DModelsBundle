# Bulb vase

Round matt white vase with a thin neck, filled with dried white blossom and a few wine-red sprigs.

- **Size:** 0.19 m wide, 0.20 m deep, 0.44 m high.
- **Origin:** on the table, middle of the foot.
- **Files:** `bulb-vase.glb`, `bulb-vase.html` (viewer), `bulb-vase.blend`, `scripts/build.py`, `renders/`.

**Parts:** `blossom`, `red_sprigs`, `stems`, `vase`.

**To recolor:** vase is `ceramic_matt`, blossom is `blossom_white`, sprigs is `sprig_wine`. All materials: `blossom_white`, `sprig_wine`, `stem_brown`, `ceramic_matt`.

**Guessed:** the kind of flower.

**Checks:** `check_item.py` passes (4 parts, 79,678 triangles, 3.70 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** every stem goes through the neck, and the petals are finer.
