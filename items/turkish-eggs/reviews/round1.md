# Review round 1: turkish-eggs
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus two extra views of the bread

## Problems
1. (high) One slice of bread goes through the wall of the bowl. Its lower corner sticks out of the outside of the bowl, up to 10 mm, from 32 mm above the table. Evidence: extra view from the left and back; also seen at the left rim in 01 and 03_closeup_butter; measured on bread_1 (11 points outside the wall below the rim, largest radius 108 mm against 98 mm). Change: bring bread_1 in and turn it along the rim: centre about 15 mm nearer the middle and rz near .8 in place of .50, then test that every point below z .046 stays within radius .090.
2. (medium) The two slices go through each other, by up to 5.8 mm, so they look like one heart-shaped piece from the front. Evidence: 04_front, 07_back; bread_1 against bread_2, measured. Change: give both slices the same turn and set one clearly in front of the other: 14 mm apart across the slice and about 25 mm apart sideways.
3. (medium) The chilli butter does not read as butter. It lies in nine small hard shards with spiky, star-like edges and steep sides, like bits of red plastic or ketchup. Evidence: 02_closeup_egg, 03_closeup_butter, 06_top_down; build.py, the puddle calls (wob .30 to .45, h .0026). Change: make it a thin film: two or three large pools with smooth round edges (wob about .12, h about .0010) that run into the swirls of the yoghurt, plus a few round drops, in a clearer orange-red with some see-through (alpha about .8).
4. (low) The cut yolk looks like a mushroom: a flat cap on top of the egg and a round worm below it. The text says that the egg is cut, but there is no cut. Evidence: 02_closeup_egg. Change: open a slit about 20 mm long in the top of egg_right, put the yolk in the slit, and make the run flat and wider at the bottom (about 4 mm at the top, 9 mm at the foot, 1 mm thick), ending in a small pool.

## Checked and fine
- Bowl 19.6 cm wide and 4.6 cm high, eggs 6 cm: real sizes
- Eggs sit in the yoghurt, yoghurt meets the wall of the bowl all round
- Dill and chilli flakes lie on the food
- Bread crust and crumb are on the right faces
- pieces.py line is correct; no moves

Verdict: FIX THEN PASS
