"""Compact 2-part kickstand for a 15-16" portable monitor (VESA 75).

Part 1: 90 x 90 VESA plate with 4 angled sockets on its back
        (2 tilts for landscape, 2 for portrait).
Part 2: flat A-frame leg; its tab plugs into a socket, shoulders bear on the socket face.
No hinge, no knobs: pull the leg out and plug it into another socket.

Run headless:
  /Applications/Blender.app/Contents/MacOS/Blender -b --python compact.py
Outputs compact/stl/*.stl, compact/preview_*.png and a report on stdout.
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
import build_stand as bs
from build_stand import (box2, cyl, hull, union, cut, xform, dup, clear, mass_props,
                         T, ROT_X, ROT_Y, BACK)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "compact")
bs.OUT = OUT

# ---------------- parameters (mm, kg) ----------------
PLATE, PLATE_T, VESA = 90, 6, 75
TAB_W, TAB_T, TAB_D = 22, 6, 20        # leg tab (width, thickness, socket depth)
CLR = 0.25                             # socket clearance per side
WALL = 3
SHOULDER_W = 30                        # leg width at the socket face (shoulders bear here)
LEG_L, FOOT_W, FRAME = 160, 140, 9     # socket face -> desk, foot width, strut width
MON_KG, MON_T = 1.0, 10
MONITORS = {"landscape": (360, 225), "portrait": (225, 360)}
# sockets: name, orientation, pivot offset along that orientation's "up" (mm), target tilt
SOCKETS = [("L15", "landscape", 32, 15), ("L25", "landscape", 13, 25),
           ("P15", "portrait", -45, 15), ("P25", "portrait", -28, 25)]
# orientation frame -> plate frame (plate: x across landscape, y back, z up in landscape)
ORIENT = {"landscape": Matrix.Identity(4), "portrait": ROT_Y(90)}   # portrait "up" = plate +x


def n_pivot(alpha):
    """Socket face distance behind the plate front so the socket bottom stays 2 mm in the plate."""
    return TAB_D * math.sin(math.radians(alpha)) + PLATE_T - 2 + (TAB_T / 2 + CLR) * math.cos(math.radians(alpha))


def tilt_for(alpha, d, u0):
    a = math.radians(alpha)
    u = d + u0 - LEG_L * math.cos(a)
    n = n_pivot(alpha) + LEG_L * math.sin(a)
    return math.degrees(math.atan2(u, n))


def solve_alpha(d, u0, target):
    lo, hi = 5.0, 85.0                      # tilt rises with alpha in this range
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if tilt_for(mid, d, u0) < target else (lo, mid)
    return round((lo + hi) / 2)


def socket_frame(orient, u0, alpha):
    """Leg frame: origin at the socket face centre, leg along -z, width x, thickness y."""
    return ORIENT[orient] @ T((0, n_pivot(alpha), u0)) @ ROT_X(alpha)


# ---------------- parts ----------------
def make_plate(sockets):
    p = xform(bs.rbox(PLATE, PLATE, PLATE_T, 8, (0, 0, PLATE_T / 2), "plate"), ROT_X(-90))  # y 0..6
    for i, (_, orient, u0, alpha) in enumerate(sockets):
        F = socket_frame(orient, u0, alpha)
        # widths differ slightly so neighbouring bosses never share a coplanar face
        hw, ht = SHOULDER_W / 2 + 0.37 * i, TAB_T / 2 + CLR + WALL + 0.23 * i
        corners = [F @ Vector((x, y, z)) for x in (-hw, hw) for y in (-ht, ht) for z in (0, TAB_D + WALL)]
        corners = [Vector((c.x, max(c.y, PLATE_T / 2), c.z)) for c in corners]  # never through the front
        pts = corners + [Vector((c.x, PLATE_T / 2, c.z)) for c in corners]   # wedge down to the plate
        boss = hull([tuple(c) for c in pts])
        union(p, boss)
    for _, orient, u0, alpha in sockets:
        F = socket_frame(orient, u0, alpha)
        hole = box2(-TAB_W / 2 - CLR, TAB_W / 2 + CLR, -TAB_T / 2 - CLR, TAB_T / 2 + CLR, -30, TAB_D)
        cut(p, xform(hole, F))
    for i in (-1, 1):
        for j in (-1, 1):
            cut(p, cyl(4.5, 60, (i * VESA / 2, 20, j * VESA / 2), "y"))  # M4 through + screwdriver access
            cut(p, cyl(8.5, 60, (i * VESA / 2, 30 + 3.5, j * VESA / 2), "y"))  # head counterbore
    return p


def check_pockets(sockets, wall=1.5):
    """Pairwise overlap of pockets grown by `wall` (want 0: every pocket keeps a wall)."""
    def grown(s):
        _, orient, u0, alpha = s
        g = TAB_W / 2 + CLR + wall, TAB_T / 2 + CLR + wall
        return xform(box2(-g[0], g[0], -g[1], g[1], 0, TAB_D + wall), socket_frame(orient, u0, alpha))
    for i in range(len(sockets)):
        for j in range(i + 1, len(sockets)):
            a, b = grown(sockets[i]), grown(sockets[j])
            bs._bool(a, b, "INTERSECT")
            v = abs(mass_props(a)[0]) if len(a.data.polygons) else 0.0
            clear([a])
            print(f"pocket wall {sockets[i][0]}/{sockets[j][0]}: overlap {v:.1f} mm3")


def make_leg():
    t = TAB_T
    def slab(pts2d, y0, y1, name="slab"):
        return hull([(x, y, z) for x, z in pts2d for y in (y0, y1)], name)
    leg = slab([(-SHOULDER_W / 2, 0), (SHOULDER_W / 2, 0), (FOOT_W / 2, -LEG_L), (-FOOT_W / 2, -LEG_L)],
               -t / 2, t / 2, "leg")
    union(leg, box2(-TAB_W / 2, TAB_W / 2, -t / 2, t / 2, -1, TAB_D - 0.5))       # tab
    # A-frame window, leaving struts + top block + foot bar
    zt, zb = -22, -(LEG_L - 12)
    def half_w(z): return SHOULDER_W / 2 + (FOOT_W - SHOULDER_W) / 2 * (-z / LEG_L)
    cut(leg, slab([(-half_w(zt) + FRAME, zt), (half_w(zt) - FRAME, zt),
                   (half_w(zb) - FRAME, zb), (-half_w(zb) + FRAME, zb)], -t, t))
    return leg


# ---------------- assembly / analysis ----------------
def place(parts, sock):
    name, orient, u0, alpha = sock
    w, hgt = MONITORS[orient]
    d = hgt / 2
    th = tilt_for(alpha, d, u0)
    W = BACK(th)
    # plate frame origin at the VESA centre on the monitor back (monitor frame: x across, y back, z up)
    P = W @ T((0, 0, d)) @ ORIENT[orient].inverted()
    out = {"monitor": xform(box2(-w / 2, w / 2, -MON_T, 0, 0, hgt), W),
           "plate": dup(parts["plate"], P),
           "leg": dup(parts["leg"], P @ socket_frame(orient, u0, alpha))}
    for o in out.values(): o.hide_render = False
    return th, out


def overlap(a, b):
    t = dup(a); bs._bool(t, b, "INTERSECT", keep=True)
    v = abs(mass_props(t)[0]) if len(t.data.polygons) else 0.0
    clear([t]); return v


def seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (a + ab * t - p).length


def analyse(parts, sockets):
    print("\n=== sockets ===")
    for s in sockets:
        th, mv = place(parts, s)
        W = BACK(th)
        foot = min(v.co.z for v in mv["leg"].data.vertices)
        low = [v.co for v in mv["leg"].data.vertices if v.co.z < foot + 1.0]
        fy, fx = sum(c.y for c in low) / len(low), max(abs(c.x) for c in low)
        hits = {"leg/monitor": round(overlap(mv["leg"], mv["monitor"]), 1),
                "leg/plate": round(overlap(mv["leg"], mv["plate"]), 1),
                "plate/monitor": None}
        # monitor nudged 0.2 mm forward: their faces touch by design (coplanar = boolean noise)
        nudged = xform(dup(mv["monitor"]), T(W @ Vector((0, -0.2, 0)) - W @ Vector()))
        hits["plate/monitor"] = round(overlap(mv["plate"], nudged), 1)
        clear([nudged])
        items = [(MON_KG, mass_props(mv["monitor"])[1])]
        for k in ("plate", "leg"):
            v, c = mass_props(mv[k]); items.append((v * bs.DENSITY * bs.FILL, c))
        M = sum(m for m, _ in items)
        com = sum((c * m for m, c in items), Vector()) / M
        top = max(v.co.z for v in mv["monitor"].data.vertices)
        w = MONITORS[s[1]][0]
        a, b, c, e = Vector((-w / 2, 0)), Vector((w / 2, 0)), Vector((fx, fy)), Vector((-fx, fy))
        p = Vector((com.x, com.y))
        f = {"pull fwd": seg_dist(p, a, b), "push side": min(seg_dist(p, b, c), seg_dist(p, e, a)),
             "push back": seg_dist(p, c, e)}
        stable = 0 < com.y < fy
        print(f"{s[0]} {s[1]:9s} alpha {s[3]:2d} -> tilt {th:5.1f} | foot z={foot:+.1f} y={fy:.0f} "
              f"stable={stable} | " + " ".join(f"{k} {M * 9.81 * v / top:.1f}N" for k, v in f.items())
              + f" | overlaps {hits}")
        clear(mv.values())


def render(parts, sockets):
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
    cols = {"monitor": (0.08, 0.08, 0.08, 1), "plate": (0.95, 0.55, 0.15, 1), "leg": (0.2, 0.45, 0.8, 1)}

    def shot(fname, loc, target, ortho=None, sock=None, objs=()):
        mv = {}
        if sock:
            _, mv = place(parts, sock)
            for k, o in mv.items(): o.color = cols[k]
        for o in objs: o.hide_render = False
        cam_d.type = "ORTHO" if ortho else "PERSP"
        if ortho: cam_d.ortho_scale = ortho
        cam.location = loc
        cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(OUT, fname)
        bpy.ops.render.render(write_still=True)
        clear(mv.values())
        for o in objs: o.hide_render = True

    byname = {s[0]: s for s in sockets}
    shot("preview_landscape.png", (-650, -800, 380), (0, 40, 110), sock=byname["L15"])
    shot("preview_back.png", (550, 700, 360), (0, 40, 100), sock=byname["L25"])
    shot("preview_portrait.png", (-650, -800, 450), (0, 40, 170), sock=byname["P15"])
    shot("preview_side_portrait.png", (900, 80, 190), (0, 80, 190), ortho=760, sock=byname["P25"])
    # bare plate close-up (sockets) on the desk-free view
    desk.hide_render = True
    pl = dup(parts["plate"], ROT_X(90)); pl.color = cols["plate"]; pl.hide_render = True
    shot("preview_plate.png", (150, -170, 150), (0, 0, 8), objs=[pl])


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sockets = []
    for name, orient, u0, target in SOCKETS:
        d = MONITORS[orient][1] / 2
        sockets.append((name, orient, u0, solve_alpha(d, u0, target)))
    print("socket angles:", sockets)
    check_pockets(sockets)
    parts = {"plate": make_plate(sockets), "leg": make_leg()}
    print("\n=== print parts ===")
    b = bs.drop_to_bed(dup(parts["plate"], ROT_X(90))); bs.export(b, "1_vesa_plate_sockets"); clear([b])
    b = bs.drop_to_bed(dup(parts["leg"], ROT_X(90))); bs.export(b, "2_leg"); clear([b])
    for o in parts.values(): o.hide_render = True
    analyse(parts, sockets)
    render(parts, sockets)


main()
