# Review round 1: wall-tiled

Looked at: Pictures 01, 02; GLB node list read directly.

## Problems

- **HIGH: 15 of the 18 tiles are missing from the GLB.** It holds only `tile_1_1`, `tile_1_2`, `tile_1_3`, the grout and the wall. The pictures show all 18 because the copies are in the scene but not in the item's collection: they are linked to `bpy.context.collection`, which is not the item's own one. The exporter, the part count and the checker all skip them (5 parts instead of 20). In a browser the wall is bare grout except for three tiles at the lower left. Change: `bpy.data.collections["wall-tiled"].objects.link(o)`, then check that the build reports 20 parts.
- **LOW: waves are faint.** In picture 01 the wall reads nearly flat. Change: `AMP = .0024` instead of `.0016` (tile is 9 mm, there is room; keep the grout behind the lowest point, now y .003).
- **LOW: a 2.5 mm slot shows on the end of the section** between the grout (ends y .007) and the wall (starts y .0095). Change: make the grout bed reach y .0095.

## Checked and fine

1.20 x .12 x 2.70, tile face at y = 0, outer tiles stop 1 mm inside each end so the joint carries on to the next section.

## Verdict

**FIX THEN PASS**
