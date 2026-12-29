FIX

Overall: the page curve, the uneven halves and the printed lines work well, and the size is right (page 0.150 x 0.225 m). The text is not mirrored. The binding and the ribbon need work.

## Must
1. The cover is three loose strips. The spine strip ends at x +-0.0034 and the boards start at x +-0.0055: 2.1 mm open slots over the full length, with the table showing through at both ends of the book.
   Fix: `cover_spine` 0.0106 wide in place of 0.0068 (0.2 mm left each side, reads as the hinge groove), 0.0024 thick in place of 0.0016, centre z 0.0013. That also closes the dark hole under the page block (its underside is at z 0.0029, the spine now ends at 0.0017).
2. The page cuts through the ribbon at the lower edge: a white line right across the ribbon at y -0.1125, seen in the hero and the close-up. The ribbon starts to drop exactly at the page edge, and its points are 6 mm apart, so the straight piece between them passes under the corner.
   Fix: add a path point at y -0.1133 and let the drop start there: `over = -H / 2 - .0008 - p[1]`.

## Should
1. The top end of the ribbon is a cut tab lying over the page edge: it ends at y 0.1135, 1 mm out in the air.
   Fix: one more point at the start, x 0.001, y 0.1140, z 0.003, so it goes down into the spine.

## Could
1. Left and right page carry exactly the same line pattern, clear from above. A second page picture, or one that starts with a chapter title, would fix it.
2. The edges of the page block are one flat colour. Fine lines (about 0.5 mm apart) in a small texture would read as pages.
3. A 0.8 mm gap runs down the gutter between the two halves. Start the pages at x 0.0001 in place of 0.0004.
4. No page numbers.
