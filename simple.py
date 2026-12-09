"""Simple kickstand: no screws, no glue (except the 4 VESA screws), every part prints without support.

VESA X plate with a square hub that holds the front half of a ball socket; a loose split ring holds
the back half and a twist-lock cap (3 ramped bayonet lugs) presses the ring onto the ball through a
45 deg cone. The leg ends in a 30 mm ball trapped between the two halves: one joint gives tilt and
360 deg rotation. Turn the cap clockwise (seen from the back) = clamp the ball; back it off = move the leg.
Every overhang is a 45 deg cone: the bayonet faces, the cap's ceiling and the ring's outside.

Run headless:
  /Applications/Blender.app/Contents/MacOS/Blender -b --python simple.py
Outputs simple/stl/*.stl, simple/preview_*.png and a report on stdout.
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix
import build_stand as bs
from build_stand import (box2, cyl, hull, rbox, union, cut, xform, dup, clear,
                         mass_props, obj_from_bm, T, ROT_X, ROT_Y, BACK)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "simple")
bs.OUT = OUT

# ---------------- parameters (mm, kg) ----------------
# mount frame: origin = VESA centre on the monitor back, +y away from the monitor, +z up the monitor
BALL_R, SOCK_CLR = 15, 0.15           # leg ball radius, socket radius over the ball
SKIN = 2                              # plastic between the socket and the monitor
BALL_Y = SKIN + BALL_R                # ball centre = pivot
NECK_D = 10                           # round neck between ball and leg
MAX_OFF = 48                          # max leg angle off the plate normal (any direction -> 360 deg)
OPEN = MAX_OFF + math.degrees(math.asin(NECK_D / 2 / BALL_R)) + 1   # cap opening half-angle
HUB_W, HUB_R = 56, 10                 # square hub (rounded corners)
BOSS_R, LUG_R = 20, 23                # boss core radius / boss lug tip radius
SKIRT_IN, CAP_R = 23.4, 31            # cap skirt inner / outer radius (7.6 mm wall: carries the ball's wedge load past the slot)
CAP_LUG_IN = 20.4                     # cap lug tip radius
BOSS_TOP = BALL_Y - 1                 # front socket ends here (86 deg past the front pole)
LUGS, LUG_W = 3, 50                   # bayonet lugs and their width (deg); gaps 70 deg
LUG_PHASE = 95                        # puts a lug gap at -x (slot); lug ends miss the boss vertices
FOLD_OFF = 85                         # folded leg: deg off the plate normal, lies toward -x (short edge);
                                      # in portrait the plate turns so -x points down: the slot gives low tilts
SLOT_USE = 75                         # in use, leg in the slot at most this far off the normal (flatter: no lower tilt, wobbly)
SLOT_MID = -6                         # cap angle (from first contact, + = looser) where its slot is centred
FOLD_NOTCH_W = 11                     # notch in the boss for the neck (fixed)
CAP_NOTCH_W = 24                      # slot in the cap: wider, so it stays open over the clamping range
RAMP = 2.0                            # axial travel over one lug width (helix, self-locking)
LUG_T = 2.5                           # thinnest lug section
NOMINAL = 40                          # deg from insertion to first contact with the ball
CAP_BACK = BALL_Y + 8                 # cap back face
RING_Y = BALL_Y                        # socket ring: flat bottom at the ball's equator (prints on it),
RING_R = 23                           # 45 deg cone outside, pressed down and in by the cap's ceiling
RING_GAP = 0.05                       # cap ceiling above the ring's cone at first contact
KEY_X1 = 18.0
KEY_W, KEY_H = 4.4, 1.4               # pin on the boss top that stops the ring turning (its slot stays at -x)
WING_L, WING_W = 7, 10                # two grip wings on the cap (top / bottom, clear of the fold notch)
ARM_W, ARM_T = 13, 5                  # X arms, front flush with the monitor; VESA 75 + 100 on the diagonals
LEG_W, LEG_T = 20, 10                 # leg bar
NECK_FLAT = 3.5                       # neck underside flat (printed side down), 45 deg tangent of the 10 mm neck
DIAMOND_WEB = 4                       # web between the leg's diamond windows
NECK_L = 28                           # ball centre -> start of the 20 mm bar (clears the cap at MAX_OFF)
LEG_L = 170                          # ball centre -> desk contact
BOOT_T, BOOT_H, BOOT_FIT = 1.6, 22, 0.15   # TPU foot boot: wall, height, grip per side
BOOT_KEEL = 1.0                       # T bar's 45 deg keel: its flat (bed contact) sits this far below the round
FOOT_W, FOOT_R = 70, 8                # T foot on the boot: capsule length / radius (side stability)
ALPHAS = range(5, 115, 5)            # leg angle from the monitor plane (stepless in use)
CAP_NM, MU, MU_LUG = 2.0, 0.3, 0.3    # hand torque on the cap wings, PETG/PETG friction (conservative)
MON_KG, MON_T = 1.0, 10
MONITORS = {"landscape": (360, 225), "portrait": (225, 360)}
THETA_OK = (8, 35)
PITCH = RAMP / math.radians(LUG_W)    # mm per rad
CONE = LUG_R - BOSS_R                  # bayonet faces are 45 deg cones: rise CONE mm across the lug
LUG_TIP = 1.2                         # boss lug, thinnest at its tip
LUG_Y0 = BOSS_TOP - 0.3 - LUG_TIP - CONE - RAMP   # boss lug front face at the boss, lowest point


def helix(theta_loc):
    """Boss lug front face at r = BOSS_R (= cap lug back face at first contact), theta in deg from the
    lug's start; both faces rise 1 mm per mm of radius (45 deg cone)."""
    return LUG_Y0 + PITCH * math.radians(theta_loc)


# cap lugs at first contact span [LUG_W + 10 - NOMINAL, 2 LUG_W + 10 - NOMINAL] from each boss lug start
CAP_LUG_A0 = LUG_W + 10 - NOMINAL
CAP_FRONT = helix(CAP_LUG_A0) + (CAP_LUG_IN - BOSS_R) - LUG_T
HUB_TOP = CAP_FRONT - 1.2


# ---------------- parts ----------------
def heal(ob):
    """Close pinholes the EXACT boolean can leave (merge near-duplicate verts, fill boundary loops)."""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data); bm.free(); return ob


def P(r, y, deg):
    """Point at radius r, angle deg around +y. +deg runs counter-clockwise seen from the back."""
    a = math.radians(deg)
    return (r * math.cos(a), y, -r * math.sin(a))


def sector(r0, r1, a0, a1, ylo, yhi, n=24, name="lug"):
    """Annular sector around +y whose front/back faces follow ylo(deg), yhi(deg); a face function may
    return (y at r0, y at r1) for a conical face."""
    bm = bmesh.new()
    rows = []
    two = lambda v: v if isinstance(v, tuple) else (v, v)
    for k in range(n + 1):
        d = a0 + (a1 - a0) * k / n
        (l0, l1), (h0, h1) = two(ylo(d)), two(yhi(d))
        rows.append([bm.verts.new(P(r0, l0, d)), bm.verts.new(P(r1, l1, d)),
                     bm.verts.new(P(r1, h1, d)), bm.verts.new(P(r0, h0, d))])
    for k in range(n):
        A, B = rows[k], rows[k + 1]
        for i in range(4):
            bm.faces.new((A[i], A[(i + 1) % 4], B[(i + 1) % 4], B[i]))
    bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1])
    return obj_from_bm(bm, name)


def sphere(r, c, name="sph"):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=72, v_segments=36, radius=r)
    bmesh.ops.translate(bm, vec=c, verts=bm.verts)
    return obj_from_bm(bm, name)


def cone_y(apex_y, half_deg, length, name="cone"):
    R = length * math.tan(math.radians(half_deg))
    pts = [(0, apex_y - 0.01, 0)] + [P(R, apex_y + length, 360 * k / 72) for k in range(72)]
    return hull(pts, name)


def fold_pose(off):
    """Leg pose (from the ball centre) tipped `off` deg from the plate normal toward -x (the portrait
    leg plane), flat side toward the monitor."""
    return T((0, BALL_Y, 0)) @ ROT_Y(90) @ ROT_X(90 - off)


def fold_notch(width, length=45):
    """Volume swept by a neck of `width` between the normal cone (MAX_OFF) and the fold angle."""
    pts = []
    for off in (MAX_OFF - 5, FOLD_OFF + 1):
        m = fold_pose(off)
        for zz in (0, -length):
            pts += [m @ Vector((width / 2 * math.cos(2 * math.pi * k / 32), width / 2 * math.sin(2 * math.pi * k / 32), zz))
                    for k in range(32)]
    return hull([tuple(p) for p in pts], "notch")


def make_plate():
    """VESA X plate + square hub: front half of the socket and a boss with 3 ramped bayonet lugs."""
    body = rbox(HUB_W, HUB_W, HUB_TOP, HUB_R, (0, 0, HUB_TOP / 2), name="plate")
    xform(body, ROT_X(-90))                                          # extrusion axis z -> y
    R = 50 * math.sqrt(2)
    for ang in (45, -45):
        u = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        pts = [(e * R * u[0] + ARM_W / 2 * math.cos(2 * math.pi * k / 32), yy,
                e * R * u[1] + ARM_W / 2 * math.sin(2 * math.pi * k / 32))
               for e in (-1, 1) for k in range(32) for yy in (0, ARM_T)]
        union(body, hull(pts, "arm"))
    union(body, cyl(2 * BOSS_R, BOSS_TOP - HUB_TOP + 0.5, (0, (HUB_TOP - 0.5 + BOSS_TOP) / 2, 0), "y"))
    for k in range(LUGS):
        a0 = 360 * k / LUGS + LUG_PHASE
        union(body, sector(BOSS_R - 0.5, LUG_R, a0, a0 + LUG_W,             # front face: 45 deg cone, prints
                           lambda d, a0=a0: (helix(d - a0) - 0.5, helix(d - a0) + CONE),   # without support
                           lambda d: BOSS_TOP - 0.3))
    union(body, box2(BALL_R + 0.6, KEY_X1, BOSS_TOP - 0.5, RING_Y + KEY_H, -KEY_W / 2, KEY_W / 2, "key"))  # ring key at +x
    for s in (37.5, 50):
        for i in (-1, 1):
            for j in (-1, 1):
                cut(body, cyl(4.5, 30, (i * s, 0, j * s), "y"))
                cut(body, cyl(8.5, 4, (i * s, ARM_T, j * s), "y"))   # M4 head counterbore 2 mm (back)
    cut(body, sphere(BALL_R + SOCK_CLR, (0, BALL_Y, 0)))            # front socket
    cut(body, fold_notch(FOLD_NOTCH_W))                              # fold notch for the neck
    return heal(body)


def ring_cone(off, r0, depth=0.0, name="rc"):
    """Solid under the 45 deg cone y = RING_Y + off + (RING_R - r), r <= r0 (the ring's outside / the
    cap's ceiling), with a vertical side `depth` deep at r0."""
    yc = lambda r: RING_Y + off + RING_R - r
    pts = [P(r, yc(r), 360 * (k + 0.5) / 72) for r in (r0, 4) for k in range(72)]
    if depth: pts += [P(r0, yc(r0) - depth, 360 * (k + 0.5) / 72) for k in range(72)]
    return hull(pts, name)


def make_cap():
    """Twist-lock cap in its first-contact pose: skirt with 3 inward lugs, 45 deg ceiling that presses
    the socket ring, opening for the leg. Prints lugs down: every overhang is 45 deg."""
    cap = cyl(2 * CAP_R, CAP_BACK - CAP_FRONT, (0, (CAP_FRONT + CAP_BACK) / 2, 0), "y", name="cap")
    for sz in (-1, 1):                                               # grip wings top / bottom (clear of the slot)
        pts = [(x, y, sz * (CAP_R - 6)) for y in (CAP_FRONT, CAP_BACK) for x in (-WING_W / 2, WING_W / 2)]
        pts += [(WING_W / 2 * math.sin(2 * math.pi * k / 24), y,
                 sz * (CAP_R + WING_L - WING_W / 2) + WING_W / 2 * math.cos(2 * math.pi * k / 24))
                for k in range(24) for y in (CAP_FRONT, CAP_BACK)]
        union(cap, hull(pts, "wing"))
    y_bore = RING_Y + RING_GAP + RING_R - SKIRT_IN + 0.3               # just into the ceiling cone
    cut(cap, cyl(2 * SKIRT_IN, 2 * (y_bore - CAP_FRONT), (0, CAP_FRONT, 0), "y", seg=90))   # skirt bore
    cut(cap, ring_cone(RING_GAP, SKIRT_IN))                                    # 45 deg ceiling over the ring
    for k in range(LUGS):
        a0 = 360 * k / LUGS + LUG_PHASE + CAP_LUG_A0
        r1 = SKIRT_IN + 0.5
        union(cap, sector(CAP_LUG_IN, r1, a0, a0 + LUG_W, lambda d: CAP_FRONT - 1,
                          lambda d, a0=a0: (helix(d - a0 + CAP_LUG_A0) + CAP_LUG_IN - BOSS_R,
                                            helix(d - a0 + CAP_LUG_A0) + r1 - BOSS_R)))
    cut(cap, box2(-60, 60, CAP_FRONT - 5, CAP_FRONT, -60, 60))         # lugs flush with the front face
    cut(cap, cone_y(BALL_Y, OPEN, CAP_BACK - BALL_Y + 5))            # leg opening
    cut(cap, xform(fold_notch(CAP_NOTCH_W), ROT_Y(-SLOT_MID)))       # slot, lines up around SLOT_MID
    return heal(cap)


def make_ring():
    """Socket ring (back half of the socket): flat bottom on the ball's equator, 45 deg cone outside,
    split at -x for the folded leg, notch over the boss key. Prints flat side down."""
    ring = ring_cone(0, RING_R, name="ring")                          # flat bottom at RING_Y
    cut(ring, sphere(BALL_R + SOCK_CLR, (0, BALL_Y, 0)))
    cut(ring, cone_y(BALL_Y, OPEN, 30))                              # leg opening
    cut(ring, fold_notch(FOLD_NOTCH_W + 1))                          # split: the folded leg passes here
    cut(ring, box2(BALL_R - 1, KEY_X1 + 0.5, RING_Y - 1, RING_Y + KEY_H + 0.6,
                   -KEY_W / 2 - 0.3, KEY_W / 2 + 0.3))               # key slot (5 mm bridge)
    return heal(ring)


def make_leg():
    """Leg frame: ball centre at origin, leg runs along -z, rounded end touches the desk."""
    w, t = LEG_W, LEG_T
    fz = -(LEG_L - FOOT_R)
    leg = sphere(BALL_R, (0, 0, 0), "leg")
    union(leg, cyl(NECK_D, NECK_L, (0, 0, -NECK_L / 2), "z"))
    zb = -math.sqrt(BALL_R ** 2 - NECK_FLAT ** 2)                    # neck underside when printed: flat at 45 deg
    cut(leg, box2(-w, -NECK_FLAT, -w, w, -NECK_L, zb))               # tangent -> a clean 14 mm bridge
    pts = [(NECK_D / 2 * math.cos(2 * math.pi * k / 32), NECK_D / 2 * math.sin(2 * math.pi * k / 32), -NECK_L)
           for k in range(32)]
    tl = (w - NECK_D) / 2                                            # 45 deg taper: prints without support
    pts += [(x, y, -NECK_L - tl) for x in (-w / 2, w / 2) for y in (-t / 2, t / 2)]
    union(leg, hull(pts, "taper"))
    union(leg, box2(-w / 2, w / 2, -t / 2, t / 2, fz, -NECK_L - tl))
    union(leg, cyl(t, w - 0.01, (0, 0, fz), "x"))
    hw = w / 2 - 4.5                                                 # lightening: diamond windows, their tops are
    z = -(NECK_L + 20 + hw)                                          # 45 deg when printed on the side
    while z - hw > -(LEG_L - 32):
        cut(leg, hull([(0, y, z + hw) for y in (-t, t)] + [(0, y, z - hw) for y in (-t, t)] +
                      [(x, y, z) for x in (-hw, hw) for y in (-t, t)], "win"))
        z -= 2 * hw + DIAMOND_WEB
    cut(leg, box2(-BALL_R - 5, -w / 2, -BALL_R - 5, BALL_R + 5, -BALL_R - 5, BALL_R + 5))  # ball flat = the bar's side:
    return heal(leg)                                                 # leg prints on that side with no support


def make_boot():
    """TPU boot pushed over the leg's rounded end (stretch fit, no glue): grips the desk. Leg frame."""
    w, t, b = LEG_W, LEG_T, BOOT_T
    fz = -(LEG_L - FOOT_R)
    top = fz + BOOT_H - t / 2
    boot = box2(-w / 2 - b, w / 2 + b, -t / 2 - b, t / 2 + b, fz, top, "boot")
    union(boot, cyl(t + 2 * b, w + 2 * b, (0, 0, fz), "x"))
    k = FOOT_R + BOOT_KEEL                                           # T bar across the leg: round bar with a
    c = math.sqrt(2) * FOOT_R - k                                    # 45 deg keel down to a flat (teardrop):
    pts = [(sx * FOOT_W / 2, FOOT_R * math.cos(q), fz + FOOT_R * math.sin(q))   # prints keel down, no overhang
           for sx in (-1, 1) for q in [2 * math.pi * j / 48 for j in range(48)]]
    pts += [(sx * FOOT_W / 2, sy * c, fz - k) for sx in (-1, 1) for sy in (-1, 1)]
    union(boot, hull(pts, "tbar"))
    g = BOOT_FIT
    cut(boot, box2(-w / 2 + g, w / 2 - g, -t / 2 + g, t / 2 - g, fz, top + 1))
    cut(boot, cyl(t - 2 * g, w - 2 * g, (0, 0, fz), "x"))
    return heal(boot)


def make_foot():
    """Analysis-only stand-in for the T foot's desk contact, not exported."""
    return cyl(2 * FOOT_R, FOOT_W - 2 * FOOT_R, (0, 0, 0), "x", name="foot")


# ---------------- assembly ----------------
def tilt_for(alpha, d):
    """Monitor tilt from vertical when the leg is at `alpha` (deg from the monitor plane)."""
    a, r = math.radians(alpha), FOOT_R
    u = d - (LEG_L - r) * math.cos(a)
    n = BALL_Y + (LEG_L - r) * math.sin(a)
    R, phi = math.hypot(u, n), math.atan2(n, u)
    return math.degrees(math.acos(r / R) - phi)          # u cos(th) - n sin(th) = r


def place(parts, alpha, orient):
    w, hgt = MONITORS[orient]
    d = hgt / 2
    th = tilt_for(alpha, d)
    W = BACK(th)
    mount = W @ T((0, 0, d))
    if orient == "portrait": mount = mount @ ROT_Y(-90)            # monitor turned: plate -x points down
    axis = W @ T((0, 0, d)) @ T((0, BALL_Y, 0))
    global LAST_AXIS; LAST_AXIS = axis @ Vector((0, 0, 0))
    out = {
        "monitor": xform(box2(-w / 2, w / 2, -MON_T, 0, 0, hgt), W),
        "plate": dup(parts["plate"], mount),
        "cap": dup(parts["cap"], mount),
        "ring": dup(parts["ring"], mount),
        "leg": dup(parts["leg"], axis @ ROT_X(alpha)),
        "boot": dup(parts["boot"], axis @ ROT_X(alpha)),
        "foot": dup(parts["foot"], axis @ ROT_X(alpha) @ T((0, 0, -(LEG_L - FOOT_R)))),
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
            lim = SLOT_USE if orient == "portrait" and alpha < 90 else MAX_OFF    # portrait: leg may sit in the slot
            if abs(90 - alpha) > lim or not (THETA_OK[0] <= th <= THETA_OK[1]):
                clear(mv.values()); continue
            hits = {k: round(overlap(mv["leg"], mv[k]), 1) for k in ("plate", "cap", "ring", "monitor")}
            if max(hits.values()) > 1.0:
                print(f"{orient:9s} leg {alpha:3d} deg -> blocked {hits}")
                clear(mv.values()); continue
            foot = min(v.co.z for v in mv["foot"].data.vertices)
            mon_low = min(v.co.z for v in mv["monitor"].data.vertices)
            items = [(MON_KG, mass_props(mv["monitor"])[1])]
            for k in ("plate", "cap", "ring", "leg", "boot"):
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

    worst = max(g[3] for g in good)
    # ball between two sockets: every contact point slides at lever BALL_R, and each socket carries
    # at least the axial preload F -> hold >= 2 MU F R. Cap torque = lug friction + helix lead + the
    # cap's ceiling sliding on the (keyed) ring; both are 45 deg cones: normal force = F * sqrt(2).
    r_lug = (CAP_LUG_IN + LUG_R) / 2 / 1000
    r_ring = (SKIRT_IN + BALL_R + 3) / 2 / 1000
    per_N = r_lug * (MU_LUG * math.sqrt(2) + PITCH / (r_lug * 1000)) + MU * math.sqrt(2) * r_ring
    F = CAP_NM / per_N
    hold = 2 * MU * F * BALL_R / 1000
    print(f"ball clamp: {CAP_NM} N*m on the cap -> preload {F:.0f} N -> holds {hold:.2f} N*m, "
          f"worst need {worst:.2f} N*m (margin x{hold / worst:.1f}); helix lead angle "
          f"{math.degrees(math.atan(PITCH / (r_lug * 1000))):.1f} deg vs friction angle "
          f"{math.degrees(math.atan(MU_LUG)):.1f} deg (self-locking)")
    for o in MONITORS:
        ths = [g[2] for g in good if g[0] == o]
        print(f"{o}: tilt {min(ths):.1f}..{max(ths):.1f} deg" if ths else f"{o}: leg too short, not usable")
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
    cols = {"monitor": (0.08, 0.08, 0.08, 1), "plate": (0.95, 0.55, 0.15, 1), "cap": (0.25, 0.7, 0.4, 1),
            "ring": (0.9, 0.85, 0.3, 1),
            "leg": (0.2, 0.45, 0.8, 1), "boot": (0.8, 0.25, 0.2, 1), "foot": (0.2, 0.45, 0.8, 1)}
    for fname, alpha, orient, loc, target, ortho in shots:
        _, mv = place(parts, alpha, orient)
        for k, o in mv.items(): o.color = cols[k]
        mv["foot"].hide_render = True
        cam_d.type = "ORTHO" if ortho else "PERSP"
        if ortho: cam_d.ortho_scale = ortho
        cam.location = loc
        cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(OUT, fname)
        bpy.ops.render.render(write_still=True)
        clear(mv.values())


def render_exploded(parts):
    """Plate, leg and cap pulled apart along the joint axis; the cap is threaded onto the leg's neck
    (it goes on from the foot end: the ball is bigger than its opening, the 20x10 bar is not)."""
    sc = bpy.context.scene
    objs = [dup(parts["plate"], Matrix.Identity(4)),
            dup(parts["ring"], T((0, 30, 0))),
            dup(parts["cap"], T((0, 75 + 12, 0)) @ ROT_Y(NOMINAL)),
            dup(parts["leg"], T((0, BALL_Y + 75, 0)) @ ROT_X(90))]
    for o, c in zip(objs, ((0.95, 0.55, 0.15, 1), (0.9, 0.85, 0.3, 1), (0.25, 0.7, 0.4, 1), (0.2, 0.45, 0.8, 1))):
        o.color = c; o.hide_render = False
    cam = sc.camera; cam.data.type = "PERSP"
    cam.location = (260, 150, 110)
    cam.rotation_euler = (Vector((0, 70, 0)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(OUT, "preview_parts.png")
    bpy.ops.render.render(write_still=True)
    clear(objs)


def render_folded(parts):
    """Monitor lying face down, leg folded toward the short edge, seen straight down (shows it stays inside)."""
    sc = bpy.context.scene
    w, hgt = MONITORS["landscape"]
    W = T((0, 0, MON_T)) @ ROT_X(90)                                 # mount frame -> monitor face down on the desk
    objs = [xform(box2(-w / 2, w / 2, -MON_T, 0, -hgt / 2, hgt / 2), W),
            dup(parts["plate"], W), dup(parts["cap"], W), dup(parts["ring"], W),
            dup(parts["leg"], W @ fold_pose(FOLD_OFF)), dup(parts["boot"], W @ fold_pose(FOLD_OFF))]
    for o, c in zip(objs, ((0.08, 0.08, 0.08, 1), (0.95, 0.55, 0.15, 1), (0.25, 0.7, 0.4, 1), (0.9, 0.85, 0.3, 1),
                           (0.2, 0.45, 0.8, 1), (0.8, 0.25, 0.2, 1))):
        o.color = c; o.hide_render = False
    for o in sc.objects:
        if o.name.startswith("desk"): o.hide_render = False
    cam = sc.camera; cam.data.type = "ORTHO"; cam.data.ortho_scale = 400   # straight down: shows the outline
    cam.location = (0, 0, 300)
    cam.rotation_euler = (0, 0, 0)
    sc.render.filepath = os.path.join(OUT, "preview_folded.png")
    bpy.ops.render.render(write_still=True)
    clear(objs)


def joint_report(parts):
    """Bayonet fit: the cap passes the boss lugs when inserted, its ceiling meets the ring at first
    contact (ring on the ball), and nothing bottoms out over the rest of the ramp."""
    plate, cap, ring, leg = parts["plate"], parts["cap"], parts["ring"], parts["leg"]
    ball = dup(leg, T((0, BALL_Y, 0)) @ ROT_X(90))
    print(f"socket: ball R{BALL_R}, centre {BALL_Y} mm behind the monitor, front skin {SKIN} mm; "
          f"opening {OPEN:.1f} deg (leg up to {MAX_OFF} deg off the plate normal, any direction); "
          f"ball held {BALL_R - BALL_R * math.sin(math.radians(OPEN)):.2f} mm past the ring's lip")
    print(f"ring: overlap ball {overlap(ring, ball):.2f} mm3, plate {overlap(ring, plate):.2f} mm3")
    full = CAP_LUG_A0                                                # deg from first contact to full lug overlap
    drop = PITCH * math.radians(full)
    e = T((0, -0.02, 0))                                             # lug faces touch: 0.02 mm loose, else the
    for name, m in (("insert", ROT_Y(NOMINAL)), ("first contact", e),            # boolean sees a sheet
                    ("end of ramp", e @ T((0, -drop, 0)) @ ROT_Y(-full))):
        c = dup(cap, m)
        print(f"cap at {name:13s}: overlap plate {overlap(c, plate):.2f} mm3, ring {overlap(c, ring):.2f} mm3, "
              f"ball {overlap(c, ball):.2f} mm3")
        clear([c])
    print(f"bayonet: {LUGS} lugs x {LUG_W} deg, gaps {360 / LUGS - LUG_W:.0f} deg; push in, turn clockwise "
          f"(seen from the back) {NOMINAL} deg to press the ring, up to {full} deg more = {drop:.1f} mm extra "
          f"travel for print tolerance; skirt gap {CAP_FRONT - HUB_TOP:.1f} mm")
    print(f"plate overlap with ball: {overlap(plate, ball):.2f} mm3")
    fl = [dup(leg, fold_pose(FOLD_OFF)), dup(parts["boot"], fold_pose(FOLD_OFF))]
    vs = [v.co for o in fl for v in o.data.vertices]
    lp = overlap(fl[0], plate) + overlap(fl[1], plate)
    lr = overlap(fl[0], ring)
    win = []
    for a in range(-20, 31, 2):                                      # cap angle from first contact (+ = looser)
        c = dup(cap, T((0, PITCH * math.radians(a), 0)) @ ROT_Y(a))
        if overlap(fl[0], c) < 1: win.append(a)
        clear([c])
    print(f"folded {FOLD_OFF} deg toward -x: leg/boot overlap plate {lp:.2f} mm3, ring {lr:.2f} mm3; cap notch "
          f"lines up from {min(win):+d} to {max(win):+d} deg around first contact (lugs stay engaged from -{full} "
          f"to +{NOMINAL - 10})" if win else f"folded: cap notch never lines up! plate {lp:.2f} ring {lr:.2f}")
    print(f"folded: reaches {max(-v.x for v in vs):.1f} mm toward the short edge (half width "
          f"{MONITORS['landscape'][0] / 2}), {max(abs(v.z) for v in vs):.0f} mm up/down, "
          f"{max(v.y for v in vs):.0f} mm behind the monitor")
    clear(fl)
    clear([ball])


def overhangs(ob):
    """Print check above the bed: down-facing area tipped more than 46 deg from vertical (overhang),
    and flat ceilings (bridges, within 5 deg of horizontal), mm2 each."""
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.normal_update()
    over = flat = 0.0
    for f in bm.faces:
        if f.calc_center_median().z < 0.05 or f.normal.z >= 0: continue
        tilt = 90 - math.degrees(math.acos(-f.normal.z))             # 90 = flat ceiling, 0 = vertical wall
        if tilt > 85: flat += f.calc_area()
        elif tilt > 46: over += f.calc_area()
    bm.free(); return over, flat


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    parts = {"plate": make_plate(), "cap": make_cap(), "ring": make_ring(), "leg": make_leg(), "boot": make_boot(),
             "foot": make_foot()}
    print("\n=== print parts ===")
    for k, name, rot in (("plate", "1_vesa_plate", ROT_X(90)), ("cap", "2_cap", ROT_X(90)),
                         ("ring", "3_socket_ring", ROT_X(90)),
                         ("leg", "4_leg", ROT_Y(-90)), ("boot", "5_foot_boot_TPU", Matrix.Identity(4))):
        b = bs.drop_to_bed(dup(parts[k], rot))                       # print pose: flat side down,
        vs = [v.co for v in b.data.vertices]                         # centred on the bed origin
        xform(b, T((-(min(v.x for v in vs) + max(v.x for v in vs)) / 2, -(min(v.y for v in vs) + max(v.y for v in vs)) / 2, 0)))
        bm = bmesh.new(); bm.from_mesh(b.data)
        bed = sum(f.calc_area() for f in bm.faces if all(v.co.z < 0.02 for v in f.verts)); bm.free()
        ov = overhangs(b)
        bs.export(b, name); clear([b])
        print(f"   bed contact {bed:.0f} mm2; above the bed: overhang past 45 deg {ov[0]:.0f} mm2, "
              f"flat bridges {ov[1]:.0f} mm2")
        print(f"   ~{mass_props(parts[k])[0] * bs.DENSITY * bs.FILL * 1000:.0f} g")
    joint_report(parts)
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
    ] + ([("preview_side_portrait.png", mid(port), "portrait", (900, 90, 190), (0, 90, 190), 800)] if port else []))
    for o in bpy.context.scene.objects:
        if o.name.startswith("desk"): o.hide_render = True
    render_exploded(parts)
    render_folded(parts)


if __name__ == "__main__":
    main()
