# Review round 1: facade-lattice

Looked at: all 7 pictures, `scripts/build.py`, `star_grille` in `_shared/moorish.py`, `check_item.py` (PASS, 9 parts, 2,984 triangles), the piece in the building GLB (measured, plus close pictures of my own). HIGH = must fix, MEDIUM = should fix, LOW = nice to have. Sizes in metres.

## Problems

- **MEDIUM: black squares where the strips cross** (02_closeup_stars, every crossing). Strips that lie in one line overlap at the crossing with the same depth, so their faces share a plane. The small depth step in `star_grille` depends only on the angle, and two strips in one line have the same angle.
  Change: a flat round boss (.05 across, 4 mm proud) on each crossing, which hides it and looks made, or no extra length on one strip of each pair.
- **MEDIUM: light slit along the edge** (01, 02 right edge, 06). The back board is .06 narrower than the screen and .08 behind it, so from any slanting view a bright strip of lit wall shows between frame and board.
  Change: board W - .01 wide, with a taupe return .07 deep on both long sides.
- **MEDIUM: the ends run into the bands on the back wall.** The rows go from z 11.40 to 24.20, and the bands fill 11.25 to 11.55 and 24.05 to 24.35. The top rail sticks out through the lower half of the band and the foot disappears in it.
  Change on the building: start at 11.55, end at 24.05, four sections with z scale .9766 (same as the fins).
- **MEDIUM: 03_from_below is an empty grey picture.** The camera is under the studio floor.
- **LOW: the pattern does not fit the frame.** The star net repeats every .80 in a field of 1.12 x 1.56, so both columns of small stars are cut by the frame, and stubs of strips end in nothing at the sides. Change: repeat of .56 across (two whole stars), with the height of each half made to fit whole repeats too.
- **LOW: orange, not bronze.** Same metal as the fin, same change.

## Checked and fine

Frames stack and sit side by side with a joint of 8 mm. The arms reach both the board and the frame. The shadow of the stars on the board is the best detail on the outside.

Verdict: FIX THEN PASS
