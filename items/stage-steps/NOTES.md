# Stage steps

Two steps in dark carpet with metal edges up to `stage`, with a metal rail on one side.

- **Size:** 0.94 m wide, 0.56 m deep, 1.15 m high.
- **Origin:** on the floor, middle of the back edge, which goes against the stage.
- **Files:** `stage-steps.glb`, `stage-steps.html` (viewer), `stage-steps.blend`, `scripts/build.py`, `renders/`.

**Parts:** `foot_left_back`, `foot_left_front`, `foot_right_back`, `foot_right_front`, `hand_rail`, `hand_rail_middle`, `nosing_*` (2), `rail_bolt_back_*` (2), `rail_bolt_front_*` (2), `rail_cap_back`, `rail_cap_front`, `riser_*` (2), `side_left`, `side_right`, `tread_*` (2), `tread_carpet_*` (2).

**To recolor:** carpet is `carpet_charcoal`. All materials: `rubber_black`, `metal_aluminium`, `wood_black`, `carpet_charcoal`.

**Guessed:** the whole piece. No photo showed one.

**Checks:** `check_item.py` passes (22 parts, 3,736 triangles, 0.22 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** A gap behind the lower step is closed, and the top step ends flush with the back.
