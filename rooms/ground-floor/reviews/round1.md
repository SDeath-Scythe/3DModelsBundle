# Ground floor, review round 1

**Verdict: FIX** (two HIGH; the plan itself is good)

**Looked at:** the nine pictures of `build.py`, made again from the script as it is now, and 26 of my own at standing height, inside and from the street. Measured on the built scene: the box of every item, mesh against mesh, faces lying in the same plane, free width on every route from the entrance with the doors open (toilet doors and fire door at 80 degrees), rays for gaps from 13 standing points, and what can be seen of the urinals from the lobby.
Coordinates are those of `build.py` (metres, x along the building, y towards the back). Fixes marked "tested" were tried in a copy of the scene and measured again.

## Findings

**1. HIGH: the urinals can be seen from the lobby.** With the men's door open (x -11.37, y 0.90) both urinals (x -10.55, y 2.47 and 3.27) are in plain view from the space between the door and the bar. A man standing at one is visible from the whole strip in front of the door, x -12.4 to -10.9, as far as the window.
*Change in `toilets()`:* two dividers on the urinal wall, on the door side of each urinal: x -10.80 to -10.20, 3 cm thick, z 0.20 to 1.50, at y 2.20 and y 3.00. A thinned `wall-tiled` will do. Tested on a grid of standing spots 0.25 apart: urinal 2 goes from 87 spots to none, urinal 1 from 60 to 3, all three near the left wall. 1.29 stays free to the basins.

**2. HIGH: nobody can get behind the reception desk.** The planters at (-7.34, 0.42) and (-3.10, 0.42) stand at both ends of the desk (x -6.74 to -3.70, y -1.04 to -0.22). The way in is 0.50 on both sides.
*Change:* leave out the right one. The lobby's own planter at (-2.28, 1.45) is 1.3 m away and does the same job.

**3. MEDIUM: the green armchair blocks the bar.** `tub-armchair_3` (back at x -10.10) stands 0.21 behind the stools (back at x -10.31), so the stool at y -3.35 cannot be used. The way into the sofa group past the armchairs is only 0.25 to 0.34 wide.
*Change:* move the whole group 1.00 to the right and the armchairs a little further out: rug, sofas and table to x -7.15 (book -7.40, vase -6.85), armchairs to x -5.25 and x -9.05. Tested: 1.00 free behind the stools, 1.00 between desk and sofa.

**4. MEDIUM: the chairs at the window cannot be used.** Their backs are at y -6.09, the foot of the glass at y -6.28: 0.19 to pull a chair out. Between tables side by side it is 0.52 from chair back to chair back.
*Change:* table rows to y -4.94 and -2.42, columns to x 4.35, 6.70, 9.05 and 11.40 (still no table at the last place of the back row). Tested: 0.50 behind the window chairs, 0.67 between tables, 0.85 in the middle aisle, 0.91 along the buffet.

**5. MEDIUM: pale strip on the edge of the walnut panel beside the lifts.** At x -2.76 to -2.70, y 0.90, full height. The end of the lobby's left wall stands half a millimetre in front of the panel. Clear in a close picture. On the lobby side of the same corner (x -2.70, y 0.91 to 0.96) the two faces are also half a millimetre apart and will flicker.
*Change:* on this floor start that lobby wall at y 0.96, so the panel closes the corner.

**6. MEDIUM: the stairs cannot be reached in the viewer.** `item.json` has no button for the fire door and no `floors`. The lift lobby has both.
*Change:* add "Open the fire door" (`fire_door/door_leaf`, turn 80) and `floors` from 0 in steps of 0.175 (24 steps, 4.20 up; landing at 2.10).

**7. MEDIUM: the middle is empty.** From the lifts to the entrance, about x -2.7 to 2.7 and y -6 to 3, there is only bare floor, and it is the first thing a guest sees.
*Change:* one centre piece, for example a rug at (0, -2.2) with the round table and a vase on it. The table is 0.70 wide and leaves over 2 m on both sides.

**8. MEDIUM: the bar and the desk look unused.** The bar top (x -11.3, y -2.6) and the wall behind it are bare. The desk has no chair, telephone or paper; from the lounge you look onto an empty work top.
*Change:* on the bar a second coffee machine and a few cups or goblets. At the desk an office chair near (-5.2, 0.15), and the telephone and notepad on the work top.

**9. LOW: the door in the restaurant is a guest-room door.** `room-door` at x 11.34, y 0.90 has a card lock and no sign, so it reads as a bedroom beside the buffet.
*Change:* use `bathroom-door` with `wall-door-narrow`, or the `fire-door`, as a staff door. There is also no floor in the doorway (y 0.91 to 1.02): a line of outside shows under the leaf. Add a floor patch as at the toilets.

**10. LOW: walls meet the glass in the middle of a pane.** The restaurant wall (x 2.70 to 2.82, y -6.44) runs into the glass 0.30 beside the granite pillar and leaves a slot of glass there. From the street you see its raw end, plaster on one half and wood on the other. The same at both ends of the building (x -12.6 and 12.6), where the glass goes on 0.53 past the wall to x 13.19 with nothing behind it.
*Change:* a dark upright, 0.12 wide and 3.40 high, on the end of each of these three walls. Close the 0.53 at the ends with a dark panel behind the glass.

**11. LOW: from the street you look over the ceiling.** The ceiling is at 2.70, the glass goes up to 3.40. The white edge of the ceiling shows as a band, with empty sky above it.
*Change:* a dark panel behind the glass from z 2.70 to 3.40, along both glass fronts. If the building closes this part, check it there.

**12. LOW: raw wall ends at the restaurant opening.** At y -4.00 and y -1.40 (x 2.70 to 2.82) the end is half plaster, half bare edge of the wood, 2.70 high.
*Change:* a wood or stone lining 0.12 to 0.14 wide on both ends.

**13. LOW: floor patches lie on the floor at the same height.** Overlap 1 cm on each side: restaurant opening (x 2.70 to 2.71 and 2.81 to 2.82, y -4.00 to -1.40) and both toilet doors (y 0.90 to 0.91 and 1.01 to 1.02). They may flicker.
*Change:* start and end these patches `UNDER` further in, as `floor_fire_door` does.

**14. LOW: two wall faces at the same place on the stair side of the fire door.** `wall-door_3` and `wall-door_4`, and `wall-plain_8` and `wall-plain_24`, are all exactly at y 3.42. Same paint, so little shows.
*Change:* set the thin ones 1 mm further out.

## Good as it is

- It reads at once as a hotel ground floor: desk with clocks in front, lounge and bar on the left, lifts straight ahead, restaurant on the right.
- Routes at least 1.00 wide from the entrance to the desk front, both lifts, the fire door, the women's door, the restaurant opening and the restaurant's back door. The men's door has 0.76 past the leaves of the planter. The way to the stairs is 0.74 beside the open fire door, then over 1.10.
- No furniture stands in other furniture or in a wall, and nothing floats or is sunk.
- Both toilet doors and the fire door open without hitting anything. The signs are on the right doors. Cubicles are 1.17 by 1.54.
- No gap to the outside from the reception, the lounge, the restaurant floor or the toilets, apart from the doorway in 9. The stairs are open at the top, as planned.
