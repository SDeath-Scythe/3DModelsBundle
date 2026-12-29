# Review round 1: tea-trolley

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (41 parts, 8,140 triangles, 0.29 MB).

## Problems

- **MEDIUM: the handles fold into themselves at all four bends.** The bend is tighter than the pipe is thick: 1.7 mm bend radius for an 11 mm radius pipe. Rebuilt on its own, that path gives about 50 faces per handle that face inwards, and picture 02 shows a pinch and a dark crease in the bend. In a browser those faces show as nicks.
  Change: round the bend with a 35 mm radius: straight up to `H - .035`, then a quarter circle in steps of 9 degrees, moving x out by `.016 * (1 - cos t)`, y in by `.035 * (1 - cos t)` and z up by `.035 * sin t`. Tested on its own: smallest bend 32 mm and no folded faces.
- **MEDIUM: the three trays hang in the air.** Every tray keeps a 3.5 mm gap to all four posts, and nothing else holds it. The four rails also stop 0.5 mm short of the posts. The gap shows in picture 02 beside the front post.
  Change: make `tray_*_end_*` `D - .068` long, which goes 2.5 mm into each post, and the rails `W / 2 - .034` to each side.

## Checked and fine

0.81 x 0.46 x 0.93, a normal service trolley. All four wheels stand on z = 0. The castors turn on the post line with the wheel 22 mm behind it, like real ones, and one was turned a full circle without touching anything.

Verdict: FIX THEN PASS
