# Lift lobby and stairs, review round 1

**Verdict: FIX** (two HIGH; the plan itself is good)

**Looked at:** all seven pictures, eight draft pictures from other angles (inside lift 2, under and on the stairs, back to the open fire door, the ceiling joint, the signs), the viewer from outside and from its four inside spots, the walking and door test, and the exported model measured: box of every item, headroom every 0.20 m on the route, rays from seven standing points.
Coordinates are those of `build.py` (metres, x along the corridor, y towards the back). Line references are to functions in `_shared/hotel.py`.

## Findings

**1. HIGH: the wall of the stair way stands inside lift 2.** `wall-plain_20` and `_21` (left wall of `stairs_way`) fill x 0.78 to 0.90, but the inner face of the right cabin panel is at x 0.788 and the cabin ends at 0.83. Inside the right-hand lift the whole side wall is rough plaster, the steel panel and the button plate are gone, and the buttons stick out of plaster. Lift 1 is right.
*Change:* in `stairs_room`, make that wall half as thick: add `half=True` to the `R.fit("left", plain(STAIR_Y - LOBBY - T), ...)` of `stairs_way`. It then fills x 0.84 to 0.90, 1 cm clear of the cabin.

**2. HIGH: open strip above the fire door on the stair side.** The ceiling there is at 3.00 but the wall at y 3.42 stops at 2.70. Walking back to the door you look out through a gap 0.30 high and 1.80 wide (x 0.90 to 2.70).
*Change:* close it from z 2.70 to `up - .20`, x 0.90 to 2.70, y 3.30 to 3.42, with a wall section made to fit. Use the same height rule on a floor with the higher rise, where the gap would be 1.30.

**3. MEDIUM: the exit sign points at the lift.** It hangs over the fire door (x 1.50, z 2.24) and its arrow points left, so it sends people past the door to lift 2.
*Change:* leave the `arrow` part out of this copy only (the lift doors also have a part called `arrow`, so do not remove it by that name alone). Or hang the sign on the right wall at y 2.95, z 2.24, where left is the way to the door.

**4. MEDIUM: floors and ceilings lie on top of each other at the same height.** They will flicker, and a dark line already shows on the ceiling in `06_along_the_corridor` and in a close draft.
- Corridor to lobby ceiling, both at 2.70: overlap y 0.887 to 0.912, x -2.70 to 2.70.
- Corridor to lobby floor, both at 0: overlap y 0.887 to 0.900.
- Stair way to stair room floor: overlap y 5.840 to 5.852, x 0.89 to 2.71.

*Change:* no run-on on the open sides. Lobby floor and ceiling start at y 0.900, the corridor ceiling ends at 0.900 along the lobby, the stair way floor ends at 5.840.

**5. MEDIUM: light vertical hairlines on the walls in the viewer.** One at the joint of every two-section wall (behind the directory, behind the picture, in the stair way, in the corridor) and at the first and last joint of the lift wall; none at the joints between. `Room.fit` takes the hidden end faces off the middle sections only (`0 < i < len(pieces) - 1`), which is the likely cause.
*Change:* also take off the inner end of the first and the last section, with the ends swapped on the front and right walls as `Room.wall` does. Then check the lobby spot again.

**6. MEDIUM: in the viewer you cannot climb the stairs, and you cannot walk from the "In the lift" spot.** Only the floor at height 0 answers a tap. From the lift every tap hits the closed doors (test: 0.00 m, FAIL).
*Change in `item.json`:* add `floors` with the step heights, 0, 0.178, 0.356 and so on by 0.1778, up to 1.600 for the landing and on to 2.489, where the eye is still inside the model. Move the lift spot to the back corner, eye (-0.62, 1.6, -4.7), look (0.62, 1.1, -3.45): it shows the buttons, the doors and some floor.

**7. LOW: people can walk into the underside of the stairs.** The space under the upper flight is open. Headroom falls below 2.00 at x -0.77 and is 1.40 under the landing.
*Change:* on this floor, close it with a wall across at x -0.70, y 7.09 to 8.34, up to the flight (about 2.0 high).

**8. LOW: skirting stops halfway round the stair room.** The right wall and the stair way have it, the back wall and the wall beside the fire door do not.
*Change:* skirting on the back wall from x 0.85 to 2.70, and at y 3.42 from x 2.03 to 2.70.

**9. LOW: slots beside the flights.** The stairs are 2.41 wide in a room of 2.50, so 4.5 cm is open between the steps and the front and back walls, down to the floor.
*Change:* scale the stairs across by 1.033 (2.49 wide).

**10. LOW: chair and picture are not lined up.** The chair's middle is at y 1.62, the picture's at 2.10.
*Change:* chair to y 2.10. It then fills y 1.73 to 2.47 and still leaves 0.83 in front of the fire door.

**11. LOW: two pictures.** In `04_stairs` a blank wall fills half the frame; try eye (2.40, 8.00, 1.60), look (-1.60, 7.00, 0.70), lens 18, which shows both flights. `07_top_down` cuts off the stairs at the top and the corridor wall at the bottom; lens 38 instead of 46.

## Good as it is

- It reads at once as a lift lobby, with the stairs behind a fire door.
- The door opens towards the stairs, clears the wall at 80 degrees and has nothing in its way. Closed and open both work in the viewer.
- Walking: corridor 1.80 wide (1.49 at the bin), stair way 1.80, at least 2.85 headroom up to the first step, nothing above the flight on this floor. Steps are 0.178 high and 0.28 deep. The open top is as planned.
- Nothing floats. Directory, floor plates and lift displays read the right way round; the directory is clear from 1 m. The light is even.
