"""Gets one floor of the hotel ready for the walkthrough page: the scene, a list of its rooms, where you can walk, what you can see from where, and its baked light by day and in the evening.
Run from the repo root: python3 walkthrough/tools/export_floor.py ground|middle|bedroom|roof OUT_FOLDER [--quick]
Then node walkthrough/tools/pack.mjs makes the files that the page loads."""
import sys, os, json, math, random, base64
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(REPO, "_shared"))
which, out = sys.argv[1], os.path.abspath(sys.argv[2]); quick = "--quick" in sys.argv
os.makedirs(out, exist_ok=True)
sys.argv = ["build.py", out, "--no-render"]
import numpy as np
import assemble
from assemble import *

ZONES = []                                                 # every covered floor is a zone: a box with its own light


def note_cover(self, key, step, group, z=0, skip=(), open=None, _old=assemble.Room.cover):
    if group == "floor":
        c = self.cells[self.cell]; a = math.radians(c["turn"]); co, si = round(math.cos(a)), round(math.sin(a))
        p = [(c["x"] + x * co - y * si, c["y"] + x * si + y * co) for x, y in ((self.x0, self.y0), (self.x1, self.y1))]
        ZONES.append(dict(cell=self.cell, x0=min(p[0][0], p[1][0]), x1=max(p[0][0], p[1][0]), y0=min(p[0][1], p[1][1]), y1=max(p[0][1], p[1][1]), h=2.70))
    return _old(self, key, step, group, z, skip, open)


assemble.Room.cover = note_cover
src = open(os.path.join(REPO, "rooms", which + "-floor", "scripts", "build.py")).read().split('if __name__ == "__main__"')[0]
ns = {"__name__": "floor", "__file__": os.path.join(REPO, "rooms", which + "-floor", "scripts", "build.py")}
exec(compile(src, "build.py", "exec"), ns)
R = ns["R"]
from layouts import *
import layouts, courtyard
if which == "ground": ns["ground"](R); ns["behind_the_hotel"](R); ns["glass_front"](R)
elif which == "roof": layouts.roof_floor(R)
elif which == "middle": (ns.get("middle_floor") or layouts.middle_floor)(R)
else: bedroom_floor(R)
see_through(R)
up = GROUND_RISE if which == "ground" else RISE; high = 2.70 if which == "roof" else up - .20      # on the roof no flight goes on up
for z in ZONES:
    if z["cell"] == "stairs_way": z["h"] = high
ZONES[:] = [z for z in ZONES if z["cell"] not in ("stairs", "staff_stairs", "courtyard")]
if which != "ground": ZONES.append(dict(cell="corridor", x0=UNITS["U1"][0], x1=layouts.ROOF_EAST if which == "roof" else UNITS["U4"][1], y0=-CW, y1=CW, h=2.70))
ZONES.append(dict(cell="stairs", x0=UNITS["C"][0], x1=UNITS["C"][1], y0=STAIR_Y, y1=Y_OUT, h=high))
ZONES.append(dict(cell="staff_stairs", x0=STAFF["stairs"][0], x1=STAFF["stairs"][1], y0=Y_IN, y1=Y_OUT, h=high))
for i, (x, y) in enumerate([(x, LOBBY) for x in LIFTS] + [(STAFF_X["room"], STAFF["lift_y"])]): ZONES.append(dict(cell=f"lift_{i+1}", x0=x - .80, x1=x + .80, y0=y + T + .06, y1=y + T + 1.46, h=2.25))
if which == "ground":                                      # the way through the back wall, and the courtyard: the open court and its four galleries
    ZONES.append(dict(cell="courtyard_way", x0=courtyard.WAY_X - .555, x1=courtyard.WAY_X + .555, y0=Y_OUT, y1=courtyard.WALL_IN - .12, h=2.085)); ZONES.extend(courtyard.zones())
if which == "roof":                                        # the terrace in front lies under the open sky; what stands on it belongs to the building
    import rooftop
    ZONES.append(dict(cell="terrace", x0=-12.85, x1=rooftop.X1 + .05, y0=-8.50, y1=rooftop.Y0, h=2.70, open=True))
R.put("sign-digits", 0, -40, -60, 0, "furniture", name="spare_digits")
bpy.context.view_layer.update()

DOORS = {"room-door": ("door_leaf",), "bathroom-door": ("door_leaf",), "sliding-door": ("leaf",), "fire-door": ("door_leaf",), "swing-door": ("door_leaf",), "hall-door": ("door_leaf_left", "door_leaf_right"), "lift-doors": ("leaf_left", "leaf_right"), "sliding-entrance": ("door_left", "door_right"), "studded-door": ("leaf_left", "leaf_right"), "steam-room-front": ("door",)}
FIXED = ("wall-plain", "wall-door", "wall-door-narrow", "wall-door-double", "wall-end", "wall-marble", "wall-tiled", "wall-tiled-door", "wall-tiled-door-wide", "wall-window", "wall-wood", "floor-corridor", "floor-lobby", "floor-room", "floor-wood",
         "ceiling-corridor", "ceiling-grid", "ceiling-grid-led", "ceiling-room", "ceiling-tray", "courtyard-wall", "courtyard-wall-door", "zellige-floor", "terracotta-floor", "beam-ceiling")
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
    if cell == "front": zi = -1
    elif o["item"] == "lift-cabin": zi = next(i for i, z in enumerate(ZONES) if z["cell"] == "lift_" + o.name[-1])
    elif cell == "courtyard" and o["item"] in courtyard.ARCADE: zi = next(i for i, z in enumerate(ZONES) if z.get("open"))      # the arches belong to the open court
    elif o.name.startswith("wall_way_deep"): zi = next(i for i, z in enumerate(ZONES) if z["cell"] == "courtyard_way")
    else: zi = zone_of(p, cell)
    it = dict(node=o.name, key=o["item"], group=group, zone=zi, fixed=int(o["item"] in FIXED), size=round(max(b - a for a, b in zip(lo, hi)), 3))
    if o["item"] in DOORS:
        c = Vector((m.translation.x, m.translation.y, 0))
        side = [zone_of(c + facing * s * .45) for s in (1, -1)]
        if o["item"] == "sliding-entrance": side = [next((i for i, z in enumerate(ZONES) if z["cell"] == "terrace"), -1), zone_of(c - facing * .6)]
        if o["item"] == "lift-doors": side = [zone_of(c + facing * .45), next(i for i, z in enumerate(ZONES) if z["cell"] == "lift_" + o.name[-1])]
        def inside_one(p): return any(z["x0"] - .02 <= p.x <= z["x1"] + .02 and z["y0"] - .02 <= p.y <= z["y1"] + .02 for z in ZONES)
        if o["item"] not in ("sliding-entrance", "lift-doors", "steam-room-front") and not (inside_one(c + facing * .45) and inside_one(c - facing * .45)):
            print("a door that stays shut:", o.name); items.append(it); continue
        it["door"] = len(doors)
        doors.append(dict(node=o.name, key=o["item"], x=round(c.x, 3), y=round(c.y, 3), fx=round(facing.x, 3), fy=round(facing.y, 3), zones=side, leaves=[f"{o.name}/{n}" for n in DOORS[o["item"]]], **({"turn": -1} if o["item"] == "steam-room-front" else {})))
        for n in DOORS[o["item"]]:
            top = next(q for q in o.children_recursive if q.name.split(".")[0] == f"{o.name}/{n}")
            for q in (top, *top.children_recursive): leaf_of[q.name] = it["door"]
    if o["item"] == "sign-digits" and o.name.startswith("number_") and which == "bedroom": it["floor_digit"] = f"{o.name}/digit_1"
    items.append(it)
print(len(items), "items", len(ZONES), "zones", len(doors), "doors")

bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[R.key]
bpy.ops.export_scene.gltf(filepath=os.path.join(out, "floor.glb"), export_format="GLB", use_active_collection=True, export_apply=False, export_yup=True,
                          export_image_format="JPEG", export_image_quality=92, export_cameras=False, export_lights=False, export_extras=False, export_animations=False)

if which == "roof": R.groups.update({g: empty(g, R.root) for g in ("roof", "pavilion_top")}); rooftop.machines(R, 0); bpy.context.view_layer.update()      # only to walk round them and for their shade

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
    i, j = int((d["x"] - gx0) / STEP), int((d["y"] - gy0) / STEP); k = 18 if d["key"] in ("hall-door", "studded-door") else 14; inside[max(0, j - k):j + k, max(0, i - k):i + k] = True
if which == "ground": inside[int((-4.0 - gy0) / STEP):int((-1.4 - gy0) / STEP), int((2.6 - gx0) / STEP):int((2.9 - gx0) / STEP)] = True
down, ax, ay = Vector((0, 0, -1)), Vector((1, 0, 0)), Vector((0, 1, 0))
for j in range(ny):
    for i in range(nx):
        if not inside[j, i]: continue
        x, y = gx0 + (i + .5) * STEP, gy0 + (j + .5) * STEP
        if ray(Vector((x, y, 1.9)), down, 1.86): full[j, i] = True; continue
        if which == "roof" and any(z["cell"].endswith("stairs") and z["x0"] < x < z["x1"] and z["y0"] < y < z["y1"] for z in ZONES) and not ray(Vector((x, y, 1.9)), down, 1.95): full[j, i] = True; continue      # the open well over the last flight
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
# keep only what you can get to from the lobby
start = (int((2.1 - gy0) / STEP), int((-.6 - gx0) / STEP)); assert not wide[start], "the lobby is blocked"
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
json.dump(dict(floor=which, rise=up, zones=[{k: (round(v, 3) if isinstance(v, float) else v) for k, v in z.items()} for z in ZONES], doors=doors, items=items, see=see,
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
    n = max(1, round(max(W, D) / 4)); long_x = W > D; lift = z["cell"].startswith("lift_")
    if z.get("open"): continue                               # the sky lights it
    for k in range(n):
        f = (k + .5) / n; x = z["x0"] + W * (f if long_x else .5); y = z["y0"] + D * (.5 if long_x else f)
        L = (W if long_x else D) / n
        lamp(f"lamp_{i}_{k}", (x, y, z["h"] - .10), (L * .55 if long_x else W * .55, D * .55 if long_x else L * .55), 4.4 * W * D / n * (1.6 if lift else 1), (1, .92, .82))
if which == "ground":                                      # the roof of the covered walk keeps the sun out
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -7.7, 3.4)); q = bpy.context.object; q.scale = (26.4, 2.4, 1); q.visible_camera = False; ground_y = -7.7
else: ground_y = None
bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, -.8 if which == "ground" else -8)); q = bpy.context.object
m = bpy.data.materials.new("land"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.42, .38, .32, 1); q.data.materials.append(m)

PX = 12 if quick else 26                                   # dots of light for a metre
rects, faces = [], []
GALLERY = [f(z[k] for z in ZONES if z["cell"] == "courtyard") for k, f in (("x0", min), ("x1", max), ("y0", min), ("y1", max))] if any(z["cell"] == "courtyard" for z in ZONES) else [1e9]
for i, z in enumerate(ZONES):
    e, x0, x1, y0, y1, h = .006, z["x0"], z["x1"], z["y0"], z["y1"], z["h"]; W, D = x1 - x0, y1 - y0; g = .022 if not z["cell"].startswith("lift_") else .03
    a0_ = .06 if z["cell"] == "courtyard" and not z.get("open") else e; near = lambda v: a0_ if min(abs(v - t) for t in GALLERY) < .01 else e      # clear of the plaster frame round the courtyard door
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
low = {}                                                   # the wall that closes the space under a flight stands inside the box: that part of the picture is taken at the wall
for o in roots:
    if o.name.startswith("wall_under_"):
        q = [c.matrix_world @ Vector(b) for c in (o, *o.children_recursive) if c.type == "MESH" for b in c.bound_box]
        lo, hi = [min(p[j] for p in q) for j in range(3)], [max(p[j] for p in q) for j in range(3)]; side = hi[0] - lo[0] < hi[1] - lo[1]      # it faces +x, or -y
        low[next(i for i, z in enumerate(ZONES) if z["cell"] == o.name[11:])] = (2, 1, lo[1], hi[1], hi[2], Vector((hi[0] + .006, 0, 0))) if side else (5, 0, lo[0], hi[0], hi[2], Vector((0, lo[1] - .006, 0)))
for i, (c, u, v) in enumerate(faces):
    z, k, w_, h_ = rects[i]; X, Y = at[i]; parts = [(0, 1, 0, 1, 0)]
    if z in low and low[z][0] == k:
        _, j, p0, p1, top, put = low[z]; a, b, t = max(0, (p0 - c[j]) / u[j]), min(1, (p1 - c[j]) / u[j]), top / v.z; parts = [(0, a, 0, 1, 0), (b, 1, 0, 1, 0), (a, b, t, 1, 0), (a, b, 0, t, put[1 - j] - c[1 - j])]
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
flat = [o for o in roots if o["item"] in ("skirting", "cornice", "rug")]      # these would only leave dark lines on the walls
for o in roots:
    if o.parent.name.startswith("wall_") and o["item"] not in FIXED and o not in flat:
        q = [o.matrix_world.inverted() @ (c.matrix_world @ Vector(b)) for c in (o, *o.children_recursive) if c.type == "MESH" for b in c.bound_box]
        if min(p.y for p in q) > -.09: flat.append(o)          # thin things on a wall: pictures, panels, signs, switches
KEEP = ("window", "ceiling-light", "curtains", "glass-curtain-wall", "shopfront-glass", "sliding-entrance", *DOORS, *courtyard.ARCADE)
flat = [o for o in flat if o["item"] not in KEEP]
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
    im = bpy.data.images.new("noisy", AW, AH, float_buffer=True, is_data=True); im.pixels = np.concatenate([a, np.ones((AH, AW, 1), np.float32)], 2).ravel().tolist(); im.filepath_raw = "/tmp/noisy_"+which+".exr"; im.file_format = "OPEN_EXR"; im.save()
    s2 = bpy.data.scenes.new("clean"); s2.render.resolution_x, s2.render.resolution_y, s2.render.resolution_percentage = AW, AH, 100
    cm = bpy.data.cameras.new("c"); cm.type = "ORTHO"; cm.ortho_scale = max(1, AH / AW); s2.camera = bpy.data.objects.new("c", cm); s2.collection.objects.link(s2.camera); s2.camera.location.z = 1
    pm = bpy.data.meshes.new("p"); h = AH / AW / 2; pm.from_pydata([(-.5, -h, 0), (.5, -h, 0), (.5, h, 0), (-.5, h, 0)], [], [(0, 1, 2, 3)]); l = pm.uv_layers.new(name="uv")
    for k, t in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): l.data[k].uv = t
    mt = bpy.data.materials.new("p"); mt.use_nodes = True; t = mt.node_tree; t.nodes.clear(); a1, a2, a3 = t.nodes.new("ShaderNodeTexImage"), t.nodes.new("ShaderNodeEmission"), t.nodes.new("ShaderNodeOutputMaterial")
    src_ = bpy.data.images.load("/tmp/noisy_"+which+".exr", check_existing=False); src_.colorspace_settings.name = "Non-Color"; a1.image = src_; a1.interpolation = "Closest"
    t.links.new(a1.outputs[0], a2.inputs[0]); t.links.new(a2.outputs[0], a3.inputs[0]); pm.materials.append(mt); s2.collection.objects.link(bpy.data.objects.new("p", pm))
    s2.render.engine = "CYCLES"; c2 = s2.cycles; c2.device = "CPU"; c2.samples = 1; c2.use_adaptive_sampling = False; c2.pixel_filter_type = "BOX"; c2.filter_width = .01; c2.use_denoising = True; c2.denoiser = "OPENIMAGEDENOISE"; c2.denoising_input_passes = "RGB"
    s2.render.image_settings.file_format = "OPEN_EXR"; s2.render.image_settings.color_depth = "32"; s2.render.filepath = "/tmp/clean_"+which+".exr"; s2.view_settings.view_transform = "Raw"
    bpy.ops.render.render(write_still=True, scene=s2.name)
    r = bpy.data.images.load("/tmp/clean_"+which+".exr", check_existing=False); r.colorspace_settings.name = "Non-Color"; b = np.array(r.pixels[:], np.float32).reshape(AH, AW, r.channels)[..., :3]
    for q in (im, src_, r): bpy.data.images.remove(q)
    bpy.data.scenes.remove(s2); return b


def bake(name, it):
    bpy.ops.object.select_all(action="DESELECT"); sheets.select_set(True); bpy.context.view_layer.objects.active = sheets
    for go in range(3):                                      # the first bake after a render can come back black
        bpy.context.view_layer.update(); bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, margin=4)
        a = np.array(img.pixels[:], np.float32).reshape(AH, AW, 4)[..., :3]
        if a.max() > 0: break
    assert a.max() > 0, name + " is black"
    print(name, "mean", a.mean(), "99%", np.percentile(a, 99), "max", a.max())
    a = clean(a); print('cleaned', a.mean()); a = smooth(a, it); b = np.sqrt(np.clip(a / 4.0, 0, 1))   # 0 to 4, as a square root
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


def wet(z): return any(o["item"] in ("toilet", "basin-vanity", "shower-tray", "washbasin") and z["x0"] - .1 < o.matrix_world.translation.x < z["x1"] + .1 and z["y0"] - .1 < o.matrix_world.translation.y < z["y1"] + .1 for o in roots)


def lamps_in(z): return any(o["item"] == "reading-lamp" and z["x0"] - .1 < o.matrix_world.translation.x < z["x1"] + .1 and z["y0"] - .1 < o.matrix_world.translation.y < z["y1"] + .1 for o in roots)


WARM, PLAIN = (1, .74, .48), (1, .90, .78)


def dusk():
    """Evening: no sun, a dark blue sky, the ceiling lamps turned down and warmer, and the small lamps on."""
    sun.energy = 0; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (.10, .16, .36, 1); b.inputs[1].default_value = .10
    for i, z in enumerate(ZONES):
        c = z["cell"]
        if c.startswith("room_"): k, col = (.62, WARM) if wet(z) else (.30, WARM) if (z["x1"] - z["x0"]) * (z["y1"] - z["y0"]) < 9 else (.20, WARM) if lamps_in(z) else (.48, WARM)      # a bedroom has its reading lamps, a living room hasn't
        elif c in ("kitchen", "laundry_room", "front_office", "staff_room", "service_hall", "event_pantry", "linen_room", "staff_stairs", "gym"): k, col = .85, PLAIN
        elif c in ("courtyard", "terrace"): k, col = .22, WARM
        elif c.startswith("lift_"): k, col = .9, PLAIN
        elif c.startswith("toilet"): k, col = .75, PLAIN
        elif c in ("hammam", "spa", "massage", "steam_room"): k, col = .34, WARM
        elif c in ("restaurant", "billiard_room", "library", "lounge", "roof_lounge"): k, col = .42, WARM
        else: k, col = .55, WARM
        z["dim"] = round(k ** .5, 2)                        # how bright the lamps in the ceiling still look
        for li in bpy.data.lights:
            if li.name.startswith(f"lamp_{i}_"): li.energy *= k; li.color = col
    def spot(p, e, r=.05, col=(1, .66, .36)):
        li = bpy.data.lights.new("small", "POINT"); li.energy, li.shadow_soft_size, li.color = e, r, col; q = bpy.data.objects.new("small", li); st.objects.link(q); q.location = p; q.visible_camera = False
    n = 0
    for o in roots:
        m = o.matrix_world
        if o["item"] == "reading-lamp": spot(m @ Vector((0, -.17, .02)), 6.5); n += 1
        elif o["item"] == "reception-sign":
            for x in (-.7, 0, .7): spot(m @ Vector((x, -.13, 0)), 3.0)
        elif o["item"] == "wall-lantern": spot(m @ Vector((0, -.22, .10)), 7.0, .06)
        elif o["item"] == "courtyard-fountain":
            for q in range(4): spot(m @ Vector((1.15 * math.cos(q * math.pi / 2 + .8), 1.15 * math.sin(q * math.pi / 2 + .8), .55)), 3.5, .06)
        elif o["item"] == "tv": spot(m @ Vector((0, -.45, .28)), 1.6, .2, (.55, .68, 1))
    print("evening:", n, "reading lamps", flush=True)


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
    sc.render.filepath = f"/tmp/round_{which}.exr"; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(f"/tmp/round_{which}.exr", check_existing=False); im.colorspace_settings.name = "Non-Color"; W_, H_ = im.size
    a = np.array(im.pixels[:], np.float32).reshape(H_, W_, im.channels)[..., :3]; bpy.data.images.remove(im)
    Image.fromarray((np.sqrt(np.clip(a / 8, 0, 1)) * 255 + .5).astype(np.uint8)[::-1]).save(os.path.join(out, f"{tag}round_{i:02d}.png"))


rounds("")
dusk(); both("eve_"); rounds("eve_")
j = json.load(open(os.path.join(out, "floor.json")))
for z, q in zip(j["zones"], ZONES): z["eye"], z["dim"] = q["eye"], q["dim"]
j["light"] = dict(w=AW, h=AH, rects=[[r[0], r[1], at[i][0], at[i][1], r[2], r[3]] for i, r in enumerate(rects)])
json.dump(j, open(os.path.join(out, "floor.json"), "w"))
print("FLOOR_DONE", which)
