# cruet-set: review round 1

Verdict: **FIX**. The shaker caps look as if they float, and the carrying ring is lumpy.

Looked at: all draft renders, `item.json`, `scripts/build.py`, `check_item.py` (PASS), the Blender file measured, and close looks at the GLB in the real viewer. There is no photo, so it is judged against ordinary hotel pieces. Sizes are metres, Z up, as in `build.py`.

## Findings

1. **should: The steel caps seem to float over the salt and pepper.** Pictures 01, 02 and 07. The glass (alpha .08) is almost invisible and the cap only sits on its top edge, .0550, with no sleeve.
   - Fix: give the cap a sleeve over the neck. Its profile starts `(0, .0555), (.0153, .0550), (.0166, .0470), (.0173, .0474), (.0170, .0560)` and then goes on as now. Raise `glass_clear` to alpha .12. Tested in a copy with .18: the shakers read as one piece, but .18 makes the pepper grey.
2. **should: The carrying ring is a lumpy shape with an open end.** Pictures 01, 04 and 07, and in the viewer the cut end stands beside the rod. The path has only six points round the ring.
   - Fix: a straight rod from (0, .026, .0022) to (0, .026, .1200), then a true circle of radius .0165 round (0, .026, .1385) in 40 steps, ending on the rod. Tested in a copy. This also closes the 0.4 mm gap between the rod and the tray (tray at .0026, rod starts at .0030).
3. **should: The holes stand up like black pegs.** They end up to 0.6 mm above the cap and show from the side in the viewer.
   - Fix: end them at .0730 (outer holes) and .0736 (middle hole).
4. **could: The pepper's colour.** The viewer shows it as smooth brown. Fix: a darker #3a332d.

## Checked and fine

- Tray 153 x 89 mm, shakers 76 mm, toothpicks 58 mm, whole set 159 mm high.
- The guard ring clears both shakers and the toothpick glass, by 0.4 mm at the closest point.
