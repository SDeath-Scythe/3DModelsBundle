# Review round 1: kettle-tray

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `kettle-tray.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **LOW: the blue switch sticks out below the kettle handle.**
  - Evidence: its centre is 10.4 mm from the middle of the handle, whose half thickness is 6.5 mm, and it is turned against the curve, so only its inner edge meets the handle (pictures 02 and 05).
  - Change: `(.108, 0, .0735)` to `(.0942 + .0031, 0, .0752 - .0040)`, and `math.radians(20)` to `math.radians(-37.5)`. It then sits in the curve and stands about 3 mm proud.
- **LOW: the coloured edges of the 16 sachets can flicker.**
  - Evidence: they are 0.2 mm in front of the sachets, about 4 cm2 each.
  - Change: edge thickness `.0036` to `.0048` (gap 0.8 mm).

## Checked and fine

- Tray 0.42 x 0.30, kettle 0.21 high, saucers 0.14, spoons 0.11: right sizes. Cups, kettle and box do not cut into each other or the tray.
- The spout points to the back left and the handle to the front right, handy for the right hand. The comment in the script says front left.
- The box floor and the box sides are 0.2 mm apart only underneath, against the tray, where nobody sees it.
- All parts are joined. Swatch material `wood_walnut` exists. 0.76 MB, textures at most 1024.

Verdict: FIX THEN PASS
