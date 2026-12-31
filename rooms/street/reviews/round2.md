# Review round 2: the street with the town around it

All of it is fixed, except the kerbs along the town streets (12), which would have been many more pieces for something you hardly see.

`rooms/street/scripts/build.py` is meant below. ROAD = -29.8, NORTH = 31.2, SOUTH = -90.8, J = 63.5.
The positions were checked by running the placement script with real footprints read from the GLB files (nothing built, nothing written).
Right already: both buses and both trucks are in the right-hand lane, the crossing's stop lines are right, the front road joins up.

1. **Houses stand in the side streets and at the crossroads. MUST FIX**
   - Eight overlaps with a carriageway (metres into the road):
     - flat-house (58.1, 38.4), 4.1; house-terrace (54.4, 64), 3.9; house-terrace (54.4, -83.6), 3.9
     - flat-house (+/-91.5, -38), 1.25, and it closes the whole pavement; flat-house (+/-91.5, 22), .25, same
     - flat-house (58.4, -98), 2.1 into the south end of the crossroads
   - Seen: `08_the_town.jpg` (right side) and probably the house at the far end of the road in `S_w4.jpg`; most are out of these pictures and come from the numbers.
   - Fix (each new end checked):
     - `row("f s f", 23.6, ...)` -> `row("s t", 22.5, ...)`, ends at 56.8
     - `row("t f f t f f t", -56, 64, 0, 3.0)` and the one at `SOUTH + 7.2`: gap `1.5`, ends at 54.6
     - `row("f t f a t f", -50, SOUTH - 7.2, 180, 6.0)`: gap `4.0`, ends at 54.2
     - `row("f t f", ROAD + 8.0, s * (J + 28), t, 4.0)`: gap `2.0`
     - `row("t f f", ROAD - 52, s * (J + 28), t, 4.0)`: start `ROAD - 53.4`, gap `2.0`

2. **The row behind the shops goes through all six neighbours. MUST FIX**
   - Seen: `08_the_town.jpg` (lower left, houses growing out of the flats), `S_a5.jpg` (bottom left).
   - The row at `ROAD - 25.5` has its backs at y -46.1, but the neighbours reach y -46.3 to -51.4. Overlap 1.1 to 5.3 m deep.
   - Fix: line `ROAD - 25.5` -> `ROAD - 34.0`. Backs are then between y -52.9 and -54.7 (with finding 6 done), clear of the neighbours at -51.4.

3. **Houses off the pavement float 18 cm above the ground. MUST FIX**
   - Found in the numbers: they stand at P = .12, their undersides are closed there, and the page's sand is at -.06 (the render's ground at -.062). At eye height it shows as a dark slit under side and back walls. It also leaves a trench 1 m wide between pavement (6.2 from the road's middle) and house (7.2).
   - Fix: one new plain piece `yard-slab`, 1 x 1 m, .20 thick, top on z = 0, concrete. In `row()`, and for the neighbours and the mosque, put it under each house at `P - .005` and scale it to (width + gap, depth + 2.2, 1). This also fills the strips between houses.

4. **The parking places beside the hotel face the wrong way. SHOULD FIX**
   - Seen: `09_car_park.jpg`, `S_a0.jpg` right, `S_a4.jpg` right. The painted end line is on the lane side (x +/-18.0) and the open end is against the hotel wall.
   - Fix: turn `-90 * s` -> `90 * s`. The hotel wall is at 13.2 and the bays start at 12.6, so 4.8 m stays clear. To keep the back line in sight, use x `s * 15.6` with `scale.y = .89`.

5. **Holes in the pavements, and two roads on top of each other. SHOULD FIX**
   - North and south street, x 51 to 57, both sides: 6 m with no pavement, right at the crossroads. There a second `road-straight` also lies 4 mm under the first for 6 m, which can flicker.
   - Front street, x +/-56.4 to 57.0, both sides: .6 m trench.
   - Car park entrances on the north street: holes at x -25.8 to -25.4, 17.4 to 18.2 and 25.4 to 27.0; at x -18.6 to -18.2 pavement and ramp overlap.
   - Fix: replace `road-straight` at x 51.0 by `road-crossing` at x 54.0, z 0. Add pavements at x 52.2 and 54.6, and at 56.4 with `scale.x = .5`. Front street: pavement and kerb at +/-56.7 with `scale.x = .25`. Entrances: fill the three holes with `pavement` scaled to .4, .8 and 1.6 m, and trim the tile at -17.4 to run from -18.2 to -16.2.

6. **Flat-house porches block the town pavements. SHOULD FIX**
   - The porch stands 1.8 m and its step 2.8 m in front of the house line, so the step leaves .6 m of a 2.4 m pavement. 22 houses along the streets.
   - Seen: `S_a5.jpg` (right edge and left), `S_a3.jpg` (house left of the mosque).
   - Fix: in `row()`, move `flat-house` back 1.8 m from the line (and its tank with it). Room behind was checked for the rows at y 24, 38.4 and `ROAD - 34`.

7. **Large empty sand blocks on both sides of the hotel. SHOULD FIX (the most visible emptiness)**
   - Seen: `S_a0`, `S_a1` (right), `S_a2` (left), `S_a3` (foreground), `S_a5`. About 31 x 24 m in the west and 30 x 14 m in the east.
   - Fix, after finding 8:
     - West: `row("t", -8.4, -56.3, -90)` to the side street and `row("a", -6.0, -28.6, 90)` to the car park
     - East: `row("t", -12.0, 56.3, 90)` and `row("f", -5.0, 28.6, -90)`
     - `yard-slab` over the courtyards between, and a line of `pavement` at x +/-26.8 along the car park road

8. **Buildings stand right on the car park road, and one over the pavement. SHOULD FIX**
   - Seen: `S_a3.jpg` (house on the left touches the gutter), `S_a2.jpg` (lower right). house-terrace (-35, 24) ends .25 m from the road and flats-block (-34) .3 m. corner-flats (49.6, 24) stands .3 m on the pavement, its balconies 1.4 m.
   - Fix: `row("f t", -57.0, NORTH - 7.2, 180)` -> `"f a"`, ends at -31.6. flats-block x -34.0 -> -35.4. `row("f c", 27.6, ..., 180)` -> start `26.9`, gap `.3`.

9. **The same white house 41 times. SHOULD FIX**
   - Seen: `S_a5.jpg`, `S_a3.jpg`, `08_the_town.jpg`: same roof frame, same roof room and same tank in the same corner. The black roof frame gives it away.
   - Fix: a second piece `flat-house-b` from the same script: `plaster()` walls with white trim, no roof frame, roof room at x +2.4, porch at x -2.6, three floors. Use it for every second `f`, and put its tank at (3.6, 2.6). Do not mirror with a negative scale unless the page's instancing is known to handle it.

10. **Gutters and edge lines run straight across every mouth in the car park. SHOULD FIX**
    - Seen: `09_car_park.jpg`, `S_a1.jpg`, `S_a2.jpg`: pale gutter and white line between lane and bays, and across the turn from the back lane to the side lanes.
    - Fix: a piece `car-park-lane`, same size as `road-straight` (12 x 7.6), only asphalt and the dashed middle line. Use it for the 9 car park sections.

11. **Bare patches at the ends of the bays. SHOULD FIX**
    - Seen: `S_a0.jpg` (sand behind the van), `S_a2.jpg`, `S_a3.jpg`, `09_car_park.jpg` (front right).
    - Four places: x +/-15 to 18, y 19.2 to 24.6; and x +/-13.2 to 18, y -11.4 to -7.0.
    - Fix: `yard-slab` at (+/-16.5, 21.9) scaled 3.0 x 5.4 and at (+/-15.6, -9.2) scaled 4.8 x 4.5, top at z 0. One `litter-bin` or `parking-sign` on each is enough.

12. **Only the corners of the town streets have a kerb. NICE**
    - Seen: `S_a5.jpg`. The kerb of `pavement-corner` stops dead where `pavement` begins, and the pavement is .3 m narrower (6.2 against 6.5).
    - Fix: in `straight()`, pavement at `q * 5.15` and `kerb` at `q * 3.95`, like the front street. Worth it only for the arms within 45 m of the hotel.

13. **The bus has driven past its stop. NICE**
    - Seen: `S_w4.jpg`, `S_a0.jpg`. Its front door is at x -26.9; the shelter runs from -21.7 to -17.8.
    - Fix: city-bus x -22.6 -> -18.0. The front door is then at -22.3, the middle door at the shelter, and the rear at -12.5, 3.5 m before the crossing.
