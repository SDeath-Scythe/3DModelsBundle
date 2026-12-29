# Review round 1: fire-extinguisher

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `fire-extinguisher.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **MED: the safety pin, its ring and the yellow tag float.**
  - Evidence: the pin passes 1.8 mm in front of `handle_link`, so the three parts touch nothing.
  - Change: deepen the link so the pin goes through it: `(.0140, .024, .034), (0, Y + .010, .5630)` to `(.0140, .034, .034), (0, Y + .005, .5630)`.
- **MED: the hose nozzle cuts into the cylinder.**
  - Evidence: the flared end reaches x -0.0755 at z 0.09, and the cylinder side there is at -0.0796: 4 mm inside.
  - Change: flare radius .0190 to .0140 and .0175 to .0125. It then clears by 0.9 mm.
- **LOW: the label, its print and the gauge can flicker.**
  - Evidence: the label is 0.6 mm off the cylinder, the print 0.5 mm off the label, and the green field and needle 0.4 mm off the parts under them.
  - Change: label radius `R + .0006` to `R + .0010`; band, lines and pictures `R + .0011` to `R + .0020`; inner side of `wrap` `r - .0003` to `r - .0015` so the edges stay closed; green field end `.0136` to `.0140`; needle `.0140` to `.0146`.
- **LOW: the shoulder of the cylinder has visible flat steps.**
  - Evidence: four straight pieces from z 0.40 to 0.48 (picture 02).
  - Change: replace the four points after `(R, .400)` with ten on an arc: `(.030 + (R - .030) * cos t, .400 + .078 * sin t)`.

## Checked and fine

- 0.16 across and 0.594 high: right for a 6 kg one. Bracket plate on the wall, both arms reach the cylinder, hose held in its clip.
- The text matches: hose, gauge, pin and bracket. No swatches or moves. 0.35 MB, 9,832 triangles after the change.

Verdict: FIX THEN PASS
