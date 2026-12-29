# oval-mirror: review round 1

Verdict: **FIX**. A tidy model, but it looks too narrow for the piece it stands for.

Looked at: all renders, `item.json`, `scripts/build.py`, `check_item.py`, and `oval-mirror.glb` measured in Blender. Compared with the reference. Sizes are metres with Z up, as in `build.py`, unless it says three.js.

`check_item.py`: PASS, 8 parts, 5,968 triangles, 0.21 MB.

## Findings

1. **should: It is too narrow.**
   - Where: It is .440 wide and .660 tall, a ratio of .67. In the reference it hangs between two square panels turned on their corners on the same wall. Correcting for the slant of the wall with those two panels, the ratio comes out between .9 and 1.1. This is an estimate from one slanted view, so keep it a clear oval.
   - Fix: Set `W = .580` and keep `H = .660`. Move the hanger plates from x .11 to .14. The rest follows from `W`.
2. **nice: The gold line is too thin and sunken to read.**
   - Where: Pictures 01 and 02: it shows as a dark orange hairline, because it stands only about 1 mm proud over 3 mm. The reference shows no gold.
   - Fix: Drop it, or make it 4 mm wide and 2 mm proud.
3. **nice: The hanger rings are very small.**
   - Where: 16 mm across with wire 1.6 mm thick.
   - Fix: Make them 22 mm across with 2 mm wire, and keep them inside the 5 mm recess at the back.
4. **nice: The text only makes sense next to two other models.**
   - Where: "It hangs between the two woven hangings."
   - Fix: Say "It is made to hang between the red and the brown woven hangings."

## Checked and fine

- Height .660 against .792 for the panels matches the reference.
- The mirror has a ground edge and sits 1.5 mm or more inside the frame. The back is flat on y 0, and both hangers show. No parts float or flicker.
- The frame keeps one width all the way round, and the green is right.
