# Review round 1: air-diffuser

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own; also the reception picture from the entrance. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (17 parts, 6,972 triangles, 0.26 MB).

## Problems

- **MEDIUM: on a real ceiling the dark slots disappear.** The dark duct reaches 39.5 mm above z = 0 and its dark plate starts at 36 mm. The ceilings here are solid at z = 0, so they cover the duct, the spokes and the top of the first two rings. In the reception picture the diffuser is a pale disc with no dark gaps, not at all like its own picture 01.
  Change: keep everything below z = 0. Lower the rings and the cone by 26 mm (`z = -.040 - .0045 * i`), and use for the duct `[(0, -.0005), (R - .0505, -.0005), (R - .0505, -.029), (R - .0535, -.029), (R - .0535, -.0035), (0, -.0035)]`, for the rim `[(R - .050, -.030), (R - .018, -.038), (R - .004, -.036), (R, -.032), (R, -.0002), (R - .050, -.0002), (R - .050, -.030)]`, and for the spokes z = -0.0095. It then hangs 70 mm below the ceiling.
- **LOW: the middle cone floats.** The three posts above it end at z = -0.0287 and the cone's top there is at -0.0351: a 6 mm gap.
  Change: let the last set of posts run 7 mm lower, into the cone.
- **LOW: the small posts come 1.2 mm out of the underside of rings 1 to 5.** At their inner edge the post ends at ring z + 0.0078 and the ring's lower side is at z + 0.0090.
  Change: end the posts 2 mm higher.

## Checked and fine

0.72 across: large, but right for a lobby. Five even rings that step down to the middle. Every ring faces outwards (volumes measured, all positive). No faces of different colours closer than 0.3 mm.

Verdict: FIX THEN PASS
