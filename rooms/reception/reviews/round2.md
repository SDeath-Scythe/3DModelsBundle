# Reception, review round 2

**Looked at:** the new pictures, four viewer pictures, `build.py`, and the new `reception.glb` measured again, with 156,000 rays. The fix in point 4 was built in a separate copy and looked at in the viewer.

| Round 1 | State |
|---|---|
| 1 HIGH, chair in front of the desk | **Fixed.** 70 cm from `lounge-chair_4` to the desk. |
| 2 HIGH, slit in the floor at the room door | **Fixed.** Floor runs to 3.720. |
| 3 MEDIUM, no room for knees | **Fixed.** 34 cm from each chair to its table. |
| 4 MEDIUM, joints in the wood wall | **Not fixed, see below.** |
| 5 MEDIUM, no skirting on painted walls | **Fixed,** also beside the room door. |
| 6 LOW, narrow behind the bar | **Fixed.** 84 cm. |
| 7 LOW, no floor outside the entrance | **Fixed.** A 2 mm slit is left at y -3.700 to -3.698, between threshold and outside floor. End the patch at -3.69 if it shows. |
| 8, 9 LOW | Left, as suggested. |
| 10 LOW, no NOTES.md | Open. |
| 11 LOW, top picture cut off | **Fixed.** |

## Still open

**4. MEDIUM: the wood wall still shows its joints in the viewer.** A dashed light line runs from floor to ceiling at the joints on the right wall, and a fainter one on the back wall ("From the entrance"). The rendered pictures are clean. The change suggested in round 1 (boards 2 mm longer) was made and is not enough: the rounded ends now lie so close under the neighbour's face that they still show through.
*Change in `items/wall-wood/scripts/build.py`:* boards and inlays exactly `W` long, and no rounding on the boards:

    o = box(f"panel_{i+1}", (W, .018, a1 - a0), ..., bevel=0, uv=1.2, grain="x")
    box(f"inlay_{i+1}", (W, .014, J - .0006), ..., bevel=0)

Tested: all joints are gone on both walls in the same view. The black lines between the boards look the same. Then build the restaurant again too, it uses the same item.

## Checked again

- One ray in 156,000 leaves the room, through the hair gap above an entrance door (point 8 in round 1). Nothing cuts into anything else apart from the hook plates already named.
- Ways: 62 cm beside the desk, 80 cm behind the bar and to the room door, 1.2 m through the lounge. Entrance doors swing free.

Verdict: FIX THEN PASS (only point 4 and NOTES.md)

## After round 2

Point 4 is fixed as suggested. The reception was built again and the same viewer picture shows no joints. `NOTES.md` is written.
