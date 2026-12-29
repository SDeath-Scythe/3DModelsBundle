# Hotel building, review round 1

**Looked at:** the 9 pictures, 15 small pictures of my own, `build.py`, `item.json`, the scripts of all the outside items, and `hotel-building.glb` read back into Blender. Measured: size and place of every part, 2.2 million rays for gaps, straight lines of rays down and up over the walk, the lobby and the roof edge, and 4.1 million rays for faces that lie on each other.
**Tested:** I made every change for points 1 to 9 in a copy outside the repo, built it and measured it again. The gaps, the plain metal and all the large flickering areas are gone. Points 10 and 11 are not tested.
**Not covered:** no reference photo was compared, and I did not open the moving viewer (its script was read).

## Findings

**1. HIGH: the building floats 6 cm above the ground at both sides and the back.** The pavers reach down to z -.061, and the viewer and the pictures put the ground there. The stone foot of the side and back walls ends at z -.005. A ray at z -.03 from the side goes right under the building, and a dark line shows all along the foot.
*Change in build.py:* let the foot go down to the underside of the pavers.

    def foot(x, y, turn, group, fit):
        """The stone foot of a wall. It goes down to the underside of the pavers, so the building does not float."""
        sec("granite-beam", x, y, -.061, turn, group, 2.4, fit).scale.z = .858 / .8

Sides, in place of `for z in (-.003, 4.2): ...`:

    foot(s * SX, y, 90 * s, group, q); sec("granite-beam", s * SX, y, 4.2, 90 * s, group, 2.4, q)

Back, in place of `for z in (-.003, 4.2): ...`:

    foot(x, Y, 180, "back", .9985); sec("granite-beam", x, Y, 4.2, 180, "back", 2.4, .9985)

**2. HIGH: plain metal and flicker at both front corners of the ground floor.**
- From the side, the platform and the beam over the columns end at x 13.2005. That is 1 cm outside the stone that should cover them (x 13.19), so plain grey metal without joints shows: y -7.2 to -4.8, z 0 to .77, and y -7.2 to -6.2, z 4.2 to 5.0.
- From the front, the metal end of the side foot lies in exactly the same plane (y -7.190) as the stone front of the platform. This is 1 m wide and .76 m high at x 12.2 to 13.2 on both sides, and it flickers.

*Change in build.py:* end the front rows inside the side stone, and start the side stone behind the front slabs. In the entrance loop:

    x = (-12 + 2.4 * i) * .9985
    sec("granite-platform", x, -Y, 0, 0, "entrance", 2.4, .9985); sec("granite-beam", x, -Y, 4.2, 0, "entrance", 2.4, .9985)
    sec("arcade-soffit", (-12 + 2.4 * i) * 24.39 / 26.4, (BACK - Y + 1) / 2, 4.2, 0, "entrance", 2.4, 24.39 / 26.4)

(24.39 also closes a 9 mm slit at each end of the ceiling.) The two beams at the open ends of the walk:

    sec("granite-beam", s * SX, (D0 - Y + .04) / 2, 4.2, 90 * s, group, 2.4, (D0 + Y - .04) / 2.4)
    foot(s * SX, (D0 - Y + .04) / 2, 90 * s, group, (D0 + Y - .04) / 2.4)

**3. HIGH: the last shop window sticks out of the side of the building.** It ends at x 13.2005 and the side wall is at 13.19, so a white metal strip 3 m high stands on the dark stone at y -4.75 to -4.65, on both sides.
**4. HIGH: open slits along the foot and the top of the shop windows in the covered walk.** Floor: 2 cm (y -4.80 to -4.78) with nothing under it. Ceiling: 5 cm (y -4.80 to -4.75), and you look up into the empty building. Both run along all eight windows.
*Change for 3 and 4 in build.py:* bring these windows 5 cm forward and make the last one 2 cm shorter. In place of `for x in (3.6, 6.0, 9.6, 12.0): ...`:

    for x in (3.6, 6.0, 9.6): sec("shopfront-glass", s * x, BACK - .05, P, 0, "entrance", 2.4)
    sec("shopfront-glass", s * 11.99, BACK - .05, P, 0, "entrance", 2.4, 2.38 / 2.4)

**5. HIGH: hole in the floor just behind the entrance doors.** The threshold ends at y -4.64 and the lobby floor starts at -4.55: 9 cm deep, 2.4 m wide, nothing under it.
*Change in build.py:* `LB = BACK + .16`.

**6. HIGH: open slit in the roof behind the crown, and flicker there.** No low wall stands behind the crown. Between the top of the tall glass and the roof tiles (x -1.6 to 1.6, y -7.16 to -7.00) you look 22 m down inside the building. The tiles and the wall tops lie in the same plane (z 30.6, y -7.00 to -6.95, x 1.6 to 6.2 on both sides). The crown shows a black back in the same plane as its white bands (y -7.18), so it flickers.
*Change in build.py:* one row of low walls over the whole middle, in place of the line with `s * 7.3`:

    for i in range(7): sec("roof-parapet", -7.2 + 2.4 * i, -Y, TOP, 0, "roof", 2.4)

*Change in items/facade-crown/scripts/build.py:* set the back of the dark core 4 cm in.

    def bow(inset, n=48, w=W, back=.02):
        ...
        return [(-w / 2, back)] + arc + [(w / 2, back)]
    prism("core", bow(.26, w=W - .10, back=-.02), ...)

**7. MEDIUM: flicker at the outer ends of the long ledges.** The white ends and the grey or cream wall behind them share the plane x 13.2005, over about 14 x 15 cm at z 11.2 and 24.3 and thin strips at the other floors.
*Change in build.py:* let the outer piece run 3 cm past the corner, in place of `for x in (8.7, 11.7): ...`:

    sec("facade-ledge", s * 8.7, -Y, f(n) - .24, 0, "front", 3.0); sec("facade-ledge", s * 11.715, -Y, f(n) - .24, 0, "front", 3.0, 3.03 / 3)

**8. MEDIUM: the plants narrow the covered walk to 53 cm.** They stand at x 1.95, straight behind the columns at x 2.2. Leaves reach y -5.67, the column ends at -6.20.
*Change in build.py:* `BACK - .55` to `BACK - .38`. That leaves 70 cm to the leaves and 83 cm to the pot.

**9. LOW: two small things on the entrance side.**
- The glass strip over the entrance doors is clear, so you look over the lobby ceiling into the empty building. *Change in items/sliding-entrance/scripts/build.py:* in the `glass_top` line, `g` to `blue()`. It then matches the glass beside it.
- The board ends of the sign band share a plane with the grey wall (x 3.2005, y -7.76 to -7.735), a thin flicker on its two sides. *Change in items/facade-sign-band/scripts/build.py:* board width `W` to `W + .006`.

**10. LOW: no second door.** A hotel of this size has a staff or fire exit at the back or side, and no closed outside door exists in the items. *Change:* none needed now. Say so in NOTES.md, or make a plain metal door item later.

**11. LOW: no NOTES.md yet.** Note the guessed sizes, that the building is hollow apart from the small lobby, and point 10.

Rebuild the changed items (points 6 and 9) before the building.

## Checked and fine

- Scale: door 2.25 m high, each step .16 high and .32 deep, platform .80 m reached with five even risers, railing 1.00 m, floors 3.20 m, ground floor 4.20 m from the platform, window sills .95 to 1.10 m above the floor. Roof at 30.6 m, top of the crown 32.3 m. It reads as a real nine floor hotel.
- Covered walk: 1.40 m between columns and wall, 3.40 m high.
- No gaps between wall sections, at the four upper corners, or at the roof edge on the sides and back.
- Steps meet the platform and stand on the pavers. The ball plinths stand 9 cm clear of the steps.
- Railings fill their openings and stand on the platform. Lanterns touch the columns. The floodlight feet stand on the wall caps and the lamps look out to the front.
- Canopies and ledges end 6 cm apart, and the canopies stop 6 cm from the pillars. Nothing cuts through a window.
- The mirrored canopies are handled in the viewer. Both door names in `moves` exist.
- The small notch where the roof caps meet at the back corners (6 cm) hardly shows. Leave it.
- After the changes the side stone stands 1 cm out from the ends of the front rows at the corner. It reads as a normal stone joint.

Verdict: FIX THEN PASS
