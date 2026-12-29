# Review round 1: notepad

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `notepad.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. The changes below were tried on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 29 parts, 948 triangles, 0.07 MB.

## Problems

- **LOW: the red binding is wrapped round the pages and card with almost no room.**
  - Evidence: 0.4 mm over the pages, 0.5 mm at their sides and 0.1 mm above the bottom of the card, over 69 cm2 in all. The card sticks out below the binding.
  - Change: end the pages and the card at the binding. `box("card", (W, L, .0012), (0, 0, .0006)` to `box("card", (W, L - .0138, .0012), (0, -.0069, .0006)`. `box("pages", (W - .0006, L - .0006, .0068), (0, 0, .0047)` to `box("pages", (W - .0006, L - .0141, .0068), (0, -.00675, .0047)`. It looks the same from above.

## Checked and fine

- 151 x 210 x 19 mm, an A5 pad. Lowest point 0. All parts touch.
- The lines stand 0.13 mm above the paper, which is under 0.7 mm. They are left as they are: the viewer sets its near distance from the size of the item, and at that distance it can tell apart about 0.01 mm. Raising them would make them look like wires.
- The pen ring stands 0.4 mm proud of the pen, which is safe for the same reason. The pen lies on the paper and its clip is joined to it.
- The yellow matches the pads in the photos.
- Swatch material `paper_yellow` exists. `moves` is empty.

Verdict: FIX THEN PASS
