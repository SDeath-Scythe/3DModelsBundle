# Review round 1: buffet-counter

Looked at: pictures 01 and 02; `scripts/build.py`; `buffet-counter.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (43 parts, 30,000 triangles, 1.01 MB).

## Problems

- **MEDIUM: an open dish shows a flat steel plate.**
  - Evidence: the pan is closed on top at z 1.050, level with its rim (the last ring of the loft is capped). The viewer has three buttons that open the lids, so everybody will see that there is no dish inside.
  - Change: go on with the pan rings inwards and down after the rim: `rr(.485, .325, .033, z + .170)`, `rr(.475, .315, .033, z + .166)`, `rr(.465, .305, .030, z + .125)`. Add a food surface at `z + .140` in its own warm colour, or leave it as an empty pan.
- **LOW: the lid handles do not touch the lids.**
  - Evidence: 3.6 mm of air between handle and lid, on all three.
  - Change: start and end the handle at y -.3320 instead of -.3400.
- **LOW: two counters side by side overlap a little.**
  - Evidence: the cloth is 2.412 wide, the top 2.400. Set 2.404 apart, the cloths go 8 mm into each other.
  - Change: set them 2.415 apart, or take 8 mm off the wave at the two short ends.

## Checked and fine

- 2.40 x 0.75 x 0.88, chafers up to 1.21. Plates 27 cm. All good sizes. 7 cm between chafers.
- Lid buttons: right way. -100 on x lifts the front edge up and back over the rear hinge. The lids touch nothing in 6 steps, and reach y 0.387 when open, 12 mm past the rear edge of the top.
- Legs, pans and plates stand on each other. The body behind the cloth is not visible.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
