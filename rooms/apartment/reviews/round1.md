# Apartment lounge, review round 1

**Looked at:** five viewer pictures (outside, front, top, from the door, from the kitchen), `build.py`, `item.json`, and `apartment.glb` read back into Blender. Measured: size and place of every item, triangle hits, plan gaps, the narrowest point of each walking route, both door swings, and 156,000 rays.
**Not covered:** no final renders exist yet. No comparison with reference photos. Walking and door taps were tested before.

## Findings

**1. HIGH: the armchair is wedged in.** `tub-armchair_1` has 13 cm to `coffee-table_1` in front, so nobody can sit down, and 9 cm to `dining-chair_2` behind. That also closes the way between lounge and dining table. At the same time 65 cm stand empty between the dining table and the right wall.
*Change:* move the dining group to the wall (three seats, so the fourth side can be there) and the lounge a little to the left:

    R.put("dining-table", 1.95, .15)
    for dx, dy, t in ((0, .52, 0), (-.52, 0, 90), (0, -.52, 180)): R.put("dining-chair", 1.95 + dx, .15 + dy, 0, t)
    R.put("rug", -1.15, .30, 0, 90)
    R.put("coffee-table", -1.15, .15)
    R.put("tub-armchair", .10, .35, 0, -75)
    R.on("right", "canvas-art", .15, 1.45)

Tested on the measured shapes: 29 cm armchair to coffee table, 62 cm armchair to dining chair, 60 cm or more all the way from the door to the kitchen, table 5 cm from the wall. The kitchen gets about 78 cm in front instead of 62.

**2. MEDIUM: leaves of `planter_1` go through the back wall and the left wall,** 44 mm each (x -2.444, y 2.444).
*Change:* `R.put("planter", -2.03, 2.01)`. Tested: 2.6 cm clear of both walls, 30 cm to the TV.

**3. MEDIUM: 57 cm of the right wall have no skirting,** between its end at y 1.20 and the kitchen at y 1.767. The marble stops in the middle of the wall.
*Change:* `R.strip("right", "skirting", 1.2, 1.767)`.

**4. LOW: things stand in the rug, not on it.** The rug is 14 mm thick. The coffee table legs start at z 0, and one armchair foot cuts the rug edge.
*Change:* `coffee-table` at z .014. With the rug at x -1.15 the armchair is 6.6 cm clear of it (tested).

**5. LOW: the kitchen has no splashback,** only paint behind sink and hob. Fine if the reference has none, note it.

**6. LOW: nothing is built behind the bathroom door.** Note it in NOTES.md, which does not exist yet.

## Checked and fine

- No ray leaves the room. Apart from points 2 and 4 nothing cuts into anything else, except the hood chimney, which passes through the cornice and stands 13 cm further out, as it would in a real kitchen.
- Both doors swing free from 0 to 80 degrees: the room door into the lounge, the bathroom door away from it. 94 cm behind the sofa on the way to the bathroom.
- Sofa faces the TV on the back wall, 45 cm to the coffee table. TV centre 1.38.
- Kitchen: worktop .90, wall units from 1.45, hood 70 cm above the hob, right end touches the wall.
- AC 2.18 to 2.48, canvas 1.45 to 2.25.

Verdict: FIX THEN PASS
