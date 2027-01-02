# Double bed

A hotel double bed: a green velvet base in two halves, a mattress, a white duvet, a runner tied in a fan bow, two white pillows and two velvet cushions.

- **Size:** base 1.80 x 1.98 m, mattress top at 0.61 m, 1.13 m to the top of the cushions. The duvet hangs 0.06 m outside the base at the sides and foot and about 0.08 m at the two foot corners.
- **Origin:** on the floor in the middle of the bed. The foot faces the front (three.js +Z). The headboard face goes at 1.00 m behind the origin.
- **Files:** `double-bed.glb`, `double-bed.html` (viewer), `scripts/build.py` (calls the shared builder `_shared/beds.py`), `renders/`.

| Part | What it is |
|---|---|
| `base_left`, `base_right` | the two halves of the divan, with `_piping` low down |
| `foot_left_1` to `foot_right_4` | plastic feet |
| `mattress`, `mattress_piping_*` | mattress with two piping lines |
| `duvet` | one shaped sheet with two soft folds at each foot corner and a level hem |
| `runner`, `runner_bow`, `runner_knot` | runner that hangs over the left side and gathers into the bow |
| `pillow_white_*`, `cushion_green_*` | bedding, settled until it touches |

**To recolor:** the green parts all use the material `fabric_velvet`. Its texture is grey, so change the color only.

**Guessed:** exact sizes (taken from common divan sizes), the feet, the back of the bed and the mattress under the duvet.

**Checks:** `check_item.py` passes (23 parts, 136,592 triangles, 3.23 MB) and the viewer test passes. Three review rounds, see `reviews/`. The first duvet was a cloth simulation whose corners never hung well, so round 2 asked for a shaped one. Round 3 left two small points, this file and a crease that crossed itself at the foot corners. Both are fixed: a fresh count finds no crossings.

**Left as it is:** a gap of up to 8 mm under the inner half of the left pillow, and small dents on the back of the pillows, which face the headboard.