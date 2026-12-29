# bud-vase: review round 1

Verdict: **PASS**, with one point to improve on the leaves.

Looked at: all draft renders, `item.json`, `scripts/build.py`, `check_item.py` (PASS), the Blender file measured, and close looks at the GLB in the real viewer. There is no photo, so it is judged against ordinary hotel pieces. Sizes are metres, Z up, as in `build.py`.

## Findings

1. **should: The leaves are ragged, and a stub sticks out behind the stem.** Picture 02 and the viewer. The teeth are 1 mm waves drawn with only 15 steps, so they come out as a few random notches. The leaf starts in the middle of the stem, already 4 to 5 mm wide with edges raised 3.5 mm, and the stem is only 3.4 mm thick.
   - Fix: 43 steps instead of 15 (`i / 42`), `up * ww / w * (.0035 * abs(s) + .0004 * math.sin(t * 60) * abs(s) ** 3)`. Tested in a copy: the edge is clean, but part of the stub stays. To remove it, start the leaf 6 mm out from the stem and join it with a thin stalk of radius .0009 (not tested).
2. **could: Unused lines.** The `water` material and the `letters` import are not used. Fix: remove them.

## Checked and fine

- Vase 123 mm high and 70 mm wide, 225 mm with the rose, bloom about 50 mm: right for a table.
- It reads as a rose from the front, the back and above. Petals cross each other near the middle, but only where they are hidden.
- The stem stands on the vase's inner floor and clears the neck.
