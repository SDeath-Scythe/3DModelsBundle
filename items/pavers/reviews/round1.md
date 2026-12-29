# Review round 1: pavers

Looked at: pictures 02, 03 and 05; `scripts/build.py`, `item.json`, the GLB and the Blender file, measured on their own. Heights are z above the item's foot and front is -y, in metres.

## Problems

- **MEDIUM: the outer edges flicker.**
  - Evidence: the sand bed and the cut stones end on the same surface on all four sides, 0.00 mm apart. Pictures 03 and 05 show black blocks there. Underneath they are 1 mm apart.
  - Change: sand bed `(S - .01, S - .01, .04)` at z `-.029`.
- **MEDIUM: a straight line crosses the stones every 2.4 m.**
  - Evidence: stones cut at the edge of the square have a rounded edge along the cut (7.8 m of the 9.6 m round the edge, 5 mm lower than the top). Two sections side by side show it as a groove across whole stones.
  - Change: leave out of the bevel the edges with both ends on the same side of the square (x or y at `S / 2` or `-S / 2`).

## Checked and fine

- 2.40 x 2.40, stones 0.30 wide, joints 8 mm. Colours of cut stones match the other half in the next section.
- Shapes closed and facing outwards, no stretched textures, colour names in `item.json` match the model.

Verdict: FIX THEN PASS
