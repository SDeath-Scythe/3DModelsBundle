# Review round 1: box-truck

Looked at: three rough pictures, `scripts/build.py`, the exported size, and the piece standing in the street. Sizes in metres.

## Must fix

- Nothing.

## Should fix or nice to have

- **the box floats 11 cm above the frame, and the side guards hang on nothing. SHOULD FIX**
  - Chassis top is z .70, box underside is z .81. The side guards (x .98, z .45 to .67) touch neither. The rear lamps stand 1.5 cm behind the beam and above it.
  - Fix: chassis `(.10, 5.6, .27)` at z .675. Cross beams `(1.9, .08, .09)` at y -.85, .60, 2.5, z .765. Hangers `(.04, .06, .16)` at x +/-.98, y -.85 and .60, z .74. `rear_beam` `(1.9, .08, .16)` at y 3.04, z .66, and `plate_back` at y 3.085, z .66.

Verdict: PASS
