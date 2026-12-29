# Review round 1: terrace-railing

Looked at: pictures 01 and 03; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: in a row the post feet run into each other.**
  - Evidence: end posts are 30 mm from the end, their feet are 45 mm wide from the middle, so two feet overlap by 30 mm and the posts stand only 60 mm apart.
  - Change: `.06` in place of `.03` for the end posts and in the bar positions, and run the low rail the full width `W`. The two posts are then 120 mm apart, like the bars, and the low rail does not break.

## Checked and fine

- 2.40 long, 1.00 high, 0.11 between bars. All parts touch, posts stand on their feet.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
