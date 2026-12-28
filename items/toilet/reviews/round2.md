# Toilet: review round 2

Looked at: no pictures yet, so judged from the numbers only; `scripts/build.py`; `toilet.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (11 parts, 8,148 triangles, 0.24 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| HIGH lid runs into the cistern | Yes | The lid turned in steps to 95 degrees touches nothing. Open, it ends at y -.152 and keeps 5 mm to the cistern lid (y -.150) and 16 mm to the cistern body. It would only touch at 98. |

## Findings

No HIGH or MEDIUM left.

- **LOW: the seat and lid do not quite meet their hinge posts.** 3.3 mm of air to the seat and 4.3 mm to the lid when closed. It is behind the seat and hard to see. A thin hinge bar along x between post and seat would close it.

## Checked and fine

- The turn in `item.json` (-95 on x) goes the right way, with the pivot at y -.210, z .422.
- Cistern, cistern lid, flush ring and buttons still sit on each other with less than 1 mm between them. The front of the pan has not moved (y -.653).

Verdict: PASS
