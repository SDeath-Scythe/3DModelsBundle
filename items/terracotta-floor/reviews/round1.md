GOOD

Overall: true herringbone, 75 x 150 mm bricks, 4 mm joints, small height differences, warm colours. The pattern repeats every 300 mm, so the layout carries on from piece to piece.

1. SHOULD. The joints between the 0.90 m pieces show as a grid. A brick that runs over the edge gets a random colour on each side, has a bevel on the cut (so a groove across the brick), and two different bricks that meet at the edge have no mortar between them.
   Fix in `brick`: take colour and height from the position modulo 12 bricks (`R.setdefault((i % 12, j % 12), ...)`, so both halves match); at an edge where the brick is really cut, no gap and no bevel; at an edge where the brick ends, the normal 2 mm gap.
2. NICE. Four shades of one orange-red. One shade a little browner (#94553a) would look more like fired clay.
