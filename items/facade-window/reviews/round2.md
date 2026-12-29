# Review round 2: facade-window

- Fixed: picture 03 was empty. It shows the window from below.
- Fixed: the window hangs free. The frame touches the wall, and no ray passes.
- Not fixed, LOW: the thin cream line beside the window in picture 02 is still there. Round 1 gave the wrong cause. It is the cream wall itself: the grey frame ends at y 0.010 and the window starts at y 0.030, so 2 cm of cream wall shows on all four sides.
- Change: in `scripts/build.py`, the `surround` line, `.04` in place of `.01`. Tried on the mesh: only grey is left between frame and window, on all four sides.

Verdict: FIX THEN PASS
