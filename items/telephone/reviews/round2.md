# Telephone: review round 2

Reviewed: the new pictures 00 to 07, `scripts/build.py`, and `telephone.glb` measured on its own.

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| L1 digits look like a calculator display | No | 02: still separate bars with gaps at the corners. |
| L2 handset floats above its cradles | Yes | 03, 05: it now rests on both cradles. |
| L3 cord just stops at both ends | No | 03: no plug at either end. At the handset the cord ends in a bare stub. |

## Findings

- **LOW: digits (still open).** View 02, and visible in 01: the "1" reads like a colon and the "4" and "7" look broken. This is the first thing seen when zooming in, so it is worth doing. Change: in `glyph`, use `w + s` for the flat bars and `h / 2 + s` for the upright ones, so they meet at the corners.
- **LOW: cord ends (still open).** View 03. Change: a small plug, about 6 x 6 x 8 mm, at each end, set into the handset and into the body.
- **LOW: no line cable.** View 07: the back is blank. Change: a small socket on the back, with a short cable if wanted. Not needed when it stands against a headboard.

## Checked and fine

- Real size: body 165 x 215 mm, 108 mm high with the handset. Stands on its feet.
- Handset shape, coiled cord, keypad and message light read at once as a hotel room phone. Shading is clean.

Verdict: PASS
