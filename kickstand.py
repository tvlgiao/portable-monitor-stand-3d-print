"""Base-less kickstand (easel) for a 15-16" portable monitor.

The monitor's bottom edge rests on the desk; one leg hinged behind the VESA
mount props it up. Tilt lock: TILT_LOCK = "teeth" (Hirth ring, TILT_TEETH teeth;
72 -> 5 deg steps) or "friction" (stepless clamp + TPU washer).
Rotation: FREE_ROTATE = True (stepless friction on the M8 axis) or 90 deg detents.
Reuses the part helpers of build_stand.py.

Run headless:
  /Applications/Blender.app/Contents/MacOS/Blender -b --python kickstand.py
Outputs kickstand/stl/*.stl, kickstand/preview_*.png and a report on stdout.
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix
import build_stand as bs
from build_stand import (box, box2, cyl, hexp, hull, rosette, union, cut, inter, xform, dup, clear,
                         mass_props, T, ROT_X, ROT_Y, BACK, make_plate, make_knob)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kickstand")
bs.OUT = OUT                          # build_stand.export() writes to OUT/stl

# ---------------- parameters (mm, kg) ----------------
HP_T, HP_Z, HP_D = 6, 12, 44          # hinge disc thickness, web half height, disc diameter
HUB_D, HUB_T = 44, 9                  # VESA spider: hub disc (bears the hinge, holds the M8 head)
ARM_W, ARM_T = 13, 5                  # VESA spider arms (both 75 and 100 holes lie on the diagonals)
bs.PLATE_T = HUB_T
bs.CHEEK_T = 7
bs.KNOB6_D, bs.KNOB6_H = 30, 10
AXIS_Y, AXIS_Z = 17, -45              # tilt axis behind / below the VESA centre (hinge frame)
LEG_W, LEG_T, HEAD_R = 20, 10, 20
LEG_RAIL = 4.5                        # rail width either side of the lightening window
LEG_L = 150                           # tilt axis -> desk contact
FOOT_BAR = False                      # True: separate round cross-bar; False: rounded leg end touches the desk
FOOT_D, FOOT_W = (16, 100) if FOOT_BAR else (LEG_T, LEG_W - 0.2)   # contact radius = FOOT_D / 2
TILT_LOCK = "teeth"                   # "teeth" or "friction"
TILT_TEETH = 72                       # 72 -> 5 deg steps, 36 -> 10 deg
FREE_ROTATE = True                    # stepless rotation (no 90 deg detents)
if TILT_LOCK == "teeth" and TILT_TEETH != bs.TEETH:
    # finer teeth: smaller and on a wider ring so the root pitch stays printable (>= 1 mm)
    bs.TEETH, bs.TOOTH_H, bs.ROS_R = TILT_TEETH, 0.8, (12, 19.5)
FRICTION = TILT_LOCK == "friction"
WASHER_T = 1.0                        # TPU / rubber friction washer between leg head and cheek
ALPHAS = range(0, 110, 5 if FRICTION else 360 // bs.TEETH)   # leg angle from the monitor plane
KNOB_NM, MU = 1.0, 0.3                # hand torque on the M6 knob, PETG/TPU friction (conservative)
MON_KG, MON_T = 1.0, 10
MONITORS = {"landscape": (360, 225), "portrait": (225, 360)}  # width, height
THETA_OK = (8, 35)                    # usable monitor tilt from vertical
CHEEK_IN = LEG_W / 2 + (WASHER_T if FRICTION else bs.TOOTH_H + bs.TOOTH_GAP)
CHEEK_OUT = CHEEK_IN + bs.CHEEK_T


# ---------------- parts ----------------
def heal(ob):
    """Close pinholes the EXACT boolean can leave where the tooth ring meets the cheek."""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data); bm.free(); return ob


def make_hinge():
    """Hinge frame: origin = centre of the plate face touching the VESA plate, +y backward,
    +z up along the monitor. Plate y 0..HP_T; cheek on +x reaching back to the tilt axis."""
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48
        for x in (CHEEK_IN, CHEEK_OUT):
            pts.append((x, AXIS_Y + 21 * math.cos(a), AXIS_Z + 21 * math.sin(a)))
    for y in (0.5, HP_T - 0.5):        # web ends hidden inside the disc (no coplanar faces)
        for z in (-HP_Z, HP_Z):
            for x in (CHEEK_IN, CHEEK_OUT):
                pts.append((x, y, z))
    h = hull(pts, "hinge")
    union(h, cyl(HP_D, HP_T, (0, HP_T / 2, 0), "y"))
    if not FRICTION:
        ros = rosette(phase=math.pi / bs.TEETH)
        xform(ros, T((CHEEK_IN - 0.01, AXIS_Y, AXIS_Z)) @ ROT_Y(-90))   # valleys just inside the cheek face
        union(h, ros)
    cut(h, cyl(6.4, 40, (CHEEK_IN + 10, AXIS_Y, AXIS_Z), "x"))
    cut(h, hexp(bs.M6_AF, 9, (CHEEK_OUT, AXIS_Y, AXIS_Z), "x"))     # M6 head pocket
    cut(h, cyl(8.5, 30, (0, 0, 0), "y"))                            # M8 rotation axis
    if not FREE_ROTATE:
        cut(h, cyl(2.8, 30, (0, 0, -bs.PIN_R), "y"))                # M3 detent screw
    return heal(h)



def make_spider():
    """VESA 75 + 100 plate as an X: hub disc + two diagonal arms. Frame as make_plate:
    +z faces the monitor (front flush at z=HUB_T), back z=0 against the hinge disc."""
    p = cyl(HUB_D, HUB_T, (0, 0, HUB_T / 2), name="plate")
    R = 50 * math.sqrt(2)
    for ang in (45, -45):                                            # stadium arms, hull of two end circles
        u = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        pts = [(e * R * u[0] + ARM_W / 2 * math.cos(2 * math.pi * k / 32),
                e * R * u[1] + ARM_W / 2 * math.sin(2 * math.pi * k / 32), z)
               for e in (-1, 1) for k in range(32) for z in (HUB_T - ARM_T, HUB_T)]
        union(p, hull(pts, "arm"))
    for s in (37.5, 50):
        for i in (-1, 1):
            for j in (-1, 1):
                cut(p, cyl(4.5, 30, (i * s, j * s, 0)))
                cut(p, cyl(8.5, 4, (i * s, j * s, HUB_T - ARM_T)))   # M4 head counterbore 2 mm
    cut(p, cyl(8.5, HUB_T + 2, (0, 0, HUB_T / 2)))
    cut(p, hexp(bs.M8_AF, 11, (0, 0, HUB_T)))                       # M8 head pocket 5.5 deep, front
    return p


def make_leg():
    """Leg frame: tilt axis = x through origin, leg runs along -z, contact at z=-LEG_L."""
    w, t = LEG_W, LEG_T
    leg = box2(-w, w, -t / 2, t / 2, -(LEG_L - FOOT_D / 2), 0, "leg")
    union(leg, cyl(2 * HEAD_R, 2 * w + 4, (0, 0, 0), "x"))
    fz = -(LEG_L - FOOT_D / 2)
    union(leg, cyl(t, 2 * w + 4, (0, 0, fz), "x"))                  # round end inside the foot bar
    inter(leg, box2(-w / 2, w / 2, -50, 50, -LEG_L - 10, 50))
    if not FRICTION:
        ros = rosette(); xform(ros, T((w / 2, 0, 0)) @ ROT_Y(90))
        union(leg, ros)
    cut(leg, cyl(6.4, w + 10, (0, 0, 0), "x"))
    if FOOT_BAR:
        cut(leg, cyl(4.4, 40, (0, 0, fz), "y"))                     # M4 bolt into the foot bar
    # lighten the long section
    cut(leg, box2(-w / 2 + LEG_RAIL, w / 2 - LEG_RAIL, -t, t, -(LEG_L - 30), -(HEAD_R + 12)))
    ring = cyl(32, 14, (-w / 2, 0, 0), "x"); cut(ring, cyl(18, 16, (-w / 2, 0, 0), "x"))
    cut(leg, ring)                                                 # hollow the head: 7 mm deep annulus on the knob side
    return leg


def make_foot():
    """Cross-bar, leg frame at its centre: axis along x, the leg enters through a slot along +z.
    Without FOOT_BAR: an analysis-only stand-in for the leg's own rounded end (not exported)."""
    f = cyl(FOOT_D, FOOT_W, (0, 0, 0), "x", name="foot")
    if not FOOT_BAR:
        return f
    cut(f, box2(-LEG_W / 2 - bs.CLR, LEG_W / 2 + bs.CLR, -LEG_T / 2 - bs.CLR, LEG_T / 2 + bs.CLR, -2, 20))
    cut(f, cyl(4.4, 40, (0, 0, 0), "y"))
    cut(f, hexp(7.3, 6, (0, -FOOT_D / 2, 0), "y"))                 # M4 nut trap
    cut(f, box2(-200, 200, -50, 50, -50, -FOOT_D / 2 + 1))          # 1 mm flat to print on
    return f


def make_washer():
    w = cyl(38, WASHER_T, (0, 0, WASHER_T / 2), name="washer")
    cut(w, cyl(6.6, WASHER_T + 2, (0, 0, WASHER_T / 2)))
    return w


# ---------------- assembly ----------------
def tilt_for(alpha, d):
    """Monitor tilt (deg from vertical) when the leg is set to `alpha`.
    Monitor frame: x across, y = back normal, z = up the monitor, back-bottom edge on the desk."""
    a, r = math.radians(alpha), FOOT_D / 2
    u = d + AXIS_Z - (LEG_L - r) * math.cos(a)         # foot-bar centre in the monitor frame
    n = bs.PLATE_T + AXIS_Y + (LEG_L - r) * math.sin(a)
    R, phi = math.hypot(u, n), math.atan2(n, u)
    return math.degrees(math.acos(r / R) - phi)        # u cos(th) - n sin(th) = r


def place(parts, alpha, orient):
    w, hgt = MONITORS[orient]
    d = hgt / 2
    th = tilt_for(alpha, d)
    W = BACK(th)                                      # monitor frame -> world
    hinge = W @ T((0, bs.PLATE_T, d))
    axis = hinge @ T((0, AXIS_Y, AXIS_Z))
    global LAST_AXIS; LAST_AXIS = axis @ Vector((0, 0, 0))
    out = {
        "monitor": xform(box2(-w / 2, w / 2, -MON_T, 0, 0, hgt), W),
        "plate": dup(parts["plate"], W @ T((0, bs.PLATE_T, d)) @ ROT_X(90)),
        "hinge": dup(parts["hinge"], hinge),
        "knob8": dup(parts["knob8"], hinge @ T((0, HP_T, 0)) @ ROT_X(-90)),
        "leg": dup(parts["leg"], axis @ ROT_X(alpha)),
        "knob6": dup(parts["knob6"], axis @ T((-LEG_W / 2, 0, 0)) @ ROT_Y(-90)),
        "foot": dup(parts["foot"], axis @ ROT_X(alpha) @ T((0, 0, -(LEG_L - FOOT_D / 2)))),
    }
    for o in out.values(): o.hide_render = False
    return th, out


def overlap(a, b):
    t = dup(a); bs._bool(t, b, "INTERSECT", keep=True)
    v = abs(mass_props(t)[0]) if len(t.data.polygons) else 0.0
    clear([t]); return v


def seg_dist(p, a, b):
    ab, ap = b - a, p - a
    t = max(0.0, min(1.0, ap.dot(ab) / ab.length_squared))
    return (a + ab * t - p).length


def inside(p, tri):
    s = []
    for i in range(3):
        a, b = tri[i], tri[(i + 1) % 3]
        s.append((b - a).cross(p - a) if hasattr(b - a, "cross") else
                 (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x))
    return all(v > 0 for v in s) or all(v < 0 for v in s)


def analyse(parts):
    print("\n=== leg steps: tilt, desk contact, collisions, tip-over ===")
    good = []
    for orient in MONITORS:
        for alpha in ALPHAS:
            th, mv = place(parts, alpha, orient)
            if not (THETA_OK[0] <= th <= THETA_OK[1]):
                clear(mv.values()); continue
            foot = min(v.co.z for v in mv["foot"].data.vertices)
            mon_low = min(v.co.z for v in mv["monitor"].data.vertices)
            hits = {k: round(overlap(mv["leg"], mv[k]), 1) for k in ("hinge", "plate", "knob8", "monitor")}
            hits["hinge/knob6"] = round(overlap(mv["hinge"], mv["knob6"]), 1)
            if max(hits.values()) > 1.0:                  # leg runs into the hub/knob at this step
                print(f"{orient:9s} leg {alpha:2d} deg -> blocked {hits}")
                clear(mv.values()); continue
            items = [(MON_KG, mass_props(mv["monitor"])[1])]
            for k in ("plate", "hinge", "knob8", "leg", "knob6") + (("foot",) if FOOT_BAR else ()):
                v, c = mass_props(mv[k]); items.append((v * bs.DENSITY * bs.FILL, c))
            M = sum(m for m, _ in items)
            com = sum((c * m for m, c in items), Vector()) / M
            top = max(v.co.z for v in mv["monitor"].data.vertices)
            low = [v.co for v in mv["foot"].data.vertices if v.co.z < foot + 1.5]
            fy = sum(c.y for c in low) / len(low)
            fx = max(c.x for c in low)
            w = MONITORS[orient][0]
            poly = [Vector((-w / 2, 0)), Vector((w / 2, 0)), Vector((fx, fy)), Vector((-fx, fy))]
            c2 = Vector((com.x, com.y))
            ok = inside(c2, poly[:3]) or inside(c2, [poly[0], poly[2], poly[3]])
            edges = {"pull fwd": seg_dist(c2, poly[0], poly[1]),
                     "push side": min(seg_dist(c2, poly[1], poly[2]), seg_dist(c2, poly[3], poly[0])),
                     "push back": seg_dist(c2, poly[2], poly[3])}
            fv = Vector((0, fy, 0))
            f = {k: M * 9.81 * v / top for k, v in edges.items()}
            # torque the tilt joint must hold if the desk were frictionless (worst case)
            r_foot = M * 9.81 * com.y / fy
            need = abs(r_foot * (fy - LAST_AXIS.y)) / 1000
            print(f"{orient:9s} leg {alpha:2d} deg -> monitor tilt {th:5.1f} | foot z={foot:+.1f} "
                  f"monitor z_min={mon_low:+.1f} foot y={fv.y:4.0f} | stable={ok} "
                  + " ".join(f"{k} {v:.1f}N" for k, v in f.items()) + f" | hinge needs {need:.2f} N*m"
                  + f" | overlaps {hits}")
            good.append((orient, alpha, th, min(f.values()), need))
            clear(mv.values())
    if FRICTION:
        def r_eff(r0, r1): return 2 / 3 * (r1 ** 3 - r0 ** 3) / (r1 ** 2 - r0 ** 2)
        clamp = KNOB_NM / (0.2 * 0.006)                       # N, M6 thread
        cap = MU * clamp * (r_eff(3.3, 19) + r_eff(3.3, bs.KNOB6_D / 2 - 2)) / 1000
        worst = max(g[4] for g in good)
        print(f"friction hinge: clamp {clamp:.0f} N -> holds {cap:.1f} N*m, worst need {worst:.2f} N*m "
              f"(margin x{cap / worst:.1f})")
        for o in MONITORS:
            ths = [g[2] for g in good if g[0] == o]
            print(f"{o}: stepless tilt {min(ths):.0f}..{max(ths):.0f} deg")
    return good


def render(parts, shots):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "OBJECT"
    sc.display.shading.show_shadows = True
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1000
    sc.world = bpy.data.worlds.new("w")
    cam_d = bpy.data.cameras.new("cam"); cam_d.clip_end = 10000
    cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
    desk = box2(-400, 400, -400, 500, -4, 0, "desk"); desk.color = (0.75, 0.72, 0.66, 1)
    cols = {"monitor": (0.08, 0.08, 0.08, 1), "plate": (0.95, 0.55, 0.15, 1), "hinge": (0.25, 0.7, 0.4, 1),
            "knob8": (0.85, 0.2, 0.2, 1), "knob6": (0.85, 0.2, 0.2, 1), "leg": (0.2, 0.45, 0.8, 1),
            "foot": (0.2, 0.45, 0.8, 1)}
    for fname, alpha, orient, loc, target, ortho in shots:
        _, mv = place(parts, alpha, orient)
        for k, o in mv.items(): o.color = cols[k]
        cam_d.type = "ORTHO" if ortho else "PERSP"
        if ortho: cam_d.ortho_scale = ortho
        cam.location = loc
        cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(OUT, fname)
        bpy.ops.render.render(write_still=True)
        clear(mv.values())


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    parts = {"plate": make_spider(), "hinge": make_hinge(), "leg": make_leg(),
             "knob8": make_knob(bs.KNOB8_D, bs.KNOB8_H, bs.M8_AF, 8.5, "knob8"),
             "knob6": make_knob(bs.KNOB6_D, bs.KNOB6_H, bs.M6_AF, 6.5, "knob6"), "foot": make_foot()}
    print("\n=== print parts ===")
    bs.export(parts["plate"], "1_vesa_plate")
    b = bs.drop_to_bed(dup(parts["hinge"], ROT_Y(90))); bs.export(b, "2_hinge_plate"); clear([b])
    b = bs.drop_to_bed(dup(parts["leg"], ROT_Y(-90))); bs.export(b, "3_leg"); clear([b])
    bs.export(parts["knob8"], "4_knob_M8_rotate")
    bs.export(parts["knob6"], "5_knob_M6_tilt")
    if FOOT_BAR:
        b = bs.drop_to_bed(dup(parts["foot"])); bs.export(b, "6_foot_bar"); clear([b])
    if FRICTION:
        w = make_washer(); bs.export(w, "7_friction_washer_TPU"); w.hide_render = True
    for o in parts.values(): o.hide_render = True
    good = analyse(parts)
    land = [g for g in good if g[0] == "landscape"]
    port = [g for g in good if g[0] == "portrait"]
    mid = lambda L: L[len(L) // 2][1] if L else 60
    render(parts, [
        ("preview_landscape.png", mid(land), "landscape", (-650, -800, 380), (0, 40, 110), None),
        ("preview_back.png", mid(land), "landscape", (550, 750, 380), (0, 40, 100), None),
        ("preview_portrait.png", mid(port), "portrait", (-650, -800, 450), (0, 40, 170), None),
        ("preview_side_landscape.png", mid(land), "landscape", (900, 90, 140), (0, 90, 140), 700),
        ("preview_side_portrait.png", mid(port), "portrait", (900, 90, 190), (0, 90, 190), 800),
    ])


main()
