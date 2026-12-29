FIX

Overall: a good stack with believable sizes (largest book 0.27 x 0.195 x 0.040 m) and nice gold lines. Books don't cut into each other, no flicker. The glasses are badly placed.

## Must
1. The right arm of the glasses hangs in the air past the back edge of the top book. It leaves the blue cover at about y 0.06 and its tip is at (0.034, 0.096), 2.5 cm above the level of the next book and beyond that one too. The left tip rests properly. The glasses would tip over.
   Fix: glasses at (0.001, -0.0185) in place of (0, 0.010), turned -4 degrees in place of +14 (the top book is turned -9). All of it then lies on the book, about 5 mm or more inside the edge.

## Should
1. The weave of the cloth is much too coarse: about 40 threads per 0.25 m, 6 mm per thread, so the covers look like wicker in the close-ups. Real book cloth is about 1 mm.
   Fix: `uv=.05` in place of `.25` for the four books.

## Could
1. The rims sit 0.8 mm above the cover (lowest point 0.1339, cover 0.1331). Lower the glasses by 0.6 mm (arm tips are 0.4 mm up now, so end them 0.6 mm higher).
2. No nose pads: two small clear drops, 0.008 x 0.004 x 0.012, on the inner side of each rim.
3. The arms are 0.114 m from front to tip, real ones about 0.140. It fits the small book, so leave it unless the top book grows.
