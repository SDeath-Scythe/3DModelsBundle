# Reception, review round 1

**Looked at:** the 6 new pictures, three viewer pictures, `build.py`, `assemble.py`, `item.json`, and `reception.glb` read back into Blender. Measured: every part's size and place, triangle hits between items, plan gaps, all door swings, about 45,000 rays at the edges and corners, 44,000 in all directions, and rays around the entrance and the room door.
**Not covered:** no usable reference photo (the only file in the reference folder is a black picture), so sizes are judged against the item notes and normal building sizes. No moving viewer.

## Findings

**1. HIGH: a lounge chair stands 10 cm from the front of the reception desk.** Chair 4 reaches y 1.236 and the desk starts at 1.330, over the left 50 cm of the desk. Guests cannot stand there (pictures 01, 02 and 03).
*Change, together with point 3:* put the two groups at y -1.85 and .25, and the planter between them at y -.80:

    for y in (-1.85, .25):
        R.put("lounge-chair", -2.90, y, 0, 90); R.put("lounge-chair", -1.05, y, 0, -90); R.put("side-table", -1.975, y)
    R.put("planter", -2.90, -.80); R.put("planter", -2.90, -3.05)

Tested on the measured shapes: 69 cm from chair to desk, 1.3 m between the groups, 31 cm or more from a chair to a planter (nobody walks there), and 1.86 m free between the chairs and the luggage cart.

**2. HIGH: open slit in the floor at the room door.** The floor ends at x 3.612 and the threshold starts at 3.636, so there is a hole 24 mm wide and 90 cm long. Rays from eye height go through it.
*Change:* `R.patch("floor-lobby", (2.4, 2.4), 3.612, 3.72, -3.47, -2.53, "floor_door")`.

**3. MEDIUM: only 16 cm between each lounge chair and its table,** so there is no room for knees.
*Change:* the x values in point 1 give 33 cm on both sides.

**4. MEDIUM: joints show in the wood wall.** In the viewer a dashed light line runs from floor to ceiling at the section joints (seen on the right wall), and picture 05 shows it faintly. Each wood panel has a 1 mm rounded edge that ends exactly on the joint. `_join` removes only the flat end faces, so two rounded edges meet and catch the light.
*Change:* in `items/wall-wood/scripts/build.py`, make the panels `W + .002` wide instead of `W - .001`. The flat faces then meet and the rounded edges lie inside the neighbour. Not tested: look at the joints in the viewer, and at the end beside the painted door section, afterwards.

**5. MEDIUM: the painted walls have no skirting.** The window walls, the front wall and the door section meet the floor bare, while the corridor and guest room have a marble skirting (pictures 03 and 05).
*Change:* `skirting=(0, 2)` on the front wall, `skirting=(0, 1, 2)` on the left wall (it stays 2.9 cm behind the sheers), and beside the door `R.strip("right", "skirting", -3.6, -3.529)` and `R.strip("right", "skirting", -2.471, -2.4)`. If it is left off on purpose, say so in NOTES.md.

**6. LOW: 74 cm behind the bar for staff.** Enough to pass, tight to work in.
*Change:* `bar-counter` x 2.55 to 2.45 and the stools x 1.80 to 1.70. Tested: 84 cm behind the bar, 65 cm from the last stool to the desk.

**7. LOW: the entrance doors open outwards over nothing.** They reach y -4.46 and the floor ends at -3.61. It shows when they are opened in the viewer.
*Change:* add an outside landing: `R.patch("floor-lobby", (2.4, 2.4), -1.2, 1.2, -4.8, -3.70, "floor_outside")`.

**8. LOW: thin gaps around the entrance doors** (6 mm at the hinge side, 4 mm in the middle, 10 mm on top). Normal for glass doors, so leave them.

**9. LOW: the curtain hook plates touch the back wall** (3 mm into the wood at y 3.60). Hidden behind the drape, leave it.

**10. LOW: no NOTES.md yet.** Note the guessed layout and the missing room behind the door.

**11. LOW: picture 06 is cut off.** The entrance, the clock wall and half of the cart and trolley are outside the frame.
*Change:* `lens=50` to `lens=32` for `06_top_down`.

## Checked and fine

- No light gap at any inside corner, at the ceiling edges, or at the floor edges, apart from point 2.
- No furniture cuts into other furniture. Everything on the floor stands at z 0. Clocks and curtains touch their walls. The air outlet meets the ceiling at 2.70.
- Entrance: doors hit nothing from 0 to 80 degrees. The cart starts 40 cm to the side of the opening and blocks nothing. Both node names in `moves` exist.
- Room door: opens away from the lobby and hits nothing. 1.28 m free between it and the cart.
- Behind the desk: 1.45 m to the wall. Staff can pass on both sides (64 cm left, 62 cm right). Desk to bar 83 cm, desk to last stool 66 cm.
- Bar: open at both ends. Stools are 23 cm from the top and 27 cm apart, seat 0.77 under a 1.08 m top.
- No cornice, which is right with the tray ceiling and the curtain rail.
- Heights: desk 1.12, clocks 1.95 (three different hours), windows 0.62 to 2.30, entrance 2.70 with 2.15 m doors, cart 1.85, chairs 0.76, tables 0.50. All plausible.

Verdict: FIX THEN PASS
