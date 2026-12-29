# plate-setting: review round 1

Verdict: **FIX**. The place mat reads as a crumpled, padded sheet, not as woven linen.

Looked at: all draft renders, `item.json`, `scripts/build.py`, `check_item.py` (PASS), the Blender file measured, and close looks at the GLB in the real viewer. There is no photo, so it is judged against ordinary hotel pieces. Sizes are metres, Z up, as in `build.py`.

## Findings

1. **should: The weave on the mat is about ten times too big.** Every picture, and the viewer, shows soft squares about 5 cm wide. `linen_n.jpg` holds about 40 threads per tile and the mat uses `uv=2.5` (metres per tile).
   - Fix: `uv=.25` on `place_mat`, and also on the napkin and the hem. Tested in a copy: it reads as a woven mat.
2. **should: The bread plate is too small and hangs over the mat.** It is 132 mm across (bread plates are 150 to 170 mm) and its edge is at x -.2262, 1.2 mm past the mat edge at -.2250.
   - Fix: `plate("side_plate", .075, -.1495, .0845, .0021, .0040)`. That keeps it on the mat (edge at -.2245 and .1595) and leaves 3 mm to the dinner plate.
3. **could: No knife and fork.** A breakfast setting without cutlery looks unfinished. Fix: a 200 mm fork and a 220 mm knife, either here or as their own item. There is 60 mm of mat to the right of the plate for the knife, but hardly any room on the left, so move the dinner plate or put both on the right.
4. **could: The linen swatch does not match.** `item.json` says #d8c3a0, the material is #c9b99d. Fix: use the same value.

## Checked and fine

- Dinner plate 260 mm, mat 450 x 320 mm, napkin 116 mm high. The napkin's foot is on the plate, and the open back looks right for a folded napkin.
- The line on both plates follows the rim, with no flicker.
