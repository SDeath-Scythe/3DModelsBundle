# Housekeeping cart

The cart for cleaning the rooms: sheets, towels and paper on the shelves, small bottles on top, and a red bag at the end for used linen.

- **Size:** 1.30 m wide, 0.52 m deep, 1.30 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `housekeeping-cart.glb`, `housekeeping-cart.html` (viewer), `housekeeping-cart.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back`, `bag`, `bag_arm_back`, `bag_arm_back_plate`, `bag_arm_front`, `bag_arm_front_plate`, `bag_ring`, `bag_shelf`, `base`, `bath_mats`, `bath_towels_left`, `bath_towels_middle`, `bath_towels_right`, `caster_*_axle` (4), `caster_*_fork_left` (4), `caster_*_fork_right` (4), `caster_*_hub` (4), `caster_*_stem` (4), `caster_*_top` (4), `caster_*_tyre` (4), `cleaning_cloths`, `end_left`, `end_right`, `hand_towels`, `paper_roll_*` (12), `pillowcases`, `push_bar`, `sheets_left`, `sheets_right`, `shelf_*` (2), `small_bottles_*` (3), `small_bottles_*_caps` (3), `spray_*` (4), `spray_*_cap` (4), `spray_*_head` (4), `spray_*_label` (4), `spray_*_trigger` (4), `tray`, `tray_wall`, `wrapped_soaps`.

**To recolor:** bag is `fabric_canvas`. All materials: `cart_grey`, `fabric_canvas`, `metal_silver`, `fabric_towel`, `plastic_grey`, `rubber_grey`, `fabric_cloth`, `fabric_sheet`, `bottle_amber`, `plastic_white`, `plastic_black`, `plastic_green`, `plastic_blue`.

**Guessed:** the whole piece. No photo shows the laundry.

**Checks:** `check_item.py` passes (92 parts, 88,112 triangles, 3.01 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** What the review found is fixed; the points are in `reviews/`.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
