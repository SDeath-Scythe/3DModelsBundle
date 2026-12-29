# Review round 1: lift-doors

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `lift-doors.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes); both doors slid in 12 steps and tested against the fixed parts. No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **MED: the two doors hang from nothing.**
  - Evidence: the leaves end at z 2.088 and the track starts at 2.093, a 5 mm gap with no part between them (picture 07).
  - Change: add two hangers a leaf in the leaf loop: `for i, x in enumerate((-.15, .15)): box(f"leaf_hanger_{s}_{i+1}", (.060, .012, .0085), (x, 0, CH + .0405), root, dark, bevel=0, parent=k)`. They run 1.8 mm into the leaf and 1.8 mm into the track, and stay inside the track over the whole slide.
- **LOW: the front trim stands 2.3 mm off the wall.**
  - Evidence: the wall face is at y -0.060; the back of `trim_*` is at -0.0623.
  - Change: move the trims 2 mm back (`-T / 2 - .0083` to `-T / 2 - .0063`, three places) and everything on them with it (display .0170 to .0150, digit bars .0203 to .0183, arrow .0208 and .0198 to .0188 and .0178). Make the three jamb parts `T + .002` deep, centred on y .001, so they do not poke through the trim.
- **LOW: the meeting edges of the doors can flicker when open.**
  - Evidence: `leaf_edge_*` and `leaf_panel_*` have faces 0.4 mm apart over about 90 cm2.
  - Change: pivot x `LW / 2 + .0008` to `LW / 2 + .0012`, and edge x `LW / 2 - .0026` to `LW / 2 - .0022`. The gap is then 0.8 mm.

## Checked and fine

- The frame is 0.968 wide and 2.086 high in the 0.976 x 2.094 opening: 4 mm free each side, 8 mm on top, both covered by the trims.
- Both `moves` nodes exist. Slid 0.46, the doors clear the whole 0.900 opening (inner edges at 0.460) and touch only the track and the sill. They run behind the wall, with 10 mm between.
- The wall is centred on y = 0 here, but `wall-door` has its wall from y 0 to 0.12. In a scene this item goes 0.06 further back.
- Fits `lift-cabin`: same 0.900 x 2.050 opening and floors level. The rearmost part (sill) ends at y 0.115, so the cabin goes at y 0.115 or more.
- The digit reads 3 and the arrow points up. Swatch material `steel_brushed` exists. 0.07 MB.

Verdict: FIX THEN PASS
