# Review round 1: sign-digits

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `sign-digits.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The changes below were built and measured on a copy outside the repo. Metres, front is -y.

## Problems

- **MEDIUM: the 1 reads as a capital I.**
  - Evidence: `digit_1` is a plain bar, 7 x 50 mm, with no flag (pictures 01, 02, 04). On a door, 101 would look like I0I.
  - Change: add this at the end of `_shared/lettering.py` (nothing else there changes):
    ```
    def one(o):
        """Give a digit 1 its flag: the font draws it as a bare stroke, which reads as a capital I."""
        z = [v.co.z for v in o.data.vertices]; z0, h = min(z), max(z) - min(z); bm = bmesh.new()
        bm.faces.new([bm.verts.new((x * h, 0, z0 + t * h)) for x, t in ((-.048, 0), (.096, 0), (.096, 1), (-.008, 1), (-.200, .87), (-.200, .73), (-.048, .83))])
        bm.normal_update(); bmesh.ops.triangulate(bm, faces=bm.faces); box_uv(bm); bm.to_mesh(o.data); bm.free()
    ```
    and in `scripts/build.py`: `from lettering import letters` to `from lettering import letters, one`, and a new line after `o = letters(...)`: `    if c == "1": one(o)`. Tried: it reads as a 1, 15 mm wide, still 50 mm high and centred.

## Checked and fine

- All 11 digits: own origin exactly in the middle, back on y = 0, 3 mm thick, 50 mm high. They are separate on purpose.
- No face is missing or turned round. Swatch material `brass_brushed` exists. The text matches.

Verdict: FIX THEN PASS
