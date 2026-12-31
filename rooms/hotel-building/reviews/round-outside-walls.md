# Hotel building, review of the new outside walls

**Looked at:** the 10 building pictures, the page pictures (sides, back, left, top right, entrance), the overviews of the 12 remade pieces with single views, the three stone pictures, also laid side by side and across their edge, the build scripts, and how the walkthrough page packs and draws the pieces.
**Measured:** the new building GLB read back into Blender, and 16 close pictures of my own at corners, bands, fins, screens and roof line.
The five new pieces have their own `reviews/round1.md`. HIGH = must fix, MEDIUM = should fix, LOW = nice to have. Sizes in metres.

## Must fix

1. **HIGH: mirrored pieces are inside out on the walkthrough page.** The front left corner and the back corner on the other side show no white blocks, only thin outlines of them (`e_back.jpg` left corner, `e_left.jpg` middle corner). The three canopies on the left of the front show the inside of their top instead of their underside (`e_up.jpg`, `t_o1.jpg`: compare left and right). The page data holds 15 mirrored places: 12 `facade-corner` and 3 `facade-canopy`. `pack.mjs` turns triangles round only for a mirror inside an item, and the page draws many copies in one go, where a mirrored copy keeps its wrong side out. Blender pictures do not show this.
   Change: in `pack.mjs`, when the matrix of a place has a negative determinant, store a mirrored copy of the shape with its triangles turned round, and give the place a matrix without the mirror. The item viewer already skips mirrored parts when it groups copies.
2. **HIGH: corner blocks lie over the first and last window of both sides** (`e_sideR.jpg`). Numbers and change in `facade-corner`.
3. **HIGH: cornice and bands do not turn the back corners** (`e_back.jpg`, `08_back_corner`). A .52 notch in the roof line and a .20 notch in each of three bands, with raw ends. Both need corner pieces.
4. **HIGH: fins run past the bands at both ends** (`e_topR.jpg`), and the star screens on the back do the same. Fins and screens: from z 11.55 to 24.05, four sections, z scale .9766.
5. **HIGH: stone joints break in the back wall.** `facade-plain` is 1.20 wide, which is one and a half blocks, and every piece starts the picture again at its left edge. So the bond is wrong wherever two of them meet, and straight lines run up through all courses (`e_back.jpg`, `08_back_corner`). The widths are also stretched to different sizes: blocks are 61, 77, 80 and 84 cm long beside each other in one wall.
   Change: make a second `facade-plain` that starts half a picture further (`lay` with left = -w/2 - 1.2, checked so that joints carry on), use the two in turn, and share out the back wall so that no piece is scaled by more than 5%.

## Should fix

6. **MEDIUM: brown patches on the fins** (`e_back.jpg`, `e_sideR.jpg`). Each fin is a stack of light and dark rectangles. `openSky` in `light.js` tilts the reflection by a random amount for every .95 x 1.60 square, meant for window panes, but it does so for all metal.
   Change: use the random tilt only for glass, for instance when roughness is below .10.
7. **MEDIUM: the cream stone repeats like a checkerboard.** The picture is 1.60 square and has one dark and one very pale block in the same course, so the same pair comes back every 1.60 across and up. It shows on all large walls from far (`e_back.jpg`, `02_front`).
   Change: a 3.20 x 3.20 picture, or half the difference between blocks and no single darkest or palest block.
8. **MEDIUM: the front wings are plainer than the sides.** `facade-three-windows` has bare holes with a thin sill, while the side windows have a white surround, hood, sill and vent. The front should be the richest side.
   Change: the same white surround (.12 wide, .05 proud) and hood on the three windows, or one long hood and sill across all three.
9. **MEDIUM: front ledges and side bands do not meet** (`e_topR.jpg`, middle). At floors 3 and 7 the ledge top is at +.24 above the floor line and the band top at +.15, the ledge stands out .49 and the band .20, and both stop with a cut end at the corner. The brown neck shows between them.
   Change: let the ledge turn the corner with a mitred end .30 long on the side, put the two tops at the same height, and let the band end against it.
10. **MEDIUM: end faces of the corner blocks are thrown away on the page.** The new `OUTSIDE` rule in `pack.mjs` drops every face that looks backwards, to save the backs of walls. The ends of the side legs of `facade-corner` look the same way, so those ends are open. Found in the code; the camera of the page pictures does not reach it.
    Change: leave `facade-corner` out of that rule.
11. **MEDIUM: a thin upright line every 1.60 through the middle of the stones**, clearest on the dark stone (`facade-slits-round` 02_closeup_round_tops and 03_cap, `facade-slits` 03_top_of_slits), faint on the cream stone (`facade-three-windows` 02_closeup_window, above the windows). The colour picture wraps round well; the line is in the relief. In `make_stone.py` the lean of each block is `lean * x` with x counted from the edge of the picture, so a block that crosses the edge jumps in height there.
    Change: count x and y from the block's own corner (`u` in `blocks`), so the lean carries on across the edge.

## Remade pieces, one by one

| Piece | Finding |
|---|---|
| facade-one-window | Good. The best window on the building. LOW: the opening inside the white surround is still cream stone; make it white too. |
| facade-two-windows | LOW: no sill under the windows, while all others have one. The dark panel ends without an edge; add a thin white line round it. |
| facade-window | LOW: the wide taupe frame is one flat band with a blotchy surface. Add a step (.10 wide, .02 deeper) and halve the bump. |
| facade-strip | LOW: same flat taupe frame. Glass sits only 2 cm behind the wall face, which is fine with the deep frame. |
| facade-slits | LOW: the white sill stops 10 cm in front of the glass and dark stone shows behind it. Make the sill .30 deep. |
| facade-slits-round | MEDIUM: stones inside the round openings are a quarter smaller than on the face (closeup_round_tops), because the cut lays its own picture at 1.2 and the wall at 1.6. Call `lay` again after `cut`, and lay the curved part along the arch. |
| facade-louvre | LOW: open saw-tooth ends where it stands beside flat cream stone (left side of 01, `03_entrance`). Add a white upright edge .05 wide, .12 deep on both sides. |
| facade-ledge | See 9. The piece itself is sound. |
| facade-plain | See 5. |
| facade-three-windows | See 8. |
| facade-pilaster | Good. Joints meet round the corner and across floors. |
| facade-sign-band | LOW: the side is a bare brown slab .53 deep, plain to see from the steps (`t_o1.jpg`). Let the white boards run round the sides. |

## Nice to have

12. **LOW: the roof box is still plain cream paint** beside a parapet that is now stone (`07_roof`). Give it the stone or the white boards.
13. **LOW: a dark upright slit in the granite at the front corners**, z 4.2 to 5.0, where the front beam ends 1 cm before the side one.
14. **LOW: the back wall is flat between the bands.** Its only relief is the two screens and the narrow louvre strip. One more pair of screens or a white frame round the middle part would help.

## Checked and fine

Course heights run on round all four corners and from floor to floor. The window frames sit in their openings without gaps. In the pictures I saw no flicker on the walls themselves, only black faces at the ends of band and cornice; I did not run a ray test for shared planes. The dark wings, the white pilasters and the granite foot work well together and the front reads clearly from far.

Verdict: FIX THEN PASS
