"""Puts finished items together into a room, a corridor or a hall.

Every item keeps its own node and its own part names. Things that hang on a wall go in that wall's group
(`wall_back`, `wall_left`, `wall_right`, `wall_front`, `ceiling`), so a viewer can hide the side you look through.
Copies of an item share one mesh, and items that use the same material share it too.
"""
import json, os
from contextlib import contextmanager
import hotelkit as hk
from hotelkit import *

REPO = os.path.join(HERE, "..")
ROT = {"back": 0, "left": 90, "right": -90, "front": 180}       # the way an item's front turns to face the room
OUT = {"wall_back": (0, 1, 0), "wall_front": (0, -1, 0), "wall_left": (-1, 0, 0), "wall_right": (1, 0, 0), "ceiling": (0, 0, 1)}

UNDER = .012                                                     # how far walls, floors and ceilings run on behind each other in the corners


def item_size(key):
    """Width and height of an item, from its own file."""
    d = json.load(open(os.path.join(REPO, "items", key, key + ".json"))); return d["w"], d["h"]


def tint(m, look, color):
    """A copy of a material in another color. A texture stays and is multiplied by the color, which a GLB can hold."""
    t = m.copy(); t.name = f"{m.name.split('.')[0]}_{look}"; nt = t.node_tree; b = nt.nodes["Principled BSDF"].inputs["Base Color"]; c = srgb(color)
    if not b.is_linked: b.default_value = c
    else:
        n = b.links[0].from_node
        if n.type == "MIX":
            for i in n.inputs:
                if i.type == "RGBA" and not i.is_linked and i.enabled: i.default_value = c
        else:
            src = b.links[0].from_socket; x = nt.nodes.new("ShaderNodeMix"); x.data_type, x.blend_type = "RGBA", "MULTIPLY"; x.inputs[0].default_value = 1
            nt.links.new(src, x.inputs[6]); x.inputs[7].default_value = c; nt.links.new(x.outputs[2], b)
    t.diffuse_color = c; return t


class Room:
    def __init__(self, key, x0, x1, y0, y1, h=2.70, groups=("floor", "furniture", *OUT), light=False):
        self.light = light                                       # use the light copies of the items (see tools/light_items.mjs), for whole floors
        self.key, self.root, self.h = key, start(key), h
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.col = bpy.data.collections[key]
        self.lib, self.n, self.groups, self.same, self.trimmed, self.cell, self.cells = {}, {}, {}, {}, {}, None, {}
        self.ceilings = []                                      # every ceiling, for the smoke detectors
        self.look, self.dyed = None, {}                          # a set of room colors, see looks.py
        self.lift = 0.0                                          # height of the floor that is being placed, when several floors go into one room
        for g in groups:
            self.groups[g] = empty(g, self.root)

    def zone(self, x0, x1, y0, y1):
        """Carry on with another room next to this one. Walls, tiles and wall items use these inside edges from here on."""
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1

    @contextmanager
    def at(self, cell, x, y, turn, x0, x1, y0, y1, z=0):
        """Work on one room of a whole floor in that room's own coordinates: x, y and turn say where its middle stands on the floor
        and which way it is turned. Everything placed inside the `with` block goes into nodes named group/cell."""
        old = (self.cell, self.x0, self.x1, self.y0, self.y1)
        self.cell = cell
        self.cells.setdefault(cell, dict(x=x, y=y, z=z + self.lift, turn=turn, box=[x0, x1, y0, y1], top={}))
        self.zone(x0, x1, y0, y1)
        yield self.cells[cell]
        self.cell, self.x0, self.x1, self.y0, self.y1 = old

    def top(self, group):
        """The node that new items of a group go into."""
        if self.cell is None: return self.groups[group]
        c = self.cells[self.cell]
        if group not in c["top"]:
            e = empty(f"{group}/{self.cell}", self.groups[group], (c["x"], c["y"], c["z"])); e.rotation_euler = (0, 0, math.radians(c["turn"]))
            c["top"][group] = e
        return c["top"][group]

    def _load(self, key):
        """Import an item once and hand back its top node."""
        if key in self.lib: return self.lib[key]
        old = set(bpy.data.objects)
        f = os.path.join(REPO, "_shared", "light", key + ".glb") if self.light and key != "sliding-entrance" else os.path.join(REPO, "items", key, key + ".glb")
        assert os.path.exists(f), f"{f} is missing" + (": run node _shared/tools/light_items.mjs first" if self.light else "")
        bpy.ops.import_scene.gltf(filepath=f)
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

    def art(self, side, keys, s, mid=1.60, gap=.14):
        """A picture, or a row of them, hung with its middle at a height, as people hang pictures. s = the middle of the row."""
        keys = [keys] if isinstance(keys, str) else keys; size = [item_size(k) for k in keys]
        x = s - (sum(w for w, h in size) + gap * (len(keys) - 1)) / 2; flip = side in ("front", "right")
        for k, (w, h) in zip(keys[::-1] if flip else keys, size[::-1] if flip else size): self.on(side, k, x + w / 2, mid - h / 2); x += w + gap

    def dye(self, key, mesh):
        """The same mesh with the fabrics of the current look. Each one is made once, so copies in one look still share it."""
        name, colors = self.look
        def want(m): b = m.name.split(".")[0]; return colors.get(f"{key}/{b}") or colors.get(b)
        if mesh is None or not any(m and want(m) for m in mesh.materials): return mesh
        if (mesh.name, name) not in self.dyed:
            d = mesh.copy(); d.name = f"{mesh.name}__{name}"
            for i, m in enumerate(mesh.materials):
                if not (m and want(m)): continue
                k = (m.name, want(m))
                if k not in self.dyed: self.dyed[k] = tint(m, name, want(m))
                d.materials[i] = self.dyed[k]
            self.dyed[(mesh.name, name)] = d
        return self.dyed[(mesh.name, name)]

    def put(self, key, x, y, z=0, turn=0, group="furniture", name=None, pose=None, leave=()):
        """Place an item. turn is in degrees, seen from above. pose = {part: (rx, ry, rz) degrees} opens a door and so on. leave = parts to leave out."""
        self.n[key] = self.n.get(key, 0) + 1
        nm = name or f"{key}_{self.n[key]}"

        top = self.top(group)

        def copy(o, parent):
            c = bpy.data.objects.new(f"{nm}/{o.name.split('.')[0]}" if parent != top else nm, o.data)
            if self.look: c.data = self.dye(key, o.data)
            self.col.objects.link(c)
            c.parent = parent
            c.rotation_mode = "XYZ"
            c.matrix_basis = o.matrix_local.copy() if o.parent else Matrix()
            p = (pose or {}).get(o.name.split(".")[0])
            if p: c.rotation_euler = [a + math.radians(b) for a, b in zip(c.rotation_euler, p)]
            for q in sorted(o.children, key=lambda q: q.name):
                if q.name.split(".")[0] not in leave: copy(q, c)
            return c
        t = copy(self._load(key), top)
        t["item"] = key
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

    def number(self, wall, text, s, z, out=0, size=.05):
        """Digits side by side, from the model with loose digits. s, z = the middle of the number, out = how far the plate stands off the wall."""
        lib = {c.name.split(".")[0][-1]: c for c in self._load("sign-digits").children}
        w = [max(v.co.x for v in lib[c].data.vertices) * 2 for c in text]; gap = .011
        x = -(sum(w) + gap * (len(w) - 1)) / 2; k = size / .05
        self.n["sign-digits"] = self.n.get("sign-digits", 0) + 1
        top = self.top("wall_" + wall); t = empty(f"number_{text}_{self.n['sign-digits']}", top)
        X, Y = {"back": (s, self.y1 - out), "front": (s, self.y0 + out), "left": (self.x0 + out, s), "right": (self.x1 - out, s)}[wall]
        t.location, t.rotation_euler, t.scale = (X, Y, z), (0, 0, math.radians(ROT[wall])), (k, k, k); t["item"] = "sign-digits"
        for i, c in enumerate(text):
            o = bpy.data.objects.new(f"{t.name}/digit_{i+1}", lib[c].data); self.col.objects.link(o); o.parent = t; o.location = (x + w[i] / 2, 0, 0); x += w[i] + gap; o["part"] = "digit_" + c
        return t

    def fit(self, side, pieces, z=0, height=None, half=False, skirting=(), cornice=(), ends=(True, True)):
        """A wall whose sections are made to fit. pieces = [(item, its own width, width here), ...], None for an opening; height = how high the wall is here
        (its sections are 2.70 m); half = a wall that two rooms share, each side gets half of it; skirting and cornice = piece numbers;
        ends = whether the wall runs on a little behind the next one at its low and high end."""
        a = a0 = self.x0 if side in ("back", "front") else self.y0
        end = self.x1 if side in ("back", "front") else self.y1
        ax = 0 if side in ("back", "front") else 1
        for i, (key, own, w) in enumerate(pieces):
            if key:
                o = self.on(side, key, a + w / 2, z)
                lo, hi = ("-x", "+x") if side in ("back", "left") else ("+x", "-x")          # leave out the end faces that meet another section
                self._join(o, (own,), ((lo,) if i and pieces[i - 1][0] else ()) + ((hi,) if i < len(pieces) - 1 and pieces[i + 1][0] else ()))
                e0, e1 = UNDER * (i == 0 and ends[0]), UNDER * (i == len(pieces) - 1 and ends[1])
                o.scale.x = (w + e0 + e1) / own + .001 / own; o.location[ax] += (e1 - e0) / 2
                if height: o.scale.z = height / 2.70
                if half: o.scale.y = half if half is not True else .5
            for what, where, zz in (("skirting", skirting, z), ("cornice", cornice, z + (height or 2.70))):
                on = where is True or i in (where or ())
                if not on: continue
                if what == "skirting" and key and "door" in key:                    # only the bits beside the door frame
                    d = {"wall-door": .529, "wall-door-double": .900}.get(key, .454)
                    for lo, hi in ((a, a + w / 2 - d), (a + w / 2 + d, a + w)):
                        if hi - lo > .004: self.piece(side, what, lo, hi, zz)
                elif key: self.piece(side, what, a, a + w, zz)
            a += w
        assert abs(a - end) < 1e-6, (side, a, end)

    def piece(self, side, key, lo, hi, z=0):
        """Skirting or cornice from lo to hi, made to fit."""
        n = max(1, round((hi - lo) / 1.2)); w = (hi - lo) / n
        for i in range(n):
            o = self.on(side, key, lo + w * (i + .5), z); self._join(o, (1.2,), ()); o.scale.x = w / 1.2 + .001
        return o

    def cover(self, key, step, group, z=0, skip=(), open=None):
        """Floor or ceiling sections over the whole room, each made a little larger or smaller so that they fit. step = their own size.
        They run on under the walls. open = {side: metres} for a side without a wall, where another floor carries on: how far to run there."""
        open = open or {}
        nx, ny = max(1, round((self.x1 - self.x0) / step[0])), max(1, round((self.y1 - self.y0) / step[1]))
        w, d = (self.x1 - self.x0) / nx, (self.y1 - self.y0) / ny
        if group == "ceiling": self.ceilings.append(dict(cell=self.cell, key=key, box=(self.x0, self.x1, self.y0, self.y1), z=z, w=w, d=d))
        for i in range(nx):
            for j in range(ny):
                if (i, j) in skip: continue
                o = self.put(key, self.x0 + w * (i + .5), self.y0 + d * (j + .5), z, 0, group)
                if group == "ceiling": self._join(o, step, ())
                for ax, k, n, own, real in ((0, i, nx, step[0], w), (1, j, ny, step[1], d)):
                    a, b = open.get(("left", "front")[ax], UNDER) * (k == 0), open.get(("right", "back")[ax], UNDER) * (k == n - 1)
                    o.scale[ax] = (real + a + b) / own + .001 / own; o.location[ax] += (b - a) / 2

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

    def patch(self, key, size, x0, x1, y0, y1, name, z=0, group="floor"):
        """A piece of floor for a doorway (or of ceiling): the section made to fit from x0 to x1 and y0 to y1."""
        o = self.put(key, (x0 + x1) / 2, (y0 + y1) / 2, z, 0, group, name=name)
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
    cam.lens, cam.clip_start, cam.clip_end = lens, .02, 600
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
