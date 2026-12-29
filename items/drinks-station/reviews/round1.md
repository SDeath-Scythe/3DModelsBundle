# drinks-station: review round 1

Verdict: **FIX**. Two doors cut into the cabinet when they are open.

Looked at: all draft renders, `item.json`, `scripts/build.py`, `check_item.py` (PASS), the Blender file measured, and close looks at the GLB in the real viewer. There is no photo, so it is judged against ordinary hotel pieces. Sizes are metres, Z up, as in `build.py`.

## Findings

1. **must: The middle and right doors cut into the cabinet when open.** At -100 degrees the hinge edge goes 1.6 mm into `upright_2` and `upright_3` and 2.6 mm into `bottom`. At -95 it still cuts `bottom`.
   - Fix, in `item.json`: turn `[0, -90, 0]`. Tested: nothing touches, also with all three drawers out.
2. **should: A dark slot above the drawers.** Pictures 01, 02 and 03. There are 24 mm between the drawer fronts (top .846) and the stone (.870), and 3.5 mm of that opens straight into the cabinet.
   - Fix: `DR, DH = .162, zt - .006`. The fronts then end 8 mm under the stone and cover the rail. Tested in a copy: closed, and nothing touches in either move.
3. **should: The marble repeats.** The same veins appear twice, side by side, in picture 06. The tile is .8 m and the top is 1.42 m.
   - Fix: `uv=1.5` on `stone_top`. Tested in a copy.
4. **could: The top hardly covers the fronts.** It is 1.5 mm in front of them; 10 to 20 mm is normal. Fix: move the front edge of `stone_top` to y -.292.
5. **could: The drawers are empty.** Fix: a cutlery tray or a stack of napkins in one.

## Checked and fine

- 1.42 x .59 x .90 m, a normal serving height.
- The doors open to the front and the drawers slide out .28 of .43 m, so they stay held. Doors do not hit each other, the drawers or the handles.
- Plates and bowls stand on their shelves and clear the drawers above. The back is closed and clean.
