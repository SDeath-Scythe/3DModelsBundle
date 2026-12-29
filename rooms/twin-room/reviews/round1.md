# Twin room, review round 1

**Looked at:** five viewer pictures (outside, from the door, from the window, bathroom, top), `build.py`, `item.json`, and `twin-room.glb` read back into Blender. Measured: size and place of every item, triangle hits between items, plan gaps, the narrowest point of each walking route, both door swings, and 312,000 rays at the edges, corners and in all directions.
**Not covered:** no final renders exist yet, so light and materials are only judged in the viewer. No comparison with reference photos. Walking and door taps were tested before.

## Findings

**1. HIGH: the way to the bathroom is only 38 cm wide.** `single-bed_2` reaches x 1.411 and `wardrobe_1` starts at x 1.780, side by side from y .28 to 1.00. This is the only way from the room to the bathroom door.
*Change:* move the beds 25 cm to the left and close the gap between the headboards from 18 to 8 cm:

    for x in (-1.10, .60): ...            # was (-.95, .85): headboard, bed and reading lamp
    bedside-table, telephone, canvas-art: x -.25     # was -.05

Tested on the measured shapes: 64 cm to the wardrobe, 56 cm between the beds, 8 cm on each side of the bedside table.

**2. HIGH: `tub-armchair_1` stands inside `single-bed_1`.** The front of the chair goes up to 29 cm into the bed (x -1.527 to -1.235, y .34 to .93): seat, frame and foot cut through duvet, mattress and base. Visible from the door.
*Change, together with point 1:* put the seating in front of the bed:

    R.put("tub-armchair", -1.68, -.22, 0, 40)
    R.put("tub-armchair", -1.68, -1.66, 0, 140)
    R.put("round-table", -1.80, -.94)

Tested: 23 cm chair to bed, 30 cm chair to desk, 7.5 cm chair to table (same as now), 6 cm table to curtain. Nothing touches.

**3. LOW: the desk has no chair.** Same as in the guest room. Add one or note it.

**4. LOW: no NOTES.md yet.**

## Checked and fine

- No ray leaves the bedroom or the bathroom. The guest room fixes (corners, doorway floors, skirting beside the doors, cornice beside the curtain) are all in this room.
- Apart from point 2 nothing cuts into anything else. Everything on the floor stands at z 0, the telephone on its table.
- Both doors swing free from 0 to 80 degrees. The coat stand is 38 cm from the room door frame.
- Beds stop 1.8 cm in front of the headboards. Reading lamps sit over the bed centres.
- Heights: lamps 1.32, canvas 1.50 to 2.30, TV 1.09 to 1.66, AC 2.18 to 2.48, bathroom mirror top 1.92, towel ring beside the basin.
- Bathroom: 68 cm basin to toilet, 42 cm toilet to shower.

Verdict: FIX THEN PASS
