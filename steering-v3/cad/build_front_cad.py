# =====================================================================================
# WARNING: STILL IN THE BUILD PHASE. PLEASE DON'T BUILD FROM THIS YET.
# I haven't built or tested this steering on the real robot yet. This is my working
# design, and parts of it may change once I put it together. It also doesn't match the
# parts I ordered on 11/18 yet (Ruland collar, 15 mm standoffs, M5 x 40 screws).
# I don't recommend anyone build or use it until you've completely thought it through
# yourself, or wait for me to build it first and post how it went.
# =====================================================================================
# Cemani front steering (2 front corners + front axle), parametric CAD. Units: mm.
# Run:  ~/.local/cadenv/bin/python build_front_cad.py
# Axes: x = right, y = forward (front of robot), z = up. z = 0 is the BOTTOM face of the 2020 frame.
# Source of truth: ../steps-4ws.js (window.DIMS) and ../../docs/archive/steering-v3/viewer-4ws-ucf204.html (archived) (corner(), axle(), makeAct()).
# Edit DIMS / FRAME / CAT below and re-run: every part, the assembly, the clash report and the meshes rebuild.
import math, json, os, sys, itertools
import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp

OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(f"{OUT}/parts", exist_ok=True)

# ---------------- DIMS (copied from steps-4ws.js, 2026-11-16) ----------------
DIMS = dict(
    piv=32, inL=70,
    bolt4=[[32, 32], [-32, 32], [32, -32], [-32, -32]], sqF=86, holeR=6, ear=12, boss=14, ins=7, bossR=28, shaftR=9.525,
    colH=12.7, colFlR=19.05,   # 11/16: 3/4 in double-split CLAMP collar, 1-1/2 OD x 1/2 wide, no flange (was flanged 16 tall)
    plateT=6.35, blackT=6,
    fbpU=11.5, fslots=[[-9, -32.75], [-9, 32.75], [32, -32.75], [32, 32.75]],
    arm=[12.5, 57.3], acth=[-25, -85],   # 11/16 CHECK: arm moved FRONT + outboard so the uncut 200 mm rod gives 246 eye-to-eye (was [-17.8,-57.3])
    m5L=70, m5Lf=25,
    heimOD=22.23, heimBore=7.94, heimT=11.1, heimL=34.93, heimShank=12.7, heimBoltL=38.1, heimSpacer=8.0, rodD=7.94,
    actRet=246, actRear=12, actFront=9, actTubeR=15.25, actPin=6.35,
    brkW=38, brkD=39.6, brkPinL=40.4,
    pin=[-120, -30], stubL=110,
)
# frame layout (viewer-4ws-ucf204.html)
FRAME = dict(XR=142.5, YAX=228.6, YACT=32, YE=272.5, sideRailY0=-60.0, crossL=265.0)
# catalog / listing values used where DIMS is silent (see README "Assumed values")
CAT = dict(
    m5bL=18.0, m5bHead=(8.5, 5.0), m5bWasher=(10.0, 5.3, 1.0), sleeve=(12.0, 5.2, 12.0),  # 11/16: M5 x 30 SHCS bearing bolts, M5 washer, sleeve 12 OD x 5.2 ID x 12
    tnut=(10.0, 12.0), tnutHole=5.0,                                                 # drop-in M5 T-nut for 2020, 10 wide x 12 long
    m5Head=(8.5, 5.0), fender=(20.0, 5.3, 1.2), m5Nut=(8.0, 5.0),                     # ISO 4762 M5, listing fender washer, listing nylock
    colBolt=(5.0, 12.0, 10.0),                                                       # collar-to-plate: M5 x 12 flat head (drill + tap one hole in each collar half)
    pin=dict(d=19.05, L=63.5, headR=14.3, headT=6.35, grip=57.5, hole=4.8, cutTo=52.0),  # 3/4 x 2-1/2 clevis pin; cutTo = shank length after cutting (None = as bought)
    rodL=200.0, jam=(12.7, 4.76),                                                    # Matt's 200 mm 5/16-24 rod, 5/16-24 jam nuts 1/2 AF
    heimNut=(12.7, 8.0), heimHead=(12.7, 5.5),                                       # 5/16 nylock 1/2 AF, 5/16 hex head 1/2 AF
    actBolt=(6.35, 38.1), actNut=(11.1, 7.0), actHead=(11.1, 4.5),                    # 1/4 bolt (1-1/2 in, see README), 1/4 nylock 7/16 AF
    trEngage=15.0,                                                                   # thread engagement of the tie rod in each heim
    act=dict(tab=(20, 18, 18), gbFace=12, gbLen=22, gbLat=(-24, 58), gbZ=42, motorR=20, motorLat=37, motorEnd=144,
             tubeR=15.25, tubeEnd=216, rodR=10, eyeR=10),                            # LACT4P drawing (parts/9_...png)
    eyeDrop=11.0,                                                                    # actuator eye centre below the plate (rod is 20 dia)
)
STEER_DEG = 30.0

D = DIMS; F = FRAME
XR, YAX, YACT, YE = F["XR"], F["YAX"], F["YACT"], F["YE"]
zE = -D["ear"]; zBo = zE - D["boss"]; zI = zBo - D["ins"]; zC = zI - D["colH"]; zP = zC - D["plateT"]; zK = zP - D["blackT"]
zt = zP + D["plateT"] + D["heimSpacer"] + D["heimT"] / 2                      # tie rod / heim centre height
V = cq.Vector

COLORS = dict(rail=(0.64, 0.66, 0.68), brkt=(0.45, 0.47, 0.5), bolt=(0.33, 0.35, 0.37), zinc=(0.75, 0.77, 0.8),
              ucf=(0.12, 0.25, 0.56), insert=(0.85, 0.86, 0.88), shaft=(0.78, 0.79, 0.81), collar=(0.88, 0.55, 0.2),
              plate=(0.62, 0.72, 0.84), black=(0.11, 0.11, 0.12), env=(0.2, 0.2, 0.22), tire=(0.16, 0.16, 0.17),
              hub=(0.24, 0.43, 0.72), chrome=(0.89, 0.9, 0.92), act=(0.23, 0.24, 0.26), zerk=(0.8, 0.65, 0.2),
              nylon=(0.95, 0.95, 0.9))

# ---------------- primitive helpers (local coords) ----------------
def cylz(r, z0, z1, x=0, y=0):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(r).extrude(z1 - z0).val()

def ringz(ro, ri, z0, z1, x=0, y=0):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(ro).circle(ri).extrude(z1 - z0).val()

def boxc(sx, sy, sz, x=0, y=0, z=0):
    return cq.Solid.makeBox(sx, sy, sz, V(x - sx / 2, y - sy / 2, z - sz / 2))

def hexnut(af, d, h, z0=0):
    return cq.Workplane("XY").workplane(offset=z0).polygon(6, af / math.cos(math.pi / 6)).circle(d / 2).extrude(h).val()

def cyl_between(a, b, r):
    a, b = V(*a), V(*b); d = b - a
    return cq.Solid.makeCylinder(r, d.Length, a, d.normalized())

def capscrew(d, L, hd, hh):            # head below z=0, shank z 0..L (points up)
    return cylz(hd / 2, -hh, 0).fuse(cylz(d / 2, 0, L)).clean()

def hexbolt(d, L, af, hh):
    return cq.Workplane("XY").workplane(offset=-hh).polygon(6, af / math.cos(math.pi / 6)).extrude(hh).val().fuse(cylz(d / 2, 0, L)).clean()

def flathead(d, L, hd):                 # countersunk 90 deg; big face at z=0, cone up, shank to z=L
    hh = (hd - d) / 2
    cone = cq.Solid.makeCone(hd / 2, d / 2, hh, V(0, 0, 0), V(0, 0, 1))
    return cone.fuse(cylz(d / 2, hh - 0.01, L)).clean()

def washer(od, idd, t, z0=0):
    return ringz(od / 2, idd / 2, z0, z0 + t)

def mv(s, x=0, y=0, z=0):
    return s.translate(V(x, y, z))

def rotz(s, deg, cx=0, cy=0):
    return s.rotate(V(cx, cy, 0), V(cx, cy, 1), deg)

def mirror_x(s):
    return s.mirror("YZ")

# ---------------- 2020 B-type 6 mm slot profile (same as viewer PROF2020) ----------------
SIDE = [[-9.4, -10], [-3.1, -10], [-3.1, -8.2], [-5.6, -8.2], [-5.6, -6.6], [-2.9, -4.4], [2.9, -4.4], [5.6, -6.6], [5.6, -8.2], [3.1, -8.2], [3.1, -10], [9.4, -10]]
def prof_pts():
    pts = []
    for k in range(4):
        c, s = round(math.cos(k * math.pi / 2)), round(math.sin(k * math.pi / 2))
        for x, y in SIDE: pts.append((x * c - y * s, x * s + y * c))
    return pts
def rail2020(L):                        # along +z, centred
    w = cq.Workplane("XY").workplane(offset=-L / 2).polyline(prof_pts()).close().extrude(L)
    return w.faces(">Z").workplane().hole(4.2).val()
def rail_at(L, axis, x, y, z):
    s = rail2020(L)
    if axis == "y": s = s.rotate(V(0, 0, 0), V(1, 0, 0), 90)
    if axis == "x": s = s.rotate(V(0, 0, 0), V(0, 1, 0), 90)
    return mv(s, x, y, z)

def lbracket(legA, legB, t=3.0, w=18.0):  # corner bracket: leg A along +x (plate in XZ? no) -> local: leg1 on plane x=0 going +y, leg2 on plane y=0 going +x
    a = cq.Solid.makeBox(t, legA, w, V(0, 0, 0)); b = cq.Solid.makeBox(legB, t, w, V(0, 0, 0))
    return a.fuse(b).clean()

def tnut():                              # drop-in T-nut, trapezoid section, M6 thread hole; local: sits on slot lip at z=1.8
    w, l = CAT["tnut"]
    sec = cq.Workplane("XZ").polyline([(-w / 2, 1.8), (w / 2, 1.8), (w / 2, 3.4), (3.25, 5.2), (-3.25, 5.2), (-w / 2, 3.4)]).close().extrude(l / 2, both=True)
    return sec.val().cut(cylz(CAT["tnutHole"] / 2, 0, 6))

# ---------------- bought / made parts (local coords, pivot at origin, u = +x outward for the RIGHT side) ----------------
def ucf_housing():
    s = cq.Workplane("XY").workplane(offset=zE).rect(D["sqF"], D["sqF"]).extrude(D["ear"]).edges("|Z").fillet(8).val()
    s = s.fuse(cylz(D["bossR"], zBo, zE + 0.01)).clean()
    s = s.cut(cylz(D["shaftR"] + 5, zBo - 1, 1))
    for x, y in D["bolt4"]: s = s.cut(cylz(D["holeR"], zE - 1, 1, x, y))
    zb = zBo + D["boss"] / 2
    s = s.cut(cyl_between((0, D["bossR"] - 6, zb), (0, D["bossR"] + 1, zb), 1.6))   # zerk tapped hole
    return s

def zerk():
    zb = zBo + D["boss"] / 2
    a = cyl_between((0, D["bossR"] - 6, zb), (0, D["bossR"] + 1, zb), 1.6)
    hx = cq.Workplane("XZ", origin=(0, D["bossR"] + 1, 0)).center(0, zb).polygon(6, 8 / math.cos(math.pi / 6)).extrude(-4).val()
    b = cyl_between((0, D["bossR"] + 5, zb), (0, D["bossR"] + 9, zb), 2.2)
    ball = cq.Solid.makeSphere(2.6, V(0, D["bossR"] + 10.2, zb))
    return a.fuse(hx).fuse(b).fuse(ball).clean()

SET_ANG = [math.pi + 0.7, math.pi - 0.7]; zSet = zI + 3.5
def insert_ring():
    s = ringz(D["shaftR"] + 5, D["shaftR"], zI, 0)
    for a in SET_ANG:
        s = s.cut(cyl_between((math.cos(a) * 9, math.sin(a) * 9, zSet), (math.cos(a) * 16, math.sin(a) * 16, zSet), 3.0))
    return s
def set_screw(a):
    return cyl_between((math.cos(a) * (D["shaftR"] + 0.6), math.sin(a) * (D["shaftR"] + 0.6), zSet), (math.cos(a) * (D["shaftR"] + 5), math.sin(a) * (D["shaftR"] + 5), zSet), 3.0)

def clevis_pin():                       # head on top of the bearing inner ring (z = 0), shank down, cross hole at the grip
    P = CAT["pin"]; L = P["cutTo"] or P["L"]
    s = cylz(P["d"] / 2, -L, 0).fuse(cylz(P["headR"], 0, P["headT"])).clean()
    if not P["cutTo"] or P["cutTo"] > P["grip"] + P["hole"]:
        zc = -(P["grip"] + P["hole"] / 2)
        s = s.cut(cyl_between((-15, 0, zc), (15, 0, zc), P["hole"] / 2))
    return s

COLB = [(0, 14.3), (0, -14.3)]   # one M5 per collar half, between the clamp screws
CLAMP = dict(x=11, y0=-19, y1=-5, z=zC + 10.5)
def collar_half(sgn):                 # double-split clamp collar half (sgn +1 = +y half), 0.6 mm gap at the split
    s = ringz(D["colFlR"], D["shaftR"], zC, zI).intersect(boxc(60, 30, 40, 0, sgn * (15 + 0.6), (zC + zI) / 2))
    x, y = COLB[0 if sgn > 0 else 1]
    s = s.cut(cylz(CAT["colBolt"][0] / 2, zC - 1, zC + CAT["colBolt"][1] - D["plateT"] + 1, x, y))
    for cx_ in (13, -13):
        s = s.cut(cyl_between((cx_, -25, (zC + zI) / 2), (cx_, 25, (zC + zI) / 2), 2.5))
        s = s.cut(cyl_between((cx_, -30, (zC + zI) / 2), (cx_, -16, (zC + zI) / 2), 4.6))   # screw head counterbore
    return s
def clamp_screws():
    out = []
    for cx_ in (13, -13):
        out.append(capscrew(5, 22, 8.5, 5).rotate(V(0, 0, 0), V(1, 0, 0), -90).translate(V(cx_, -16, (zC + zI) / 2)))
    return out

OUTL = [[-42, -95], [14, -95], [56, -70], [56, 50], [30, 72], [-3, 72], [-12, 50], [-42, 50]]   # front tab carries the arm hole (11/16)
SLOT_W, SLOT_L = 8.0, 13.0
def steering_plate(right):
    s = cq.Workplane("XY").workplane(offset=zP).polyline(OUTL).close().extrude(D["plateT"]).val()
    s = s.cut(cylz(CAT["pin"]["d"] / 2 + 0.15, zP - 1, zP + 10))
    for u, v in D["fslots"]:
        s = s.cut(cq.Workplane("XY").workplane(offset=zP - 1).center(u, v).slot2D(SLOT_L, SLOT_W, 90).extrude(10).val())
    s = s.cut(cylz(8.2 / 2, zP - 1, zP + 10, *D["arm"]))
    if right: s = s.cut(cylz(6.6 / 2, zP - 1, zP + 10, *D["acth"]))
    d, L, hd = CAT["colBolt"]
    for x, y in COLB:
        s = s.cut(cylz(d / 2 + 0.25, zP - 1, zP + 10, x, y))
        s = s.cut(cq.Solid.makeCone(hd / 2 + 0.2, 0.01, hd / 2 + 0.2, V(x, y, zP - 0.01), V(0, 0, 1)))
    return s

BP = (56.0, 100.0)
def black_plate():
    s = boxc(BP[0], BP[1], D["blackT"], D["fbpU"], 0, zK + D["blackT"] / 2)
    for u, v in D["fslots"]: s = s.cut(cylz(2.75, zK - 1, zP + 1, u, v))
    return s

SM = dict(hubU=100, hubZ=66, tireR=101.6, tireW=56, upY=28, linkY=21, linkU=[-6, 52], linkZ=[26, 58], shockTop=[-16, 6], shockBot=[50, 78], knU=62)
def xz_plate(pts, t, y):              # (u, z) polygon -> plate t thick centred on y
    return cq.Workplane("XZ", origin=(0, y + t / 2, 0)).polyline(pts).close().extrude(t).val()
def shock_module_envelope():          # local: black plate bottom at z=0, centre u=0
    parts = []
    for s in (-1, 1): parts.append(xz_plate([[-24, 0], [24, 0], [24, -14], [4, -30], [4, -74], [-16, -74], [-24, -56]], 5, s * SM["upY"]))
    for lz in SM["linkZ"]:
        for s in (-1, 1):
            u0, u1 = SM["linkU"]
            parts.append(cq.Workplane("XZ", origin=(0, s * SM["linkY"] + 2, 0)).center((u0 + u1) / 2, -lz).slot2D(u1 - u0 + 11, 11, 0).extrude(4).val())
    for s in (-1, 1): parts.append(xz_plate([[44, -14], [66, -14], [66, -94], [50, -94], [44, -70]], 5, s * SM["upY"]))
    parts.append(boxc(6, 2 * SM["upY"] + 5, 80, SM["knU"] + 1, 0, -54))
    a = (SM["shockTop"][0], 0, -SM["shockTop"][1]); b = (SM["shockBot"][0], 0, -SM["shockBot"][1])
    ab = [b[i] - a[i] for i in range(3)]
    parts.append(cyl_between(tuple(a[i] + 0.15 * ab[i] for i in range(3)), tuple(a[i] + 0.9 * ab[i] for i in range(3)), 12.5))
    for (u, z) in [(SM["linkU"][0], SM["linkZ"][0]), (SM["linkU"][0], SM["linkZ"][1]), (SM["linkU"][1], SM["linkZ"][0]), (SM["linkU"][1], SM["linkZ"][1]), tuple(SM["shockTop"]), tuple(SM["shockBot"])]:
        parts.append(cyl_between((u, -SM["upY"] - 4, -z), (u, SM["upY"] + 4, -z), 2.5))
    s = parts[0]
    for p in parts[1:]: s = s.fuse(p)
    return s.clean()
def wheel_envelope():                 # local: hub centre at origin, axle along +x (outward)
    W, R = SM["tireW"], SM["tireR"]
    prof = [(-W / 2 + 1, 73), (-W / 2, 90), (-W / 2 + 3, 99), (-W / 2 + 9, R), (W / 2 - 9, R), (W / 2 - 3, 99), (W / 2, 90), (W / 2 - 1, 73)]
    tire = cq.Workplane("XY").polyline(prof).close().revolve(360, (0, 0, 0), (1, 0, 0)).val()
    hub = cq.Solid.makeCylinder(74, W - 4, V(-(W - 4) / 2, 0, 0), V(1, 0, 0))
    face = cq.Solid.makeCylinder(28, 6, V(W / 2 - 2, 0, 0), V(1, 0, 0))
    ax = cq.Solid.makeCylinder(7, W / 2 + 12, V(-(W / 2 + 12), 0, 0), V(1, 0, 0))
    return tire.fuse(hub).fuse(face).fuse(ax).clean()

def heim():                           # ball centre origin, bore along z, shank along +x
    hb = D["heimBore"]; body_t = 8.0
    head = ringz(D["heimOD"] / 2, 7.94, -body_t / 2, body_t / 2)
    ball = cq.Solid.makeSphere(7.94, V(0, 0, 0)).intersect(boxc(20, 20, D["heimT"])).cut(cylz(hb / 2, -10, 10))
    shank = cq.Solid.makeCylinder(D["heimShank"] / 2, D["heimL"] - 9.5, V(9.5, 0, 0), V(1, 0, 0))
    shank = shank.cut(cq.Solid.makeCylinder(hb / 2, 17.45 + 0.1, V(D["heimL"] - 17.45, 0, 0), V(1, 0, 0)))
    return head.fuse(ball).fuse(shank).clean()

def actuator(L):                       # rear hole at origin, axis +x, holes along z. L = hole-to-hole now
    A = CAT["act"]; parts = {}
    tl, tw, th = A["tab"]
    body = boxc(tl, tw, th, A["gbFace"] - tl / 2, 0, 0).cut(cylz(3.2, -20, 20))
    g0, g1 = A["gbFace"], A["gbFace"] + A["gbLen"]; la, lb = A["gbLat"]
    gb = cq.Solid.makeBox(g1 - g0, (A["motorLat"]) - la, A["gbZ"], V(g0, la, -A["gbZ"] / 2))
    gb = gb.fuse(cq.Solid.makeCylinder(A["gbZ"] / 2 if False else (lb - A["motorLat"]), g1 - g0, V(g0, A["motorLat"], 0), V(1, 0, 0)).intersect(boxc(200, 200, A["gbZ"], 0, 0, 0)))
    body = body.fuse(gb)
    body = body.fuse(cq.Solid.makeCylinder(A["motorR"], A["motorEnd"] - g1, V(g1, A["motorLat"], 0), V(1, 0, 0)))
    body = body.fuse(cq.Solid.makeCylinder(A["tubeR"], A["tubeEnd"] - g1, V(g1, 0, 0), V(1, 0, 0))).clean()
    rodL = (L - A["eyeR"]) - A["tubeEnd"] + 25         # rod starts 25 inside the tube
    rod = cq.Solid.makeCylinder(A["rodR"], rodL, V(A["tubeEnd"] - 25, 0, 0), V(1, 0, 0))
    eye = cylz(A["eyeR"], -A["rodR"], A["rodR"], L, 0).fuse(cq.Solid.makeBox(A["eyeR"], 2 * A["rodR"], 2 * A["rodR"], V(L - A["eyeR"], -A["rodR"], -A["rodR"])))
    rod = rod.fuse(eye).clean().cut(cylz(3.2, -20, 20, L, 0))
    return body, rod

# ---------------- assembly ----------------
PARTS = []      # dict(name, type, shape, color, grp)  grp: frame | L | R | tie | act
def add(name, ptype, shape, color, grp):
    PARTS.append(dict(name=name, type=ptype, shape=shape, color=color, grp=grp))

UNIQUE = {}     # type -> (local shape, color, qty, source, note)
def uniq(ptype, shape, color, source, note=""):
    if ptype not in UNIQUE: UNIQUE[ptype] = [shape, color, 0, source, note]
    UNIQUE[ptype][2] += 1

# frame
y0r = F["sideRailY0"]; yFront = YE + 7 + 10
for sx, nm in ((-1, "L"), (1, "R")):
    L = yFront - y0r; s = rail_at(L, "y", sx * XR, (yFront + y0r) / 2, 10)
    add(f"frame_side_rail_{nm}_front_portion", "2020_side_rail_front_portion", s, COLORS["rail"], "frame")
    uniq("2020_side_rail_front_portion", rail_at(L, "y", 0, 0, 0), COLORS["rail"], "have", f"existing frame rail, front {L:.0f} mm shown")
for y, nm in ((YE + 7, "front"), (YACT, "middle")):
    add(f"frame_{nm}_cross_rail", "2020_cross_rail_265", rail_at(F["crossL"], "x", 0, y, 10), COLORS["rail"], "frame")
    uniq("2020_cross_rail_265", rail_at(F["crossL"], "x", 0, 0, 0), COLORS["rail"], "have", "existing frame cross rail")

def corner(sx, right):
    nm = "R" if right else "L"
    cx, cy = sx * (XR - D["piv"]), YAX
    xin = sx * (XR - 2 * D["piv"])
    y0 = YAX - D["inL"]; irL = YE - 3 - y0
    add(f"{nm}_inboard_rail_2020", "2020_inboard_rail", rail_at(irL, "y", xin, (YE - 3 + y0) / 2, 10), COLORS["rail"], "frame")
    uniq("2020_inboard_rail", rail_at(irL, "y", 0, 0, 0), COLORS["rail"], "buy", f"2020 cut to {irL:.1f} mm")
    cpL = 2 * D["piv"] - 20
    add(f"{nm}_cross_piece_2020", "2020_cross_piece", rail_at(cpL, "x", sx * (XR - D["piv"]), y0 + 10, 10), COLORS["rail"], "frame")
    uniq("2020_cross_piece", rail_at(cpL, "x", 0, 0, 0), COLORS["rail"], "buy", f"2020 cut to {cpL:.0f} mm")
    lb = lbracket(18, 18)
    # corner brackets sit OUTSIDE both rails in the inside corner. lbracket legs run +y (plane x=0) and +x (plane y=0).
    both = lambda: lb.mirror("YZ").mirror("XZ"); yonly = lambda: lb.mirror("XZ")
    b1 = (both() if sx > 0 else yonly()).translate(V(xin - sx * 10, YE - 3, 1))          # inboard rail -> front cross rail
    b2 = (both() if sx > 0 else yonly()).translate(V(sx * (XR - 10), y0, 1))             # cross piece -> side rail
    b3 = (yonly() if sx > 0 else both()).translate(V(xin + sx * 10, y0, 1))              # cross piece -> inboard rail
    add(f"{nm}_L_bracket_inrail_to_front_rail", "2020_L_bracket", b1, COLORS["brkt"], "frame")
    add(f"{nm}_L_bracket_cross_to_side_rail", "2020_L_bracket", b2, COLORS["brkt"], "frame")
    add(f"{nm}_L_bracket_cross_to_inrail", "2020_L_bracket", b3, COLORS["brkt"], "frame")
    for _ in range(3): uniq("2020_L_bracket", lb, COLORS["brkt"], "buy", "20x20 corner bracket, 3 mm, simplified (no screw holes)")
    tn = tnut()
    m6 = capscrew(5, CAT["m5bL"], *CAT["m5bHead"]); wd, wi, wt = CAT["m5bWasher"]; BN = f"m5x{CAT['m5bL']:.0f}_bearing_bolt"
    for i, (x, y) in enumerate(D["bolt4"]):
        X, Y = cx + x, cy + y
        sod, sid, sl = CAT["sleeve"]; slv = ringz(sod / 2 - 0.15, sid / 2, zE, zE + sl)
        add(f"{nm}_tnut_m5_2020_{i}", "tnut_m5_2020", mv(tn, X, Y), COLORS["zinc"], "frame"); uniq("tnut_m5_2020", tn, COLORS["zinc"], "buy", "standard M5 drop-in T-nut for 2020 (simplified section)")
        add(f"{nm}_step_sleeve_12od_5p2id_{i}", "step_sleeve_12od_5p2id", mv(slv, X, Y), COLORS["chrome"], "frame")
        uniq("step_sleeve_12od_5p2id", slv, COLORS["chrome"], "buy", f"12 OD x 5.2 ID x {sl:.0f} L aluminium (10 L is safer if the ear is under 12)")
        add(f"{nm}_washer_m5_{i}", "washer_m5", mv(washer(wd, wi, wt, zE - wt), X, Y), COLORS["zinc"], "frame"); uniq("washer_m5", washer(wd, wi, wt), COLORS["zinc"], "buy", "M5 flat 10 OD")
        add(f"{nm}_{BN}_{i}", BN, mv(m6, X, Y, zE - wt), COLORS["bolt"], "frame"); uniq(BN, m6, COLORS["bolt"], "buy", "ISO 4762 socket head")
    hs = ucf_housing(); hs = hs if sx > 0 else mirror_x(hs)
    add(f"{nm}_UCF204-12_housing", "ucf204-12_housing", mv(hs, cx, cy), COLORS["ucf"], "frame"); uniq("ucf204-12_housing", ucf_housing(), COLORS["ucf"], "buy", "catalog dims, caliper on arrival")
    zk = zerk(); add(f"{nm}_UCF204_zerk", "ucf204_zerk", mv(zk, cx, cy), COLORS["zerk"], "frame"); uniq("ucf204_zerk", zk, COLORS["zerk"], "buy", "comes with bearing")
    T = f"{nm}"   # turning group
    ins = insert_ring(); ins = ins if sx > 0 else mirror_x(ins)
    add(f"{nm}_UCF204_insert_ring", "ucf204-12_insert", mv(ins, cx, cy), COLORS["insert"], T); uniq("ucf204-12_insert", insert_ring(), COLORS["insert"], "buy", "comes with bearing, 3/4 in bore")
    for k, a in enumerate(SET_ANG):
        ss = set_screw(a); ss = ss if sx > 0 else mirror_x(ss)
        add(f"{nm}_UCF204_set_screw_{k}", "ucf204_set_screw", mv(ss, cx, cy), COLORS["bolt"], T); uniq("ucf204_set_screw", set_screw(0), COLORS["bolt"], "buy", "comes with bearing")
    cp = clevis_pin(); PN = "clevis_pin_3-4x2-1-2" + ("_cut" if CAT["pin"]["cutTo"] else "")
    add(f"{nm}_{PN}", PN, mv(cp, cx, cy), COLORS["shaft"], T); uniq(PN, cp, COLORS["shaft"], "buy", f"3/4 x 2-1/2 clevis pin, grip 57.5" + (f", cut to {CAT['pin']['cutTo']} under head" if CAT["pin"]["cutTo"] else ", as bought"))
    for k, sg in enumerate((1, -1)):
        ch = collar_half(sg); ch = ch if sx > 0 else mirror_x(ch)
        add(f"{nm}_clamp_collar_3-4_half_{k}", "clamp_collar_3-4_double_split_half", mv(ch, cx, cy), COLORS["collar"], T)
        uniq("clamp_collar_3-4_double_split_half", collar_half(1), COLORS["collar"], "buy", "3/4 double-split clamp collar, 1-1/2 OD x 1/2 wide (2 halves = 1 collar); drill + tap 1 x M5 per half")
    for k, cs in enumerate(clamp_screws()):
        cs = cs if sx > 0 else mirror_x(cs)
        add(f"{nm}_collar_clamp_screw_{k}", "collar_clamp_screw_M5x22", mv(cs, cx, cy), COLORS["bolt"], T); uniq("collar_clamp_screw_M5x22", clamp_screws()[0], COLORS["bolt"], "buy", "comes with the collar")
    fh = flathead(*CAT["colBolt"][:2], CAT["colBolt"][2])
    for k, (x, y) in enumerate(COLB):
        add(f"{nm}_collar_to_plate_M5x12_flathead_{k}", "collar_to_plate_M5x12_flathead", mv(fh, cx + sx * x, cy + y, zP), COLORS["bolt"], T)
        uniq("collar_to_plate_M5x12_flathead", fh, COLORS["bolt"], "buy", "locks the plate to the collar (torque + holds the plate up); countersunk under the plate")
    pl = steering_plate(right); pl = pl if sx > 0 else mirror_x(pl)
    pn = "steering_plate_right" if right else "steering_plate_left"
    add(f"{nm}_{pn}", pn, mv(pl, cx, cy), COLORS["plate"], T); uniq(pn, pl, COLORS["plate"], "laser-cut", "1/4 in (6.35) aluminium")
    bp = black_plate(); bp = bp if sx > 0 else mirror_x(bp)
    add(f"{nm}_black_shock_plate", "black_shock_plate", mv(bp, cx, cy), COLORS["black"], T); uniq("black_shock_plate", black_plate(), COLORS["black"], "have", "56 x 100 x 6, 4 holes 41 x 65.5 (tape reading)")
    m5 = capscrew(5, D["m5Lf"], *CAT["m5Head"]); fw = washer(*CAT["fender"]); ny = hexnut(CAT["m5Nut"][0], 5, CAT["m5Nut"][1])
    for k, (u, v) in enumerate(D["fslots"]):
        X, Y = cx + sx * u, cy + v
        add(f"{nm}_screw_M5x25_{k}", "screw_M5x25_SHCS", mv(m5, X, Y, zK), COLORS["bolt"], T); uniq("screw_M5x25_SHCS", m5, COLORS["bolt"], "buy", "ISO 4762")
        add(f"{nm}_fender_washer_M5_{k}", "fender_washer_M5x20", mv(fw, X, Y, zP + D["plateT"]), COLORS["zinc"], T); uniq("fender_washer_M5x20", fw, COLORS["zinc"], "have", "5.3 / 20 / 1.2")
        add(f"{nm}_nylock_M5_{k}", "nylock_M5", mv(ny, X, Y, zP + D["plateT"] + CAT["fender"][2]), COLORS["zinc"], T); uniq("nylock_M5", ny, COLORS["zinc"], "have", "8 AF x 5")
    se = shock_module_envelope(); se = se if sx > 0 else mirror_x(se)
    add(f"{nm}_shock_module_envelope", "shock_module_envelope", mv(se, cx + sx * D["fbpU"], cy, zK), COLORS["env"], T); uniq("shock_module_envelope", shock_module_envelope(), COLORS["env"], "have", "fit envelope only, not for manufacture")
    we = wheel_envelope(); we = we if sx > 0 else mirror_x(we)
    add(f"{nm}_wheel_8in_hub_motor_envelope", "wheel_8in_hub_motor_envelope", mv(we, cx + sx * (D["fbpU"] + SM["hubU"]), cy, zK - SM["hubZ"]), COLORS["tire"], T)
    uniq("wheel_8in_hub_motor_envelope", wheel_envelope(), COLORS["tire"], "have", "8 in tire, 56 wide, fit envelope only")
    # heim bolt + nut (turn with plate)
    ax, ay = cx + sx * D["arm"][0], cy + D["arm"][1]
    hbolt = hexbolt(D["heimBore"], D["heimBoltL"], *CAT["heimHead"]).rotate(V(0, 0, 0), V(1, 0, 0), 180)
    add(f"{nm}_heim_bolt_5-16x1.25", "bolt_5-16x1.5_hex", mv(hbolt, ax, ay, zt + D["heimT"] / 2), COLORS["bolt"], T); uniq("bolt_5-16x1.5_hex", hbolt, COLORS["bolt"], "buy", "5/16 x 1-1/2 (1-1/4 too short with the 8 mm spacer)")
    hsp = ringz(8.0, D["heimBore"] / 2 + 0.1, zP + D["plateT"], zP + D["plateT"] + D["heimSpacer"])
    add(f"{nm}_heim_spacer_5-16", "heim_spacer_5-16x8", mv(hsp, ax, ay), COLORS["zinc"], T); uniq("heim_spacer_5-16x8", hsp, COLORS["zinc"], "buy", "5/16 ID x 16 OD x 8 mm spacer (or washer stack): lifts the heim clear of the plate and the M5 nuts")
    hn = hexnut(CAT["heimNut"][0], D["heimBore"], CAT["heimNut"][1])
    add(f"{nm}_heim_nylock_5-16", "nylock_5-16", mv(hn, ax, ay, zP - CAT["heimNut"][1]), COLORS["zinc"], T); uniq("nylock_5-16", hn, COLORS["zinc"], "buy", "1/2 AF")
    if right:
        hx, hy = cx + D["acth"][0], cy + D["acth"][1]
        ab = hexbolt(CAT["actBolt"][0], CAT["actBolt"][1], *CAT["actHead"]).rotate(V(0, 0, 0), V(1, 0, 0), 180)
        add("R_actuator_bolt_1-4", "bolt_1-4x1.5_hex", mv(ab, hx, hy, zP + D["plateT"]), COLORS["bolt"], T); uniq("bolt_1-4x1.5_hex", ab, COLORS["bolt"], "buy", "1/4 x 1-1/2 (was 1-1/4, too short)")
        an = hexnut(CAT["actNut"][0], CAT["actBolt"][0], CAT["actNut"][1])
        add("R_actuator_nylock_1-4", "nylock_1-4", mv(an, hx, hy, zP - CAT["eyeDrop"] - CAT["act"]["rodR"] - CAT["actNut"][1]), COLORS["zinc"], T); uniq("nylock_1-4", an, COLORS["zinc"], "buy", "7/16 AF")
    return dict(p=(cx, cy), arm=(ax, ay))

CL = corner(-1, False); CR = corner(1, True)

# actuator mount (fixed)
PX, PY = D["pin"]; stubZ = -10
add("actuator_stub_2020", "2020_actuator_stub", rail_at(D["stubL"], "x", -XR + D["stubL"] / 2 - 10, PY, stubZ), COLORS["rail"], "frame")
uniq("2020_actuator_stub", rail_at(D["stubL"], "x", 0, 0, 0), COLORS["rail"], "buy", f"2020 cut to {D['stubL']} mm")
lbs = cq.Solid.makeBox(3, 18, 20, V(-XR + 10, PY - 9, 0)).fuse(cq.Solid.makeBox(20, 18, 3, V(-XR + 10, PY - 9, 0))).clean()
add("actuator_stub_L_bracket", "2020_L_bracket", lbs.translate(V(0, 0, 0)), COLORS["brkt"], "frame"); uniq("2020_L_bracket", None, None, "buy")
# the turning-pose actuator eye height: level with the rear pin
eyeZ = zP - CAT["eyeDrop"]
PIN = (PX, PY, eyeZ)
def rear_clevis():   # PLACEHOLDER: vertical-pin clevis under the stub (LA-LD's pin is parallel to its base; see README)
    base = boxc(D["brkW"], D["brkD"], 3, PX, PY, stubZ - 10 - 1.5)
    ztop = PIN[2] + CAT["act"]["tab"][2] / 2 + 0.5; zbot = PIN[2] - CAT["act"]["tab"][2] / 2 - 0.5
    web = cq.Solid.makeBox(4, 22, (stubZ - 10) - (zbot - 4), V(PX - 20, PY - 11, zbot - 4))
    ear_top = cylz(10, ztop, stubZ - 13, PX, PY).fuse(cq.Solid.makeBox(20, 20, (stubZ - 13) - ztop, V(PX - 20, PY - 10, ztop)))
    ear_bot = cylz(10, zbot - 4, zbot, PX, PY).fuse(cq.Solid.makeBox(20, 20, 4, V(PX - 20, PY - 10, zbot - 4)))
    s = base.fuse(web).fuse(ear_top).fuse(ear_bot).clean()
    return s.cut(cylz(D["actPin"] / 2, zbot - 10, stubZ, PX, PY))
add("actuator_rear_pin_bracket_PLACEHOLDER", "actuator_rear_pin_bracket_PLACEHOLDER", rear_clevis(), COLORS["brkt"], "frame")
uniq("actuator_rear_pin_bracket_PLACEHOLDER", rear_clevis().translate(V(-PX, -PY, 0)), COLORS["brkt"], "placeholder", "stands in for the LA-LD bracket, vertical pin")
pin_s = cylz(D["actPin"] / 2, PIN[2] - CAT["act"]["tab"][2] / 2 - 4.5 - 2, PIN[2] - CAT["act"]["tab"][2] / 2 - 4.5 - 2 + D["brkPinL"] + 2, PX, PY)
add("actuator_rear_pin_6.35", "pin_6.35x40", pin_s, COLORS["chrome"], "frame"); uniq("pin_6.35x40", pin_s.translate(V(-PX, -PY, 0)), COLORS["chrome"], "have", "comes with LA-LD bracket")

# ---------------- kinematics ----------------
def rot2(v, a): return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))
oL = (CL["arm"][0] - CL["p"][0], CL["arm"][1] - CL["p"][1]); oR = (CR["arm"][0] - CR["p"][0], CR["arm"][1] - CR["p"][1])
L0 = math.dist(CL["arm"], CR["arm"])
aH = (D["acth"][0], D["acth"][1])
def solve_left(aR):
    if aR == 0: return 0.0
    B = (CR["p"][0] + rot2(oR, aR)[0], CR["p"][1] + rot2(oR, aR)[1])
    g = lambda a: math.dist(B, (CL["p"][0] + rot2(oL, a)[0], CL["p"][1] + rot2(oL, a)[1])) - L0
    lo, hi = -1.2, 1.2; glo = g(lo)
    for _ in range(60):
        m = (lo + hi) / 2; gm = g(m)
        if (gm < 0) == (glo < 0): lo, glo = m, gm
        else: hi = m
    return (lo + hi) / 2

def pose(aR_deg):
    aR = math.radians(aR_deg); aL = solve_left(aR)
    out = []
    for p in PARTS:
        s = p["shape"]
        if p["grp"] == "L": s = rotz(s, math.degrees(aL), *CL["p"])
        elif p["grp"] == "R": s = rotz(s, aR_deg, *CR["p"])
        out.append(dict(p, shape=s))
    A = (CL["p"][0] + rot2(oL, aL)[0], CL["p"][1] + rot2(oL, aL)[1]); B = (CR["p"][0] + rot2(oR, aR)[0], CR["p"][1] + rot2(oR, aR)[1])
    d = ((B[0] - A[0]) / L0, (B[1] - A[1]) / L0); ang = math.degrees(math.atan2(d[1], d[0]))
    hm = heim()
    out.append(dict(name="tie_heim_CF5_left", type="heim_CF5_5-16-24_RH", shape=mv(rotz(hm, ang), A[0], A[1], zt), color=COLORS["chrome"], grp="tie"))
    out.append(dict(name="tie_heim_CF5_right", type="heim_CF5_5-16-24_RH", shape=mv(rotz(hm, ang + 180), B[0], B[1], zt), color=COLORS["chrome"], grp="tie"))
    eng = (2 * D["heimL"] + CAT["rodL"] - L0) / 2; e = D["heimL"] - eng
    a3 = (A[0] + d[0] * e, A[1] + d[1] * e, zt); b3 = (B[0] - d[0] * e, B[1] - d[1] * e, zt)
    out.append(dict(name="tie_rod_5-16-24", type="tie_rod_5-16-24", shape=cyl_between(a3, b3, D["rodD"] / 2), color=COLORS["chrome"], grp="tie"))
    jn = hexnut(CAT["jam"][0], D["rodD"], CAT["jam"][1]).rotate(V(0, 0, 0), V(0, 1, 0), 90)   # axis along +x, from x=0..t
    for nmj, P0, sgn in (("left", A, 1), ("right", B, -1)):
        x0 = D["heimL"] + 0.3
        j = jn if sgn > 0 else jn.mirror("YZ")
        out.append(dict(name=f"tie_jam_nut_{nmj}", type="jam_nut_5-16-24", shape=mv(rotz(mv(j, sgn * x0 if sgn > 0 else -x0), ang), P0[0], P0[1], zt), color=COLORS["zinc"], grp="tie"))
    H = (CR["p"][0] + rot2(aH, aR)[0], CR["p"][1] + rot2(aH, aR)[1], eyeZ)
    Lact = math.dist(PIN, H); hd = math.degrees(math.atan2(H[1] - PIN[1], H[0] - PIN[0]))
    body, rod = actuator(Lact)
    sgn = 1  # motor on the left of the actuator axis (looking from pin to plate) = toward front-left
    out.append(dict(name="actuator_LACT4P_body", type="actuator_LACT4P_body", shape=mv(rotz(body, hd), *PIN), color=COLORS["act"], grp="act"))
    out.append(dict(name="actuator_LACT4P_rod", type="actuator_LACT4P_rod", shape=mv(rotz(rod, hd), *PIN), color=COLORS["chrome"], grp="act"))
    return out, dict(aR=aR_deg, aL=math.degrees(aL), stroke=Lact, tieL=L0, engage=eng)

# ---------------- checks ----------------
def vol(s):
    pr = GProp_GProps(); BRepGProp.VolumeProperties_s(s.wrapped, pr); return pr.Mass()
def common_vol(a, b):
    op = BRepAlgoAPI_Common(a.wrapped, b.wrapped); op.Build()
    return vol(cq.Shape.cast(op.Shape())) if op.IsDone() else -1
def mindist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped); d.Perform(); return d.Value()
def bb_overlap(a, b, pad=0.0):
    A, B = a.BoundingBox(), b.BoundingBox()
    return not (A.xmax + pad < B.xmin or B.xmax + pad < A.xmin or A.ymax + pad < B.ymin or B.ymax + pad < A.ymin or A.zmax + pad < B.zmin or B.zmax + pad < A.zmin)

def check(parts, tag):
    clashes = []
    for a, b in itertools.combinations(parts, 2):
        if not bb_overlap(a["shape"], b["shape"]): continue
        v = common_vol(a["shape"], b["shape"])
        if v > 0.5: clashes.append((a["name"], b["name"], round(v, 1)))
    return clashes

def group(parts, pred): return [p for p in parts if pred(p["name"])]
def clearance(parts, A, B):
    best = (1e9, None, None)
    for a in A:
        for b in B:
            if not bb_overlap(a["shape"], b["shape"], pad=best[0]): continue
            d = mindist(a["shape"], b["shape"])
            if d < best[0]: best = (d, a["name"], b["name"])
    return best

# ---------------- export ----------------
def to_assy(parts, name):
    assy = cq.Assembly(name=name)
    for p in parts: assy.add(p["shape"], name=p["name"], color=cq.Color(*p["color"]))
    return assy

def export_meshes(parts, glb, stl=None, explode=None):
    import trimesh, numpy as np
    sc = trimesh.Scene(); allm = []
    for p in parts:
        vs, fs = p["shape"].tessellate(0.15, 0.3)
        m = trimesh.Trimesh(np.array([v.toTuple() for v in vs]), np.array(fs), process=False)
        if explode and p["name"] in explode: m.apply_translation(explode[p["name"]])
        c = [int(255 * x) for x in p["color"]] + [255]
        m.visual = trimesh.visual.ColorVisuals(m, face_colors=np.tile(c, (len(fs), 1)))
        m.metadata["name"] = p["name"]
        sc.add_geometry(m, node_name=p["name"], geom_name=p["name"]); allm.append(m)
    sc.export(glb)
    if stl: trimesh.util.concatenate(allm).export(stl)

if __name__ == "__main__":
    report = {}
    straight, k0 = pose(0)
    # intended contacts that are threaded / pressed (volume overlap expected)
    INTENDED = [("_zerk", "_housing"), ("shock_module_envelope", "wheel_8in"), ("actuator_LACT4P_body", "actuator_LACT4P_rod")]
    def filt(cl):
        return [c for c in cl if not any((x in c[0] and y in c[1]) or (x in c[1] and y in c[0]) for x, y in INTENDED)]
    print("checking straight-ahead ...", flush=True)
    report["straight"] = dict(kin=k0, clashes=filt(check(straight, "0")))
    for a in (STEER_DEG, -STEER_DEG):
        pp, kk = pose(a); print(f"checking {a:+.0f} ...", flush=True)
        report[f"{a:+.0f}"] = dict(kin=kk, clashes=filt(check(pp, str(a))))
        frame = group(pp, lambda n: n.startswith("frame") or "inboard_rail" in n or "cross_piece" in n or "L_bracket" in n or "UCF204-12_housing" in n or "bearing_bolt" in n or "stub" in n or "rear_pin" in n)
        tires = group(pp, lambda n: "wheel" in n); act = group(pp, lambda n: n.startswith("actuator_LACT4P"))
        turning_R = group(pp, lambda n: n.startswith("R_") and ("plate" in n or "envelope" in n or "nylock" in n or "heim" in n or "bolt" in n))
        report[f"{a:+.0f}"]["clear"] = dict(tire_vs_frame=clearance(pp, tires, frame), tire_vs_actuator=clearance(pp, tires, act),
                                             actuator_vs_frame=clearance(pp, act, frame + group(pp, lambda n: n.startswith("L_") or n.startswith("tie_"))),
                                             actuator_vs_right_corner=clearance(pp, act, [p for p in turning_R if "actuator" not in p["name"]]),
                                             tie_vs_everything=clearance(pp, group(pp, lambda n: n.startswith("tie_")), [p for p in pp if not p["name"].startswith("tie_") and "heim_bolt" not in p["name"]]))
    frame = group(straight, lambda n: n.startswith("frame") or "inboard_rail" in n or "cross_piece" in n or "L_bracket" in n or "UCF204-12_housing" in n or "bearing_bolt" in n or "stub" in n or "rear_pin" in n)
    report["straight"]["clear"] = dict(tire_vs_frame=clearance(straight, group(straight, lambda n: "wheel" in n), frame),
                                       tire_vs_actuator=clearance(straight, group(straight, lambda n: "wheel" in n), group(straight, lambda n: n.startswith("actuator_LACT4P"))))
    json.dump(report, open(f"{OUT}/clash_report.json", "w"), indent=1, default=str)
    print(json.dumps(report, indent=1, default=str))

    # STEP: full assembly + one per unique part
    assy = to_assy(straight, "cemani_front_steering")
    from cadquery.occ_impl.exporters.assembly import exportAssembly
    exportAssembly(assy, f"{OUT}/front_steering_assembly.step")
    # add actuator/tie pieces to the unique list
    for p in straight:
        if p["grp"] in ("tie", "act"): uniq(p["type"], None, p["color"], "have" if "heim" in p["type"] or "actuator" in p["type"] or "tie_rod" in p["type"] else "buy")
    UNIQUE["heim_CF5_5-16-24_RH"][0] = heim(); UNIQUE["heim_CF5_5-16-24_RH"][4] = "CF5 5/16 bore, 5/16-24 RH female"
    UNIQUE["tie_rod_5-16-24"][0] = cyl_between((0, 0, 0), (CAT["rodL"], 0, 0), D["rodD"] / 2)
    UNIQUE["tie_rod_5-16-24"][4] = f"Matt's 200 mm rod, uncut: {k0['tieL']:.1f} eye to eye, {k0['engage']:.1f} mm into each heim"
    UNIQUE["jam_nut_5-16-24"][0] = hexnut(CAT["jam"][0], D["rodD"], CAT["jam"][1]); UNIQUE["jam_nut_5-16-24"][4] = "come with the heims"
    b, r = actuator(k0["stroke"]); UNIQUE["actuator_LACT4P_body"][0] = b; UNIQUE["actuator_LACT4P_rod"][0] = r
    UNIQUE["actuator_LACT4P_body"][4] = "Glideforce LACT4P-12V-10, simplified from the drawing"; UNIQUE["actuator_LACT4P_rod"][4] = f"shown at {k0['stroke']:.1f} mm pin to pin"
    for t, (s, c, q, src, note) in UNIQUE.items():
        if s is None: continue
        cq.exporters.export(cq.Workplane().add(s), f"{OUT}/parts/{t}.step")
    # DXF outlines of the two plates
    for right in (False, True):
        pl = steering_plate(right); pl = pl if right else mirror_x(pl)
        cq.exporters.export(cq.Workplane().add(pl).section(zP + 1), f"{OUT}/parts/steering_plate_{'right' if right else 'left'}.dxf")
    json.dump({t: dict(qty=q, source=src, note=note) for t, (s, c, q, src, note) in UNIQUE.items()}, open(f"{OUT}/parts_list.json", "w"), indent=1)
    # meshes
    export_meshes(straight, f"{OUT}/front_steering_assembly.glb", f"{OUT}/front_steering_assembly.stl")
    # exploded right corner (stack order along z)
    EXP = [("R_tnut", 60), ("R_step_sleeve", -30), ("R_washer_m5", -55), ("R_m5x", -85), ("R_UCF204-12_housing", -30), ("R_UCF204_zerk", -30),
           ("R_UCF204_insert", -70), ("R_UCF204_set", -70), ("R_clevis", 60), ("R_clamp_collar_3-4_half_0", -110), ("R_clamp_collar_3-4_half_1", -125), ("R_collar_clamp", -118), ("R_steering_plate", -175), ("R_collar_to_plate", -215),
           ("R_black", -245), ("R_screw_M5", -290), ("R_fender", -140), ("R_nylock_M5", -115), ("R_shock", -245), ("R_wheel", -245),
           ("R_heim_bolt", -110), ("R_heim_spacer", -60), ("R_heim_nylock", -200), ("R_actuator_bolt", -95), ("R_actuator_nylock", -215), ("tie_heim_CF5_right", -145)]
    keep = [p for p in straight if (p["name"].startswith("R_") or p["name"] == "tie_heim_CF5_right")]
    ex = {}
    for p in keep:
        for k, dz in EXP:
            if p["name"].startswith(k): ex[p["name"]] = (0, 0, dz); break
    export_meshes(keep, f"{OUT}/corner_right_exploded.glb", explode=ex)
    import base64
    pl = json.load(open(f"{OUT}/parts_list.json"))
    with open(f"{OUT}/viewer_data.js", "w") as f:
        cols = {p["name"]: "#%02x%02x%02x" % tuple(int(255 * c) for c in p["color"]) for p in straight}
        types = {p["name"]: p["type"] for p in straight}
        f.write("window.CAD={types:" + json.dumps(types) + ",colors:" + json.dumps(cols) + ",parts:" + json.dumps(pl) + ",kin:" + json.dumps({k: v["kin"] for k, v in report.items()}) + ",")
        for key, fn in (("assy", "front_steering_assembly.glb"), ("expl", "corner_right_exploded.glb")):
            f.write(key + ':"' + base64.b64encode(open(f"{OUT}/{fn}", "rb").read()).decode() + '",')
        f.write("};\n")
    print("done")
