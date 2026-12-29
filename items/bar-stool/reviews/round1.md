# Review round 1: bar-stool

Looked at: pictures 01 and 02; `scripts/build.py`; `bar-stool.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (17 parts, 6,676 triangles, 0.44 MB).

## Problems

- **MEDIUM: the two back posts come up through the seat cushion.**
  - Evidence: at z 0.72 to 0.77 the posts are at y 0.146 to 0.168 while the cushion goes back to y 0.20. They cut up to 29 mm inside the leather, with no hole or seam round them.
  - Change: run the posts behind the cushion: per post `(n.x*.160, n.y*.160 - .004, SEAT-.075)`, `(n.x*.236, .210, SEAT-.070)`, `(n.x*.236, .210, SEAT+.020)`, then forward into the back face of the back band, ending at `(n.x*R, n.y*R - .035, SEAT+.110)`.

## Checked and fine

- Seat 0.768 high, 0.31 under the top of the 1.08 bar counter. Foot rail 0.27 high in front, 0.50 below the seat. Back top 0.98.
- All four foot rails end inside the legs, legs meet the seat frame, glides stand on z = 0.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
