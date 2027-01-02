# Review round 1: porthole-wall

Looked at: 00_all_views, 01, 02 and 03 at full size, scripts/build.py, item.json, and the sizes of every part in the finished file; plus one extra close picture of the big rim

## Problems
1. (medium) The wood picture on the rims breaks off at four places. At each one the color and the lines jump, as if two pieces were badly glued. Evidence: 02_closeup_rim, lower right and upper right of the big opening. Change: lay the picture round the ring, so the wood lines follow the bend (along = angle times radius, across = depth), the same way grain_round does it for table edges, with its one seam at the bottom.
2. (low) The last "Rims" button is white, but the rims do not turn white, because the color is multiplied with the honey-colored wood; it looks almost the same as the first one. Evidence: item.json colors #f2ead8 and #f4f2ec; oak() uses wood_honey.jpg. Change: take "#f4f2ec" out, or swap it for a clearly different wood color such as "#c98f5e".
3. (low) Wrong English in the text: "let light and looks through". Change to "Five round openings of different sizes let light and views through."

## Checked and fine
- All five rims fill their holes, go right through the wall and stand out 10 mm on both sides
- No openings touch each other or the edge of the wall
- Openings are round, no corners to see
- Wall is 16 cm thick, fine for a partition

Verdict: FIX THEN PASS
