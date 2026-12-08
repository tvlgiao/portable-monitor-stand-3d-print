"""Portable-monitor stand (15-16") - VESA 75/100, portrait/landscape rotation,
adjustable tilt with a toothed (Hirth) lock, ballast base + tip-over analysis.

Run headless:
  /Applications/Blender.app/Contents/MacOS/Blender -b --python build_stand.py
Outputs stl/*.stl (print-oriented), preview_*.png and a stability report on stdout.
Units: 1 Blender unit = 1 mm.
"""
import bpy, bmesh, math, os, itertools
from mathutils import Matrix, Vector

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "base")

# ---------------- parameters (mm, kg) ----------------
LEAN = 5                 # backward lean of the upright
BASE_X, BASE_Y0, BASE_Y1 = 216, -123, 87    # foot footprint (bar foot at y=0, front = -y)
BASE_T, BASE_R = 16, 15
POCKET_X, POCKET_D = 170, 11               # ballast pockets: width, depth incl. lid
POCKETS = [(-82, 58), (51, 48)]            # (centre y, length y) front / rear
LID_T = 2.4
BAR_W, BAR_T = 30, 16    # upright width (x) x thickness (y)
AXIS = 188               # tilt axis distance from upright bottom
HEAD_R = 20              # round head of the upright around the tilt axis
SEAT = 2                 # upright sits this far above the slot floor
SOCK_WALL, SOCK_H = 8, 40
CLR = 0.3
# Hirth lock between upright head (+x face) and bracket cheek
TEETH, TOOTH_H, ROS_R = 36, 1.4, (8, 19.5)
TILT_STEPS = [-10, 0, 10, 20, 30]           # bracket angle; monitor tilt = LEAN + angle
# bracket
CHEEK_T = 8
FP_BACK, FP_T = 36, 8    # front plate: back face distance in front of the tilt axis, thickness
FP_X0, FP_Z = -32, 32
PIN_R = 25
# VESA plate / knobs
PLATE, PLATE_T = 118, 10
M8_AF, M6_AF, M5_AF = 13.3, 10.3, 8.4
KNOB8_D, KNOB8_H = 28, 13
KNOB6_D, KNOB6_H = 36, 12
# analysis
MON_KG = 1.0             # 15.6" portable monitor ~0.7-1.1 kg
MON_T = 10
MON_LAND, MON_PORT = (360, 225), (225, 360)
DENSITY = 1.27e-6        # kg/mm3 (PETG)
FILL = 0.55              # effective solid fraction (walls + infill)
BALLAST_KG = 0.6         # both pockets together (steel shot / washers)
FEET_INSET = 15


# ---------------- mesh helpers ----------------
def obj_from_bm(bm, name):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


def box(sx, sy, sz, c=(0, 0, 0), name="box"):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    bmesh.ops.translate(bm, vec=c, verts=bm.verts)
    return obj_from_bm(bm, name)


def box2(x0, x1, y0, y1, z0, z1, name="box"):
    return box(x1 - x0, y1 - y0, z1 - z0, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), name)


def cyl(d, h, c=(0, 0, 0), axis="z", seg=64, name="cyl"):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=d / 2, radius2=d / 2, depth=h)
    rot = {"z": Matrix.Identity(3), "y": Matrix.Rotation(math.pi / 2, 3, "X"),
           "x": Matrix.Rotation(math.pi / 2, 3, "Y")}[axis]
    bmesh.ops.rotate(bm, matrix=rot, verts=bm.verts)
    bmesh.ops.translate(bm, vec=c, verts=bm.verts)
    return obj_from_bm(bm, name)


def hexp(af, h, c=(0, 0, 0), axis="z"):
    return cyl(2 * af / math.sqrt(3), h, c, axis, seg=6, name="hex")


def hull(points, name="hull"):
    bm = bmesh.new()
    for p in points: bm.verts.new(p)
    res = bmesh.ops.convex_hull(bm, input=bm.verts)
    drop = {v for v in res["geom_interior"] + res["geom_unused"] if isinstance(v, bmesh.types.BMVert)}
    bmesh.ops.delete(bm, geom=list(drop), context="VERTS")
    return obj_from_bm(bm, name)


def rbox(sx, sy, sz, r, c=(0, 0, 0), name="rbox", seg=48):
    """Rounded-corner box: one n-gon outline extruded (clean topology for booleans)."""
    ring = []
    for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        a0 = math.atan2(j, i) - math.pi / 4
        for k in range(seg // 4):
            a = a0 + k * (math.pi / 2) / (seg // 4 - 1)
            ring.append((c[0] + i * (sx / 2 - r) + r * math.cos(a), c[1] + j * (sy / 2 - r) + r * math.sin(a)))
    bm = bmesh.new()
    bot = [bm.verts.new((x, y, c[2] - sz / 2)) for x, y in ring]
    top = [bm.verts.new((x, y, c[2] + sz / 2)) for x, y in ring]
    n = len(ring)
    bm.faces.new(bot[::-1]); bm.faces.new(top)
    for k in range(n):
        bm.faces.new((bot[k], bot[(k + 1) % n], top[(k + 1) % n], top[k]))
    return obj_from_bm(bm, name)


def rosette(phase=0.0, sub=4, name="ros"):
    """Hirth ring on z=0 facing +z; height depends on angle only, so two copies mesh."""
    r0, r1 = ROS_R
    n = TEETH * 2 * sub
    bm = bmesh.new()
    rows = []
    for i in range(n):
        a = 2 * math.pi * i / n + phase
        t = (i % (2 * sub)) / sub          # 0..2 along one tooth
        z = TOOTH_H * (1 - abs(t - 1))     # triangle wave: 0 valley, h crest
        ca, sa = math.cos(a), math.sin(a)
        rows.append([bm.verts.new((r0 * ca, r0 * sa, z)), bm.verts.new((r1 * ca, r1 * sa, z)),
                     bm.verts.new((r1 * ca, r1 * sa, -0.6)), bm.verts.new((r0 * ca, r0 * sa, -0.6))])
    for i in range(n):
        A, B = rows[i], rows[(i + 1) % n]
        bm.faces.new((A[0], A[1], B[1])); bm.faces.new((A[0], B[1], B[0]))
        bm.faces.new((A[1], A[2], B[2], B[1]))
        bm.faces.new((A[2], A[3], B[3], B[2]))
        bm.faces.new((A[3], A[0], B[0], B[3]))
    return obj_from_bm(bm, name)


def _bool(a, b, op, keep=False):
    m = a.modifiers.new("b", "BOOLEAN")
    m.operation, m.object, m.solver = op, b, "EXACT"
    bpy.context.view_layer.objects.active = a
    bpy.ops.object.modifier_apply(modifier=m.name)
    if not keep: bpy.data.objects.remove(b, do_unlink=True)
    return a


def union(a, b): return _bool(a, b, "UNION")
def cut(a, b): return _bool(a, b, "DIFFERENCE")
def inter(a, b): return _bool(a, b, "INTERSECT")


def xform(ob, mat):
    ob.data.transform(mat); ob.data.update(); return ob


def dup(ob, mat=Matrix.Identity(4), name=None):
    c = ob.copy(); c.data = ob.data.copy(); c.name = name or ob.name + "_d"
    bpy.context.collection.objects.link(c)
    return xform(c, mat)


def clear(objs):
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)


def mass_props(ob):
    """Volume (mm3) and centroid of a closed mesh."""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    vol, cen = 0.0, Vector()
    for f in bm.faces:
        a, b, c = (v.co for v in f.verts)
        v = a.dot(b.cross(c)) / 6
        vol += v; cen += v * (a + b + c) / 4
    bm.free()
    return vol, (cen / vol if vol else cen)


def is_manifold(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bad = [e for e in bm.edges if not e.is_manifold]
    msg = True if not bad else f"False ({len(bad)} edges, e.g. {tuple(round(c, 1) for c in bad[0].verts[0].co)})"
    bm.free(); return msg


ROT_X = lambda deg: Matrix.Rotation(math.radians(deg), 4, "X")
ROT_Y = lambda deg: Matrix.Rotation(math.radians(deg), 4, "Y")
BACK = lambda deg: ROT_X(-deg)          # tilts +z toward +y (backward)
T = Matrix.Translation
BAR_FRAME = T((0, 0, BASE_T)) @ BACK(LEAN)           # upright local frame (z along bar)
AXIS_FRAME = BAR_FRAME @ T((0, 0, SEAT + AXIS))      # tilt axis (along x)
TOOTH_GAP = 0.2                                  # axial backlash of the Hirth lock
CHEEK_IN = BAR_W / 2 + TOOTH_H + TOOTH_GAP
CHEEK_OUT = CHEEK_IN + CHEEK_T


# ---------------- parts ----------------
def make_bar():
    w, t = BAR_W, BAR_T
    bar = box2(-w, w, -t / 2, t / 2, 0, AXIS, "bar")
    union(bar, cyl(2 * HEAD_R, 2 * w + 4, (0, 0, AXIS), "x"))
    inter(bar, box2(-w / 2, w / 2, -50, 50, -1, AXIS + 50))
    ros = rosette(); xform(ros, T((w / 2, 0, AXIS)) @ ROT_Y(90))   # teeth on +x face
    union(bar, ros)
    cut(bar, cyl(6.4, w + 10, (0, 0, AXIS), "x"))                 # M6 tilt bolt
    for z in (SEAT + 10, SEAT + 28):                               # M5 socket bolts (along x)
        cut(bar, cyl(5.4, w + 2, (0, 0, z), "x"))
    return bar


def feet():
    return [(x, y) for x in (-BASE_X / 2 + FEET_INSET, BASE_X / 2 - FEET_INSET)
            for y in (BASE_Y0 + FEET_INSET, BASE_Y1 - FEET_INSET)]


def make_base():
    by = (BASE_Y0 + BASE_Y1) / 2
    base = rbox(BASE_X, BASE_Y1 - BASE_Y0, BASE_T, BASE_R, (0, by, BASE_T / 2), "base")
    ox, oy = BAR_W / 2 + SOCK_WALL, BAR_T / 2 + SOCK_WALL
    s = box2(-ox, ox, -oy, oy, -15, SOCK_H, "sock")
    cut(s, box2(-BAR_W / 2 - CLR, BAR_W / 2 + CLR, -BAR_T / 2 - CLR, BAR_T / 2 + CLR, SEAT, SOCK_H + 5))
    for z in (SEAT + 10, SEAT + 28):
        cut(s, cyl(5.4, 2 * ox + 2, (0, 0, z), "x"))
        cut(s, hexp(M5_AF, 4.5, (-ox + 2, 0, z), "x"))           # nut trap, -x wall
    xform(s, BAR_FRAME)
    union(base, s)
    cut(base, box2(-300, 300, -300, 300, -100, 0))                # flat underside
    px, pd = POCKET_X, POCKET_D
    for py, pyy in POCKETS:                                        # ballast pockets + lid ledge
        cut(base, box2(-px / 2, px / 2, py - pyy / 2, py + pyy / 2, BASE_T - pd, BASE_T + 1))
        cut(base, box2(-px / 2 - 3, px / 2 + 3, py - pyy / 2 - 3, py + pyy / 2 + 3,
                       BASE_T - LID_T, BASE_T + 1))
    for x, y in feet():
        cut(base, cyl(10.6, 3, (x, y, 0.5)))                      # 10 mm rubber feet
    return base


def make_lid(pyy):
    px = POCKET_X
    return box2(-px / 2 - 3 + CLR, px / 2 + 3 - CLR, -pyy / 2 - 3 + CLR, pyy / 2 + 3 - CLR, 0, LID_T, "lid")


def make_bracket():
    """Tilt-axis frame (axis = x through origin). Cheek on +x side, front plate in front (-y)."""
    fy0, fy1 = -FP_BACK - FP_T, -FP_BACK
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48
        for x in (CHEEK_IN, CHEEK_OUT):
            pts.append((x, 22 * math.cos(a), 22 * math.sin(a)))
    for y in (fy0, -18):
        for z in (-FP_Z, FP_Z):
            for x in (CHEEK_IN, CHEEK_OUT):
                pts.append((x, y, z))
    br = hull(pts, "bracket")
    union(br, box2(FP_X0, CHEEK_OUT, fy0, fy1, -FP_Z, FP_Z))
    ros = rosette(phase=math.pi / TEETH)                           # half-tooth shift: crest->valley
    xform(ros, T((CHEEK_IN, 0, 0)) @ ROT_Y(-90))
    union(br, ros)
    cut(br, cyl(6.4, 40, (CHEEK_IN + 10, 0, 0), "x"))
    cut(br, hexp(M6_AF, 9, (CHEEK_OUT, 0, 0), "x"))               # M6 head pocket 4.5 deep
    cut(br, cyl(8.5, 30, (0, fy1, 0), "y"))                       # M8 rotation axis
    cut(br, cyl(2.8, 30, (0, fy1, -PIN_R), "y"))                  # M3 detent screw (self-tap)
    return br


def make_plate(detents=True):
    # plate frame: +z faces the monitor, back (z=0) against the bracket front plate
    p = rbox(PLATE, PLATE, PLATE_T, 8, (0, 0, PLATE_T / 2), "plate")
    for s in (37.5, 50):
        for i in (-1, 1):
            for j in (-1, 1):
                cut(p, cyl(4.5, PLATE_T + 2, (i * s, j * s, PLATE_T / 2)))
                cut(p, cyl(8.5, 6.4, (i * s, j * s, 0), seg=40))   # M4 head counterbore, 3.2 deep
    cut(p, cyl(8.5, PLATE_T + 2, (0, 0, PLATE_T / 2)))
    cut(p, hexp(M8_AF, 11, (0, 0, PLATE_T)))                      # M8 head pocket 5.5 deep, front
    for k in range(4 if detents else 0):                           # detents 0/90/180/270
        a = math.pi / 2 * k
        cut(p, cyl(3.6, 8, (PIN_R * math.cos(a), PIN_R * math.sin(a), 0)))
    for i in (-1, 1):
        cut(p, box(14, 40, 6, (i * 37.5, 0, PLATE_T)))
        cut(p, box(40, 14, 6, (0, i * 37.5, PLATE_T)))
    return p


def make_knob(d, h, af, hole, name):
    k = cyl(d, h, (0, 0, h / 2), name=name)
    n = 8 if d < 32 else 10
    for i in range(n):
        a = 2 * math.pi * i / n
        cut(k, cyl(7, h + 2, ((d / 2 + 1.5) * math.cos(a), (d / 2 + 1.5) * math.sin(a), h / 2)))
    cut(k, cyl(hole, h + 2, (0, 0, h / 2)))
    cut(k, hexp(af, 13, (0, 0, h)))                                # nut pocket 6.5 deep
    return k


# ---------------- assembly ----------------
PLATE_IN_AXIS = T((0, -FP_BACK - FP_T, 0)) @ ROT_X(90)           # plate +z -> -y (front)


def place(parts, ang, portrait):
    H = AXIS_FRAME @ BACK(ang)
    out = {
        "bracket": dup(parts["bracket"], H),
        "plate": dup(parts["plate"], H @ PLATE_IN_AXIS),
        "knob8": dup(parts["knob8"], H @ T((0, -FP_BACK, 0)) @ ROT_X(-90)),
    }
    mw, mh = MON_PORT if portrait else MON_LAND
    out["monitor"] = xform(box(mw, MON_T, mh), H @ T((0, -FP_BACK - FP_T - PLATE_T - MON_T / 2 - 0.5, 0)))
    for o in out.values(): o.hide_render = False
    return out


def overlap(a, b):
    t = dup(a); _bool(t, b, "INTERSECT", keep=True)
    v = abs(mass_props(t)[0]) if len(t.data.polygons) else 0.0
    clear([t]); return v


def analyse(parts):
    bar_w, base = parts["w_bar"], parts["base"]
    print("\n=== collisions (overlap mm3, want ~0) ===")
    for ang in TILT_STEPS:
        mv = place(parts, ang, portrait=True)
        hits = {k: round(overlap(mv[k], bar_w), 1) for k in ("bracket", "plate", "knob8", "monitor")}
        hits["knob6"] = round(overlap(mv["bracket"], parts["w_knob6"]), 1)
        hits["monitor/base"] = round(overlap(mv["monitor"], base), 1)
        zmin = min(v.co.z for v in mv["monitor"].data.vertices)
        print(f"bracket {ang:+3d} (monitor tilt {LEAN + ang:+3d} deg): {hits}  portrait bottom z={zmin:.0f}")
        clear(mv.values())

    print("\n=== tip-over: horizontal push at top edge of the monitor that starts tipping (N) ===")
    fx = [x for x, _ in feet()]; fy = [y for _, y in feet()]
    static = []
    for k in ("w_bar", "base", "w_knob6"):
        v, c = mass_props(parts[k]); static.append((v * DENSITY * FILL, c))
    for i, (py, _) in enumerate(POCKETS):
        lid_v, _ = mass_props(parts[f"lid{i}"])
        static.append((lid_v * DENSITY * FILL, Vector((0, py, BASE_T - 1))))
    worst = {}
    for ballast in (0.0, BALLAST_KG):
        worst[ballast] = 1e9
        for portrait, ang in itertools.product((False, True), TILT_STEPS):
            mv = place(parts, ang, portrait)
            items = list(static)
            for k in ("bracket", "plate", "knob8"):
                v, c = mass_props(mv[k]); items.append((v * DENSITY * FILL, c))
            _, mc = mass_props(mv["monitor"]); items.append((MON_KG, mc))
            tot = sum(l for _, l in POCKETS)
            for py, l in POCKETS:
                items.append((ballast * l / tot, Vector((0, py, BASE_T - 6))))
            M = sum(m for m, _ in items)
            com = sum((c * m for m, c in items), Vector()) / M
            top = max(v.co.z for v in mv["monitor"].data.vertices)
            W = M * 9.81
            f = {"back": W * (max(fy) - com.y) / top, "fwd": W * (com.y - min(fy)) / top,
                 "side": W * (max(fx) - abs(com.x)) / top}
            worst[ballast] = min(worst[ballast], min(f.values()))
            print(f"ballast {ballast:.1f}kg {'portrait ' if portrait else 'landscape'} tilt {LEAN + ang:+3d}: "
                  f"mass {M:.2f}kg COM y={com.y:+5.1f} z={com.z:5.1f} top={top:4.0f} | push "
                  + " ".join(f"{k} {v:4.1f}" for k, v in f.items()))
            clear(mv.values())
    for b, w in worst.items():
        print(f"WORST ballast {b:.1f} kg: {w:.1f} N  (= {w / 9.81 * 1000:.0f} g hanging sideways at the top edge)")

    mv = place(parts, TILT_STEPS[-1], True)
    ax = AXIS_FRAME @ Vector((0, 0, 0))
    tq = 0.0
    for k in ("bracket", "plate", "knob8"):
        v, c = mass_props(mv[k]); tq += v * DENSITY * FILL * 9.81 * (c.y - ax.y)
    _, mc = mass_props(mv["monitor"]); tq += MON_KG * 9.81 * (mc.y - ax.y)
    print(f"tilt-lock torque at max tilt: {abs(tq) / 1000:.2f} N*m (tooth load at r=14 mm: {abs(tq) / 14:.0f} N)")
    clear(mv.values())


# ---------------- export / render ----------------
def tidy(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bm.to_mesh(ob.data); bm.free(); ob.data.update()


def export(ob, name):
    for o in bpy.context.scene.objects: o.select_set(False)
    ob.select_set(True)
    os.makedirs(os.path.join(OUT, "stl"), exist_ok=True)
    bpy.ops.wm.stl_export(filepath=os.path.join(OUT, "stl", name + ".stl"), export_selected_objects=True)
    d = ob.dimensions
    print(f"{name}: {d.x:.0f} x {d.y:.0f} x {d.z:.0f} mm, manifold={is_manifold(ob)}")


def drop_to_bed(ob):
    zmin = min(v.co.z for v in ob.data.vertices); return xform(ob, T((0, 0, -zmin)))


def render_views(parts):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "OBJECT"
    sc.display.shading.show_shadows = True
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1000
    sc.world = bpy.data.worlds.new("w")
    cam_d = bpy.data.cameras.new("cam"); cam_d.clip_end = 10000
    cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
    blue, orange, red = (0.2, 0.45, 0.8, 1), (0.95, 0.55, 0.15, 1), (0.85, 0.2, 0.2, 1)
    parts["w_bar"].color = parts["base"].color = blue
    parts["w_knob6"].color = red
    for i, (py, _) in enumerate(POCKETS):
        dup(parts[f"lid{i}"], T((0, py, BASE_T - LID_T)), "w_lid").color = (0.35, 0.35, 0.4, 1)

    def shot(fname, loc, target, ang, portrait, monitor=True, ortho=None):
        mv = place(parts, ang, portrait)
        mv["bracket"].color, mv["plate"].color, mv["knob8"].color = (0.25, 0.7, 0.4, 1), orange, red
        mv["monitor"].color = (0.08, 0.08, 0.08, 1)
        mv["monitor"].hide_render = not monitor
        cam_d.type = "ORTHO" if ortho else "PERSP"
        if ortho: cam_d.ortho_scale = ortho
        cam.location = loc
        cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(OUT, fname)
        bpy.ops.render.render(write_still=True)
        clear(mv.values())

    shot("preview_parts.png", (420, 330, 330), (0, 0, 140), 10, False, monitor=False)
    shot("preview_back.png", (380, 520, 330), (0, 0, 160), 10, True, monitor=True)
    shot("preview_landscape.png", (-700, -850, 450), (0, 0, 170), 10, False)
    shot("preview_portrait.png", (-700, -850, 450), (0, 0, 190), 0, True)
    shot("preview_side_min.png", (900, -20, 190), (0, -20, 190), TILT_STEPS[0], True, ortho=640)
    shot("preview_side_max.png", (900, -20, 190), (0, -20, 190), TILT_STEPS[-1], True, ortho=640)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    parts = {"bar": make_bar(), "base": make_base(), "bracket": make_bracket(), "plate": make_plate(),
             "knob8": make_knob(KNOB8_D, KNOB8_H, M8_AF, 8.5, "knob8"),
             "knob6": make_knob(KNOB6_D, KNOB6_H, M6_AF, 6.5, "knob6"),
             "lid0": make_lid(POCKETS[0][1]), "lid1": make_lid(POCKETS[1][1])}

    print("\n=== print parts ===")
    export(parts["base"], "1_base")
    export(parts["lid0"], "2a_lid_front")
    export(parts["lid1"], "2b_lid_rear")
    b = drop_to_bed(dup(parts["bar"], ROT_Y(-90))); export(b, "3_upright"); clear([b])
    b = drop_to_bed(dup(parts["bracket"], ROT_Y(90))); export(b, "4_tilt_bracket"); clear([b])
    export(parts["plate"], "5_vesa_plate")
    export(parts["knob8"], "6_knob_M8_rotate")
    export(parts["knob6"], "7_knob_M6_tilt")

    parts["w_bar"] = dup(parts["bar"], BAR_FRAME @ T((0, 0, SEAT)), "w_bar")
    parts["w_knob6"] = dup(parts["knob6"], AXIS_FRAME @ T((-BAR_W / 2, 0, 0)) @ ROT_Y(-90), "w_knob6")
    for k in ("bar", "bracket", "plate", "knob8", "knob6", "lid0", "lid1"):
        parts[k].hide_render = True
    analyse(parts)
    render_views(parts)


if __name__ == "__main__":
    main()
