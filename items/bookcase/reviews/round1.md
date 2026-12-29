FIX

Overall: a believable library bookcase of the right size (1.28 over the crown x 0.475 x 2.36 m, shelves 0.33 m apart). Doors turned from 0 to 95 degrees in 5 degree steps: they hit nothing. The repo check passes, no flicker found. One pile of books and the text are wrong.

## Must
1. The leaning blue book on shelf 1 (`books_2`) goes through the lying pile (`books_lying`). Its foot reaches x 0.4013, the lowest book of the pile starts at x 0.369: 32 mm inside each other, plainly seen from the front.
   Fix: in the pile, length `h * 1.25` in place of `h * 1.5` (both places on that line) and `x1 = IN / 2 - .006`. The pile then starts at x 0.4075, 6 mm clear.
2. The viewer text says "five rows of books". There are four (z 0.81, 1.17, 1.525, 1.88), and the script says four.
   Fix: "four rows of books" in item.json.

## Should
1. The closed doors stand in front of the cupboard top. Door fronts are at y -0.443, the front edge of `cupboard_top` is at y -0.432, so the doors stick out 11 mm past the board above them.
   Fix: depth `D + LD + .035` in place of `+ .012` in size and centre of `cupboard_top` (front at y -0.455, 12 mm past the doors, still behind the knobs at -0.475).
2. The doors open on an empty box, 0.676 m high with no shelf.
   Fix: a shelf 1.151 x 0.360 x 0.024 centred at y -0.215, z 0.440 (front edge at y -0.395, 26 mm behind the doors), and one or two rows or piles of books on it, no further forward than y -0.39.
3. The cloth weave on the books is much too coarse: about 40 threads per 0.25 m, so 6 mm per thread. Real book cloth is about 1 mm.
   Fix: `uv=.05` in place of `.25` in `row()` in _shared/books.py and for `books_lying`.

## Could
1. A 0.6 mm open joint runs down the side at y -0.36 between `side_*` and `cupboard_side_*`. One L shaped side, or an overlap of 1 mm, would hide it.
2. From behind, the crown is open: a dark slot from z 2.285 to 2.346. Not seen against a wall. A strip 1.199 x 0.010 x 0.060 at y -0.006, z 2.315 closes it.
