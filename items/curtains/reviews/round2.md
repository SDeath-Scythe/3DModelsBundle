# Curtains and sheers: review round 2

Reviewed: pictures 00 to 07, the viewer's test picture, `scripts/build.py`, `check_item.py`, and `curtains.glb` measured on its own. Heights are Z above the floor.

`check_item.py`: PASS (28 parts, 58,624 triangles, 1.63 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| M1 sheers hang on nothing | Yes | 01, 03, 04: 12 gliders for each sheer. Measured: they run from the cloth (2.6225) to the rail (2.6465). |
| M2 rail stops short of the ceiling, and runs into the cornice | Yes | The brackets now end at 2.6999. The bedroom scripts leave the cornice off the window wall. There is no `NOTES.md` yet to say so (L4). |
| L1 ropes go into the cloth | No | Still `+ .012` in the script. Measured: cloth up to 6 mm inside the right rope and 3 mm inside the left one. It cannot be seen in 02. |
| L2 hook plate past the wall section | No | `tie_hook_plate_right` still ends at x = 1.203, and the section at 1.200. |
| L3 sheers only just meet | No | Both still end at x = 0.0067. |

## New findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. Ropes in the cloth.** Fix: `+ .020` instead of `+ .012` for `rx` and `ry`.

**L2. Hook plate over the section's edge by 3 mm.** It does no harm beside another wall section, but it would go into a side wall. Fix: move both hooks 10 mm inwards.

**L3. No overlap in the middle.** Measured from hem to rail, the gap is 0.1 mm at most, so no slit shows. Real sheers overlap. Fix: let one side go about 40 mm past the middle, and set it a few millimetres further back.

**L4. The three points above were left without a reason, and `NOTES.md` is missing.** Fix: take them, or say why not. Also write there that this item replaces the cornice on its wall and needs a 2.70 m ceiling.

## Checked and fine

- Rail 2.36 m wide, 2.40 m over the hooks, for a 1.80 m window: a normal cover. Hems 9 to 15 mm above the floor.
- Pleats, the sweep into the ties, tassels and the light sheers look right in every view. The sheers let the window show through.
- Sheers, drapes, ropes and hooks do not run through each other, apart from L1. The sheers stay 43 mm in front of the wall, clear of the sill.

Verdict: PASS
