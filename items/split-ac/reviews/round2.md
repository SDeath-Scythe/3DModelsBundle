# Split air conditioner: review round 2

Reviewed: pictures 00 to 07, the viewer's test picture, `scripts/build.py`, `check_item.py`, and `split-ac.glb` measured on its own. Heights are Z above the item's origin.

`check_item.py`: PASS (10 parts, 2,120 triangles, 0.09 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| H1 louvres buried in the body | Yes | 01, 02, 04: two full blades can be seen. Measured: both lie about 10 to 14 mm in front of the outlet slope, and inside the end caps. |
| M1 blades white instead of dark | Yes | Both use `plastic_louvre`, a dark grey a little lighter than the outlet. |

## New findings

### HIGH

None.

### MEDIUM

**M1. The dark inner body shows through the white front panel.**
- Evidence: 01, 02, 03 and 04 show a thin black line across the whole front, about 48 mm below the top. It is not a modelled seam. Measured on the GLB at z = 0.248: the front of `shell_back` is at y = -0.21450 and the front of `front_panel` at y = -0.21446, so the dark part is in front. Over the rest of the front, the two faces are only 0.04 to 0.25 mm apart.
- In the browser it is worse: the viewer's test picture has the same line, plus broken black dashes down both ends of the panel. They will flicker when the view turns, and more from across a room.
- Fix: behind the panel (z above 0.105), move the front and top of `shell_back` back by about 5 mm, so that it lies clear behind the 3.5 mm thick panel. For example start the arc at `-D + .054` with a radius of `.048`, and step out to `-D + .001` only below the panel's lower edge. If a seam is wanted at that height, model one like `panel_seam`.

### LOW

**L1. The height used in the rooms puts the unit into the cornice.**
- Evidence: the room scripts hang it at 2.28 m, so its top is at 2.577. The `cornice` comes down to 2.56, and measured, the end caps, the panel and the body all cut into it. A real unit also needs open space above it for the grille.
- Fix: in the room scripts, hang it at about 2.15 to 2.20 m. Write the height in `NOTES.md`.

## Checked and fine

- 0.90 x 0.216 x 0.297 m is a normal size for a bedroom unit. Back on y = 0, origin at the bottom middle.
- Both flaps have their pivot on the front edge. Turned up to 60 degrees, the back edge swings down and they do not touch the casing or each other.
- The display reads 22 the right way round. Grille, end caps and fins look right, and nothing floats.

Verdict: FIX THEN PASS
