# Bedroom floor, review round 1

**Verdict: FIX** (four HIGH, all small changes; the rooms themselves are good)

**Looked at:** the draft GLB and its pictures (01 and 09 were not there yet), and three extra pictures. Measured: every item against every other (mesh against mesh), all 15 doors swung from 0 to 95 degrees, free width on foot from the corridor with the doors open at 80, faces within 0.5 mm of each other, and rays for gaps from 24 standing points.
Coordinates are the cell's own, in metres, as in `_shared/layouts.py`; `corridor` uses the floor's own. Fixes marked "tested" were built in a copy and measured again.

## Findings

**1. HIGH: the apartment cannot be entered.** Door 203 stands at x 4.02 in the corridor, which is y 3.66 in `room_03`. There the apartment's right wall is closed. Its opening is at y 1.26, which is x 6.42, and shows the back of the corridor wall. From inside you see a door frame round a painted wall, next to the kitchen.
*Change in `bedroom_floor()`:* door 203 to `u["U3"] + 1.2`, and the picture at ("front", 7.2) to ("front", 4.3), because the number plate now comes to x 7.07 to 7.24. Tested: the door swings free, also past the coat stand, and there is 0.80 clear to the kitchen and 0.65 to the bedroom.

**2. HIGH: a slit of 22 mm in the floor and in the ceiling of every room.** At x 1.14, where bedroom and hall meet, from the front wall (y -2.40) to the bathroom wall. In all six rooms and in the apartment's bedroom (there y -4.86 to -2.58). Both sides stop 11.5 mm short of the line. The ceiling line shows in picture 05.
*Change in `bedroom()` and `apartment()`:* `open=dict(right=.0005)` and `open=dict(left=.0005)` in place of `.0005 - UNDER`. Tested: closed.

**3. HIGH: open slits at the doors and at the lobby.** 11.5 mm at every room door (`corridor`, y 0.900 to 0.912 on both sides), 10.5 mm to the lift lobby and to the lounge. Same cause as finding 1 of the middle floor.
*Change in `corridor()`:* `floor-corridor` gets `o.scale.x = 1 + 2 * UNDER / 1.8 + .001`. Tested: closed.

**4. HIGH: in the twin rooms the wardrobe, the window and one side of a bed cannot be reached.** `room_02`, `room_04`, `room_07`:
- `single-bed_2` ends at x 0.36, the wardrobe starts at x 0.52. That is 0.16 in front of the mirror door.
- The armchair at (-2.96, -0.12) touches the corner of the other bed (x -2.48, y 0.28), so the space between bed and window is closed off.

*Change in `bedroom()`:* `bx = -1.50` for twin rooms, and leave out the armchair at y -0.12 there. Tested: 0.61 in front of the wardrobe, 0.80 to the window, 0.55 between the beds as before, 0.48 between bed and curtain. Headboards end at x -3.16 and clear the curtain.

**5. MEDIUM: two wall faces at the same place.** `room_06`, back wall (behind the beds), y 2.40, x -3.66 to -1.16, full height: the wall of the stairs comes out in the same place. It may flicker right behind the headboard.
*Change:* `half=True` on the left wall in `stairs_room()`, see finding 3 of the middle floor.

**6. MEDIUM: the steel sills of the lift doors lie 0.2 mm above the floor** and will flicker. See finding 4 of the middle floor.

**7. LOW: no chair at any desk.** All six rooms and the apartment. The front of the desk is free (over 0.80).
*Change:* one `dining-chair` or `office-chair` at each desk, for example at (-1.35, -1.62) facing the wall. This also replaces the armchair that goes in the twin rooms. Check the 0.55 to the bed afterwards.

**8. LOW: no paper holder in the bathrooms.** All seven. Only the public cubicles have one.
*Change:* a small holder on the front wall beside the toilet, about 0.70 high. A new small item, or left out on purpose: then say so in the notes.

**9. LOW: the picture in the living room hangs beside the sofa.** `room_03`: `canvas-art_10` at x -0.30 to 0.90, the sofa at x -2.48 to -0.42.
*Change:* picture to x -1.45, over the middle of the sofa. It stays 0.54 clear of the frame of the door between the two rooms.

## Good as it is

- The other 14 doors stand in their openings and open to 95 degrees without touching anything. Each number stands beside its own door; plates and pictures are clear of the frames.
- No furniture stands in other furniture or in a wall, and nothing floats or is sunk.
- Double rooms: 0.55 to the wardrobe and beside the bed, 0.60 to the window, 0.80 to the desk and the hall mirror.
- Bathrooms: 0.60 to 0.65 to basin, toilet and shower with the door open.
- The apartment is good inside: sofa, screen, kitchen, both windows and the bathroom can all be reached.
- Nothing is mirrored or upside down, although the rooms at the back are turned round.
