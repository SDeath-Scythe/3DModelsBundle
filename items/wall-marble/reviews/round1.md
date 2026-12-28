# Review round 1: wall-marble

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own; also the reception picture and the shared stone picture. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (6 parts, 360 triangles, 0.16 MB).

## Problems

- **LOW: the stone picture repeats inside each slab.** One picture covers 1.90 and a slab is 2.70 high, so the lowest 0.80 and the top 0.80 of every slab are the same.
  Change: `uv=2.7` on the slabs.
- **LOW: small closed loops and dark blobs in the veins.** Picture 02, right edge, and many in the shared `marble_grey.jpg`. Close up it looks a little like a cracked map. It looks fine from across the room.
  Change: in `make_textures.py` lower the fine warp on the thin veins of the grey marble.
- **LOW: no metal strip where the slab wall ends.** The two inner joints have a strip, but at each end 2 mm is left open down to the pale wall 18 mm behind.
  Change: only matters when two sections stand side by side: then make the outer slabs run to the section edge.

## Checked and fine

2.40 x 2.70, the face is on y = 0, so it meets the wood and plain sections flush. Three 0.80 slabs, metal strips 2.5 mm behind the face. The three slabs start at different places in the stone picture. No faces of different colours closer than 0.3 mm.

Verdict: PASS
