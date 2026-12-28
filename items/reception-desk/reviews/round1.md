# Review round 1: reception-desk

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own; also the reception picture from the entrance. No picture shows the staff side, so that side was judged from measurements only. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (44 parts, 4,352 triangles, 0.50 MB).

## Problems

- **LOW: no room for knees on the staff side.** The work top is at sitting height (0.76), but the shelf at 0.42 runs the whole 1.90 between the pedestals and its edge is only 193 mm behind the work top's edge.
  Change: make the shelf and its supports 0.15 deep instead of 0.30, and move their centre to `-D / 2 + .306 + .075`. That leaves 0.34 for knees.
- **LOW: the shelf ends poke 1 mm out of the outer side of their supports.** Shelf ends at x = 0.950, supports end at 0.949.
  Change: shelf width `W - 1.146`, so it ends at the inner face of the supports.
- **LOW: a 4 mm slit at both front corners of the metal kick plate.** The front plate's back is at y = -0.344 and the side plates start at -0.340.
  Change: side plates `D - .096` long, centred on y = 0.008.
- **LOW: the six drawers do not open.** They are fixed boxes in front of a solid pedestal, while the bedside table's drawer slides.
  Change: fine for a room model. If the desk is sold on its own, give the drawers pivots and hollow the pedestals.

## Checked and fine

3.04 x 0.82, guest counter at 1.12 and work top at 0.76: right for a small hotel. Ten equal 0.30 front panels with 6 mm dark joints, and the joints carry on round the corners. The stone counter comes 20 mm out over the front. Desk stands on z = 0. No faces of different colours closer than 0.3 mm.

Verdict: PASS
