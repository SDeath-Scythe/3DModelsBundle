# Review round 1: dining-chair

Looked at: pictures 01 and 02; `scripts/build.py`; `dining-chair.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (10 parts, 14,014 triangles, 0.44 MB). It does not measure how deep parts go into each other.

## Problems

- **HIGH: the rear corners of the seat stick out through the back shell.**
  - Evidence: the seat is a rounded rectangle, the back is an oval band. At the two rear corners (x +-0.221, y 0.221, z 0.425) the seat comes 45 mm out of the outside of the band. Picture 01 shows it as a bulge at the lower left of the back.
  - Change: let the rear half of the seat follow the band. In `rr()`, for each point with `y > Y0`: `s = hypot(x / RX, (y - Y0) / RY)`, and if `s > 1.02` move the point to `x * 1.02 / s`, `Y0 + (y - Y0) * 1.02 / s` (move the RX, RY, Y0 line above `rr`). The seat then ends inside the thickness of the band.
- **MEDIUM: the top line of the back has two hard corners.**
  - Evidence: the top is flat at z 0.836 from 50 to 130 degrees, then drops in a straight slope. Both pictures show a sharp corner on each side, which upholstery does not have.
  - Change: in `sec()` replace `min(1, e * 1.25) ** 1.3` by a soft step: `t_ = min(1, e / .92)`, then `t_ * t_ * (3 - 2 * t_)`.
- **LOW: not centred on its origin.**
  - Evidence: y runs from -0.270 to 0.318.
  - Change: move everything 24 mm to the front, or note it in `NOTES.md`.

## Checked and fine

- 0.55 x 0.59 x 0.84, seat 0.48 high. The front half is at most 0.68 high, so it slides under the dining table (0.716 clear).
- Channels are even and end inside the seat. Legs meet the seat and stand on their glides.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
