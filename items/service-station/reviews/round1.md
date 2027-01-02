# Review round 1: service-station
Looked at: all 7 pictures, scripts/build.py, item.json, the moves tested on the saved model, plus extra views with the doors and the top drawer open

## Problems
1. (high) The right door swings into the drawers. It turns about its back edge, so its thickness passes through both drawer fronts from the first degrees of the turn. At 95 degrees it also leans over the drawers, and the open top drawer then goes straight through the door. Evidence: build.py lines 17 to 21 (hinge at yf) and the moves in item.json; measured at 15, 45, 90 and 95 degrees; extra view with both open. Change: put both hinges at the front corner of the doors: P = empty(..., (hx, yf - t, 0)), and move the door front and its pull by +t in y inside it (front centre at +t / 2). Change the turns to -90 and 90 in item.json. The open door then stays left of the drawers (x up to .1785) and the drawer can slide past it.
2. (medium) The cutlery is not cutlery. All four compartments hold the same five thin sticks with a flat end; there is no fork, knife or spoon. Evidence: build.py lines 36 to 39; extra view of the open drawer. Change: make four simple shapes: a fork with four prongs, a knife with a blade, a large spoon and a small spoon with an oval bowl, one kind in each compartment.
3. (low) Glasses and bottles look like milky plastic, not clear glass. Evidence: 02_closeup_shelves; build.py line 51 (alpha .30, with both walls adding up). Change: lower alpha to about .14, as in the shared clear glass.
4. (low) The napkins look like three white tiles: thick, hard blocks with a coarse bump. Evidence: 02_closeup_shelves; build.py line 62. Change: make a pile of about 10 thin folded napkins (4 to 8 mm each), turned a little against each other, with a finer weave.
5. (low) The oak has broad, strongly yellow and brown bands, nearly the same on every front. Evidence: 03_closeup_drawers. Change: use a finer and calmer grain (.5 in place of .9), and shift it on each front.
6. (low) No picture shows the doors or the drawer open, though the text is about them. Evidence: renders/. Change: add one picture with the doors and the top drawer open.

## Checked and fine
- Worktop at 91 cm, 1.41 m wide, 47 cm deep, 1.98 m high: real sizes
- Left door opens free, and the drawer alone slides free and keeps 10 cm inside
- Plates, bowls, glasses, cups, bottles and menus all stand on their shelves and do not touch each other
- Pulls touch the fronts; panel, shelves, top and base touch
- Grain runs upright on the fronts and along the shelves
- Text in item.json is correct

Verdict: FIX THEN PASS
