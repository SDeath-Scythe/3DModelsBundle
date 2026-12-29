"""The furniture of the rooms, as functions, so that a whole floor can hold them. Each one is called inside `with R.at(...)`
and uses that room's own coordinates. The single rooms in rooms/ keep their own scripts."""
from hotel import *

W, D, DN, O, M, TL, TD = "wall-plain", "wall-door", "wall-door-narrow", "wall-wood", "wall-marble", "wall-tiled", "wall-tiled-door"


def span(key, w, own=1.2): n = max(1, round(w / own)); return [(key, own, w / n)] * n


def see_through(R):
    """The blue glass of the building is a mirror from the street. On a floor you stand inside, so there it lets you look out."""
    for m in {s.material for o in bpy.data.collections[R.key].objects if o.type == "MESH" for s in o.material_slots if s.material}:
        if m.name.startswith("glass_blue"):
            b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (.32, .52, .68, 1); b.inputs["Metallic"].default_value = 0; b.inputs["Alpha"].default_value = .30
            m.name = "glass_see_through"; m.use_backface_culling = False; m.surface_render_method = "BLENDED"


def lounge_group(R, x, y, turn=0):
    """Two lounge chairs with a side table between them, facing the way `turn` says."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for k in (-1, 1): R.put("lounge-chair", x + k * .72 * c, y + k * .72 * s, 0, turn)
    R.put("side-table", x, y)


def laid_table(R, x, y, i=0):
    R.put("dining-table", x, y)
    for dx, dy, t in ((0, -.52, 180), (0, .52, 0), (-.52, 0, 90), (.52, 0, -90)): R.put("dining-chair", x + dx, y + dy, 0, t)
    for k, t in ((-1, 0), (1, 180)):
        R.put("plate-setting", x + k * .035, y + k * .228, .7503, t)
        R.put("water-goblet", x - k * .305, y + k * .115, .7503, t); R.put("cup-and-saucer", x - k * .300, y + k * .275, .7503, t - 35)
    R.put("cruet-set", x - .085, y, .7503, 0); R.put("bud-vase", x + .075, y, .7503, 40 * i)


def toilets(R, men):
    """A public toilet 2.34 m wide. The door is in the front wall, the cubicles stand at the back."""
    w, yb = R.x1 - R.x0, R.y1
    c = w / 2
    for i in range(2):
        o = R.put("toilet-cubicle", R.x0 + c * (i + .5), yb, 0, 0); o.scale.x = c / 1.2
        R.put("toilet", R.x0 + c * (i + .5) - .02, yb)
    side, sg = ("left", 1) if men else ("right", -1)
    s0 = R.y0 + 1.55
    for i in range(2):
        R.on(side, "basin", s0 + .80 * i); R.on(side, "mirror-shelf", s0 + .80 * i, 1.22)
    other = "right" if men else "left"
    if men:
        for i in range(2): R.on(other, "urinal", s0 - .1 + .80 * i)
    R.on(other, "hand-dryer", R.y0 + .95 if not men else R.y0 + 2.95, 1.18)
    R.put("floor-bin", (R.x1 - .20) if men else (R.x0 + .20), R.y0 + (.55 if men else .30))
    for y in (R.y0 + .9, R.y0 + 2.4, yb - .75): R.put("ceiling-light", (R.x0 + R.x1) / 2, y, R.h + .072, 0, "ceiling")
