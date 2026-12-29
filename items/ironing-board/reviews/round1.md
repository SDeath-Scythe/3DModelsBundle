FIX

Overall: reads at once as an ironing board, 1.24 x 0.38 m board at 0.90 m is right, the iron (plate 0.254 x 0.116) is good and lifts 0.16 m without touching anything. The rails under the board are wrong. The repo check prints PASS.

## Must
1. The two slide rails stick out past the board at the nose. They lie at y +-0.162 to 0.174 from x -0.500 on, but the cover is only 0.131 wide (from the middle) at x -0.50 and 0.153 at x -0.40, so about 20 cm of each rail hangs in open air, up to 43 mm outside the edge. Clear in the top view and the hero view.
   They also miss the inner legs: `top_bar_inner` ends at y +-0.132, 30 mm short of the rails.
   Fix: rails at y +-0.105 in place of +-0.168 and x -0.450 to 0.400 (centre -0.025, length 0.85). The board is 0.145 wide there, so they stay hidden. Both top bars then pass under the rails; lower the bars and the leg tops from H - 0.045 to H - 0.054 (also in `t`, so the pin stays on the crossing) so they touch the rails and don't cut into them.

## Should
1. The weave of the cover is far too coarse: the linen picture has about 40 threads and is spread over 0.50 m, so one thread is 12.5 mm. It looks like a basket, not cotton.
   Fix: `uv=.12` in place of `.5` on `cover` (3 mm), `nstr` .25.
2. The feet sit in the middle, not at the ends: on the inner frame at y 0.005 to 0.075, almost touching each other. It would wobble.
   Fix: length 0.045 in place of 0.070, centre at y +-(w - 0.060): 0.0375 to 0.0825 on the inner frame, 0.0675 to 0.1125 on the outer one.

## Could
1. The cord is short and the plug dangles 0.34 m above the floor. A real one is about 2 m: let it reach the floor and lie in one loop there. If so, leave the lower part out of the `iron` node, or the loop lifts with it.
