"""Simple kickstand: 3 printed parts, 2 bolts.

VESA X plate; a disc with two ears bolted to its centre with one M6 (captive nyloc in the plate)
so the ears + leg rotate 360 deg on friction; a flat leg clamped between the ears by one M6
bolt with a wing nut. Tighten the wing nut = leg holds its angle; loosen = fold.

Run headless:
  /Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
Outputs simple/stl/*.stl, simple/preview_*.png and a report on stdout.
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
import build_stand as bs
from build_stand import (box2, cyl, hexp, hull, union, cut, inter, xform, dup, clear,
                         mass_props, T, ROT_X, ROT_Y, BACK)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "simple")
bs.OUT = OUT

# ---------------- parameters (mm, kg) ----------------
# mount frame: origin = VESA centre on the monitor back, +y away from the monitor, +z up the monitor
BODY_R = 24                           # hub / rotating disc radius
# rotation joint: M6 button head (+ flat + wave washer) in the ear disc -> captive M6 nyloc in the hub.
# The nut cannot turn (hex pocket) and the head side drags far less than the big disc face, so the
# bolt stays put while the disc slips on the hub: the preload does not wind up or back off.
HUB_T, SKIN_T = 10, 1.5               # VESA hub thickness; solid skin on the monitor side
NYLOC_H, NUT6_AF = 6.0, 10.3          # M6 nyloc (DIN 985) height, hex pocket across flats
DISC_T, CB_D, CB_DIA = 8, 6, 13       # ear disc thickness, counterbore depth / dia for head + washers
HEAD_H, WASHER_T, WAVE_T = 3.3, 1.6, 1.0   # ISO 7380 M6 head, ISO 7089 washer, DIN 137B wave (compressed)
ROT_HOLD_NM = 1.5                     # target rotation friction: turns by hand, does not creep
ARM_W, ARM_T = 13, 5                  # X arms, front flush with the monitor; VESA 75 + 100 on the diagonals
LEG_W, LEG_T, HEAD_R = 20, 10, 12     # leg: width between the ears, thickness, round head radius
EAR_T, EAR_GAP = 6, 0.3               # ear thickness, clearance each side of the leg head
AXIS_Z = 0                            # tilt axis at the VESA centre (ears in the middle)
AXIS_Y = HUB_T + DISC_T + HEAD_R + 1.5   # tilt axis behind the monitor (leg head clears the M6 head)
LEG_L = 185                           # tilt axis -> desk contact
BOLT_D = 6.4                          # M6 clearance
ALPHAS = range(30, 115, 5)            # leg angle from the monitor plane (stepless in use)
KNOB_NM, MU = 1.0, 0.3                # hand torque on the wing nut, PETG/PETG friction (conservative)
MON_KG, MON_T = 1.0, 10
MONITORS = {"landscape": (360, 225), "portrait": (225, 360)}
THETA_OK = (8, 35)
EAR_IN = LEG_W / 2 + EAR_GAP
EAR_OUT = EAR_IN + EAR_T


# ---------------- parts ----------------
def heal(ob):
    """Close pinholes the EXACT boolean can leave (merge near-duplicate verts, fill boundary loops)."""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data); bm.free(); return ob


def ring_pts(cy, cz, r, xs, n=48):
    return [(x, cy + r * math.cos(2 * math.pi * k / n), cz + r * math.sin(2 * math.pi * k / n))
            for k in range(n) for x in xs]


def make_plate():
    """VESA X plate + hub with a captive M6 nyloc (pocket opens to the back, solid skin on the monitor side)."""
    body = cyl(2 * BODY_R, HUB_T, (0, HUB_T / 2, 0), "y", name="plate")
    R = 50 * math.sqrt(2)
    for ang in (45, -45):
        u = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        pts = [(e * R * u[0] + ARM_W / 2 * math.cos(2 * math.pi * k / 32), yy,
                e * R * u[1] + ARM_W / 2 * math.sin(2 * math.pi * k / 32))
               for e in (-1, 1) for k in range(32) for yy in (0, ARM_T)]
        union(body, hull(pts, "arm"))
    for s in (37.5, 50):
        for i in (-1, 1):
            for j in (-1, 1):
                cut(body, cyl(4.5, 30, (i * s, 0, j * s), "y"))
                cut(body, cyl(8.5, 4, (i * s, ARM_T, j * s), "y"))   # M4 head counterbore 2 mm (back)
    cut(body, cyl(6.5, HUB_T - SKIN_T + 1, (0, SKIN_T + (HUB_T - SKIN_T + 1) / 2, 0), "y"))   # bolt bore, blind at the skin
    cut(body, hexp(NUT6_AF, 2 * NYLOC_H + 0.4, (0, HUB_T, 0), "y"))  # captive nyloc, pocket opens to the back
    return heal(body)


def make_ears():
    """Rotating bracket: disc on the hub's back + two ears at the centre, mount frame."""
    y0, y1 = HUB_T, HUB_T + DISC_T
    br = cyl(2 * BODY_R, DISC_T, (0, (y0 + y1) / 2, 0), "y", name="ears")
    for sx in (-1, 1):                                               # ears: D shape, disc -> tilt axis
        xs = (sx * EAR_IN, sx * EAR_OUT)
        pts = ring_pts(AXIS_Y, AXIS_Z, HEAD_R, xs)
        pts += [(x, y1 - 0.5, AXIS_Z + dz) for x in xs for dz in (-HEAD_R - 4, HEAD_R + 4)]
        union(br, hull(pts, "ear"))
    cut(br, cyl(6.5, 40, (0, y0, 0), "y"))                           # M6 rotation bolt
    cut(br, cyl(CB_DIA, 2 * CB_D, (0, y1, 0), "y"))                  # counterbore: head + washers sit flush
    cut(br, cyl(BOLT_D, 2 * EAR_OUT + 10, (0, AXIS_Y, AXIS_Z), "x"))
    cut(br, hexp(bs.M6_AF, 6, (-EAR_OUT, AXIS_Y, AXIS_Z), "x"))     # M6 head pocket 3 mm, left ear
    return heal(br)


def make_leg():
    """Leg frame: tilt axis = x through origin, leg runs along -z, rounded end touches the desk."""
    w, t = LEG_W, LEG_T
    fz = -(LEG_L - t / 2)
    leg = box2(-w / 2, w / 2, -t / 2, t / 2, fz, 0, "leg")
    union(leg, cyl(2 * HEAD_R, w + 0.01, (0, 0, 0), "x"))
    union(leg, cyl(t, w - 0.01, (0, 0, fz), "x"))
    cut(leg, cyl(BOLT_D, w + 10, (0, 0, 0), "x"))
    cut(leg, box2(-w / 2 + 4.5, w / 2 - 4.5, -t, t, -(LEG_L - 25), -(HEAD_R + 8)))   # lightening slot
    return leg


def make_foot():
    """Analysis-only stand-in for the leg's rounded end (not exported)."""
    return cyl(LEG_T, LEG_W - 0.2, (0, 0, 0), "x", name="foot")


# ---------------- assembly ----------------
def tilt_for(alpha, d):
    """Monitor tilt from vertical when the leg is at `alpha` (deg from the monitor plane)."""
    a, r = math.radians(alpha), LEG_T / 2
    u = d + AXIS_Z - (LEG_L - r) * math.cos(a)
    n = AXIS_Y + (LEG_L - r) * math.sin(a)
    R, phi = math.hypot(u, n), math.atan2(n, u)
    return math.degrees(math.acos(r / R) - phi)          # u cos(th) - n sin(th) = r


def place(parts, alpha, orient):
    w, hgt = MONITORS[orient]
    d = hgt / 2
    th = tilt_for(alpha, d)
    W = BACK(th)
    mount = W @ T((0, 0, d))
    axis = mount @ T((0, AXIS_Y, AXIS_Z))
    global LAST_AXIS; LAST_AXIS = axis @ Vector((0, 0, 0))
    out = {
        "monitor": xform(box2(-w / 2, w / 2, -MON_T, 0, 0, hgt), W),
        "plate": dup(parts["plate"], mount),
        "ears": dup(parts["ears"], mount),
        "leg": dup(parts["leg"], axis @ ROT_X(alpha)),
        "foot": dup(parts["foot"], axis @ ROT_X(alpha) @ T((0, 0, -(LEG_L - LEG_T / 2)))),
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
    s = [(tri[(i + 1) % 3].x - tri[i].x) * (p.y - tri[i].y) - (tri[(i + 1) % 3].y - tri[i].y) * (p.x - tri[i].x)
         for i in range(3)]
    return all(v > 0 for v in s) or all(v < 0 for v in s)


def analyse(parts):
    print("\n=== leg angles: tilt, collisions, tip-over ===")
    good = []
    for orient in MONITORS:
        for alpha in ALPHAS:
            th, mv = place(parts, alpha, orient)
            if not (THETA_OK[0] <= th <= THETA_OK[1]):
                clear(mv.values()); continue
            hits = {k: round(overlap(mv["leg"], mv[k]), 1) for k in ("plate", "ears", "monitor")}
            if max(hits.values()) > 1.0:
                print(f"{orient:9s} leg {alpha:3d} deg -> blocked {hits}")
                clear(mv.values()); continue
            foot = min(v.co.z for v in mv["foot"].data.vertices)
            mon_low = min(v.co.z for v in mv["monitor"].data.vertices)
            items = [(MON_KG, mass_props(mv["monitor"])[1])]
            for k in ("plate", "ears", "leg"):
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
            f = {k: M * 9.81 * v / top for k, v in edges.items()}
            need = abs(M * 9.81 * com.y / fy * (fy - LAST_AXIS.y)) / 1000   # frictionless desk, worst case
            print(f"{orient:9s} leg {alpha:3d} deg -> monitor tilt {th:5.1f} | foot z={foot:+.1f} "
                  f"monitor z_min={mon_low:+.1f} | stable={ok} "
                  + " ".join(f"{k} {v:.1f}N" for k, v in f.items()) + f" | hinge needs {need:.2f} N*m | {hits}")
            good.append((orient, alpha, th, need))
            clear(mv.values())

    def r_eff(r0, r1): return 2 / 3 * (r1 ** 3 - r0 ** 3) / (r1 ** 2 - r0 ** 2)
    clamp = KNOB_NM / (0.2 * 0.006)                          # N, M6 thread
    cap = MU * clamp * 2 * r_eff(BOLT_D / 2, HEAD_R) / 1000  # two faces: leg head between the ears
    worst = max(g[3] for g in good)
    print(f"friction hinge: clamp {clamp:.0f} N -> holds {cap:.1f} N*m, worst need {worst:.2f} N*m "
          f"(margin x{cap / worst:.1f})")
    for o in MONITORS:
        ths = [g[2] for g in good if g[0] == o]
        print(f"{o}: tilt {min(ths):.1f}..{max(ths):.1f} deg")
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
    cols = {"monitor": (0.08, 0.08, 0.08, 1), "plate": (0.95, 0.55, 0.15, 1), "ears": (0.25, 0.7, 0.4, 1),
            "leg": (0.2, 0.45, 0.8, 1), "foot": (0.2, 0.45, 0.8, 1)}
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


def rotation_report():
    """Bolt length and friction budget of the rotation joint."""
    under_head = HUB_T + DISC_T - CB_D + WASHER_T + WAVE_T           # y of the head's underside
    head_top = under_head + HEAD_H
    nut_bottom = HUB_T - NYLOC_H - 0.2
    lo, hi = under_head - SKIN_T - 0.3, under_head - nut_bottom      # longest that misses the skin, shortest through the nut
    L = max(l for l in (8, 10, 12, 14, 16) if l <= lo)
    def r_eff(r0, r1): return 2 / 3 * (r1 ** 3 - r0 ** 3) / (r1 ** 2 - r0 ** 2)
    r_disc = r_eff(NUT6_AF / math.sqrt(3), BODY_R) / 1000            # disc slips on the hub face
    F = ROT_HOLD_NM / (MU * r_disc)
    drag = 0.15 * F * r_eff(3.2, 5.25) / 1000                         # steel washer under the head
    print(f"rotation: M6x{L} button head (fits {hi:.1f}..{lo:.1f} mm; ends {under_head - L - SKIN_T:.1f} mm above the skin), "
          f"head top {head_top:.1f} vs disc face {HUB_T + DISC_T:.1f}, leg head clears by {AXIS_Y - HEAD_R - head_top:.1f} mm")
    print(f"rotation: hold {ROT_HOLD_NM} N*m needs clamp {F:.0f} N (~{F * 0.2 * 0.006:.2f} N*m on the key); "
          f"drag on the bolt head {drag:.2f} N*m (nyloc must resist more; DIN 985 M6 typ. >= 0.4)")


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    parts = {"plate": make_plate(), "ears": make_ears(), "leg": make_leg(), "foot": make_foot()}
    print("\n=== print parts ===")
    b = bs.drop_to_bed(dup(parts["plate"], ROT_X(90))); bs.export(b, "1_vesa_plate"); clear([b])
    b = bs.drop_to_bed(dup(parts["ears"], ROT_X(90))); bs.export(b, "2_ear_bracket"); clear([b])
    b = bs.drop_to_bed(dup(parts["leg"], ROT_Y(-90))); bs.export(b, "3_leg"); clear([b])
    rotation_report()
    for o in parts.values(): o.hide_render = True
    good = analyse(parts)
    land = [g for g in good if g[0] == "landscape"]
    port = [g for g in good if g[0] == "portrait"]
    mid = lambda L: L[len(L) // 2][1] if L else 80
    render(parts, [
        ("preview_back.png", mid(land), "landscape", (550, 750, 380), (0, 40, 90), None),
        ("preview_detail.png", mid(land), "landscape", (260, 330, 200), (0, 40, 80), None),
        ("preview_landscape.png", mid(land), "landscape", (-650, -800, 380), (0, 40, 110), None),
        ("preview_side_landscape.png", mid(land), "landscape", (900, 90, 140), (0, 90, 140), 700),
        ("preview_side_portrait.png", mid(port), "portrait", (900, 90, 190), (0, 90, 190), 800),
    ])


if __name__ == "__main__":
    main()
