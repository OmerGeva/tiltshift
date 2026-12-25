"""Seattle Repertory Theatre: Bagley Wright Theatre, 1983, and Leo K. Theatre, 1996.

The frame is a survey point beside the northeast corner of the stepped lobby
wing, with north up. Zero height is the entrance plaza on the east side.
Extents and levels follow the 2021 federal lidar. The neon artwork on the
building is left out.
"""
from math import asin, cos, hypot, pi, radians, sin

from art import glass, metal, warm, washed

PLACE = dict(
    name="Seattle Repertory Theatre",
    at=[-122.3534, 47.6241],
    angle=0,
    group="attraction",
    view=[-9, -25, 7, 18.55, 58, -48],
    anchor=[-12, -23, 25],
    detail=60,
    replace=[[(-41, -80.7), (-4.4, -80.7), (-4.4, -73.9), (12, -73.9), (15.3, -66), (15.3, -8), (13.6, -1),
              (13.6, 6.4), (-1.4, 6.4), (-1.4, 21.1), (-28.6, 26.1), (-41, 26.1)],
             [4.6, 6.5, 13.6, 40.9]],
)

# Painted stucco, darker toward the top.
GREENS = [(3.4, "e9f0d6"), (7.9, "e0ebcb"), (12.2, "d5e3c0"), (16.0, "c8dab4"), (19.8, "bbd0aa"), (99, "abc49e")]
CLAY = "b0634f"
RED = "9c3b34"                    # coping, joints and window frames
ROOF, PALE = "c3c5c0", "e3e5df"
BASE = "6e3a34"
PANE = glass("35434a")
ROOM = warm("35434a")             # the same glass by day, lit at night
UNIT = metal("b4b9b8")
JOINT = 1.6                       # spacing of the horizontal joints

SOFFIT = 2.7                      # underside of the green fascia
BAY = (8.42, -23.25, 6.88)        # center and radius of the curved bay
DRUM = (6.29, -64.92)
WINDOW = (4.8, 10.6)              # sill and head of the tall window


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward."""
    out, n = [], len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u, v = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        p, q = (-(by-ay)/u, (bx-ax)/u), (-(cy-by)/v, (cx-bx)/v)
        k = d / (1 + p[0]*q[0] + p[1]*q[1])
        out.append((bx + k*(p[0]+q[0]), by + k*(p[1]+q[1])))
    return out


def arc(x, y, r, a, b, n):
    return [(x + r*cos(radians(a+(b-a)*i/n)), y + r*sin(radians(a+(b-a)*i/n))) for i in range(n+1)]


def face(m, a, b, z, top, tint=None, joints=True):
    """One wall, painted in graded bands with sunk red joints."""
    low = z
    for limit, color in GREENS if tint is None else [(99, tint)]:
        high = min(top, limit)
        if high > low:
            m.quad((*a, low), (*b, low), (*b, high), (*a, high), color)
            low = high
    if m.detail and joints:
        w = m.wall(a, b)
        for i in range(1, 16):
            if z + .3 < i*JOINT < top - .5:
                w.panel(w.length/2, i*JOINT, w.length, .1, "c9b59b" if tint is None else "84402f", .025)


def volume(m, ring, z, roof, top, tint=None, cap=ROOF, holes=(), skip=(), bottom=False, joints=True):
    """Walls, a red coping and a roof set down behind the parapet."""
    n, inner = len(ring), inset(ring, .24)
    for i in range(n):
        a, b, c, d = ring[i], ring[(i+1) % n], inner[(i+1) % n], inner[i]
        if i not in skip:
            face(m, a, b, z, top-.16, tint, joints)
        m.quad((*a, top-.16), (*b, top-.16), (*b, top), (*a, top), RED)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), RED)
        m.quad((*c, roof), (*d, roof), (*d, top), (*c, top), "bdbfb2")
    m.cap(inner, roof, cap, holes)
    if bottom:
        m.cap(ring[::-1], z, "a9ad9c")


def block(x, y, u, v):
    return [(x, y), (u, y), (u, v), (x, v)]


def glazing(m, path, z, h, pitch, lit, frame=.11):
    """Red-framed bays. `lit` numbers the occupied rooms."""
    k = 0
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        n = max(1, round(w.length/pitch))
        s = w.length/n
        if m.detail:
            for i in range(n):
                w.panel((i+.5)*s, z, s, h, ROOM if k+i in lit else PANE, 0)
                w.panel(i*s + frame/2, z, frame, h, RED, .05)
            w.panel(w.length/2, z + h*.72, w.length, .09, RED, .045)
            w.panel(w.length/2, z, w.length, .16, RED, .045)
        else:
            w.panel(w.length/2, z, w.length, h, PANE, 0)
            for i in range(n):
                if k+i in lit:
                    w.panel((i+.5)*s, z, s-frame, h, ROOM, .06)
        k += n


def stage(m):
    """The main roof, with the fly tower and auditorium rising through it."""
    well = [(-38.7, -57), (-34.2, -57), (-34.2, -53.2), (-38.7, -53.2)]
    volume(m, [(-41, -79.9), (-31.9, -79.9), (-31.9, -57), (-11.6, -57), (-11.6, -53.1), (-1.7, -53.1), (-1.7, -45.9), (6.1, -45.9),
               (6.1, -.1), (-1.4, -.1), (-1.4, 21.1), (-41, 21.1)], 0, 7.87, 8.2, holes=[well[::-1]])
    for a, b in zip(well, well[1:] + well[:1]):      # light well by the stage door
        m.quad((*b, .05), (*a, .05), (*a, 7.87), (*b, 7.87), "aebb9b")
    m.cap(well, .05, "85877f")
    volume(m, block(-31.95, -38.55, -16, -8.1), 7.5, 23.74, 24.15)
    volume(m, block(-16.2, -38.5, 6.3, -8.15), 7.5, 14.5, 14.88)
    volume(m, [(-41.05, 20.9), (-34, 20.9), (-34, 23.2), (-28.7, 23.2), (-28.7, 26), (-41.05, 26)], 0, 4.2, 4.45)


def lobby(m):
    """Stepped wing, curved bay and the glazed ground floor."""
    e = 13.1
    for y0, y1, roof in ((-38.4, -34.7, 7.31), (-34.7, -30.8, 9.76), (-30.8, -28.2, 12.66),
                         (-18.3, -15.8, 12.66), (-15.8, -12.2, 9.76), (-12.2, -8.3, 7.31), (-8.3, -1, 4.75)):
        volume(m, block(6, y0, e, y1), SOFFIT, roof, roof+.3)
    # Ribbon windows look out over each terrace.
    for k, (y, z) in enumerate(((-38.4, 4.55), (-34.7, 7.85), (-30.8, 10.3), (-15.8, 10.3), (-12.2, 7.85), (-8.3, 5.3))):
        south = k < 3
        w = m.wall((6.4, y), (e, y)) if south else m.wall((e, y), (6.4, y))
        s = w.length/2 + (-.35 if south else .35)
        w.panel(s, z-.1, 5.5, 1.55, RED, .05)
        w.panel(s, z, 5.3, 1.35, PANE, .08)
        w.panel(s + (1.32 if k % 2 else -1.32), z, 2.5, 1.35, ROOM if k in (0, 2, 4) else PANE, .1)
        if m.detail:
            for i in range(1, 4):
                w.panel(s - 2.65 + 5.3*i/4, z, .08, 1.35, RED, .13)
    # The curved bay, open in the middle for a tall recessed window.
    x, y, r = BAY
    half = asin(3.1/r)*180/pi
    end = asin(4.95/r)*180/pi
    curve = [(x + r*cos(radians(a)), y + r*sin(radians(a))) for a in
             (-end, -(end+half)/2, -half, -half/2, 0, half/2, half, (end+half)/2, end)]
    ring = [(6, y-4.95)] + curve + [(6, y+4.95)]
    volume(m, ring, SOFFIT, 14.66, 14.95, skip=(3, 4, 5, 6))
    low, high = WINDOW
    for a, b in zip(curve[2:6], curve[3:7]):
        face(m, a, b, SOFFIT, low)
        face(m, a, b, high, 14.79)
    (ax, ay), (bx, by) = curve[2], curve[6]
    back = 13.35
    m.cap([(back, ay)] + curve[2:7] + [(back, by)], low, "c9d2b6")
    m.cap(([(back, ay)] + curve[2:7] + [(back, by)])[::-1], high, "a9b294")
    m.quad((back, ay, low), (ax, ay, low), (ax, ay, high), (back, ay, high), RED)
    m.quad((bx, by, low), (back, by, low), (back, by, high), (bx, by, high), RED)
    w = m.wall((back, ay), (back, by))
    for i in range(4):
        for j in range(4):
            w.panel(w.length*(i+.5)/4, low + (high-low)*j/4, w.length/4, (high-low)/4,
                    ROOM if (i, j) in ((0, 0), (1, 0), (3, 0), (1, 1), (2, 2)) else PANE, 0)
    for i in range(5 if m.detail else 0):
        w.panel(.06 + (w.length-.12)*i/4, low, .12, high-low, RED, .05)
        w.panel(w.length/2, low + (high-low-.12)*i/4, w.length, .12, RED, .045)
    # A solid, shaded base under the bay.
    m.box(9.4, -19.6, 0, 5.7, 37.2, SOFFIT, BASE, top=False, bottom=False)
    m.cap(block(6, -38.4, e, -1)[::-1], SOFFIT, "a9ad9c")
    m.cap(([(e, y-4.95)] + curve[1:-1] + [(e, y+4.95)])[::-1], SOFFIT-.01, "a9ad9c")

    # Low entrance hall, bent around the drum.
    cx, cy = DRUM
    n = 16 if m.detail else 10
    outer = arc(cx, cy, 8.95, -134.5, 40.5, n)
    hall = [(-4.7, -71.3)] + outer + [(e, -38.3), (-4.7, -38.3)]
    volume(m, hall, SOFFIT, 3.9, 4.2, bottom=True, joints=False)
    inner = [(-4.7, -70.2), (.55, -70.2)] + arc(cx, cy, 7.85, -137.7, 42.5, n) + [(12.05, -38.1)]
    glazing(m, inner, 0, SOFFIT, 1.9, {2, 5, 6, 10, 13, 14, 18, 23, 26, 27, 31})
    volume(m, arc(cx, cy, 7.2, 0, 360, 28 if m.detail else 16)[:-1], 3.9, 5.98, 6.35, CLAY, joints=False)
    m.column(cx, cy, 5.98, .55, 1.2, UNIT, 10 if m.detail else 6)
    for i in range(6):
        a = radians(-118 + 28*i)
        m.column(cx + 8.45*cos(a), cy + 8.45*sin(a), 0, .19, SOFFIT, "e6ecd6", 8 if m.detail else 5, cap=False)
    for px, py in ((12.4, -42), (12.4, -55), (cx+8.3, cy), (cx, cy-8.3)):
        m.light(px, py, .9, 2.8, "ffc98c")
    # Roof well with its screen and air handler, and a framed skylight.
    m.box(1.4, -53.6, 3.9, 2.9, 9.0, 2.0, UNIT)
    m.box(5.65, -51.75, 3.9, .3, 11.5, 2.2, "c9d6b2", top=RED)
    m.box(-3.3, -59.1, 3.9, 2.8, 5.9, 2.75, "c9d6b2", top=ROOF)
    m.box(9.5, -43.2, 3.9, 4.6, 3.6, .45, RED)
    m.box(9.5, -43.2, 4.36, 4.0, 3.0, .06, PANE)


def second_stage(m):
    """Leo K. Theatre, a clay-colored hall with waving walls."""
    north = [(-10.85, -54.4), (-13, -55.1), (-16, -55.85), (-19, -55.9), (-22, -54.5), (-24.5, -53.1), (-32, -52.6)]
    east = [(-10.85, -78.5), (-10.4, -75), (-9.5, -73), (-8.95, -71), (-8.6, -68), (-9.1, -65), (-9.7, -63), (-10.5, -61)]
    ring = [(-32, -80.05), (-10.85, -80.05)] + east + north
    volume(m, ring, 7.9, 10.34, 10.75, CLAY, joints=False)
    face(m, (-32, -80.05), (-10.85, -80.05), 0, 7.9)
    volume(m, block(-12, -78.6, -4.55, -53), 0, 7.56, 8.15)
    m.quad((-10.85, -80.05, 0), (-10.85, -78.6, 0), (-10.85, -78.6, 7.9), (-10.85, -80.05, 7.9), "d0ddba")
    # Openings toward the stair, set by eye.
    w = m.wall((-4.55, -78.6), (-4.55, -71.4))
    w.panel(3.6, 3.7, 5.2, 2.6, RED, .05)
    for i in range(4):
        w.panel(3.6 - 1.86 + 1.24*i, 3.82, 1.14, 2.36, ROOM if i in (0, 2) else PANE, .09)
    w = m.wall((-32, -80.05), (-10.85, -80.05))
    w.panel(16.6, 3.4, 4.4, 3.0, RED, .05)
    for i in range(3):
        w.panel(16.6 - 1.42 + 1.42*i, 3.52, 1.3, 2.76, ROOM if i == 1 else PANE, .09)
    # Outside stair along the south wall, falling to the east.
    s, t, a, b, top = -80.65, -78.55, -10.8, -4.0, 3.9
    n = 14 if m.detail else 5
    for y in (s, t):
        p = [(a, y, 0), (b, y, 0), (b, y, 1.0), (a, y, top+1.0)]
        m.quad(*(p if y == s else p[::-1]), "e9f0d6")
        q = [(a, y, 0), (b, y, 0), (b, y, 1.0), (a, y, top+1.0)]
        q = [(u, y+.22 if y == s else y-.22, v) for u, _, v in q]
        m.quad(*(q[::-1] if y == s else q), "dbe4c6")
        lo, hi = (s, s+.22) if y == s else (t-.22, t)
        m.quad((a, lo, top+1.0), (b, lo, 1.0), (b, hi, 1.0), (a, hi, top+1.0), RED)
        m.quad((b, lo, 0), (b, hi, 0), (b, hi, 1.0), (b, lo, 1.0), "e9f0d6")
    for i in range(n):
        w = (b-a)/n
        m.box(a + (i+.5)*w, (s+t)/2, 0, w, t-s-.44, top*(n-i)/n, "b9bab2", bottom=False)
    m.quad((a, t, 0), (a, s, 0), (a, s, top+1.0), (a, t, top+1.0), "e9f0d6")


def walk(m):
    """Covered walk from the lobby toward Mercer Street."""
    ring = [(-1.45, -1), (13.5, -1), (13.5, 40.8), (4.7, 40.8), (4.7, 6.4), (-1.45, 6.4)]
    volume(m, ring, 3.45, 4.63, 4.95, cap=PALE, bottom=True, joints=False)
    m.box(5.6, 2.6, 0, 13.0, 7.0, 3.45, BASE, top=False, bottom=False)
    w = m.wall((12.1, -.9), (12.1, 6.1))
    for i in range(4):
        w.panel(1.05 + 1.65*i, .3, 1.4, 2.6, ROOM if i == 1 else PANE, .06)
    for i in range(7):
        y = 40.2 - 5.4*i
        for x in (5.25, 12.95):
            m.box(x, y, 0, .55, .4, 3.45, "e2e8d4", top=False, bottom=False)
        if i in (0, 2, 4):
            m.light(9.1, y-2.7, .8, 2.6, "ffcf98")


def equipment(m):
    for x, y, w, d, z, h in ((-36.2, -21.5, 2.2, 6.9, 7.87, 2.35), (-36.8, -32.8, 3.4, 8.8, 7.87, 2.7),
                             (-39, -63.5, 2.4, 8.6, 7.87, 1.45), (-36, -67.3, 2.6, 8.8, 7.87, 1.9)):
        m.box(x, y, z, w, d, h, UNIT, bottom=False)
        if m.detail:
            for i in range(3):
                m.box(x, y + d*(i-1)/3, z+h, w*.55, w*.55, .14, "858b8b", bottom=False)
    for x, y, s, z, h in ((-28.6, -4.4, 2.0, 7.87, .7), (-17.6, -4.4, 2.0, 7.87, .7), (-3.3, -4.7, 1.2, 7.87, .6),
                          (1.0, -4.3, 1.1, 7.87, .6), (-5.6, -46.4, 1.1, 7.87, .7)):
        m.box(x, y, z, s, s, h, PALE, bottom=False)
    # Stage smoke hatches lie low on the fly tower roof.
    for y in (-15.3, -29.2):
        for x in (-25.8, -22.3):
            m.box(x, y, 23.74, 1.7, 5.4, .34, "d3d5d0", bottom=False)
    for y in (-64.5, -67.1, -69.8, -72.5):
        m.box(-27.8, y, 10.34, 2.3, 1.2, .5, CLAY, bottom=False)
    m.box(-19.1, -59.6, 10.34, .9, 3.0, 1.1, UNIT, bottom=False)
    if m.detail:
        for y in (-20.4, -22.2, -24.0, -25.8):
            m.column(-1.5, y, 14.5, .34, .6, PALE, 8)


def build(m):
    stage(m)
    lobby(m)
    second_stage(m)
    walk(m)
    equipment(m)
