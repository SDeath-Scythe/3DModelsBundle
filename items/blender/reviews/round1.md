# Review round 1: blender
Looked at: all 7 pictures, scripts/build.py, item.json, both moves tested at 5 steps, plus an extra view of the handle

## Problems
1. (medium) The handle is pushed through the glass, and its cut round ends show inside the jug wall as grey stumps. Evidence: 01, 03_closeup_jug and the extra view; build.py line 23; measured: both ends go about 2 to 3 mm into the wall. Change: end the tube on the outer face of the jug (x .0690 above, .0598 below) and cover each end with a flat black plate about 24 x 30 mm and 4 mm thick that lies on the glass.
2. (medium) The jug is milky and looks like frosted plastic; the blades can hardly be seen. Evidence: 01, 03_closeup_jug, 04_front; build.py line 8 (alpha .17, nearly white). Change: alpha about .06 with a colour such as #c9d6d6.
3. (medium) The scale cannot be read. The numbers 400, 800 and 1200 are white, 4 mm high, on a pale jug; in all pictures you see only faint dashes. Evidence: 03_closeup_jug, 04_front; build.py lines 31 to 33. Change: dark print such as #2a2a2b in its own material, number size .0130 in place of .0085 (moved right to x .020), lines .0020 thick.
4. (low) The jug has no pouring lip. The code makes one, but it does nothing, because the straight front edge has no points near the middle; the front of the rim measures y -.0715, the same as the other sides. Evidence: build.py lines 20 to 22. Change: add points along the front edge (for example every 7 mm) before lip() is used.
5. (low) The left button is black on black and nearly invisible. Evidence: 01, 04_front; build.py line 16. Change: make it a dull red, such as #8a2f2a, as a stop button.

## Checked and fine
- Size is real: base 20 cm, 47 cm high with the jug
- The jug lifts straight up with lid and blades and touches nothing
- The dial turns in its ring and its white mark turns with it
- Lid, collar, coupling, feet and blades touch what they sit on
- Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
