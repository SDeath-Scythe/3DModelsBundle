# Review round 1: wall-art-panel

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (10 parts, 5,304 triangles, 0.54 MB).

## Problems

- **MEDIUM: the stems and some petals lie too close to what is behind them.** The first stem's front is at y = -0.0177 and the paper at -0.0175: 0.20 mm apart over 14 cm2. The rose flower at lower right (x 0.20, z 0.37) is 0.20 to 0.28 mm in front of the green leaves over 4 cm2, and the blue flower 0.24 mm over 0.5 cm2. These are different colours, so they can flicker from a few metres away.
  Change: `Yb, Yl, Yf = -.0179, -.0187, -.0190`. That gives at least 0.4 mm everywhere, and the flower centres (-0.0211) still clear the glass (-0.0235).

## Checked and fine

0.60 x 0.90 and 30 mm deep, a good size for a corridor. Mitred frame with clean corners. Paper and glass are held 3 to 5 mm inside the frame. All print stays inside the paper. It looks like a simple pressed flower print, and the picture is our own.

Verdict: FIX THEN PASS
