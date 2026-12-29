FIX

Overall: a clear, believable rack (0.57 x 0.46 x 1.02 m) with papers of a real size, and the text reads the right way on front and back. The print breaks at the fold and the front joint is clumsy.

## Must
1. Broken print along the fold of all four papers. The back half of the curve and the top of the back page start at texture height 0.40, which is the middle of the headline "New garden opens by the sea". So a row of black streaks runs along the top of every paper (seen from the front and from above), and on the back the headline is cut in half and smeared.
   Fix: start the back at 0.365 in place of `.40` (empty paper, between the rule at 0.375 and the first text line at 0.355), in all four places of that line.

## Should
1. The slanted sides stick out past the front posts: their square end reaches y -0.236, the post front is at y -0.223, so 13 mm hangs over as a sharp block on both sides.
   Fix: `y0 = -.208` in place of `-.221`, and front posts 0.440 high in place of 0.428.
2. The back page is stretched about 2.7 times in height: 0.40 of the picture is spread over the whole 0.425 m, so the text lines look like tall blocks.
   Fix: show the text band twice. For the 14 back rows (j 22 to 35) take m = (j - 22) % 7 and give the face v from .360 - .345 * m / 7 to .360 - .345 * (m + 1) / 7. That leaves about 1.3 times.

## Could
1. Sheets 1 and 2 cut into each other a little low on the back of every paper (paper 1 at z 0.11 to 0.14, 8 to 10 face pairs), hidden between the sheets. Use the spread factors .4, .7, 1 for the three sheets in place of .8, .8, 1.
2. All four papers are the same edition. A second front page for rods 2 and 4 would look more real.
3. `newspaper-rack.blend1` is a leftover backup file in the item folder. Leave it out of the push.
