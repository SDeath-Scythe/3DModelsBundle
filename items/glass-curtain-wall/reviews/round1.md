# Review round 1: glass-curtain-wall

Looked at: pictures 01, 02 and 05; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **LOW: small black squares at both ends in pictures 01 and 05.**
  - Evidence: the ends of both rails lie exactly on the outer side of the end posts (x -1.60 and 1.60, 66 cm2 at each end of a rail).
  - Change: make both rails `W - .004` wide.

## Checked and fine

- 3.20 x 3.20. The panes reach 5 mm into the rail of the next floor, so stacking leaves no slit.
- Every pane reaches 5 mm into its bars. No gap to see through.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
