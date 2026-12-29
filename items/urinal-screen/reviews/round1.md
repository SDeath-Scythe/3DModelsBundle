# Urinal screen, review round 1

**Verdict: FIX** (one MEDIUM, small)

**Looked at:** the seven pictures, the script and the GLB, measured part by part. Coordinates as in `build.py`, in metres.

## Findings

**1. MEDIUM: the board does not match the cubicles.** They stand in the same toilet and are both called walnut laminate, but the cubicles show wood grain on a lighter tone and this board is plain dark brown (`#6b4a35`, no texture). In the pictures it looks like painted metal, and the text says walnut.
*Change:* take the material of `toilet-cubicle`: `mat("laminate_walnut", "#c9a98e", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.12, coat=.15)`, with the grain upright. Check the colour choices in `item.json` afterwards.

**2. LOW: the wall plates have no screws.** Both plates (x -0.040 to 0.040, z 0.15 to 0.21 and 1.09 to 1.15) are bare, while the cheeks do have screws.
*Change:* two screw heads on each plate, at x -0.030 and 0.030, y -0.0045.

**3. LOW: the screws on the cheeks are smooth buttons.** 13 mm wide, 3 mm high, no slot or socket. Only seen close by.
*Change:* a small dark hexagon in the middle, or leave it.

## Good as it is

- Size is right: board 0.60 deep, 1.30 high, 3 cm thick, 3 cm off the wall. Hung at 0.20 it reaches 1.50.
- The back is at y 0, the plates stand 0.2 mm off the wall, so nothing flickers against it.
- The cheeks sit on both faces of the board with no gap to be seen, and nothing goes through the board.
- Light: 86 KB.
