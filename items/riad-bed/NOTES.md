# Riad bed

A cedar double bed with three horseshoe arches in the headboard, star lattice on painted boards and a striped throw.

- **Size:** 2.13 m wide, 2.19 m deep, 1.91 m high.
- **Mattress:** 1.80 x 2.00 m, with its top at 0.61 m.
- **Origin:** on the floor in the middle of the mattress. The foot faces the front (three.js +Z). The back of the headboard is 1.12 m behind the origin, so put the origin 1.13 m from a wall.
- **Files:** `riad-bed.glb`, `riad-bed.html` (viewer), `riad-bed.blend`, `scripts/build.py`, `renders/`. The bedding comes from `_shared/beds.py`, the arches and the lattice from `_shared/moorish.py`.

| Part | What it is |
|---|---|
| `arch_*`, `column_*`, `arch_sill` | the three arches of the headboard and the slim columns between them |
| `headboard_lattice_*`, `frieze_lattice`, `headboard_painted` | star lattice in front of a painted board |
| `cornice_*`, `battlement_*` | the top, with stepped battlements |
| `post_left`, `post_right`, `finial_*` | the posts, with walnut inlay and brass studs |
| `foot_frame`, `side_left`, `side_right` | the lattice frames round the base |
| `mattress`, `duvet`, `pillow_white_*`, `cushion_red_*` | bedding |
| `throw`, `tassels_left`, `tassels_right` | the striped throw across the foot |

**To recolor:** the boards behind the lattice are `paint_teal`. The throw and the cushions are `fabric_throw`, its stripes `fabric_cream` and `fabric_saffron`.

**Guessed:** the whole piece. No photo was used: the arches, stars and cedar follow the Moroccan courtyard, and the size of the mattress follows `double-bed`.

**Left as it is:** the lattice has no back faces, because the painted board stands right behind it. The throw has no underside where it lies on the duvet. `check_item.py` notes both as open edges.

**Checks:** `check_item.py` passes (106 parts, 119,354 triangles, 3.83 MB) and the viewer test passes. Only the builder has reviewed it so far, see `reviews/`.
