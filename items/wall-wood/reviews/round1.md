# Review round 1: wall-wood

Looked at: quick pictures 01 and 02, `scripts/build.py`, `check_item.py`, and the GLB measured on its own; also the reception pictures. Sizes in metres unless marked mm, Z up, room side is -Y.

`check_item.py`: PASS (14 parts, 840 triangles, 0.33 MB).

## Problems

- **MEDIUM: the grain breaks at every section joint.** The grain runs sideways, and one wood picture covers 1.00 while a section is 1.20 wide. So the pattern jumps by 0.20 at every joint. In the reception picture of the bar, the sections on the right wall show clear upright cut lines through all seven rows.
  Change: `uv=1.2` on the panels. One picture then fits one section exactly and the grain runs on from one section to the next.
- **LOW: the wood is very orange.** Pictures 01 and 02: strong red orange over the whole wall. It fits the rest of the set, but on five sections in a row it looks older than a modern hotel.
  Change: optional: start with the quieter swatch `#b9a48f` that the viewer already offers. The same goes for the desk.

## Checked and fine

1.20 x 2.70, face on y = 0. The black lines are 8 mm high, lie 2.5 mm behind the wood, and are at the same heights in every section, so they line up along a wall. No faces of different colours closer than 0.3 mm.

Verdict: FIX THEN PASS
