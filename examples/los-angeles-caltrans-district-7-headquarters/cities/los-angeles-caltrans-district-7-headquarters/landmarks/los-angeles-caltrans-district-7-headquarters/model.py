"""Caltrans District 7 Headquarters, 100 South Main Street, Los Angeles.

Morphosis, 2004. Local +X runs along the slab toward 2nd Street, +Y toward
Los Angeles Street, so the plaza and Main Street lie on the negative Y side.
Z is measured from the Main Street sidewalk. Outlines, roof folds and heights
follow the 2023 federal lidar. Facade rhythm is an original approximation.
"""
from math import hypot

from art import (clear_glass, convex_parts, edges, glass, leaf, lit, metal, warm)

PLACE = dict(
    name="Caltrans District 7 Headquarters",
    at=[-118.243244518, 34.051220372],
    angle=-127.805,
    group="attraction",
    view=[2, -10, 24, 18.05, 58, 172],
    anchor=[0, 0, 63],
    detail=90,
    replace=[[[-55, -21.7], [-10.2, -21.7], [-10.2, -65], [57.5, -65], [57.5, 21.6],
              [56, 21.6], [56, 38.7], [-55, 27.9]],
             [-63, -21.7, -55, 21.6]],
    lot=dict(ground=[[-64.2, -67.5], [74.6, -67.5], [74.6, 40], [56, 40], [-55, 29.2], [-64.2, 28.3]],
             surface="plaza"),
)

SKIN = metal("a4abae")            # perforated aluminium screen
SKINS = [metal("9aa2a5"), metal("adb4b6"), metal("a0a6a7")]
SEAM = metal("899194")
HOOD = metal("b7bcba")
SOLID = metal("b2b5b4")           # unperforated end panels
DARK = metal("4b5257")            # podium metal
BAND = glass("353e43")
SLIT = "2a3034"
STEEL = metal("878f92")
FRAME = metal("c9cdcb")
CONCRETE = "b5aea2"
BOARD = "a49d91"
PAVING = "c1bbb0"
STEP = "aaa499"
DECK = "c8c5bd"
UNIT = metal("d0d2cf")
DUCT = metal("b9bebd")
TEAL = glass("4f7276")
CELL = metal("454c52")            # photovoltaic fins
MESH = clear_glass("aeb8ba")
IVY = leaf("55703b")
ROOM = warm("5d7a7b")
SOFT = warm("9aa2a5")             # rooms glowing through the screen
BAR = lit("cdece2")

W, E = -21.7, 21.6                # long walls of the slab
N, S = -63.0, 56.6                # its glass north end and shaded south end
FOOT = -55.0                      # podium, set back below the glass
LIFT, ROOF = 19.9, 56.0
BRIM = 23.45                      # glass end starts above the light bar
RISE = (ROOF-LIFT)/9
PLAZA = 1.0


def extrude(m, u0, u1, ring, tint, other=None, ends=True):
    """Counterclockwise (v, z) outline carried along +X, optionally tapering."""
    far = other or ring
    for (a, b), (c, d) in zip(edges(ring), edges(far)):
        m.quad((u0, *a), (u0, *b), (u1, *d), (u1, *c), tint)
    if ends:
        for u, shape, flip in ((u0, ring, True), (u1, far, False)):
            for part in convex_parts(list(shape)):
                for i in range(1, len(part)-1):
                    p, q, r = part[0], part[i], part[i+1]
                    if flip:
                        q, r = r, q
                    m.tri((u, *p), (u, *q), (u, *r), tint)


def plate(m, u0, u1, line, tint, t=.35):
    """A folded sheet. The line gives its upper surface with v increasing."""
    under = []
    for i, (v, z) in enumerate(line):
        a, b = line[max(0, i-1)], line[min(len(line)-1, i+1)]
        dv, dz = b[0]-a[0], b[1]-a[1]
        n = hypot(dv, dz)
        under.append((v+t*dz/n, z-t*dv/n))
    extrude(m, u0, u1, under+list(line)[::-1], tint)


def beam(m, a, b, w, tint):
    m.beam(a, b, w/2, tint, 4)


def block(m, u0, v0, z0, u1, v1, z1, tint, top=None, bottom=False):
    m.box((u0+u1)/2, (v0+v1)/2, z0, u1-u0, v1-v0, z1-z0, tint, top=top, bottom=bottom)


def ground(m):
    # Raised plaza with steps on Main Street, then the walled south terrace.
    m.prism([(-57.6, -60.2), (-10.2, -60.2), (-10.2, W), (-57.6, W)], 0, PLAZA, CONCRETE, PAVING)
    for i in range(2):
        block(m, -57.6, -61.4+i*.6, 0, -10.2, -60.2, (i+1)*PLAZA/3, STEP)
    block(m, 56, -66, 0, 73, 39, PLAZA, CONCRETE, PAVING)
    block(m, 73, -66.2, 0, 74.3, 39.4, 3.7, IVY, BOARD)
    block(m, 58.6, -66.2, 0, 73, -65.2, 3.4, IVY, BOARD)
    block(m, 56, 38.5, 0, 73, 39.4, 3.4, BOARD)
    # Court behind the open steel frame, ramping up to its Main Street wall.
    extrude(m, -10.2, 9.7, [(-63.8, 0), (-22, 0), (-22, 1), (-38, 1), (-63.8, 4.3)], BOARD)
    if m.detail:
        block(m, 1.4, -63.95, 0, 7.6, -63.8, 3.1, SLIT)
        for v in (-34, -46):
            block(m, -47, v, PLAZA, -41, v+.7, PLAZA+.5, BOARD)
        for u in range(-52, -12, 8):
            block(m, u, -59.6, PLAZA+.02, u+.12, -30, PLAZA+.05, STEP)
    for u, v, h in ((-45, -29, 4.2), (-23, -33, 5), (-35.7, -39.4, 4.4), (-46, -41.4, 4.6),
                    (-27.5, -41, 4.8), (-37.6, -44, 4.2)):
        m.tree(u, v, PLAZA, h)


def screen(m, face, sign):
    """One of the two long screens: seams, scoops, slits and scattered rooms."""
    m_ = m.model if hasattr(m, "model") else m
    long, low = face.length, LIFT-.2
    # Toward 1st Street the sheet stops above the light bar. The Los Angeles
    # Street side reaches down almost to the podium roof.
    foot = low if sign < 0 else 15.8
    s1 = (lambda u: u-N) if sign < 0 else (lambda u: 57.5-u)
    face.panel(s1((FOOT+57.5)/2), foot, 57.5-FOOT, ROOF+1.1-foot, SKIN, .32)
    face.panel(s1((N+FOOT)/2), BRIM, FOOT-N, ROOF+1.1-BRIM, SKIN, .32)
    end = 13.5                                        # solid bay toward 2nd Street
    s0 = (lambda u: u-N) if sign < 0 else (lambda u: 57.5-u)
    face.panel(s0(57.5-end/2), 15.8, end, 36.4, SOLID, .36)
    if m_.detail:
        for i in range(1, 19):
            a = N if low+i*RISE/2 > BRIM else FOOT
            face.panel(s0((a+57.5)/2), low+i*RISE/2, 57.5-a, .13, SEAM, .39)
        for i in range(74):                          # uneven perforation
            k = (i*37+11*(sign > 0)) % 97
            u = N+4+(k*1.09) % 95
            f = (i*7+k) % 18
            if u < FOOT and f < 2:
                continue
            face.panel(s0(u+3), low+f*RISE/2+.09, 4+(k % 4)*1.7, RISE/2-.1, SKINS[(i+k) % 3], .345)
    for f in range(9):
        for b in range(28):
            seed = (f*f*13+b*29+f*b*5+(7 if sign > 0 else 0)) % 31
            if seed < 6 and (f or b > 1):
                face.panel(s0(N+3.6+b*3.65), LIFT+f*RISE+1.25, 2.9, .95, SOFT, .41)
    for u, f, w in ((-39, 3, 23), (-1, 2, 22), (30, 7, 19), (-18, 6, 11)) if sign < 0 else (
                   (34, 7.6, 30), (-34, 2, 17), (-28, .4, 16)):
        face.panel(s0(u), LIFT+f*RISE+.55, w, .8, SLIT, .43)
    scoops = ((-58, 4.7), (-54, 5.4), (-50, 4), (-49.4, 3.4), (-48.3, 3), (-47.6, 2.5), (-52, 2),
              (-50, 1.3), (-47, 5.6), (-42, 6.8), (-38, 5.1), (-37.2, 4.8), (-32, 7.6), (-28.6, 6.3),
              (-24, 7.5), (-20, 3.5), (-15, 1.4), (-13, 3.7), (-12, 2.8), (-4, .8), (-9, 8),
              (3, 5.2), (6, 6.4), (9, 1.2), (13, 7.5), (14.5, 6.8), (16, 5.9), (16.6, 5.2), (18, 4.7),
              (19, 6.2), (20.5, 5.6), (22, 4.2), (24, 3), (27, 1.8), (29, 5.4), (33, 4.4), (36, 8.1),
              (38, 2.4), (41, 6.1), (42, 8.3))
    for i, (u, f) in enumerate(scoops):
        if not m.detail and i % 3:
            continue
        u = u if sign < 0 else -u-6
        w = (1.9, 2.1, 3.9)[i % 3]
        face.box(s0(u), LIFT+f*RISE+.2, w, .85, .62, HOOD, .7)


def tower(m):
    m.prism([(FOOT, W), (S, W), (S, E), (FOOT, E)], LIFT, ROOF, TEAL, cap=False)
    m.prism([(N, W), (FOOT, W), (FOOT, E), (N, E)], BRIM, ROOF, TEAL, cap=False, bottom=True)
    block(m, N, W, ROOF-.02, S, E, ROOF, DECK)
    # Dark podium metal below, with a deep reveal under the overhang.
    m.prism([(FOOT, W+.6), (56, W+.6), (56, E), (FOOT, E)], 0, LIFT, DARK, cap=False)
    screen(m, m.wall((N, W), (57.5, W)), -1)
    screen(m, m.wall((57.5, E), (N, E)), 1)
    # The screens fold outward into a hood with a walkway behind the rail.
    hood = [(-22.6, 57.1), (-21.5, 56), (-18.4, 60), (-18.4, 60.4), (-21.8, 60.4)]
    extrude(m, -64.9, 63.8, hood, HOOD)
    extrude(m, -64.9, 58.5, [(-v, z) for v, z in hood[::-1]], HOOD)
    for v, far in ((-21.85, 63.8), (21.85, 58.5)):
        block(m, -64.9, v-.07, 61.55, far, v+.07, 61.7, STEEL)
        block(m, -64.9, v-.02, 60.4, far, v+.02, 61.55, MESH)
        if m.detail:
            n = 42
            for i in range(n+1):
                u = -64.8+(far+64.7)*i/n
                block(m, u-.05, v-.06, 60.4, u+.05, v+.06, 61.55, STEEL)
            for i in range(24):
                u = -62+i*5.1
                s = 1 if v > 0 else -1
                beam(m, (u, 22.2*s, 57), (u, 18.6*s, 59.9), .16, STEEL)
    for v in (W-.42, E+.42):
        block(m, N, v-.02, 56.35, 57.5, v+.02, 56.95, SLIT)
    # Screens sail past the south end at the top floors.
    for v, far in ((W-.45, 63.5), (E+.45, 58.4)):
        block(m, 57.5, v-.05, 47.5, far, v+.05, 57.2, MESH)
        for z in (47.5, 52.3, 57.1):
            block(m, 57.3, v-.09, z, far, v+.09, z+.16, STEEL)
        block(m, far-.18, v-.09, 47.5, far, v+.09, 57.2, STEEL)


def north(m):
    face = m.wall((N, E), (N, W))
    for f in range(1, 9):
        z = LIFT+f*RISE
        face.panel(face.length/2, z, face.length, .42, metal("8fa09f"), .05)
        for b in range(18):
            if (f*17+b*7+f*b*3) % 13 < 3:
                face.panel(1.2+b*2.407, z+.55, 2.1, RISE-.85, ROOM, .06)
    if m.detail:
        for i in range(19):
            face.box(i*2.407, BRIM, .11, .24, ROOF-BRIM, FRAME, .08)
        for f in range(1, 9):
            face.panel(face.length/2, LIFT+f*RISE+2.7, face.length, .08, FRAME, .09)
    block(m, N-.25, W, ROOF, N+.1, E, ROOF+.75, STEEL)
    # The long glass light bar slides out past both corners.
    block(m, -63.6, -32.5, 19.9, -60.1, 26, 23.3, BAR, FRAME, True)
    for z in (19.75, 23.25):
        block(m, -63.8, -32.7, z, -59.9, 26.2, z+.2, FRAME, bottom=True)
    if m.detail:
        for i in range(25):
            v = -32.5+i*58.5/24
            block(m, -63.76, v-.06, 19.9, -63.6, v+.06, 23.3, FRAME)
        for i in range(5):
            v = -32.5+i*2.4
            block(m, -60.1, v-.06, 19.9, -59.95, v+.06, 23.4, FRAME)
    for v in (-15, -5, 5, 15):                       # columns under the overhang
        beam(m, (-55, v, 14), (-61, v, 19.7), .6, STEEL)
    m.light(-65, -8, 17, 15, "d5fff0")
    m.light(-61, -34, 15, 9, "d5fff0")


def south(m):
    """Photovoltaic fins in front of glass, beside the escape stair."""
    face = m.wall((S, W), (S, E))
    face.panel(face.length/2, 15, face.length, LIFT-15, BAND, .02)
    if m.detail:
        for i in range(7):
            m.wall((56, W), (56, E)).panel(21.6, 6.2+i*1.15, 43, .22, STEEL, .05)
    a, b = 6.2, 43.1
    for f in range(10):
        z = 15.8+f*4.05
        for k in range(16):
            if (f*19+k*11+f*k) % 17 < 3:
                face.panel(a+1.3+k*2.3, z+.55, 1.9, 1.5, ROOM, .05)
        for t in ((0, 2.15, 3.1) if m.detail else (0, 2.15)):
            deep = 1.05 if t < 3 else .5
            solar_fin(m, S+.5, S+.5+deep, z+t, z+t+.4*deep, W+a, W+b)
    for i in range(10 if m.detail else 5):
        s = a+(b-a)*i/(9 if m.detail else 4)
        face.box(s, 15, .16, .2, 43.4, STEEL, 1.15)
    for z in (57.1, 58.3):
        face.box((a+b)/2, z, b-a, .18, .16, STEEL, 1.15)
    # Zigzag stair hung off the Main Street corner.
    lo, hi = -21.9, -15.9
    for u in (58.9, 63.4):
        for v in (lo+.3, hi-.3):
            if m.detail or u > 60:
                block(m, u-.12, v-.12, PLAZA, u+.12, v+.12, 60.4, STEEL)
    for f in range(14):
        z = 4.6+f*3.98
        block(m, 57.4, lo, z, 63.8, lo+1.6, z+.22, STEEL, bottom=True)
        if z > 56:
            break
        if m.detail:
            block(m, 57.4, hi-1.4, z+1.99, 63.8, hi, z+2.2, STEEL, bottom=True)
            flight(m, 61.1, 63.7, (lo+1.6, z+.1), (hi-1.4, z+2.1))
            flight(m, 58.3, 60.7, (hi-1.4, z+2.1), (lo+1.6, z+4.1))
        block(m, 63.72, lo, z+.2, 63.8, lo+1.6, z+1.25, SKIN)
        # Raking mesh parapets make the sawtooth seen down 2nd Street.
        for u in ((57.5, 63.72) if m.detail else (63.72,)):
            m.quad((u+.08, lo+1.6, z), (u+.08, hi, z+2.1), (u+.08, hi, z+3.3), (u+.08, lo+1.6, z+1.2), SKIN)
            m.quad((u, hi, z+2.1), (u, lo+1.6, z), (u, lo+1.6, z+1.2), (u, hi, z+3.3), SKIN)


def solar_fin(m, u0, u1, z0, z1, v0, v1):
    """A sloping solar fin, high at the wall and low at its outer edge."""
    t = .1
    a = [(u0, z1-t), (u1, z0), (u1, z0+t), (u0, z1)]
    for (p, q), (r, s) in edges(a):
        m.quad((p, v1, q), (p, v0, q), (r, v0, s), (r, v1, s), CELL)


def flight(m, u0, u1, a, b):
    if a[0] > b[0]:
        a, b = b, a
    plate(m, u0, u1, [a, b], STEEL, .25)


def podium(m):
    """Tapered Los Angeles Street block."""
    ring = [(FOOT, E), (56, E), (56, 38.7), (FOOT, 27.9)]
    m.prism(ring, 0, 14.7, SOLID, DECK)
    for a, b in ((ring[1], ring[2]), (ring[2], ring[3]), (ring[3], ring[0])):
        face = m.wall(a, b)
        s = face.length/2
        face.box(s, 14.6, face.length, .3, .85, SOLID, -.15)
        face.panel(s, 0, face.length, 1.5, BOARD, .1)
        face.panel(s, 1.5, face.length, 2.5, DARK, .06)
        for z in (6.2, 10.3):
            face.panel(s, z, face.length*.94, 1.45, BAND, .05)
            n = max(3, int(face.length/3.2))
            for i in range(n):
                if (i*7+int(z)*5) % 11 < 2:
                    face.panel(face.length*(.03+.94*(i+.5)/n), z+.2, 2.2, 1.05, ROOM, .07)
        if m.detail:
            for z in (1.9, 2.3, 2.7, 3.1, 3.5):
                face.panel(s, z, face.length, .12, SKIN, .1)
            for z in (4.9, 8.6, 9.5, 12.7, 13.7):
                face.panel(s, z, face.length, .12, SEAM, .05)
    lid = [(22, 14.7), (31.3, 14.7), (31.3, 16.4), (28.4, 17.3), (22.4, 14.9)]
    near = [(v if v < 23 else v-2.1, z) for v, z in lid]
    extrude(m, -21.5, 25, near, SKIN, lid)


def skirt(m):
    # Sheet metal peels off the slab above the plaza, then tucks back in.
    line = [(-22.6, 1.2), (-24.6, 10.7), (-22.4, 19.4)]
    extrude(m, -55.6, 9.7, line[:1]+[(W+.6, 1.2), (W+.6, 19.4)]+line[:0:-1], SKIN)
    if m.detail:
        for z in (3.4, 5.8, 8.2, 13.1, 15.6, 17.7):
            v = -22.6-2*(z-1.2)/9.5 if z < 10.7 else -24.6+2.2*(z-10.7)/8.7
            block(m, -55.6, v-.05, z, 9.7, v+.1, z+.08, SEAM)
    plate(m, -55.6, 57.5, [(-25.2, 17.5), (-24.4, 17.7), (-22.1, 19.3)], SKIN, .2)
    # Glazed lobby under the lifted edge near the entrance.
    face = m.wall((-22, -24.75), (9.7, -24.75))
    face.panel(face.length/2, 1.05, face.length, 4, TEAL, 0)
    for i in range(10):
        if i % 4 == 1:
            face.panel(1.6+i*3.17, 1.2, 2.7, 3.5, ROOM, .03)
    face.box(face.length/2, 5, face.length, 3, .3, SKIN, -1.2)


def canopy(m):
    """A folded ribbon around the plaza on leaning concrete piers."""
    extrude(m, -56.2, -51.7, [(-50.6, 7.3), (-26.5, 6.1), (-26.5, 6.5), (-50.6, 7.7)], SKIN)
    extrude(m, -51.7, -18.4, [(-50.6, 7.3), (-46.8, 6.7), (-46.8, 7.1), (-50.6, 7.7)], SKIN,
            [(-51.8, 7.3), (-48.4, 6.7), (-48.4, 7.1), (-51.8, 7.7)])
    extrude(m, -55.6, -9.5, [(-27, 7.3), (-23.9, 5.4), (-23.9, 5.8), (-27, 7.7)], SKIN,
            [(-28.6, 7.3), (-23.9, 5.4), (-23.9, 5.8), (-28.6, 7.7)])
    extrude(m, -22.4, -9.5, [(-32, 6.4), (-28.5, 7.3), (-28.5, 7.6), (-32, 6.8)], SKIN)
    for v, w in ((-29, 5.4), (-38.6, 5), (-48.2, 4.6)):
        low = [(-55.8, v-w/2), (-52.8, v-w/2), (-52.8, v+w/2), (-55.8, v+w/2)]
        up = [(-55.2, v-w/4), (-53.4, v-w/4), (-53.4, v+w/4), (-55.2, v+w/4)]
        m.prism(low, .2, 6.5, CONCRETE, roof=up, cap=False)
    for u in (-37, -21.5):
        m.prism([(u-1.3, -49.9), (u+1.3, -49.9), (u+1.3, -49), (u-1.3, -49)], PLAZA, 7, CONCRETE,
                roof=[(u+.4, -49.9), (u+1.8, -49.9), (u+1.8, -49), (u+.4, -49)], cap=False)
    # Blank glass wall beside the entrance, and two flagpoles.
    block(m, -10.6, -58.5, PLAZA, -10.3, -33.5, 5, TEAL, FRAME)
    if m.detail:
        for i in range(11):
            block(m, -10.7, -58.5+i*2.5, PLAZA, -10.6, -58.4+i*2.5, 5, FRAME)
    for v, tint in ((-49, "8d4650"), (-44.5, "dedbd2")):
        m.column(-13, v, PLAZA, .09, 12.3, FRAME, 6)
        block(m, -13.03, v+.1, 11.2, -12.97, v+2.6, 12.9, tint, bottom=True)
        if m.detail:
            m.column(-13, v, 13.3, .16, .2, HOOD, 6)
    m.light(-34, -47, 5, 13, "ffd9a6")
    m.light(-20, -29, 4, 9, "ffe6c4")


def wing(m):
    """Main Street wing under a folded metal shell."""
    block(m, 9.7, -63.5, 0, 56, W+.5, 14.9, SOLID, DECK)
    for u0, v0, u1, v1 in ((9.7, -63.5, 10, W), (55.7, -63.5, 56, W), (10, -63.5, 55.7, -63.2)):
        block(m, u0, v0, 14.9, u1, v1, 15.6, SOLID)
    street = m.wall((9.7, -63.5), (56, -63.5))
    street.panel(23.15, 0, 46.3, 3.9, BOARD, .06)
    street.panel(23.15, 3.9, 46.3, 10.6, TEAL, .05)
    side = m.wall((56, -63.5), (56, W))
    for z in (6.2, 10.4):
        side.panel(23, z, 36.5, 1.5, BAND, .05)
        for i in (1, 4, 9):
            side.panel(6.4+i*3.4, z+.2, 2.2, 1.1, ROOM, .08)
    if m.detail:
        for z in (2.4, 3.8, 5.1, 9, 12.9, 13.9):
            side.panel(side.length/2, z, side.length, .12, SEAM, .06)
    court = m.wall((9.7, W), (9.7, -63.5))
    court.panel(court.length/2, 1, court.length-.5, 13.4, TEAL, .05)
    for f in range(3):
        for i in range(13):
            if (f*5+i*7) % 11 < 3:
                court.panel(2.2+i*3.1, 2+f*4.3, 2.6, 2.5, ROOM, .08)
    for i in range(17 if m.detail else 5):
        z = 2+i*(.78 if m.detail else 3.1)
        block(m, 8.75, -62.8, z, 8.95, -24.8, z+(.16 if m.detail else .3), FRAME, bottom=True)
    if m.detail:
        for i in range(8):
            block(m, 8.95, -62.3+i*5.2, 1, 9.15, -62.15+i*5.2, 14.9, STEEL)

    # Open steel frame carrying the shell past the end of the wing.
    for u in (-10, -3.4, 3.2):
        for v in (-64, -59.6):
            block(m, u-.25, v-.25, 0 if v < -62 else 3.6, u+.25, v+.25, 15.4, FRAME)
        if m.detail:
            for z in (4.4, 8, 11.7, 15):
                block(m, u-.18, -63.8, z, u+.18, -59.8, z+.36, FRAME, bottom=True)
    for z in (4.4, 8, 11.7, 15):
        for v in (-64, -59.6):
            block(m, -10.2, v-.2, z, 9.7, v+.2, z+.4, FRAME, bottom=True)
    if m.detail:
        for i in range(9):
            z = 5.2+i*1.1
            block(m, -10.25, -63.8, z, -10.1, -59.6, z+.12, FRAME, bottom=True)
    for u in range(-9, 57, 13):
        beam(m, (u, -63.7, 1.6), (u, -65.6, 11.8), .55, CONCRETE)

    # The shell: lower return, knee, ridge and valley.
    shell = [(-64.9, 4.1), (-66.9, 13.1), (-64.1, 21.5)]
    skin = [(-64.7, 4.1), (-66.6, 13.1), (-63.9, 21.1)]
    extrude(m, -12.9, 58.5, skin+shell[::-1], SKIN)
    plate(m, 9.7, 58.5, [(-64.1, 21.5), (-50.1, 16.4), (-46.8, 17.4)], SKIN, .3)
    plate(m, -12.9, 9.7, [(-64.1, 21.5), (-61.6, 20.6)], SKIN, .3)
    plate(m, 43.7, 58.5, [(-46.8, 17.4), (-45.6, 17.7), (-40.5, 16.9), (-38.7, 19.6), (-24.7, 17.7),
                          (-21.8, 17.7)], SKIN, .3)
    for u in (57.9, 50.5, 44.3):
        for v, z, h in ((-62.4, 15, 20.4), (-49.6, 15, 16), (-38.4, 15, 19), (-24.6, 15, 17.2)):
            if m.detail or u > 55:
                beam(m, (min(u, 55.4), v, z), (u, v, h), .34, STEEL)
    if m.detail:
        face = [((-64.93, 4.1), (-66.93, 13.1), 6), ((-66.93, 13.1), (-64.13, 21.5), 6),
                ((-64, 21.5), (-50.2, 16.45), 7)]
        for i, (a, b, n) in enumerate(face):
            for k in range(1, n):
                v, z = a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n
                u0 = -12.9 if i < 2 else 9.7
                block(m, u0, v-.05, z-.02, 58.5, v+.05, z+.06, SEAM)
        for k in range(9):                            # rafters under the south lip
            v = -62.5+k*1.45
            block(m, 44, v, 20.45-(v+62.5)*.364, 58.5, v+.18, 20.6-(v+62.5)*.364, STEEL, bottom=True)
        for i in range(26):                          # perforation patches
            u, k = 12+(i*17) % 43, i % 5
            z = 13.2+k*1.4+.12
            v = -66.96+(z-13.1)/3
            m.quad((u, v, z), (u+3.4, v, z), (u+3.4, v+.4, z+1.2), (u, v+.4, z+1.2), SKINS[i % 3])
    # A plain blank panel stands in for the oversized street number.
    extrude(m, -8.8, 8.8, [(-67.1, 13.1), (-64.3, 20.6), (-67.7, 20.6), (-68.1, 13.1)][::1], SOLID)


def rooftop(m):
    # Values come from flat lidar returns above the 56 m roof deck.
    def slab(u0, v0, u1, v1, top, tint, thick=.4, legs=True):
        block(m, u0, v0, top-thick, u1, v1, top, tint, bottom=True)
        if legs:
            for u in (u0+1, (u0+u1)/2, u1-1):
                for v in (v0+1, v1-1):
                    block(m, u-.17, v-.17, ROOF, u+.17, v+.17, top-thick, STEEL)
    slab(-45.7, -12, -19.3, 12.2, 61.7, "bdb9af")
    slab(-19.3, -3, -10, 6, 61.25, "bdb9af", legs=False)
    slab(-19.3, 6, -15.5, 11.8, 61.7, "bdb9af", legs=False)
    block(m, -10, -7.6, ROOF, 11.7, 7.6, 60.3, UNIT, "cfcdc6")
    block(m, 13.2, -5.3, ROOF, 45, 5.3, 61.85, UNIT, "dedcd5")
    block(m, 15.5, -5.2, 61.85, 23.3, 5.6, 64.95, UNIT, "e3e1da")
    m.column(20.65, -2.07, 64.95, .09, 2.35, STEEL, 5)
    m.column(26.2, 1.3, 61.85, .3, 4, UNIT, 8)
    m.column(26.2, 1.3, 65.85, .08, .95, STEEL, 5)
    units = [(-54.4, 12.7, -38.5, 17, 59.5), (-32, 13, -14.5, 17, 59.6), (-7.7, 12.5, 8.8, 17, 59.8),
             (24, 13.3, 31.5, 16.8, 59.9), (35, 12.3, 52.5, 17, 58.9),
             (-54.4, -16.8, -38, -12.4, 59.5), (-35, -16.8, -14.5, -12.5, 59.6), (-8, -16.8, 9, -12, 60),
             (36, -17, 52.5, -12.2, 58.9)]
    for i, (u0, v0, u1, v1, top) in enumerate(units):
        block(m, u0, v0, ROOF, u1, v1, top, UNIT)
        if m.detail:
            for k in range(3):
                u = u0+(u1-u0)*(k+.5)/3
                m.column(u, (v0+v1)/2, top, 1.15, .3, DUCT, 10, cap=SLIT)
            side = v0-.03 if v0 < 0 else v1+.03
            w = m.wall((u0, side), (u1, side)) if v0 < 0 else m.wall((u1, side), (u0, side))
            for k in range(3):
                w.panel(w.length/2, ROOF+.7+k*.75, w.length-1, .3, DUCT, .02)
    for i in range(4):
        u = 17.2+i*4.6
        block(m, u, -17.7, ROOF+.8, u+3.2, -10.8, 60.8, UNIT, bottom=True)
        if m.detail:
            for v in (-16, -12.6):
                m.column(u+1.6, v, 60.8, 1.2, .28, DUCT, 10, cap=SLIT)
    # Ducts loop around the ends of the plant.
    for s in (-1, 1):
        for u in (-54.4, 50.5):
            a, b = sorted((s*2.2, s*12.7))
            block(m, u, a, 57.4, u+2, b, 58.9, DUCT, bottom=True)
        a, b = sorted((s*1.2, s*3.1))
        block(m, -52.4, a, 57.4, -45, b, 58.85, DUCT, bottom=True)
        block(m, 45, a, 57.4, 50.5, b, 58.85, DUCT, bottom=True)
    if m.detail:
        block(m, 11.8, 10, 58.4, 42, 12.2, 59.9, DUCT, bottom=True)
        block(m, 24, -10, 58.4, 26, 10, 59.8, DUCT)
        for u in (-34, 12.5):
            beam(m, (u, 9, ROOF), (u+4, 9, 60.2), .5, STEEL)


def build(m):
    ground(m)
    tower(m)
    north(m)
    south(m)
    podium(m)
    skirt(m)
    canopy(m)
    wing(m)
    rooftop(m)
