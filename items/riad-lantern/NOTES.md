# Riad lantern

An eight-sided hanging lantern in pierced brass, with star lattice over coloured glass.

- **Size:** 0.33 m wide, 0.33 m deep, 1.18 m high with its chain.
- **Origin:** on the ceiling, z = 0; it hangs down from there. The lantern without its chain is 0.74 m high.
- **Files:** `riad-lantern.glb`, `riad-lantern.html` (viewer), `riad-lantern.blend`, `scripts/build.py`, `renders/`.
- **To hang it lower or higher:** change `CHAIN` in the script.

**Parts:** `ceiling_cup`, `chain`, `ring`, `crown`, `dome`, `dome_glow`, `moulding_top`, `side_*` (8, each with its `glass_*`, `lattice_*`, `bar_low_*`, `bar_high_*`, `post_*` and `post_ring_*`), `bulb`, `moulding_low`, `bowl`, `bowl_glow`, `drop`.

**To recolor:** the metal is `brass`, with `brass_dark` for the small bars and rings. The glass is `glass_amber` (four sides), `glass_blue` (two), `glass_red` and `glass_green` (one each).

**Guessed:** the whole lantern. No photo was used.

**Left as it is:** the glass and the warm shells behind the holes glow by themselves, but the model holds no lamp. A room has to add its own light. The lattice has no back faces, because the glass stands right behind it; `check_item.py` notes them as open edges.

**Checks:** `check_item.py` passes (60 parts, 47,088 triangles, 1.39 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
