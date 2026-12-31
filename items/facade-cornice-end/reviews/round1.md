# Review round 1: facade-cornice-end

Looked at: all 7 pictures (together and the close ones enlarged), `scripts/build.py`, the GLB (triangles read), the check log. Sizes in metres unless marked mm.

## Good

- In the pictures the end is closed and turns back into the wall. Lines and groove run round the turn.

## Must fix

- **`check_item.py` fails**: one face without area in `board`, `foot` and `top`. In `mitre()` with `lb = None`, the profile points at y .01 fall on the same place in the second and third row, so the face between them has no width. The exported GLB holds no such triangle and nothing shows in the pictures, so this is only about the check. Change: leave out that face for k = 1 when both points are at y .01, then build again.

## Nice to have

- Beside the bracket the overhang stands .52 past the brown board with nothing under it. A bracket on the end face would carry it.

Verdict: FIX THEN PASS
