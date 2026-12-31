# Review round 1: road-junction

Looked at: three rough pictures, `scripts/build.py`, the exported size, and the piece standing in the street. Sizes in metres.

## Must fix

- **stop lines are in the wrong lane on all four arms. MUST FIX**
  - A car coming in on the +x arm drives towards -x, so its lane is y > 0. The script paints y < 0. `road-crossing` has it right (x > 0 with y > 0).
  - Fix: in `pick`, change `v * u * t < 0` to `v * u * t > 0`.

## Should fix or nice to have

- **gutters and edge lines run on past the rounded kerb. SHOULD FIX**
  - The kerb starts to curve at 6.0 m from the middle, but the gutter and white line go straight on to 3.8 m, so they end as loose strips in the asphalt.
  - Fix: add `-5.95, 5.95` to `c`, and draw gutters and edge lines only where `abs(u) > 5.95`.

Verdict: FIX FIRST. All of it is done in the final piece.
