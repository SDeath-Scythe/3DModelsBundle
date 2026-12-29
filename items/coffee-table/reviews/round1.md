# Review round 1: coffee-table

Looked at: pictures 01 and 02; `scripts/build.py`; `coffee-table.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (16 parts, 1,696 triangles, 0.31 MB). It does not look for parts that hang free.

## Problems

- **MEDIUM: the lower shelf rests on nothing.**
  - Evidence: the shelf ends at x +-0.485, the two rails that should carry it start at x +-0.4995. That is a 14.5 mm open gap at both ends, and 1.2 mm to the nearest leg. Picture 02 shows the gap between shelf and rail.
  - Change: make the shelf `2 * X + .0214` wide instead of `W - .13`, so it lies on both rails and ends flush with their outside. It is 0.465 deep and still passes between the legs.

## Checked and fine

- 1.10 x 0.60 x 0.42, normal size. Legs, aprons and top meet. Shelf height 0.14.
- Grain runs along the length of each part.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
