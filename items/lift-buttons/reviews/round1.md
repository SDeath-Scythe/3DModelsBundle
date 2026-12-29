# Review round 1: lift-buttons

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `lift-buttons.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **LOW: the arrows can flicker.**
  - Evidence: they are 0.4 mm in front of the buttons.
  - Change: `-.0118, -.0112, root, black` to `-.0122, -.0112, root, black` (gap 0.8 mm).
- **LOW: the back of the plate can flicker.**
  - Evidence: plate and back box are 0.3 mm apart over 166 cm2 (picture 07).
  - Change: plate from `-.0060, -.0003` to `-.0060, -.0010`; back box from `-.0008, 0` to `-.0020, 0`.

## Checked and fine

- Plate 0.092 x 0.220, buttons 42 mm: right for lift call buttons. The up button is lit, as the text says; the arrows point up and down.
- The back is on y = 0. All 10 parts are joined. Swatch material `steel_brushed` exists. 0.07 MB.

Verdict: FIX THEN PASS
