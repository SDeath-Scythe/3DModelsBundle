# Review round 1: weight-bench

Looked at: all 7 pictures at full size; `scripts/build.py`; `item.json`; `weight-bench.glb` measured on its own (which parts touch, faces closer than 0.7 mm, sizes); the reference photos; `check_item.py`. The changes below were tried on a copy outside the repo: all 33 parts then hold together and nothing lies in one plane any more. The softer pads and the shorter back pad were not tried. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (33 parts, 6,992 triangles, 0.27 MB). It does not see the points below.

## Problems

- **HIGH: the leg rollers are not joined to the bench.**
  - Evidence: `leg_post`, its bars and the four rollers (11 parts) touch nothing else. The post passes 6 mm in front of the end of `top_beam` (picture 02).
  - Change: start `top_beam` at y -.572 instead of -.545.
- **HIGH: the sides of the two posts lie in the same plane as the beams, which leaves black patches.**
  - Evidence: the posts, `top_beam` and `spine` are all 0.055 wide, so their sides are all at x 0.0275. Pictures 02 and 05 show black corners under the seat beam at both posts. The overlap is 49 cm2 at the back post and 24 cm2 at the front one.
  - Change: make `front_post` and `back_post` .051 wide instead of .055.
- **LOW: the back pad goes into the seat pad.**
  - Evidence: up to 19 mm at the hinge, along the whole width.
  - Change: start `back_pad` at .020 instead of -.010.
- **LOW: the pads look crumpled.**
  - Evidence: pictures 01 to 04 show deep wrinkles all over. The pads in the photos are smooth.
  - Change: in `leather_black` change `nstr=.4` to about `.12`.
- **LOW: the note in `build.py` speaks of a button that lays the back flat.**
  - Evidence: `moves` is empty, and the prop could not follow the back.
  - Change: take "the button lays it flat" out of the comment.

## Checked and fine

- 0.57 x 1.29 x 0.94, seat 0.457 high, back at 40 degrees. Real bench sizes.
- The prop reaches the pin in the back rails and stands between its two plates.
- The text matches: the back tipped up and foam rollers. Swatch materials `leather_black` and `steel_grey` exist.

Verdict: FIX THEN PASS
