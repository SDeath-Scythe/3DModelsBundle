"""Gets one floor of the restaurant ready for the walkthrough page: the scene, a list of its rooms, where you can walk, what you can see from where, and its baked light by day and in the evening.
Run from the repo root: python3 restaurant/walkthrough/tools/export_floor.py ground|upper|roof OUT_FOLDER [--quick]
Then node restaurant/walkthrough/tools/pack.mjs makes the files that the page loads."""
import sys, os, json, math, random, base64
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(REPO, "_shared"))
which, out = sys.argv[1], os.path.abspath(sys.argv[2]); quick = "--quick" in sys.argv
os.makedirs(out, exist_ok=True)
sys.argv = ["build.py", out, "--no-render"]
import numpy as np
from lounge import *

# every room is a zone: a box with its own light. The upper lounge bends round the private room, so it is two boxes
PLAN, ZONES = ZONES, []
for cell, (x0, x1, y0, y1, h, sky) in PLAN[which].items():
    for b in ([(x0, x1, y0, 3.06), (-3.48, x1, 3.06, y1)] if cell == "upper_lounge" else [(x0, x1, y0, y1)]):
        ZONES.append(dict(cell=cell, x0=b[0], x1=b[1], y0=b[2], y1=b[3], h=h, **({"open": True} if sky else {})))
if which == "ground": R = Room("lounge-ground", X0, X1, FRONT, MID, h=H, light=True); ground(R); ground_front(R)
elif which == "upper": R = Room("lounge-upper", X0, X1, OVER, MID, h=H, light=True); upper(R); upper_front(R)
else: R = Room("lounge-roof", X0, X1, OVER, MID, h=LOW, light=True); roof(R)
bpy.context.view_layer.update()

DOORS = {"entrance-pull-doors": ("door_left", "door_right"), "arched-door-wall": ("door_left", "door_right"), "swing-door": ("door_leaf",), "bathroom-door": ("door_leaf",), "fire-door": ("door_leaf",)}
WIDE = ("entrance-pull-doors", "arched-door-wall")          # doors with two leaves
FIXED = ("limewash-wall", "ribbed-wall", "niche-wall", "arched-window-wall", "arched-door-wall", "open-doorway-wall", "porthole-wall", "garden-wall", "terrace-wall", "white-parapet", "wall-plain", "wall-tiled", "wall-tiled-door", "wall-tiled-door-wide",
         "concrete-floor", "terrace-tiles", "roof-deck", "ceiling-room", "ceiling-grid-led", "soffit-panel", "terrace-step", "outside-wall")
CELLS = {"front": dict(ground="lounge", upper="upper_lounge").get(which), "steps": "terrace"}      # parts that stand in no room of their own
roots = [o for o in R.root.children_recursive if o.get("item")]
FRONT = Vector((0, -1, 0))


def zone_of(p, cell=None):
    """The zone a point is in, or the nearest one, first of all in its own room."""
    def far(z): return math.hypot(max(z["x0"] - p.x, 0, p.x - z["x1"]), max(z["y0"] - p.y, 0, p.y - z["y1"]))
    own = [i for i, z in enumerate(ZONES) if z["cell"] == cell] or range(len(ZONES))
    return min(own, key=lambda i: (round(far(ZONES[i]), 3), (ZONES[i]["x1"] - ZONES[i]["x0"]) * (ZONES[i]["y1"] - ZONES[i]["y0"])))


items, leaf_of, doors = [], {}, []
for o in roots:
    m = o.matrix_world; group, _, cell = o.parent.name.partition("/")
    lo = [min((c.matrix_world @ Vector(b))[k] for c in (o, *o.children_recursive) if c.type == "MESH" for b in c.bound_box) for k in range(3)]
    hi = [max((c.matrix_world @ Vector(b))[k] for c in (o, *o.children_recursive) if c.type == "MESH" for b in c.bound_box) for k in range(3)]
    mid = Vector([(a + b) / 2 for a, b in zip(lo, hi)])
    p = mid.copy(); facing = (m.to_3x3() @ FRONT).normalized()
    if group.startswith("wall_"): p = Vector((mid.x, mid.y, mid.z)) + facing * .25
    zi = zone_of(p, CELLS.get(cell, cell))
    it = dict(node=o.name, key=o["item"], group=group, zone=zi, fixed=int(o["item"] in FIXED), size=round(max(b - a for a, b in zip(lo, hi)), 3))
    if o["item"] in DOORS:
        c = Vector((m.translation.x, m.translation.y, 0))
        side = [zone_of(c + facing * s * .45) for s in (1, -1)]
        if o["item"] == "entrance-pull-doors": side = [zone_of(c + facing * .6), zone_of(c - facing * .6)]
        def inside_one(p): return any(z["x0"] - .02 <= p.x <= z["x1"] + .02 and z["y0"] - .02 <= p.y <= z["y1"] + .02 for z in ZONES)
        if not (inside_one(c + facing * .45) and inside_one(c - facing * .45)):
            print("a door that stays shut:", o.name); items.append(it); continue
        it["door"] = len(doors)
        doors.append(dict(node=o.name, key=o["item"], x=round(c.x, 3), y=round(c.y, 3), fx=round(facing.x, 3), fy=round(facing.y, 3), zones=side, leaves=[f"{o.name}/{n}" for n in DOORS[o["item"]]]))
        for n in DOORS[o["item"]]:
            top = next(q for q in o.children_recursive if q.name.split(".")[0] == f"{o.name}/{n}")
            for q in (top, *top.children_recursive): leaf_of[q.name] = it["door"]
    items.append(it)
print(len(items), "items", len(ZONES), "zones", len(doors), "doors")

bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[R.key]
bpy.ops.export_scene.gltf(filepath=os.path.join(out, "floor.glb"), export_format="GLB", use_active_collection=True, export_apply=False, export_yup=True,
                          export_image_format="JPEG", export_image_quality=92, export_cameras=False, export_lights=False, export_extras=False, export_animations=False)

# ---- where you can walk: a grid of 5 cm, looked at from above and sideways with every door open
sc, dg = bpy.context.scene, bpy.context.evaluated_depsgraph_get()
from mathutils.bvhtree import BVHTree
vs, ts, kind, base = [], [], [], 0                          # kind of every triangle: -1 solid, -2 glass, or the door that it belongs to
for o in R.root.children_recursive:
    if o.type != "MESH": continue
    me = o.data; me.calc_loop_triangles(); n, t = len(me.vertices), len(me.loop_triangles)
    v = np.empty(n * 3, np.float64); me.vertices.foreach_get("co", v); M = np.array(o.matrix_world); v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    f = np.empty(t * 3, np.int32); me.loop_triangles.foreach_get("vertices", f); mi = np.empty(t, np.int32); me.loop_triangles.foreach_get("material_index", mi)
    glass = np.array([bool(q.material and q.material.name.startswith(("glass", "sheer"))) for q in o.material_slots] or [False])
    k = np.full(t, leaf_of[o.name]) if o.name in leaf_of else np.where(glass[np.clip(mi, 0, len(glass) - 1)], -2, -1)
    vs.append(v); ts.append(f.reshape(-1, 3) + base); kind.append(k); base += n
tree = BVHTree.FromPolygons(np.concatenate(vs).tolist(), np.concatenate(ts).tolist(), all_triangles=True); kind = np.concatenate(kind).tolist(); del vs, ts
print("tree of", len(kind), "triangles", flush=True)


def ray(p, d, length, glass=False, seen=None):
    """The first thing in the way, going through open doors (and through glass)."""
    while length > 1e-4:
        at, _, f, far = tree.ray_cast(p, d, length)
        if at is None: return None
        k = kind[f]
        if k == -1 or (k == -2 and not glass): return at
        if k >= 0 and seen is not None: seen.add(k)
        p = at + d * .002; length -= far + .002
    return None


STEP = .05
gx0, gy0 = min(z["x0"] for z in ZONES) - .3, min(z["y0"] for z in ZONES) - .3
nx, ny = [math.ceil((max(z[b] for z in ZONES) + .3 - g) / STEP) for b, g in (("x1", gx0), ("y1", gy0))]
full = np.zeros((ny, nx), bool); inside = np.zeros((ny, nx), bool)
for z in ZONES:
    inside[int((z["y0"] - gy0) / STEP):int(math.ceil((z["y1"] - gy0) / STEP)), int((z["x0"] - gx0) / STEP):int(math.ceil((z["x1"] - gx0) / STEP))] = True
for d in doors:                                           # the bit of floor in every doorway
    i, j = int((d["x"] - gx0) / STEP), int((d["y"] - gy0) / STEP); k = 20 if d["key"] in WIDE else 14; inside[max(0, j - k):j + k, max(0, i - k):i + k] = True
def strip(x0, x1, y0, y1): inside[int((y0 - gy0) / STEP):int(math.ceil((y1 - gy0) / STEP)), int((x0 - gx0) / STEP):int(math.ceil((x1 - gx0) / STEP))] = True
strip(3.15, 4.35, 8.20, 8.70)                              # the open doorway to the stairs, on every floor
if which == "ground": strip(-6.6, -5.4, 8.20, 8.70); strip(4.9, 7.1, -5.1, -4.6)      # the one to the hall, and the top of the steps
down, ax, ay = Vector((0, 0, -1)), Vector((1, 0, 0)), Vector((0, 1, 0))
for j in range(ny):
    for i in range(nx):
        if not inside[j, i]: continue
        x, y = gx0 + (i + .5) * STEP, gy0 + (j + .5) * STEP
        if ray(Vector((x, y, 1.9)), down, 1.86): full[j, i] = True; continue
        if which != "ground" and any(z["cell"].endswith("stairs") and z["x0"] < x < z["x1"] and z["y0"] < y < z["y1"] for z in ZONES) and not ray(Vector((x, y, 1.9)), down, 1.95): full[j, i] = True; continue      # the open well over the last flight
        for h in (.10, .45, .95, 1.5):
            p = Vector((x, y, h))
            if ray(p, ax, STEP): full[j, i] = True; full[j, min(nx - 1, i + 1)] = True
            if ray(p, ay, STEP): full[j, i] = True; full[min(ny - 1, j + 1), i] = True
blocked = full | ~inside
RAD = .17
r = int(RAD / STEP) + 1; wide = blocked.copy()
for dj in range(-r, r + 1):
    for di in range(-r, r + 1):
        if math.hypot(di, dj) * STEP > RAD: continue
        s = np.ones_like(blocked)
        s[max(0, dj):ny + min(0, dj), max(0, di):nx + min(0, di)] = blocked[max(0, -dj):ny + min(0, -dj), max(0, -di):nx + min(0, -di)]
        wide |= s
# keep only what you can get to from the middle of the floor
sx, sy = dict(ground=(3.0, 2.6), upper=(0, 2.0), roof=(0, 3.0))[which]; near_by = [(math.hypot(gx0 + (i + .5) * STEP - sx, gy0 + (j + .5) * STEP - sy), j, i) for j, i in zip(*np.nonzero(~wide))]
start = min(near_by)[1:]; print("start", round(min(near_by)[0], 2), "m from the middle")
free, todo = np.zeros_like(wide), [start]; free[start] = True
while todo:
    j, i = todo.pop()
    for b, a in ((j + 1, i), (j - 1, i), (j, i + 1), (j, i - 1)):
        if 0 <= b < ny and 0 <= a < nx and not wide[b, a] and not free[b, a]: free[b, a] = True; todo.append((b, a))
for i, z in enumerate(ZONES):
    s = free[int((z["y0"] - gy0) / STEP):int((z["y1"] - gy0) / STEP), int((z["x0"] - gx0) / STEP):int((z["x1"] - gx0) / STEP)]
    print(f"zone {i} {z['cell']} {z['x1']-z['x0']:.2f} x {z['y1']-z['y0']:.2f}: {s.sum()*STEP*STEP:.1f} m2 to walk on", flush=True)
from PIL import Image
Image.fromarray(np.where(free, 255, np.where(full, 0, 120)).astype(np.uint8)[::-1]).save(os.path.join(out, "walk.png"))

# ---- which zones you can see from which, and through which doors
random.seed(4)
cells = [[(gx0 + (i + .5) * STEP, gy0 + (j + .5) * STEP) for j, i in zip(*np.nonzero(free)) if z["x0"] <= gx0 + i * STEP <= z["x1"] and z["y0"] <= gy0 + j * STEP <= z["y1"]] for z in ZONES]
see = []
for a, A in enumerate(ZONES):
    row = {}
    for b, B in enumerate(ZONES):
        if a == b or not cells[a]: continue
        ways = set()
        for _ in range(60 if quick else 260):
            x, y = random.choice(cells[a]); p = Vector((x, y, 1.6)); q = Vector((random.uniform(B["x0"] + .05, B["x1"] - .05), random.uniform(B["y0"] + .05, B["y1"] - .05), random.uniform(.1, B["h"] - .1)))
            seen = set()
            if ray(p, (q - p).normalized(), (q - p).length, True, seen) is None: ways.add(tuple(sorted(seen)))
        ways = [w for w in ways if not any(set(v) < set(w) for v in ways)]
        if ways: row[b] = [list(w) for w in ways]
    see.append(row)
json.dump(dict(floor=which, rise=RISE, zones=[{k: (round(v, 3) if isinstance(v, float) else v) for k, v in z.items()} for z in ZONES], doors=doors, items=items, see=see,
               grid=dict(x=round(gx0, 3), y=round(gy0, 3), step=STEP, nx=nx, ny=ny, free=base64.b64encode(np.packbits(free, bitorder="little").tobytes()).decode())), open(os.path.join(out, "floor.json"), "w"))
print("see", [len(s) for s in see], flush=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "floor.blend"), copy=True)

# ---- light: a white sheet just in front of every wall, floor and ceiling, once with the furniture and once without
st = bpy.data.collections.new("studio"); sc.collection.children.link(st)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.86, .90, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
sun = bpy.data.lights.new("sun", "SUN"); sun.energy, sun.angle, sun.color = 3.0, .02, (1, .90, .76)
o = bpy.data.objects.new("sun", sun); st.objects.link(o); o.rotation_euler = (Vector((0, 0, 0)) - Vector((-.55, -1, .95))).to_track_quat("-Z", "Y").to_euler()
for i, z in enumerate(ZONES):
    W, D = z["x1"] - z["x0"], z["y1"] - z["y0"]; m = min(W, D) * .30
    n = max(1, round(max(W, D) / 4)); long_x = W > D; 
    if z.get("open"): continue                               # the sky lights it
    for k in range(n):
        f = (k + .5) / n; x = z["x0"] + W * (f if long_x else .5); y = z["y0"] + D * (.5 if long_x else f)
        L = (W if long_x else D) / n
        lamp(f"lamp_{i}_{k}", (x, y, z["h"] - .10), (L * .55 if long_x else W * .55, D * .55 if long_x else L * .55), 4.4 * W * D / n, (1, .92, .82))
def shade(x0, x1, y0, y1, z0, z1):
    """A box that only keeps the sun and the sky out: the floors above this one."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); q = bpy.context.object; q.scale = (x1 - x0, y1 - y0, z1 - z0); q.visible_camera = False
if which == "ground": shade(X0 - .36, X1 + .36, OVER, MID + .1, 4.05, 2 * RISE); shade(3.0, X1 + .36, MID, 11.14, RISE + .1, 3 * RISE - 1.3)      # the upper floor, and the house of the stairs
if which == "upper": shade(X0 - .36, X1 + .36, OVER, MID + .1, 4.05, RISE); shade(3.0, X1 + .36, MID, 11.14, RISE + .1, 2 * RISE - 1.3)
bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, dict(ground=-.6, upper=-4.8, roof=-9)[which])); q = bpy.context.object
m = bpy.data.materials.new("land"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.42, .38, .32, 1); q.data.materials.append(m)

PX = 12 if quick else 26                                   # dots of light for a metre
rects, faces = [], []
for i, z in enumerate(ZONES):
    e, x0, x1, y0, y1, h = .006, z["x0"], z["x1"], z["y0"], z["y1"], z["h"]; W, D = x1 - x0, y1 - y0; g = .022; near = lambda v: .05      # clear of the ribs and arches of the walls
    # floor, ceiling, then the walls that face +x, -x, +y, -y. Each is (corner, along u, along v), u x v points into the room
    for k, (c, u, v) in enumerate((((x0, y0, g), (W, 0, 0), (0, D, 0)), ((x0, y1, h - e), (W, 0, 0), (0, -D, 0)),
                                   ((x0 + near(x0), y0, 0), (0, D, 0), (0, 0, h)), ((x1 - near(x1), y1, 0), (0, -D, 0), (0, 0, h)),
                                   ((x1, y0 + near(y0), 0), (-W, 0, 0), (0, 0, h)), ((x0, y1 - near(y1), 0), (W, 0, 0), (0, 0, h)))):
        s = PX * (1 if k == 0 else .62); rects.append([i, k, max(4, round(Vector(u).length * s)), max(4, round(Vector(v).length * s))]); faces.append((Vector(c), Vector(u), Vector(v)))
AW, PAD = 1024 if not quick else 512, 2
order = sorted(range(len(rects)), key=lambda i: -rects[i][3]); x = y = row = 0; at = {}
for i in order:
    w_, h_ = rects[i][2] + 2 * PAD, rects[i][3] + 2 * PAD
    if x + w_ > AW: x, y, row = 0, y + row, 0
    at[i] = (x + PAD, y + PAD); x += w_; row = max(row, h_)
AH = 4 * math.ceil((y + row) / 4); print("light map", AW, AH)
me = bpy.data.meshes.new("sheets"); vs, uv = [], []
for i, (c, u, v) in enumerate(faces):
    z, k, w_, h_ = rects[i]; X, Y = at[i]; parts = [(0, 1, 0, 1, 0)]
    for a0, a1, b0, b1, d in parts:
        if a1 - a0 < 1e-4: continue
        for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1)): q = c + u * a + v * b; q += d * (Vector((1, 0, 0)) if k == 2 else Vector((0, 1, 0))); vs.append(q); uv.append(((X + a * w_) / AW, (Y + b * h_) / AH))
me.from_pydata([tuple(p) for p in vs], [], [tuple(range(4 * i, 4 * i + 4)) for i in range(len(vs) // 4)]); ul = me.uv_layers.new(name="uv")
for l in me.loops: ul.data[l.index].uv = uv[l.vertex_index]
white = bpy.data.materials.new("sheet"); white.use_nodes = True; nt = white.node_tree; bs = nt.nodes["Principled BSDF"]; bs.inputs["Base Color"].default_value = (1, 1, 1, 1); bs.inputs["Roughness"].default_value = 1; bs.inputs["Specular IOR Level"].default_value = 0
img = bpy.data.images.new("light", AW, AH, float_buffer=True, is_data=True); tn = nt.nodes.new("ShaderNodeTexImage"); tn.image = img; nt.nodes.active = tn
me.materials.append(white); sheets = bpy.data.objects.new("sheets", me); st.objects.link(sheets)
for k in ("diffuse", "glossy", "transmission", "volume_scatter", "shadow", "camera"): setattr(sheets, "visible_" + k, False)
sc.render.engine = "CYCLES"; cy = sc.cycles; cy.device = "CPU"; cy.samples = 24 if quick else 56; cy.max_bounces = 6; cy.diffuse_bounces = 4; cy.transparent_max_bounces = 24; cy.sample_clamp_indirect = 4; cy.use_denoising = False; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03
sc.render.bake.margin = 4; sc.render.use_persistent_data = True
flat = [o for o in roots if o["item"] in ("round-rug", "hanging-ivy") or which == "upper" and o["item"] == "plaster-column"]      # these would only leave dark lines on the walls
for o in roots:
    if o.parent.name.startswith("wall_") and o["item"] not in FIXED and o not in flat:
        q = [o.matrix_world.inverted() @ (c.matrix_world @ Vector(b)) for c in (o, *o.children_recursive) if c.type == "MESH" for b in c.bound_box]
        if min(p.y for p in q) > -.09: flat.append(o)          # thin things on a wall: pictures, panels, signs, switches
LAMPS = ("marble-globe-lamp", "dome-lamp", "leaf-lamp", "paper-lantern", "cordless-lamp", "star-lamp", "wall-lantern", "ground-uplight", "arch-light")
KEEP = ("front-glass", "folding-glass", "shop-window-dark", "diamond-panel", "folding-roof", "serving-pass", "terrace-railing", "slatted-screen", "plaster-column", *LAMPS, *DOORS)
flat = [o for o in flat if o["item"] not in KEEP or which == "upper" and o["item"] == "plaster-column"]      # the columns upstairs stand on the edge between two rooms
loose = [o for o in roots if o["item"] not in FIXED and o["item"] not in KEEP and o not in flat]
print("left out of the light:", sorted({o["item"] for o in flat}))
for o in flat:
    for q in (o, *o.children_recursive): q.hide_render = True


def smooth(a, it):
    """Take the noise out inside each sheet, but keep edges: a small bilateral filter on every rectangle."""
    o = a.copy()
    for i, (_, _, w_, h_) in enumerate(rects):
        X, Y = at[i]; s = a[Y:Y + h_, X:X + w_].copy()
        for _ in range(it):
            l = np.log(s.mean(2, keepdims=True) + .01); num, den = s * 1.0, np.ones_like(l)
            for dy in range(-2, 3):
                for dx in range(-2, 3):
                    if not (dx or dy): continue
                    jj = np.clip(np.arange(h_) + dy, 0, h_ - 1); ii = np.clip(np.arange(w_) + dx, 0, w_ - 1)
                    t = s[jj][:, ii]; k = np.exp(-(dx * dx + dy * dy) / 4.5 - ((l[jj][:, ii] - l) / .13) ** 2); num += t * k; den += k
            s = num / den
        o[Y:Y + h_, X:X + w_] = s
        for q in range(1, PAD + 1):                        # repeat the edge outwards
            o[Y - q, X:X + w_] = s[0]; o[Y + h_ - 1 + q, X:X + w_] = s[-1]
        for q in range(1, PAD + 1): o[Y - PAD:Y + h_ + PAD, X - q] = o[Y - PAD:Y + h_ + PAD, X]; o[Y - PAD:Y + h_ + PAD, X + w_ - 1 + q] = o[Y - PAD:Y + h_ + PAD, X + w_ - 1]
    return o


def clean(a):
    """Blender's denoiser, over the light map as a picture."""
    im = bpy.data.images.new("noisy", AW, AH, float_buffer=True, is_data=True); im.pixels = np.concatenate([a, np.ones((AH, AW, 1), np.float32)], 2).ravel().tolist(); im.filepath_raw = "/tmp/lounge_noisy_"+which+".exr"; im.file_format = "OPEN_EXR"; im.save()
    s2 = bpy.data.scenes.new("clean"); s2.render.resolution_x, s2.render.resolution_y, s2.render.resolution_percentage = AW, AH, 100
    cm = bpy.data.cameras.new("c"); cm.type = "ORTHO"; cm.ortho_scale = max(1, AH / AW); s2.camera = bpy.data.objects.new("c", cm); s2.collection.objects.link(s2.camera); s2.camera.location.z = 1
    pm = bpy.data.meshes.new("p"); h = AH / AW / 2; pm.from_pydata([(-.5, -h, 0), (.5, -h, 0), (.5, h, 0), (-.5, h, 0)], [], [(0, 1, 2, 3)]); l = pm.uv_layers.new(name="uv")
    for k, t in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): l.data[k].uv = t
    mt = bpy.data.materials.new("p"); mt.use_nodes = True; t = mt.node_tree; t.nodes.clear(); a1, a2, a3 = t.nodes.new("ShaderNodeTexImage"), t.nodes.new("ShaderNodeEmission"), t.nodes.new("ShaderNodeOutputMaterial")
    src_ = bpy.data.images.load("/tmp/lounge_noisy_"+which+".exr", check_existing=False); src_.colorspace_settings.name = "Non-Color"; a1.image = src_; a1.interpolation = "Closest"
    t.links.new(a1.outputs[0], a2.inputs[0]); t.links.new(a2.outputs[0], a3.inputs[0]); pm.materials.append(mt); s2.collection.objects.link(bpy.data.objects.new("p", pm))
    s2.render.engine = "CYCLES"; c2 = s2.cycles; c2.device = "CPU"; c2.samples = 1; c2.use_adaptive_sampling = False; c2.pixel_filter_type = "BOX"; c2.filter_width = .01; c2.use_denoising = True; c2.denoiser = "OPENIMAGEDENOISE"; c2.denoising_input_passes = "RGB"
    s2.render.image_settings.file_format = "OPEN_EXR"; s2.render.image_settings.color_depth = "32"; s2.render.filepath = "/tmp/lounge_clean_"+which+".exr"; s2.view_settings.view_transform = "Raw"
    bpy.ops.render.render(write_still=True, scene=s2.name)
    r = bpy.data.images.load("/tmp/lounge_clean_"+which+".exr", check_existing=False); r.colorspace_settings.name = "Non-Color"; b = np.array(r.pixels[:], np.float32).reshape(AH, AW, r.channels)[..., :3]
    for q in (im, src_, r): bpy.data.images.remove(q)
    bpy.data.scenes.remove(s2); return b


def mend(a):
    """On the walls and ceilings, dots that lie inside another wall or behind a door frame get no light at all: they take it from the nearest dot that does."""
    from scipy.ndimage import binary_dilation, distance_transform_edt, uniform_filter
    for i, (_, k, w_, h_) in enumerate(rects):
        if k == 0: continue
        X, Y = at[i]; s = a[Y:Y + h_, X:X + w_]; l = s.mean(2); bad = l < .10 * np.median(l)
        if not bad.any() or bad.mean() > .7: continue
        bad = binary_dilation(bad); near = distance_transform_edt(bad, return_distances=False, return_indices=True); t = s[near[0], near[1]]; soft = np.stack([uniform_filter(t[..., c], 5, mode="nearest") for c in range(3)], 2); s[bad] = soft[bad]
    return a


def bake(name, it):
    bpy.ops.object.select_all(action="DESELECT"); sheets.select_set(True); bpy.context.view_layer.objects.active = sheets
    for go in range(3):                                      # the first bake after a render can come back black
        bpy.context.view_layer.update(); bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, margin=4)
        a = np.array(img.pixels[:], np.float32).reshape(AH, AW, 4)[..., :3]
        if a.max() > 0: break
    assert a.max() > 0, name + " is black"
    print(name, "mean", a.mean(), "99%", np.percentile(a, 99), "max", a.max())
    a = clean(mend(a.copy())); print('cleaned', a.mean()); a = smooth(a, it); b = np.sqrt(np.clip(a / 4.0, 0, 1))   # 0 to 4, as a square root
    Image.fromarray((b * 255 + .5).astype(np.uint8)[::-1]).save(os.path.join(out, name + ".png"))


hid = [q for o in loose for q in (o, *o.children_recursive)]


def both(tag):
    """The light with the furniture, then without."""
    sheets.hide_render = False
    for o in flat:
        for q in (o, *o.children_recursive): q.hide_render = True
    bake(tag + "light", 1)
    for q in hid: q.hide_render = True
    bake(tag + "light_empty", 1)
    for q in hid: q.hide_render = False
    for o in flat:
        for q in (o, *o.children_recursive): q.hide_render = False
    sheets.hide_render = True


WARM, PLAIN = (1, .74, .48), (1, .90, .78)


def dusk():
    """Evening: no sun, a dark blue sky, the ceiling lamps turned down and warmer, and the small lamps on."""
    sun.energy = 0; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (.10, .16, .36, 1); b.inputs[1].default_value = .10
    for i, z in enumerate(ZONES):
        c = z["cell"]
        k, col = {"kitchen": (.85, PLAIN), "wash": (.62, WARM), "wc1": (.70, PLAIN), "wc2": (.70, PLAIN), "stairs": (.50, WARM)}.get(c, (.30, WARM))      # the guest rooms live by their own lamps
        z["dim"] = round(k ** .5, 2)                        # how bright the lamps in the ceiling still look
        for li in bpy.data.lights:
            if li.name.startswith(f"lamp_{i}_"): li.energy *= k; li.color = col
    def spot(p, e, r=.05, col=(1, .66, .36)):
        li = bpy.data.lights.new("small", "POINT"); li.energy, li.shadow_soft_size, li.color = e, r, col; q = bpy.data.objects.new("small", li); st.objects.link(q); q.location = p; q.visible_camera = False
    n = 0
    HANG = {"marble-globe-lamp": (-1.40, 5), "dome-lamp": (-1.10, 9), "leaf-lamp": (-.92, 8), "paper-lantern": (-.80, 12), "star-lamp": (-.55, 5), "cordless-lamp": (.20, 1.6), "ground-uplight": (.06, 3)}
    for o in roots:
        m = o.matrix_world
        if o["item"] in HANG: z, e = HANG[o["item"]]; spot(m @ Vector((0, 0, z)), e); n += 1
        elif o["item"] == "wall-lantern": spot(m @ Vector((0, -.22, .10)), 6, .06); n += 1
        elif o["item"] == "lit-tree":
            for q in range(5): spot(m @ Vector((.95 * math.cos(q * 1.257), .95 * math.sin(q * 1.257), 2.1 + .3 * (q % 3))), 3.0, .05); n += 1
        elif o["item"] == "arch-light":
            for x, z in ((-1.3, 1.0), (-1.0, 2.4), (0, 3.0), (1.0, 2.4), (1.3, 1.0)): spot(m @ Vector((x, -.6, z)), 2.5, .06); n += 1
        elif o["item"] == "back-bar":
            for x in (-.6, .6): spot(m @ Vector((x, -.3, 1.9)), 2.0, .05); n += 1
        elif o["item"] == "cake-case": spot(m @ Vector((0, -.45, 1.0)), 1.5, .05, (1, .85, .66)); n += 1
    for z in ZONES:                                          # under the open sky: a soft light from above, so that people can see what they eat
        k = {"terrace": 2.6, "roof_deck": 1.0}.get(z["cell"])
        if not k: continue
        W, D = z["x1"] - z["x0"], z["y1"] - z["y0"]; nx, ny = round(W / 3.3), max(1, round(D / 3.4))
        for a in range(nx):
            for b_ in range(ny):
                li = bpy.data.lights.new("soft", "AREA"); li.energy, li.size, li.color = k * W * D / (nx * ny), .5, (1, .72, .44); q = bpy.data.objects.new("soft", li); st.objects.link(q); q.visible_camera = False
                q.location = (z["x0"] + W * (a + .5) / nx, z["y0"] + D * (b_ + .5) / ny, 2.95)
    print("evening:", n, "small lamps", flush=True)


both("")

# ---- what shiny things reflect: a picture all around from the middle of every zone
cam = bpy.data.cameras.new("round"); cam.type = "PANO"; cam.panorama_type = "EQUIRECTANGULAR"; cam.clip_start = .05
co_ = bpy.data.objects.new("round", cam); st.objects.link(co_); sc.camera = co_; co_.rotation_euler = (math.pi / 2, 0, 0)
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = (256, 128, 100) if quick else (512, 256, 100)
cy.samples = 16 if quick else 24; cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.max_bounces = 4
sc.render.image_settings.file_format = "OPEN_EXR"; sc.render.image_settings.color_depth = "16"
def rounds(tag):
  for i, z in enumerate(ZONES):
    if not cells[i]: cells[i] = [((z["x0"] + z["x1"]) / 2, (z["y0"] + z["y1"]) / 2)]
    mx, my = (z["x0"] + z["x1"]) / 2, (z["y0"] + z["y1"]) / 2; x, y = min(cells[i], key=lambda c: math.hypot(c[0] - mx, c[1] - my))
    co_.location = (x, y, 1.45); z["eye"] = [round(x, 3), round(y, 3), 1.45]
    sc.render.filepath = f"/tmp/lounge_round_{which}.exr"; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(f"/tmp/lounge_round_{which}.exr", check_existing=False); im.colorspace_settings.name = "Non-Color"; W_, H_ = im.size
    a = np.array(im.pixels[:], np.float32).reshape(H_, W_, im.channels)[..., :3]; bpy.data.images.remove(im)
    Image.fromarray((np.sqrt(np.clip(a / 8, 0, 1)) * 255 + .5).astype(np.uint8)[::-1]).save(os.path.join(out, f"{tag}round_{i:02d}.png"))


rounds("")
dusk(); both("eve_"); rounds("eve_")
j = json.load(open(os.path.join(out, "floor.json")))
for z, q in zip(j["zones"], ZONES): z["eye"], z["dim"] = q["eye"], q["dim"]
j["light"] = dict(w=AW, h=AH, rects=[[r[0], r[1], at[i][0], at[i][1], r[2], r[3]] for i, r in enumerate(rects)])
json.dump(j, open(os.path.join(out, "floor.json"), "w"))
print("FLOOR_DONE", which)
