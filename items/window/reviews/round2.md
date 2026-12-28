# Window: review round 2

Reviewed: pictures 00 to 07, the viewer's test picture, `scripts/build.py`, `item.json`, `check_item.py`, and `window.glb` measured on its own.

`check_item.py`: PASS (28 parts, 3,248 triangles, 0.12 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| L1 no button to slide the sash | Yes | `item.json` now slides `sash_sliding` by 0.80 along X. Tested on the GLB at 0.2, 0.4, 0.8 and 0.825: it touches nothing, and the handle, lock and seals go with it. |
| L2 open gap where the sashes meet | No | Still 9 mm of air between the two meeting bars (y = -0.0045 to 0.0045), and no reason given. See L1 below. |

## New findings

### HIGH

None.

### MEDIUM

**M1. The rooms put the window in the wrong place. This is a fix for the room scripts, not for this item.**
- Evidence: every room script that uses it places it at z = 0.60 on the wall line. Measured with `wall-window`: `frame_bottom` then cuts through the stone sill (its top is at 0.6205), and the frame stands 43 mm out of the wall into the room, right up against the sheers.
- Fix: place it at z = 0.6205 and 66 mm back in the wall, for example `R.on("left", "window", 0, .6205, out=-.066)`. Measured there, it touches neither the wall, the sill nor the curtains. Write this position in `NOTES.md`.

### LOW

**L1. The gap between the meeting bars is still open.** It cannot be seen in any picture, only from the side when very close. Fix: a slim dark brush seal, about 6 mm deep, on `sash_fixed_left`, or a line in `NOTES.md` that says why it is left out.

**L2. The lock has nothing to lock into.** Evidence: 02: body and lever sit on the face of the sliding bar, and the fixed sash has no catch. Fix: a small catch on the fixed sash beside it, or leave it as decoration.

## Checked and fine

- 1.796 x 1.676 x 0.089 m, handle included. It fits the 1.80 x 1.70 opening above the sill.
- Frame bars, sash bars, seals and tracks look right in every view. Straight joints, clear glass, nothing floats and no two parts cut into each other.
- The sliding sash is on the room side, with the pull at the outer edge, where a hand would look for it.

Verdict: PASS
