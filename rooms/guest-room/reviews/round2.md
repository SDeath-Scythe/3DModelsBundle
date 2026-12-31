# Guest room, review round 2

**Looked at:** pictures 01 to 09, `build.py`, `assemble.py`, `item.json`, `NOTES.md`, and `guest-room.glb` read back into Blender. Measured: size and place of every part, triangle hits between items, gaps in plan, both doors turned through their swing in steps of 8 degrees, and about 86,000 rays at the floor, ceiling and corner edges of both rooms. The moving viewer was not opened.

## The 15 findings of round 1

| # | Finding | Now | How checked |
|---|---|---|---|
| 1 | Bathroom shell open along its edges | **Mostly fixed** | 0 rays escape at all 12 bathroom edges (and 0 in the bedroom). The brown line in the basin corner is still there, see A below |
| 2 | 29 cm beside the bed | Fixed | Chair to bed 64 cm, bed to wardrobe 70 cm, chair to desk 29 cm |
| 3 | Bed inside the headboard | Fixed | Pillows end at y 2.352, panel starts at 2.353, no triangle hits |
| 4 | Glass shelf on the tap lever | Fixed | Lever top 0.982, shelf brackets 1.062, glass 1.090, mirror 1.22 to 1.92 |
| 5 | Skirting stops short of the doors | Fixed | Four cut pieces reach both frames; pictures 03 and 09 |
| 6 | No cornice beside the curtain | Fixed | Two pieces on the window wall, ends at y -1.199 and 1.199; pictures 02, 04, 05 |
| 7 | Toilet belongs to `wall_right` | Fixed | Now in `furniture`, back on the tiles at x 4.92 |
| 8 | No picture of the front wall, 01 hides the bathroom | Fixed | 09 shows door, TV, AC and desk; 01 shows both rooms |
| 9 | Right reading lamp points away | Fixed | Both heads turn to the bed, mirrored; picture 04 |
| 10 | Towel ring far from the basin | Fixed | On the basin wall, 18 cm from the basin, 11 cm from the mirror |
| 11 | No floor under the room door | Fixed | `floor_entrance` runs to y -2.52 |
| 12 | Doorway strip overlaps the floor | Fixed | Strip x 2.412 to 2.508, meets both floors edge to edge |
| 13 | "From the door" starts at the open door | Fixed | Eye x 1.05 in `item.json` and in the HTML. Picture 02 still uses 1.30, which is fine with the door closed |
| 14 | Open notches at the outside corners | Left on purpose | Stated in `NOTES.md` |
| 15 | Desk has no chair | Left on purpose | Stated in `NOTES.md` |

## Still open

**A. LOW: thin line of bedroom paint in the basin corner** (rest of finding 1), full height, 1.5 to 3.5 mm wide, visible as the brown line right of the towel in picture 07. It is not a hole. The outer face of the bedroom wall section `wall-plain_8` ends at x 2.520, exactly level with the bathroom tiles, so its paint shows where the two tiled walls meet.
*Change:* make that one section 11 mm thinner, so it ends behind the front tiles: `thick={1: .109, 2: PAINT, 3: PAINT}` on the right bedroom wall in `build.py`. Tested on the measured geometry: paint hits in the corner go from 1199 of 6000 rays to 0, still 0 escape. Then render picture 07 again.

## New findings

None. Checked for what the fixes could have broken:

- No furniture cuts into other furniture or walls. What touches is meant to: headboard, wardrobe and thresholds on the floor, shower on tray and tiles, skirting ends on the door frames, curtain hooks on the wall.
- Nothing floats: everything on the floor is at z 0, telephone 0.5 mm above its table, wall items touch their wall.
- Bathroom door (0 to 80 degrees) and room door (0 to 80 degrees) hit nothing on the way.
- The armchairs reach just to the edge of the round table seen from above, but stay 8 cm clear of it. The table top is 2 cm from the curtain.
- Second bedside table to the bathroom door frame: 77 cm. Toilet to the shower: 42 cm.

Verdict: FIX THEN PASS

**After this review:** the corner line was fixed with the change above (`thick` on the right bedroom wall), the model was built again and picture 07 taken again. The line is gone, and the outside, inside, walking and door tests of the viewer pass.

## Checked again after the new pieces went in

The final pictures were looked at once more: the carved star panel over the bed, bath towels on their rail, the paper, the bath mat, the bins, the switches, the key card switch and the smoke detector are in place, and nothing covers a door or a socket. The bin and the towel ring were built again, because their curved parts showed their inside in a web page.
