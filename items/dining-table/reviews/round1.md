# Review round 1: dining-table

Looked at: pictures 01 and 02; `scripts/build.py`; `dining-table.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (9 parts, 3,368 triangles, 0.20 MB).

## Problems

None found.

## Checked and fine

- 0.80 x 0.80 x 0.75, 0.716 clear below the top. Base 0.446 square, enough for this top.
- Straight sides, so two tables push together without a gap.
- Top, edge, plate, column, base and glides sit on each other with gaps of 0.5 mm or less.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: PASS
