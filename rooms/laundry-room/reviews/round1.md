# Laundry room, review round 1

**Looked at:** the five draft renders (03 rendered for this review), `build.py`, `item.json`, `_shared/assemble.py`, the shelf, cart and machine scripts, and `laundry-room.glb` read back into Blender. Measured: size and place of every item, which items cut into each other, plan gaps, the widest walking route to each place, the swing of the room door and all six machine doors in steps of 5 degrees, and 90,000 rays. The moves in points 1 to 3 were tried on a copy outside the repo and measured again.
**Not covered:** `NOTES.md` and the HTML viewer (neither is there yet), final-quality renders.

## Findings

**1. HIGH: the first washing machine cannot be opened.** Its door hits the shelf at 45 degrees. The shelf reaches y 1.656, only 7 cm from the machine, and covers 15 cm of its front.
*Change (tested):* move the machines to the right and close the 18 cm gap between washers and dryers.

    for i in range(3): R.put("washing-machine", -1.40 + .62 * i, 2.4 - .345); R.put("tumble-dryer", .46 + .62 * i, 2.4 - .345)

All six doors then open to 110 degrees without touching anything. The first machine is 20 cm to the right of the shelf, and 40 cm stay free at the right wall.

**2. HIGH: nobody can stand in front of the last dryer.** The folding table is 36 cm from it, and the way there is only 18 cm wide.
*Change (tested):* move the table 30 cm towards the door, with the towels, and the cart beside it 13 cm.

    for y in (-.14, .6602): R.put("dining-table", 1.98, y)
    R.put("towel-stack", 1.98, .75, .7503, -90); R.put("towel-stack", 1.98, .25, .7503, -90)
    R.put("laundry-cart", 2.02, -1.01, 0, 90)

That leaves 66 cm in front of the dryer. The cart is 9 cm from the table, and still clear of the open room door (cart to y -1.434, door to y -1.501).

**3. MEDIUM: the cart in the middle stands in the way of the machines.** It is 62 cm from the dryers, and an open dryer door leaves 15 cm.
*Change (tested):* `R.put("laundry-cart", .10, .72, 0, 8)` to `(.10, .40, 0, 8)`. Then 94 cm are free in front of the machines, and 1.0 m between the cart and the folding table.

**4. HIGH: the viewer spot "At the shelves" is in the cart.** The eye is 5 cm from the side of the cart, so the bag fills the picture.
*Change:* in `item.json`, eye `[0.6, 1.6, -0.6]` to `[0.3, 1.6, 0.5]` (56 cm free on all sides). The picture 04 has the same problem: a third of it is the cart. Use `eye=(.3, -.5, 1.60), look=(-2.2, .8, .90)`.

**5. MEDIUM: the two shelves are exact copies, side by side.** The same three boxes, the same jugs and the same baskets in the same places, in 02 and 04.
*Change:* no new model needed. In `laundry-shelf_2`, swap the two middle shelves, which are 0.440 m apart: `sheets_1` to `sheets_3` up by 0.440, `towels_1`, `towels_2` and all parts of `jug_1` to `jug_4` down by 0.440. Everything fits (highest pile 34 cm, 40 cm of room). Also swap the baskets: `basket_1` and its slots and rolls by +0.570 along the shelf, `basket_2` and its parts by -0.570.

**6. LOW: the folding table is the restaurant's marble table on two black feet.** The height (0.75 m) and size (1.60 x 0.80 m) are right, but it looks like a dining table. A plain white or steel table would be an item of its own, so note it.

**7. LOW: nothing shows water or air.** No sink, no taps or hoses and no vent. The `basin` in the repo is a bathroom one and does not suit. Note it.

**8. LOW: 0.3 mm slits in the LED ceiling, between the tiles and the metal bars.** One ray in 90,000 got out there. It comes from `ceiling-grid-led` itself and does not show in the pictures. No change needed here.

**9. LOW: no NOTES.md yet.**

## Checked and fine

- It reads as the hotel's laundry at once: machines, linen shelves, two linen carts, the housekeeping cart, ironing board and folding table.
- Everything stands on the floor or on the table (towels 1 mm above the top). No item cuts into another one or into a wall.
- The room door swings from 0 to 90 degrees and touches nothing. Its lower edge is 6 mm above the floor.
- From the door the way in is about 1.0 m wide between the ironing board and the cart at the wall. The way to the shelves and to the folding table is at least 80 cm wide, to the housekeeping cart 88 cm.
- Ironing board: 65 cm behind it to the wall and 96 cm to the housekeeping cart, so you can stand on either side.
- The shelves are 2 cm apart and 4 cm from the wall, clear of the skirting. The housekeeping cart is 12 cm from the shelf.
- The other five machine doors open to 110 degrees. The dryer doors are 68 cm high at most and pass under the table top.
- Sizes: machines 0.85 m high and 0.60 m wide, shelves 1.81 m, ironing board 1.03 m with the iron, carts 0.87 m and 1.30 m.
- The extinguisher (z 0.60 to 1.19) and the clock on the door wall are free.
- No other gaps in the walls and floor.

Verdict: FIX
