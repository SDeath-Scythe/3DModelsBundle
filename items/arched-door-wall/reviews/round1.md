# Review round 1: arched-door-wall

Looked at: 00_all_views, 01, 02 and 03 at full size, scripts/build.py, item.json, and the sizes of every part in the finished file; plus a test of both leaves turned to 80 degrees, with two extra pictures

## Problems
1. (high) When the doors open, each leaf cuts through its door post. The leaf swings to the back, but its turning point is on its front face, so its back edge goes about 36 mm into the post. Evidence: item.json turns door_left by +80 and door_right by -80; build.py puts the turning point at y0 + .006, x = 0.6995; at 80 degrees leaf_left reaches x = -0.736, and the post lies from -0.7475 to -0.7025. Change: let the leaves open to the front, where the hinges are: in item.json use -80 for door_left and +80 for door_right, and put the turning point in the middle of the hinge pin (next point). Tested for 5, 45 and 80 degrees: the leaf then clears the post, the cross bar and the surround.
2. (medium) The hinge pins float. There is a 2 mm gap to the post and a 7 mm gap to the leaf. They are also not at the turning point. Evidence: the extra close picture shows the pin with its shadow beside it; hinge y is .0293 to .0443, post front .0462, leaf front .0510. Change: put the pins at y = .0445, x = 0.6995, and put door_left and door_right at the same x and y. Move the leaf parts back by 6.5 mm inside them (cy = .0255), so the closed leaf stays where it is.

## Checked and fine
- Leaves are 69 cm wide each and 2.13 m high, good for a double door
- Handles at 1.02 m on both sides, they point to the hinges, and their roses touch the leaf
- 7 mm between the leaves and 8 mm under them, normal
- Fixed glass sits inside its frame on all sides
- Posts, cross bar, side feet and arch join well (03)
- Name, text and swatches are right

Verdict: FIX THEN PASS
