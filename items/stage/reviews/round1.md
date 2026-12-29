# Review round 1: stage

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `stage.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. Heights are z above the floor and front is -y, in metres.

Measured: 57 parts, 17,056 triangles, 0.71 MB.

There is no stage in the photos, so it was judged against a common hotel stage.

## Problems

None found.

## Checked and fine

- 4.84 x 2.42 x 0.40 with the skirt. Lowest point 0.0005.
- The four decks stand 1 mm apart, each on its own four legs. Inside each deck all parts touch.
- No faces of two parts in one plane.
- The legs run from the feet up to the underside of the boards. The skirt covers the front and both sides, and the back is open, as the text says.
- Height against `stage-steps`: the steps are 0.133 and 0.267 high and the stage is 0.400, so all three rises are the same 0.133.
- The hem of the skirt reaches y -1.222, 22 mm in front of the deck. In a room, put the back of the steps at y -1.222.
- Swatch material `carpet_charcoal` exists. `moves` is empty.

Verdict: PASS
