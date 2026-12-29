"""Puts finished items together into a room, a corridor or a hall.

Every item keeps its own node and its own part names. Things that hang on a wall go in that wall's group
(`wall_back`, `wall_left`, `wall_right`, `wall_front`, `ceiling`), so a viewer can hide the side you look through.
Copies of an item share one mesh, and items that use the same material share it too.
"""
import os
import hotelkit as hk
from hotelkit import *

REPO = os.path.join(HERE, "..")
ROT = {"back": 0, "left": 90, "right": -90, "front": 180}       # the way an item's front turns to face the room
OUT = {"wall_back": (0, 1, 0), "wall_front": (0, -1, 0), "wall_left": (-1, 0, 0), "wall_right": (1, 0, 0), "ceiling": (0, 0, 1)}

UNDER = .012                                                     # how far walls, floors and ceilings run on behind each other in the corners


class Room:
    def __init__(self, key, x0, x1, y0, y1, h=2.70, groups=("floor", "furniture", *OUT)):
        self.key, self.root, self.h = key, start(key), h
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.col = bpy.data.collections[key]
        self.lib, self.n, self.groups, self.same, self.trimmed = {}, {}, {}, {}, {}
        for g in groups:
            self.groups[g] = empty(g, self.root)

    def zone(self, x0, x1, y0, y1):
        """Carry on with another room next to this one. Walls, tiles and wall items use these inside edges from here on."""
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1

    def _load(self, key):
        """Import an item once and hand back its top node."""
        if key in self.lib: return self.lib[key]
        old = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(REPO, "items", key, key + ".glb"))
        new = [o for o in bpy.data.objects if o not in old]
        for o in new:
            for c in list(o.users_collection): c.objects.unlink(o)
            if o.type == "MESH":
                o.data.name = f"{key}__{o.data.name.split('.')[0]}"
                for s in o.material_slots:
                    m = s.material; b = m.node_tree.nodes.get("Principled BSDF") if m.use_nodes else None
                    sig = (m.name.split(".")[0], tuple(round(v, 3) for v in b.inputs["Base Color"].default_value) if b else 0, round(b.inputs["Roughness"].default_value, 3) if b else 0,
                           tuple(sorted(n.image.name.split(".")[0] for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image)))
                    s.material = self.same.setdefault(sig, m)
        top = [o for o in new if o.parent is None]
        assert len(top) == 1, (key, [o.name for o in top])
        self.lib[key] = top[0]
        return top[0]

    def put(self, key, x, y, z=0, turn=0, group="furniture", name=None, pose=None):
        """Place an item. turn is in degrees, seen from above. pose = {part: (rx, ry, rz) degrees} opens a door and so on."""
        self.n[key] = self.n.get(key, 0) + 1
        nm = name or f"{key}_{self.n[key]}"

        def copy(o, parent):
            c = bpy.data.objects.new(f"{nm}/{o.name.split('.')[0]}" if parent != self.groups[group] else nm, o.data)
            self.col.objects.link(c)
            c.parent = parent
            c.rotation_mode = "XYZ"
            c.matrix_basis = o.matrix_local.copy() if o.parent else Matrix()
            p = (pose or {}).get(o.name.split(".")[0])
            if p: c.rotation_euler = [a + math.radians(b) for a, b in zip(c.rotation_euler, p)]
            for q in sorted(o.children, key=lambda q: q.name): copy(q, c)
            return c
        t = copy(self._load(key), self.groups[group])
        t.location, t.rotation_euler = (x, y, z), (0, 0, math.radians(turn))
        return t

    def on(self, wall, key, s, z=0, out=0, **k):
        """Put an item on a wall. s runs along x for the back and front walls and along y for the side walls."""
        x, y = {"back": (s, self.y1 - out), "front": (s, self.y0 + out), "left": (self.x0 + out, s), "right": (self.x1 - out, s)}[wall]
        return self.put(key, x, y, z, ROT[wall], "wall_" + wall, **k)

    def door(self, wall, key, s, inside=False, **k):
        """Put a door in the middle of a 12 cm wall. inside = you are in the room that it opens into, so you see its far side."""
        o = self.on(wall, key, s, out=-.06, **k)
        if inside: o.rotation_euler.z += math.pi
        return o

    def _join(self, o, sizes, cut):
        """Get a section ready to sit between others. Sections that only touch show a hairline in a web viewer, so each one laps
        half a millimetre over the next, and the end faces nobody can see are left out. cut = the ends ("-x", "+x", ...) that meet another section."""
        for i, w in enumerate(sizes): o.scale[i] = 1 + .001 / w

        def trim(c, m):
            m = m @ c.matrix_basis
            if c.type == "MESH":
                k = (c.data.name, cut)
                if k not in self.trimmed:
                    me = c.data.copy(); bm = bmesh.new(); bm.from_mesh(me)
                    at = [("xy".index(e[1]), (1 if e[0] == "+" else -1) * sizes["xy".index(e[1])] / 2) for e in cut]
                    ends = [f for f in bm.faces if any(all(abs((m @ v.co)[ax] - lim) < .0006 for v in f.verts) for ax, lim in at)]
                    if ends and len(ends) < len(bm.faces):
                        bmesh.ops.delete(bm, geom=ends, context="FACES"); bm.to_mesh(me)
                    else: me = c.data
                    bm.free(); self.trimmed[k] = me
                c.data = self.trimmed[k]
            for q in c.children: trim(q, m)
        for c in o.children: trim(c, Matrix())

    def wall(self, side, pieces, skirting=(), cornice=True, thick=None):
        """pieces = [(item, width), ...] from the low end of x or y to the high end; skirting = piece numbers that get one,
        and cornice = True for all of them or piece numbers.
        thick = {piece number: metres} for a wall that two rooms share: each side gets a thinner section and together they make one wall."""
        a = self.x0 if side in ("back", "front") else self.y0
        end = self.x1 if side in ("back", "front") else self.y1
        lo, hi = ("-x", "+x") if side in ("back", "left") else ("+x", "-x")

        def add(key, at, w, z=0):
            cut = (() if abs(at - w / 2 - a0) < 1e-6 else (lo,)) + (() if abs(at + w / 2 - end) < 1e-6 else (hi,))
            o = self.on(side, key, at, z)
            self._join(o, (w,), cut)
            if z == 0 and key != "skirting" and len(cut) < 2:      # the end in a corner runs on behind the next wall, so no light shows there
                e0, e1 = [UNDER if c not in cut else 0 for c in (lo, hi)]
                o.scale.x = (w + e0 + e1) / w + .001 / w
                o.location["xy".index("x" if side in ("back", "front") else "y")] += (e1 - e0) / 2
            return o
        a0 = a
        for i, (key, w) in enumerate(pieces):
            if key:
                o = add(key, a + w / 2, w)
                if i in (thick or {}): o.scale.y = thick[i] / .12
            for q in range(round(w / 1.2)):
                if i in skirting: add("skirting", a + 1.2 * (q + .5), 1.2)
                if cornice is True or cornice and i in cornice: add("cornice", a + 1.2 * (q + .5), 1.2, self.h)
            a += w
        assert abs(a - end) < 1e-6, (side, a, end)

    def leave_out(self, part, keep=()):
        """Take a named part out of the repeated copies of an item, apart from the copies whose numbers are in keep."""
        found = sorted((o for o in bpy.data.objects if o.name.split("/")[-1].split(".")[0] == part and o.users_scene), key=lambda o: o.name)
        for i, o in enumerate(found):
            if i in keep: continue
            for q in (*o.children_recursive, o): bpy.data.objects.remove(q, do_unlink=True)

    def strip(self, side, key, lo, hi, z=0):
        """A shorter piece of skirting or cornice, cut to length, from lo to hi along the wall."""
        o = self.on(side, key, (lo + hi) / 2, z)
        half = (hi - lo) / 2
        for c in o.children_recursive:
            if c.type != "MESH": continue
            c.data = c.data.copy(); m = c.matrix_basis; bm = bmesh.new(); bm.from_mesh(c.data)
            for sg in (-1, 1):
                inv = m.inverted()
                r = bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], plane_co=inv @ Vector((sg * half, 0, 0)), plane_no=inv.to_3x3() @ Vector((sg, 0, 0)), clear_outer=True)
                bmesh.ops.holes_fill(bm, edges=[e for e in r["geom_cut"] if isinstance(e, bmesh.types.BMEdge)])
            bm.to_mesh(c.data); bm.free()
        return o

    def patch(self, key, size, x0, x1, y0, y1, name, z=0):
        """A piece of floor for a doorway: the floor section made to fit from x0 to x1 and y0 to y1."""
        o = self.put(key, (x0 + x1) / 2, (y0 + y1) / 2, z, 0, "floor", name=name)
        o.scale.x, o.scale.y = (x1 - x0) / size[0], (y1 - y0) / size[1]
        return o

    def tiles(self, key, z, step, group, skip=()):
        nx, ny = round((self.x1 - self.x0) / step[0]), round((self.y1 - self.y0) / step[1])
        for i in range(nx):
            for j in range(ny):
                if (i, j) in skip: continue
                o = self.put(key, self.x0 + step[0] * (i + .5), self.y0 + step[1] * (j + .5), z, 0, group)
                if group == "ceiling":
                    self._join(o, step, tuple(e for e, inner in (("-x", i), ("+x", i < nx - 1), ("-y", j), ("+y", j < ny - 1)) if inner))
                for ax, k, n in ((0, i, nx), (1, j, ny)):          # the outer sections run a little under and over the walls
                    a, b = UNDER * (k == 0), UNDER * (k == n - 1)
                    o.scale[ax] += (a + b) / step[ax]; o.location[ax] += (b - a) / 2


def shot(name, eye, look, lens=22, hide=()):
    cam = bpy.data.cameras.new(name)
    cam.lens, cam.clip_start = lens, .02
    o = bpy.data.objects.new(name, cam)
    bpy.data.collections["studio"].objects.link(o)
    o.location = eye
    o.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler()
    o["hide"] = ",".join(hide)
    return o


def lamp(name, loc, size, power, color=(1, .93, .84), down=True):
    li = bpy.data.lights.new(name, "AREA")
    li.shape, li.size, li.size_y, li.energy, li.color = "RECTANGLE", size[0], size[1], power, color
    o = bpy.data.objects.new(name, li)
    bpy.data.collections["studio"].objects.link(o)
    o.location = loc
    if not down: o.rotation_euler = down or (0, 0, 0)
    o.visible_camera = False
    return o


def finish_room(a, room, shots, lamps=(), exposure=0, sky=1.0, max_mb=24, outside=False):
    """shots = {name: dict(eye=, look=, lens=, hide=[groups])}; the walls named in hide stay out of that picture.
    outside = a building: it stands on open ground in the sun."""
    sc = bpy.context.scene
    key = room.key
    bpy.context.view_layer.update()
    lo, hi = bounds()
    glb = os.path.join(a.out, key + ".glb")
    lc = bpy.context.view_layer.layer_collection.children[key]
    bpy.context.view_layer.active_layer_collection = lc
    bpy.ops.export_scene.gltf(filepath=glb, export_format="GLB", use_active_collection=True, export_apply=False, export_yup=True,
                              export_image_format="JPEG", export_image_quality=85, export_cameras=False, export_lights=False, export_extras=False, export_animations=False)
    d = hi - lo
    tris = sum(len(p.vertices) - 2 for o in item_objects() if o.type == "MESH" for p in o.data.polygons)
    mb = os.path.getsize(glb) / 1e6
    n = sum(room.n.values())
    print(f"ROOM {key} size {d.x:.2f} x {d.y:.2f} x {d.z:.2f} m, {n} items of {len(room.n)} kinds, {tris} tris, {mb:.2f} MB")
    assert mb < max_mb, mb
    json.dump(dict(key=key, w=round(d.x, 3), d=round(d.y, 3), h=round(d.z, 3), tris=tris, items=room.n), open(os.path.join(a.out, key + ".json"), "w"), indent=1)
    if a.no_render: return
    st = bpy.data.collections.new("studio"); sc.collection.children.link(st)
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.86, .90, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = sky
    for i, l in enumerate(lamps): lamp(f"lamp_{i}", **l)
    if outside:
        li = bpy.data.lights.new("sun", "SUN"); li.energy, li.angle, li.color = 3.2, .012, (1, .93, .82)
        o = bpy.data.objects.new("sun", li); st.objects.link(o); o.rotation_euler = (Vector((0, 0, 0)) - Vector((-.75, -1, 1.05))).to_track_quat("-Z", "Y").to_euler()
        me = bpy.data.meshes.new("ground"); q = 300
        me.from_pydata([(-q, -q, -.062), (q, -q, -.062), (q, q, -.062), (-q, q, -.062)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new("ground", me); st.objects.link(o)
        m = bpy.data.materials.new("ground"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.50, .46, .40, 1); m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1; me.materials.append(m)
    sc.render.resolution_x, sc.render.resolution_y = 1280, 800
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = exposure
    want = [v for v in a.views.split(",") if v]
    rd = os.path.join(a.out, "renders"); os.makedirs(rd, exist_ok=True)
    for k, s in shots.items():
        shot(k, **s)
        if want and not any(k.startswith(v) for v in want): continue
        for g in room.groups:
            for o in room.groups[g].children_recursive: o.hide_render = g in s.get("hide", ())
        aa = argparse.Namespace(**{**vars(a), "views": k})
        hk.render(aa)
    for o in room.root.children_recursive: o.hide_render = False
    if not want: montage(rd)
