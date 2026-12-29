# Meeting room, review round 1

**Looked at:** four viewer pictures (outside, top, from the door, from the screen), `build.py`, `item.json`, and `meeting-room.glb` read back into Blender. Measured: size and place of every item, triangle hits, plan gaps, the narrowest point of each walking route, the door swing, and 156,000 rays. The changes in points 1 and 2 were built in a separate copy and looked at in the viewer.
**Not covered:** no final renders exist yet. No comparison with reference photos. Walking and door taps were tested before.

## Findings

**1. HIGH: nobody can get past the chairs.** On the window side the chairs (`office-chair_1`, `_3`, `_5`, `_7`, back at x -1.994) leave 16 cm to the curtains. On the right side (`_2`, `_4`, `_6`, `_8`) 40 cm are left to the wall. The chairs also stand 7 cm in front of the tables, although that side of the table is open and the armrests (0.68) fit under the top (0.725).
*Change:* make the U narrower, move it 12 cm away from the windows and push the chairs in. See the code in point 2. Measured in the test: 61 cm on both sides, chairs 4.6 cm or more from any table part, 71 cm inside the U, 86 cm behind the two front chairs. Moving only the chairs does not reach 60 cm.

**2. MEDIUM: the table skirts go through each other at every joint.** The skirt stands 23 mm out from the table end, so:
- `meeting-table_1` / `_3` and `_2` / `_4`: two cloths cross in a 46 mm strip at y .327 to .373. Red dots show on the white tops along the joint, and a double cloth hangs between two seats.
- `meeting-table_5` crosses the end skirts of `_1` and `_2` at y -1.473 to -1.437, and there is a 10 mm gap between the tops.

*Change, for points 1 and 2 (tested):*

    def cut_skirt(o, *ends):                      # no cloth on an end that meets another table; -1 or 1 along the table
        for c in o.children:
            if "skirt" not in c.name: continue
            c.data = c.data.copy(); bm = bmesh.new(); bm.from_mesh(c.data)
            for e in ends: bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], plane_co=(e * .8995, 0, 0), plane_no=(e, 0, 0), clear_outer=True)
            bm.to_mesh(c.data); bm.free()
    U0 = .12
    for sx, t in ((-1, 90), (1, -90)):
        cut_skirt(R.put("meeting-table", U0 + .78 * sx, -.55, 0, t), -sx)
        cut_skirt(R.put("meeting-table", U0 + .78 * sx, 1.25, 0, t), sx)
    R.put("meeting-table", U0, -1.85, 0, 180)     # the end skirts of the long sides stay
    # chairs: x U0 - 1.35 and U0 + 1.35, same y and same swivel; front chairs at U0 -/+ .45, y -2.42

The red dots at the joints are gone and the tops meet. The GLB grows from 4.4 to 5.6 MB.

**3. LOW: the screen is small for ten people.** 97 cm wide, and 6 m from the front seats. Its centre is 1.38 m, just above the heads. If the U moves, put it at x .12. A larger screen would be an item of its own.

**4. LOW: the front table is narrower than the U,** 45 cm short on each side now, 28 cm after point 1. Normal with 1.8 m tables, note it.

**5. LOW: no NOTES.md yet.**

## Checked and fine

- No ray leaves the room. All tables, chairs and the planter stand at z 0. Chairs face the tables, skirts face in.
- Chairs are 30 cm apart. The door swings free from 0 to 80 degrees, and the way in is 80 cm wide.
- Planter clear of both walls. AC 2.18 to 2.48, canvas 1.50 to 2.30, curtains end before the cornices.

Verdict: FIX THEN PASS
