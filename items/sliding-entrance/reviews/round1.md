# Review round 1: sliding-entrance

Looked at: pictures 01, 02, 03 and 04; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own; both doors moved in five steps. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: the two fixed side panes hang free.**
  - Evidence: 1 mm to the side posts, 4 mm to the threshold and 4 mm to the motor box, so light passes above, below and beside them.
  - Change: give `pane` its low and high edge as values (`z0=.016, z1=DH - .004` stay for the doors). For the side panes use `z0=.010`, `z1=DH + .002` and outer edge `IN + .002`.

## Checked and fine

- 2.40 x 3.40, doors 2.23 high, open way 1.00. Each door slides 0.50 to its own side and hits nothing; it stops 55 mm before the post.
- The 4 mm above and below the moving doors is a normal running gap.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
