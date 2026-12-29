# Review round 1: water-bottle

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `water-bottle.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. The changes below were tried on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 4 parts, 4,044 triangles, 0.12 MB.

## Problems

- **LOW: the label and its band lie too close to the surface under them.**
  - Evidence: 0.5 mm from label to bottle and 0.3 mm from band to label, all the way round. Both are under the 0.7 mm limit.
  - Change: in the bottle outline, `(.0296, .0680), (.0296, .1120)` to `(.0292, .0680), (.0292, .1120)`. In `label`, every `.0298` to `.0295` and every `.0301` to `.0300`. In `label_band`, every `.0302` to `.0301` and every `.0304` to `.0307`.
- **LOW: the label has the wrong colour.**
  - Evidence: the bottles in the photos have a blue label. This one is white with a thin blue band.
  - Change: `mat("paper_label", "#f4f8fb", .5)` to `mat("paper_label", "#2a6fc0", .5)`, and `mat("paper_blue", "#2a6fc0", .5)` to `mat("paper_white", "#f4f8fb", .5)`.

## Checked and fine

- 61 mm across and 191 mm high, right for a small bottle. Lowest point 0.0004.
- All parts touch.
- The pale specks under the cap in picture 02 are light on the neck ring, not a gap.
- Swatch material `plastic_blue` exists, and only the cap uses it. `moves` is empty.

Verdict: FIX THEN PASS
