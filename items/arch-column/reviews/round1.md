GOOD (after two should fixes)

Overall: a believable slender riad column, 2.10 m high, shaft 236 mm, plinth 420 mm, capital that widens from round to the 507 x 300 mm foot of two arches. The slab is 523 x 316, so it carries the arches with 8 mm to spare all round. No black or flickering faces.

1. SHOULD. The marble on the shaft has a hard vertical seam (03_base: the veins stop dead on a line right of the middle). The box mapping changes side every 90 degrees, so there are four such seams.
   Fix: wrap the shaft: u = angle / (2 pi), v = z / .8 on the lathe faces, with keep_uv (round the shaft is 0.74 m, close to the 0.8 m of the sheet). One seam only, turned to the back (+Y).
2. SHOULD. The carved band under the slab shows a random slice of a star (02_capital): it is 54 mm high and the sheet is laid at 225 mm.
   Fix: uv .054 in both `slab_carving_*` panels, with the panel 8.5 repeats = .459 wide. A row of whole small stars.
3. NICE. The high row of leaves stands at equal angles on a rectangular capital, so there is a wide bare gap left and right of the pairs (02_capital, 05_side).
   Fix: leaves at 0, 90, 180, 270 degrees and at the four corners (33, 147, 213, 327), low row turned by 22.5 as now.
4. NICE. The leaves are smooth tongues. A deeper middle rib (.004 -> .008) and two side veins would read as carving.
5. NICE. Veins do not run on from shaft to base (z .262). A thin fillet ring there (r .122, 10 mm high) would hide it.
