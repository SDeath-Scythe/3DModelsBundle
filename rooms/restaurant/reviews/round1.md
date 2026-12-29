# Restaurant, review round 1

**Looked at:** five viewer pictures (outside, back, top, from the door, from the buffet), `build.py`, `item.json`, and `restaurant.glb` read back into Blender. Measured: size and place of every item, triangle hits, plan gaps, the narrowest point of each walking route, the door swing, and 156,000 rays.
**Not covered:** no final renders exist yet. No comparison with reference photos. Walking and door taps were tested before.

## Findings

**1. MEDIUM: both ways behind the buffet are blocked by the planters.** `planter_1` stands 6 cm from the left end of `buffet-counter_1`. `planter_2` leaves 40 cm at the right end. The 77 cm behind the counters cannot be used.
*Change:* `R.put("planter", -3.0, 3.19)` and `R.put("planter", 3.22, 3.20)`. Tested: 71 cm between the buffet and the right planter, so staff can get in there. The left end stays closed (19 cm), which is fine with one way in.

**2. MEDIUM: the seats along the front wall have 31 cm behind them.** `dining-chair_1`, `_9` and `_17` end at y -3.288, the wall is at -3.600. The chairs cannot be pulled out properly. The aisle between the two rows is 62 cm, and only 37 cm is left between the tables side by side (`dining-chair_4` to `_11`, `_12` to `_19`).
*Change:* `for x in (-2.15, -.02, 2.11): for y in (-2.25, .15):`. Tested: 51 cm behind the front seats, 72 cm between the rows, 45 cm side by side, 52 cm to the curtain at its closest, 64 cm along the wood wall, 1.08 m to the buffet.

**3. MEDIUM: the door meets a chair.** Opened past 80 degrees the leaf hits `dining-chair_20` (at 85 degrees). At the 80 degrees of the viewer it stops just in front of it.
*Change:* point 2 fixes it: the chair then starts at y -2.52 and the leaf ends at -2.70.

**4. MEDIUM: joints show in the wood wall** (`wall-wood_1` to `_6`), as in the reception. See reception round 2, point 4, for a tested fix in the item.

**5. LOW: the curtain rails run into the cornice.** `curtains_1` and `curtains_3` fill the wall to its ends, and the back and front cornices stand 7 cm out there, so rail and drape top go 2 to 5 cm into the moulding.
*Change:* `cornice=range(1, 6)` on the back and front walls, plus `R.strip("back", "cornice", -3.43, -2.4, R.h)` and the same for `"front"`. Not tested. Leave it if the cut end looks worse.

**6. LOW: a dark upright line between the two counters.** The tops are 5 mm apart and the cloth has rounded corners there. It reads as two tables side by side, so it can stay.

**7. LOW: no NOTES.md yet.**

## Checked and fine

- No ray leaves the room. No furniture cuts into other furniture. All chairs, tables, planters and counters stand at z 0.
- Chairs sit 5.6 cm off the table legs and tops, facing their table. Seats next to each other are 6.5 cm apart.
- From the door to the buffet the way is 70 cm or wider.
- The chafing dishes and plates face the guests, with 1.38 m in front of the buffet now.
- Heights: buffet top .88, dishes 1.21, canvas 1.62 to 2.42 and centred over the buffet, windows .62 to 2.30.

Verdict: FIX THEN PASS
