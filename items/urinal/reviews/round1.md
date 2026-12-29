# Review round 1: urinal

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `urinal.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The changes below were built and measured on a copy outside the repo. Metres, front is -y.

## Problems

- **LOW: the back can flicker.**
  - Evidence: the backs of `bowl` and `back` are 0.5 mm apart over about 530 cm2 (picture 07). On a wall nobody sees it, but the viewer turns all round.
  - Change: `[P(.346, -.0005,` to `[P(.346, -.0020,` (what is left is about 22 cm2, near the rounded corners, in the same white).
- **LOW: the six drain holes can flicker.**
  - Evidence: they are 0.33 mm above the drain.
  - Change: `.0022, .0004,` to `.0022, .0012,`.

## Checked and fine

- Rim 0.62 above the floor, bowl 0.346 wide and 0.35 deep, top 0.945: normal for a wall urinal. The hollow, drain and water inlet are there.
- The sensor plate floats free above the bowl on purpose: it is fixed to the wall. The back is on y = 0.
- Swatch material `ceramic_white` exists. The text matches.

Verdict: FIX THEN PASS (small things only)
