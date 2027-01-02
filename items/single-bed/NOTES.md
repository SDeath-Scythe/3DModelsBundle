# Single bed

A hotel single bed: a green velvet base, a mattress, a white duvet, a runner with a fan bow, a white pillow and a velvet cushion. Two of them make a twin room.

- **Size:** 1.14 m wide, 2.07 m deep, 1.13 m high.
- **Origin:** on the floor in the middle of the item. The foot faces the front. The headboard face goes 1.00 m behind the origin.
- **Files:** `single-bed.glb`, `single-bed.html` (viewer), `single-bed.blend`, `scripts/build.py`, `renders/`.

**Parts:** `base`, `base_piping`, `cushion_green`, `duvet`, `foot_*` (4), `mattress`, `mattress_piping_low`, `mattress_piping_top`, `pillow_white`, `runner`, `runner_bow`, `runner_knot`.

**To recolor:** velvet is `fabric_velvet`. All materials: `fabric_velvet`, `fabric_piping`, `fabric_white_linen`, `plastic_black`, `mattress_ticking`.

**Guessed:** exact sizes, the feet and the mattress under the duvet.

**Checks:** `check_item.py` passes (15 parts, 124,228 triangles, 3.00 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** It uses the same shared builder as the double bed, so it has the same shaped duvet that review asked for there.
