# Review round 1: cue rack

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; the GLB measured on its own (parts that touch, faces closer than 0.7 mm, sizes). It is not in the photos, so its shape was judged from general knowledge of such racks. The changes below were built on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured on the current script (the draft was older): 35 parts, 8,580 triangles, 0.55 MB, lowest point z 0.

## Problems

- **HIGH: all six cues go through the front edge of the top shelf.**
  - Evidence: the shelf reaches y -0.070 and the cues stand on y -0.0702 with a radius of 7 mm there, so half of each cue is inside the wood. Picture 02 shows it.
  - Change: `top_shelf` depth `.070` to `.050` and centre y `-.0350` to `-.0252`. The shelf then ends 13 mm behind the cues.
- **MED: the side boards flicker against the top and bottom boards.**
  - Evidence: they share the same back plane (gap 0) and their outer sides are 0.5 mm apart, over about 120 to 140 cm2 at each corner. It shows on the sides and from the back.
  - Change: side board size `(.075, .018, H - .100)` to `(.073, .016, H - .100)` and centre y `-.0092` to `-.0100`. Nothing flickers after that.
- **LOW: "Take a cue" pulls the cue through the lip of the shelf.**
  - Evidence: the slide goes 22 cm forward but only 6 cm up. The butt cuts 5 mm into `shelf_lip` and 2.4 mm into its brass cup.
  - Change in `item.json`: slide `[0, 0.06, 0.22]` to `[0, 0.16, 0.12]`. It clears the lip, and brushes the cup by under 1 mm.

## Checked and fine

- 0.82 x 0.135 x 1.53 with the cues, back on y = 0. Good for six cues, 12 cm apart.
- The butts stand in the brass cups on the felt, tips up, and the clips open to the front.
- The chalk rests on the felt. No loose parts.
- `wood_dark` and `cue_2` exist, and the slide axis is right (up and towards the viewer).

Verdict: FIX THEN PASS
