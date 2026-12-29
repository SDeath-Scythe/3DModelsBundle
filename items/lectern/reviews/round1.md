# Review round 1: lectern

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `lectern.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. The changes below were tried on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 19 parts, 5,380 triangles, 0.53 MB.

## Problems

- **MED: the shaped board along the front edge of the top is missing.**
  - Evidence: three of the photos show it clearly. It is a low board on the audience side with two peaks and a dip between them. It is the most recognisable part of this stand.
  - Change: add this before the line `# microphone on a bendy neck`:

```python
# shaped board along the front edge: two peaks with a dip between them
h_ = [(.340, .022), (.200, .024), (.130, .034), (.095, .062), (.065, .080), (.040, .066), (.020, .042), (0, .036)]
h_ = [(p.x, p.z) for p in smooth_path([Vector((x, 0, z)) for x, z in h_], 5)]; zc = zt(-.238) + .020
prism("top_crest", [(-.340, zc), (.340, zc)] + [(x, zc + z) for x, z in h_] + [(-x, zc + z) for x, z in h_[-2::-1]], -.247, -.229, root, wood, plane="xz", bevel=.002, grain="x")
```

- **MED: the top is too narrow for the body.**
  - Evidence: the top is 0.65 wide on a 0.60 body, 1.08 times. In the photo taken from the front it is about 1.28 times.
  - Change: `top_board` width `W + .050` to `W + .140`, and `paper_stop` width `W + .010` to `W + .100`.

## Checked and fine

- 0.65 x 0.51 x 1.45 with the microphone (0.74 wide after the change). The top slopes from about 1.15 at the front down to about 1.00 at the speaker. Right for a standing speaker.
- The slope, the paper stop, the open shelves and the microphone all face the speaker at the back.
- All parts touch and no faces of two parts lie in one plane, before or after.
- The gold crest and the dark frame are not on the stand in the photos, where the front is plain. `item.json` names the crest, so it is taken as a choice.
- No swatches. `moves` is empty.

Verdict: FIX THEN PASS
