FIX

Overall: right idea and a rich glaze, but it is not built as a tiled roof yet, and the roof floats.

1. MUST. The round cover tiles do not cover anything. The edges of the troughs stand 66 mm over the boards and the covers only 48 mm, so between the rows you see pairs of thin upright edges sticking out of the covers, and the roof reads as rows of scoops (02_tiles, 04_front). On a Moroccan roof the round covers are what you see first.
   Fix in `eave()`: troughs r .070, lift .040, height factor .43 in place of .8 (bottom stays 10 mm over the boards, edges at 40 mm); covers r .050, lift .014 (top 64 mm). The covers then lap 45 mm over each trough edge, and 50 mm of trough stays open.
2. MUST. The brackets do not touch the roof. Their top is at z .455 at the wall and .165 at the front, the underside of the boards is at .494 and .2005: a gap of 35 to 39 mm you can see through (05_side, 03_brackets).
   Fix: first and third points of `prof`: (0, .496) and (-.80, .203).
3. MUST. The wall has a flat top at z .52: at the front it sticks 26 mm up through the boards (black wedge in 05_side), at the back it leaves an open wedge of 84 mm under the boards (05, 07).
   Fix: a prism in the yz plane in place of the box: (0, 0), (E1, 0), (E1, .606), (0, .496).
4. SHOULD. Small black patches at the ends (03, 05): boards, wall and edge board end in the same plane.
   Fix: boards from x0 + .001 to x1 - .001.
5. NICE. Behind the coping you look into the open tile ends (07_back). Coping 40 mm deeper downwards (z .625 to .730) closes it.
