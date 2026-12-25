"""Former Bank of Montreal, 1885-86, now part of the Hockey Hall of Fame.

The chamfered corner faces Yonge and Front. In the local frame Front Street
is on the negative Y side and Yonge Street on the positive X side. The plan
follows the City of Toronto massing. Heights are estimated by eye.
"""
from math import cos, hypot, pi, sin, tau

from art import ashlar, circle, glass, metal, warm

OUTLINE = [[-16.87, 9.53], [-16.87, 4.63], [-15.94, -.63], [-14.94, -6.23], [-12.78, -6.24], [-12.78, -11.63],
           [-6.26, -11.63], [-6.26, -10.35], [8.27, -10.35], [13.33, -6.37], [13.33, 9.53]]

PLACE = dict(
    name="Hockey Hall of Fame (former Bank of Montreal)",
    at=[-79.3772762, 43.64696902],
    angle=17.06,
    group="attraction",
    view=[1, -2, 7.5, 19.5, 62, -50],
    detail=60,
    replace=[OUTLINE],
    lot=dict(ground=[[-17.4, 10.1], [-17.4, 4.5], [-15.4, -6.8], [-13.4, -6.8], [-13.4, -13.0], [9.2, -13.0],
                     [15.4, -8.1], [14.4, -5.6], [14.4, 10.1]], surface="plaza"),
)

STONE = ashlar("cdbb95")
BASE = ashlar("b9a98a")
REAR = ashlar("bcae92")
PALE = "d8c8a4"
TRIM = "c6b48e"
CARVED = "a8956f"
SHADE = "8f7f61"
ATTIC = ashlar("bba986")
COPING = "aeaca2"
DECK = "d6d4cd"
SIGN = "4a5052"
PANE = glass("33424a")
ROOM = warm("3a4850")
FRAME = "5d5a50"
DOOR = "64262c"
FENCE = "ddd3b4"
SKY = glass("8fa9ae")

PLINTH, SHAFT, CAPITAL, ORDER = 2.2, 2.45, 8.95, 9.7
CORNICE, PARAPET, RAIL = 11.7, 15.0, 16.05
BAY = 3.07
WALL, GLAZE = -.6, -1.0           # wall face and glass, behind the pilaster line


def offset(path, d):
    """Move an open path to its right by d, with mitred corners."""
    out, n = [], len(path)
    for i, (x, y) in enumerate(path):
        normals = []
        for j in (i - 1, i):
            if 0 <= j < n - 1:
                (a, b), (c, e) = path[j], path[j + 1]
                k = hypot(c - a, e - b)
                normals.append(((e - b) / k, (a - c) / k))
        u, v = normals[0]
        p, q = normals[-1]
        k = d / (1 + u * p + v * q)
        out.append((x + (u + p) * k, y + (v + q) * k))
    return out


# The street fronts, from the wing to the north party wall.
FRONT = [(-6.25, -10.1), (-3.75, -10.1), (-3.75, -10.35), (8.27, -10.35),
         (13.33, -6.37), (13.33, 5.6), (13.08, 5.6), (13.08, 9.53)]
STREET = [(-6.25, -10.35), (8.27, -10.35), (13.33, -6.37), (13.33, 9.53)]


def band(m, z, h, d, tint, path=FRONT, top=None):
    ring = offset(path, d) + [(-6.25, 9.53)]
    m.prism(ring, z, z + h, tint, cap=top or tint, bottom=d > .2)


def extrude(w, poly, back, front, tint, side=None):
    """Push a convex elevation shape, given as (along, up), out from a wall."""
    m, f = w.model, [w.pt(s, z, front) for s, z in poly]
    b = [w.pt(s, z, back) for s, z in poly]
    for i in range(1, len(f) - 1):
        m.tri(f[0], f[i], f[i + 1], tint)
    for i in range(len(f)):
        j = (i + 1) % len(f)
        m.quad(b[i], b[j], f[j], f[i], side or tint)


def disc(w, s, z, r, out, tint, n=12):
    extrude(w, circle(s, z, r, n), out - .12, out, tint)


def finial(m, x, y, z, h, a=0):
    """Stone pier cap with a tapering carved ornament."""
    m.box(x, y, z, .74, .74, .22, TRIM, a, bottom=False)
    k = h - .22
    ring = [(x + u * cos(a) - v * sin(a), y + u * sin(a) + v * cos(a))
            for u, v in ((-.3, -.3), (.3, -.3), (.3, .3), (-.3, .3))]
    tip = [(x + (p - x) * .42, y + (q - y) * .42) for p, q in ring]
    m.prism(ring, z + .22, z + .22 + k, CARVED, roof=tip)
    if m.detail:
        m.box(x, y, z + .22 + k * .36, .56, .56, .13, TRIM, a)


def pilaster(m, w, s, width=1.14, z=SHAFT, front=0., drop=True):
    d = front - WALL
    mid = (front + WALL) / 2
    w.box(s, z, width - .2, d - .06, CAPITAL - z, PALE, mid)
    if not m.detail:
        w.box(s, CAPITAL, width, d + .1, ORDER - CAPITAL, CARVED, mid)
        return
    w.box(s, z, width + .12, d + .1, .22, TRIM, mid)
    w.box(s, z + .22, width - .04, d + .02, .16, TRIM, mid)
    w.box(s, CAPITAL, width - .12, d + .04, .28, CARVED, mid)
    w.box(s, CAPITAL + .28, width + .02, d + .14, .28, CARVED, mid)
    w.box(s, CAPITAL + .56, width + .14, d + .22, .19, TRIM, mid)
    if drop:                       # hanging carving, reduced to three plain blocks
        for a, b, h in ((7.75, .5, .8), (7.0, .62, .7), (6.35, .34, .6)):
            w.box(s, a, b, .14, h, CARVED, front)


def bay(m, w, s, lit=False, low=False, half=BAY / 2, sill=5.2):
    """One tall arched window above a carved panel and a pair of low lights."""
    a, b, r = s - half, s + half, .78
    n, spring = (10 if m.detail else 5), 8.3
    if not m.detail:
        w.panel(s, SHAFT, 2 * half, ORDER - SHAFT, STONE, WALL)
        w.arch(s, sill, 2 * r, spring + r - sill, ROOM if lit else PANE, WALL + .05, n)
        w.panel(s, 2.75, 1.5, 1.15, ROOM if low else PANE, WALL + .05)
        w.box(s, 4.8, 2 * half, .3, .25, TRIM, WALL)
        return

    def face(s0, s1, z0, z1, tint=STONE):
        m.quad(w.pt(s0, z0, WALL), w.pt(s1, z0, WALL), w.pt(s1, z1, WALL), w.pt(s0, z1, WALL), tint)

    def reveal(p, q):
        """Side of an opening. The visible side lies to the left of p to q."""
        m.quad(w.pt(*p, WALL), w.pt(*q, WALL), w.pt(*q, GLAZE), w.pt(*p, GLAZE), SHADE)

    face(a, b, SHAFT, 2.75)
    for e, f in ((a, s - .8), (s - .14, s + .14), (s + .8, b)):
        face(e, f, 2.75, 3.9)
    for t in (-.47, .47):
        lo, hi = s + t - .33, s + t + .33
        w.panel(s + t, 2.75, .66, 1.15, ROOM if low and t < 0 else PANE, GLAZE)
        w.panel(s + t, 3.3, .66, .05, FRAME, GLAZE + .03)
        reveal((lo, 2.75), (hi, 2.75))
        reveal((hi, 2.75), (hi, 3.9))
        reveal((lo, 3.9), (lo, 2.75))
    x, y = w.xy(s, WALL + .05)
    m.column(x, y, 2.75, .12, 1.15, PALE, 6, cap=False)
    face(a, b, 3.9, sill)
    w.box(s, 3.95, 1.95, .14, .62, CARVED, WALL + .04)
    w.box(s, 4.06, .42, .2, .5, TRIM, WALL + .08)
    w.box(s, 4.68, 2 * half - .5, .3, .14, TRIM, WALL + .08)
    w.box(s, 4.95, 2 * half - 1.1, .5, .2, TRIM, WALL + .1)
    face(a, s - r, sill, spring)
    face(s + r, b, sill, spring)
    arc = [(s + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    m.quad(w.pt(s + r, spring, WALL), w.pt(b, spring, WALL), w.pt(b, ORDER, WALL), w.pt(s + r, ORDER, WALL), STONE)
    m.quad(w.pt(a, spring, WALL), w.pt(s - r, spring, WALL), w.pt(s - r, ORDER, WALL), w.pt(a, ORDER, WALL), STONE)
    for p, q in zip(arc, arc[1:]):
        m.quad(w.pt(*q, WALL), w.pt(*p, WALL), w.pt(p[0], ORDER, WALL), w.pt(q[0], ORDER, WALL), STONE)
        reveal(p, q)
        e, f = [(s + (u - s) * 1.3, spring + (v - spring) * 1.3) for u, v in (p, q)]
        m.quad(w.pt(*p, WALL + .07), w.pt(*e, WALL + .07), w.pt(*f, WALL + .07), w.pt(*q, WALL + .07), PALE)
    reveal((s + r, sill), (s + r, spring))
    reveal((s - r, spring), (s - r, sill))
    reveal((s - r, sill), (s + r, sill))
    w.arch(s, sill, 2 * r, spring + r - sill, ROOM if lit else PANE, GLAZE, n)
    w.panel(s, sill, .07, spring - sill, FRAME, GLAZE + .04)
    w.box(s, spring - .22, 2 * r, .2, .24, TRIM, GLAZE + .12)
    for t in (-1, 1):              # small imposts and slim jamb shafts
        w.box(s + t * (r + .2), spring - .22, .4, .16, .24, TRIM, WALL + .05)
        w.panel(s + t * (r + .2), sill, .22, spring - .22 - sill, PALE, WALL + .04)


def entablature(m):
    band(m, ORDER, .42, .05, PALE)
    band(m, ORDER + .42, .82, -.03, STONE)
    band(m, 10.94, .16, .18, TRIM)
    band(m, 11.28, .24, .62, TRIM)
    band(m, 11.52, CORNICE - 11.52, .74, PALE, top=COPING)
    band(m, 11.1, .18, .2, SHADE)
    if m.detail:
        for w in m.walls(offset(FRONT, .2) + [(-6.25, 9.53)])[:7]:
            n = int(w.length / .44)
            for i in range(n):
                w.box(w.length * (i + .5) / n, 11.1, .2, .34, .18, TRIM, .17)


def pediment(m, w, s):
    """Temple front above three bays, returning into the attic behind it."""
    half, rise, t, back = 6.02, 2.85, .42, -1.45
    base, k = CORNICE, rise / half
    m.tri(w.pt(s - half + .6, base, -.02), w.pt(s + half - .6, base, -.02), w.pt(s, base + rise - .3, -.02), STONE)
    for d in (-1, 1):
        foot, apex = (s + d * (half + .55), base - .1), (s, base + rise + .16)
        slab = [foot, apex, (s, apex[1] - t), (s + d * (half - .35), base - .1)]
        extrude(w, slab if d > 0 else slab[::-1], back, .74, TRIM)
        lid = [w.pt(*foot, .78), w.pt(*apex, .78), w.pt(*apex, back), w.pt(*foot, back)]
        lid = [(x, y, z + .035) for x, y, z in lid]
        m.quad(*(lid if d < 0 else lid[::-1]), COPING)
        if m.detail:
            for i in range(11):
                u = .5 + i * .46
                w.box(s + d * u, base + rise - .52 - u * k, .2, .5, .2, PALE, .22)


def balusters(m, a, b, z, h, step=.36):
    """Rail between two points, with plain turned posts up close."""
    k = hypot(b[0] - a[0], b[1] - a[1])
    w = m.wall(a, b)
    w.box(k / 2, z, k, .34, .14, TRIM)
    w.box(k / 2, z + h - .16, k, .4, .16, PALE)
    if m.detail:
        n = max(2, round(k / step))
        for i in range(n):
            x, y = w.xy(k * (i + .5) / n)
            m.column(x, y, z + .14, .105, h - .3, TRIM, 5, cap=False)
    else:
        w.box(k / 2, z + .14, k, .12, h - .3, CARVED)


def attic(m):
    """Set-back upper wall, its parapet, balustrade and stone finials."""
    face = offset(STREET, -1.3)
    ring = face + [(-6.25, 9.53)]
    inner = offset(STREET, -1.7) + [(-5.85, 9.13)]
    inner[0] = (-5.85, inner[0][1])
    inner[3] = (inner[3][0], 9.13)
    m.prism(ring, CORNICE, PARAPET, ATTIC, cap=False)
    m.cap(ring, PARAPET, PALE, holes=(inner,))
    m.sides(inner[::-1], 14.1, inner[::-1], PARAPET, REAR)
    m.cap(inner, 14.1, DECK)
    south, corner, east = [m.wall(a, b) for a, b in zip(face, face[1:])]
    x0 = face[0][0]
    y0 = face[2][1]
    yn = 9.53 - y0
    for w, cuts in ((south, (0, south.length)), (corner, (0, corner.length)), (east, (0, yn))):
        w.box((cuts[0] + cuts[1]) / 2, PARAPET - .3, cuts[1] - cuts[0], .5, .3, TRIM, .08)
    # The rail stands above the temple fronts and the corner only.
    sx, ey = -2.2 - x0, 4.0 - y0
    rail = [south.xy(sx + .5, -.2), corner.xy(0, -.2), corner.xy(corner.length, -.2), east.xy(ey - .5, -.2)]
    for a, b in zip(rail, rail[1:]):
        balusters(m, a, b, PARAPET, RAIL - PARAPET)
    spots = [(south, .45, 1.45), (south, sx, 1.75), (south, south.length - .1, 2.75),
             (east, .1, 2.75), (east, ey, 1.75), (east, yn - .45, 1.45)]
    for w, s, h in spots:
        w.box(s, CORNICE, .8, .42, PARAPET - CORNICE, PALE, .1)
        if m.detail:
            w.box(s, CORNICE, .95, .8, .95, TRIM, .12)
            w.box(s, 13.5, .4, .3, .7, CARVED, .35)
        x, y = w.xy(s, -.05)
        if h > 2:
            w.box(s, PARAPET, .78, .78, RAIL - PARAPET, PALE, -.05)
            finial(m, x, y, RAIL, 1.75, w.angle)
        else:
            finial(m, x, y, PARAPET, h, w.angle)
    # A round light and a small gable over the outer bay of each front.
    for w, s in ((south, -4.05 - x0), (east, 5.88 - y0)):
        extrude(w, [(s - 1.15, PARAPET), (s + 1.15, PARAPET), (s, 15.75)], -.4, .3, PALE, COPING)
        disc(w, s, 13.75, .62, .12, TRIM, 14 if m.detail else 8)
        disc(w, s, 13.75, .4, .17, PANE, 14 if m.detail else 8)
        for t in (-1, 1):
            w.box(s + t * .95, 12.75, .24, .2, 1.95, PALE, .06)
        balusters(m, w.xy(s - 1.2, .75), w.xy(s + 1.2, .75), CORNICE, .85, .3)
    dormer(m, corner, corner.length / 2)


def dormer(m, w, s):
    """Framed attic window on the corner, with a shell and its own gable."""
    w.box(s, CORNICE, 2.2, .75, 3.5, ATTIC, .3)
    w.panel(s, 11.95, .95, 1.45, ROOM, .7)
    w.panel(s, 12.65, .95, .07, PALE, .73)
    w.arch(s, 13.6, 1.2, .62, CARVED, .71, 8 if m.detail else 5)
    for t in (-1, 1):
        w.box(s + t * .85, CORNICE, .4, .32, 3.1, PALE, .78)
        w.box(s + t * .85, 14.3, .46, .42, .5, CARVED, .8)
        # Scrolls at the foot are plain wedges with a single round boss.
        wedge = [(s + t * 1.1, 12.4), (s + t * 1.95, 12.4), (s + t * 1.1, 13.9)]
        extrude(w, wedge if t > 0 else [wedge[1], wedge[0], wedge[2]], 0, .34, TRIM)
        if m.detail:
            disc(w, s + t * 1.55, 12.72, .3, .42, CARVED, 10)
        a, b = sorted((s + t * 1.25, s + t * 2.7))
        balusters(m, w.xy(a, .8), w.xy(b, .8), CORNICE, .85, .3)
    w.box(s, 14.8, 2.6, 1.05, .24, TRIM, .38)
    extrude(w, [(s - 1.45, 15.04), (s + 1.45, 15.04), (s, 16.2)], -.5, .98, TRIM, COPING)
    if m.detail:
        w.model.tri(w.pt(s - .95, 15.16, .995), w.pt(s + .95, 15.16, .995), w.pt(s, 15.92, .995), STONE)
    disc(w, s, 16.32, .28, .75, CARVED, 8)


def corner(m, w):
    """Chamfered face: paired pilasters, one arched window and the porch."""
    s, r, n = w.length / 2, .82, 10 if m.detail else 5
    w.panel(s, SHAFT, w.length, ORDER - SHAFT, STONE, -.3)
    w.arch(s, 6.1, 2 * r + .5, 3.25, PALE, -.24, n)
    w.arch(s, 8.1, 2 * r, r + .1, ROOM, -.19, n)
    w.panel(s, 6.1, 2 * r, 1.85, "b7a98f", -.19)       # blank panel below the fanlight
    w.box(s, 7.95, 2 * r + .3, .2, .2, TRIM, -.2)
    w.box(s, 4.85, w.length - .1, .4, .22, TRIM, -.15)
    for t in (-1, 1):
        for d in (1.32, 2.0):
            w.box(s + t * d, 5.07, .46, .3, CAPITAL + .1 - 5.07, PALE, -.18)
            w.box(s + t * d, CAPITAL + .1, .58, .42, .65, CARVED, -.16)
            if m.detail:
                for g in (-.12, 0, .12):
                    w.panel(s + t * d + g, 5.35, .05, 3.5, SHADE, -.024)
        if m.detail:
            disc(w, s + t * 2.75, 8.55, .4, -.12, CARVED, 12)
            disc(w, s + t * 2.75, 8.55, .22, -.06, PALE, 10)
    if m.detail:
        w.box(s, 10.2, 4.2, .1, .6, CARVED, .02)
    porch(m, w, s)


def porch(m, w, s):
    depth, r, spring, floor = 1.25, .92, 3.0, .75
    top, n = 4.35, 10 if m.detail else 6
    # Solid piers with a round-headed passage between them.
    for t in (-1, 1):
        w.box(s + t * 1.6, 0, 1.36, depth + .3, spring, STONE, depth / 2 - .15)
        w.box(s + t * 1.6, 0, 1.5, depth + .45, .95, BASE, depth / 2 - .1)
        for d in (1.22, 1.98):
            w.box(s + t * d, .95, .36, .22, 2.6, PALE, depth + .02)
            w.box(s + t * d, 3.55, .46, .34, .5, CARVED, depth + .02)
    arc = [(s + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    for p, q in zip(arc, arc[1:]):
        m.quad(w.pt(*q, depth), w.pt(*p, depth), w.pt(p[0], top, depth), w.pt(q[0], top, depth), STONE)
        m.quad(w.pt(*p, depth), w.pt(*q, depth), w.pt(*q, -.2), w.pt(*p, -.2), SHADE)
        if m.detail:
            e, f = [(s + (u - s) * 1.22, spring + (v - spring) * 1.22) for u, v in (p, q)]
            m.quad(w.pt(*p, depth + .05), w.pt(*e, depth + .05), w.pt(*f, depth + .05), w.pt(*q, depth + .05), PALE)
    for t in (-1, 1):
        w.box(s + t * 1.6, spring, 1.36, depth + .3, top - spring, STONE, depth / 2 - .15)
    w.box(s, 4.2, 4.7, depth + .4, .5, TRIM, depth / 2 + .05)
    w.box(s, 4.7, 5.0, depth + .7, .26, PALE, depth / 2 + .1, top=COPING)
    # Panelled doors and the glazed fan above them.
    w.panel(s, floor, 2 * r, 2.45, DOOR, .3)
    w.arch(s, spring - .02, 2 * r, r + .02, ROOM, .32, n)
    if m.detail:
        w.panel(s, floor, .05, 2.45, "35161a", .33)
        for t in (-1, 1):
            for i in range(4):
                w.panel(s + t * .45, floor + .18 + i * .57, .56, .4, "7a3339", .33)
    for i in range(4 if m.detail else 2):
        k = 4 if m.detail else 2
        w.box(s, 0, 2.0 + .1 * (k - i), depth + .15 + .34 * (k - i - 1), floor * (i + 1) / k, "a7a49b",
              (depth + .34 * (k - i - 1)) / 2)
    # Open curved gable around a blank carved tablet.
    w.box(s, 4.96, 1.25, .8, 1.15, CARVED, .5)
    if m.detail:
        w.box(s, 5.15, .7, .12, .75, TRIM, .93)
    extrude(w, [(s - 1.0, 6.11), (s + 1.0, 6.11), (s, 6.75)], .0, 1.0, TRIM, COPING)
    for t in (-1, 1):
        hood = [(s + t * .65, 4.96), (s + t * 1.95, 4.96), (s + t * 1.6, 5.4), (s + t * 1.15, 5.68), (s + t * .65, 5.75)]
        extrude(w, hood if t > 0 else hood[::-1], .1, 1.05, TRIM, COPING)
        x, y = w.xy(s + t * 2.15, .85)
        finial(m, x, y, 4.96, 1.45, w.angle)


def sash(m, w, s, z, width, h, lit=False):
    w.panel(s, z - .12, width + .36, h + .26, PALE, .05)
    w.panel(s, z, width, h, ROOM if lit else PANE, .09)
    w.panel(s, z + h / 2 - .04, width, .08, FRAME, .12)
    w.box(s, z - .26, width + .5, .34, .15, TRIM, .1)


def wing(m):
    """Three-storey office wing and the plain rear block beside the lane."""
    ring = [tuple(p) for p in OUTLINE[1:7]] + [(-6.26, 9.53), tuple(OUTLINE[0])]
    m.prism(ring, 0, 13.1, REAR, cap=False)
    m.cap(ring, 13.1, DECK)
    w = m.wall((-12.78, -11.63), (-6.26, -11.63))
    side = m.wall((-12.78, -6.24), (-12.78, -11.63))
    turn = m.wall((-6.26, -11.63), (-6.26, -10.1))
    for q in (w, side, turn):
        k = q.length
        q.panel(k / 2, 0, k, 13.1, STONE, .02)
        extra = .2 if q is not turn else 0
        q.box(k / 2, 0, k + extra, .3, PLINTH, BASE, .02)
        q.box(k / 2, 4.75, k + extra, .3, .28, TRIM, .04)
        q.box(k / 2, 9.55, k + extra, .34, .3, TRIM, .04)
        q.box(k / 2, 12.3, k + extra, .5, .24, TRIM, .1)
        q.box(k / 2, 12.54, k + 2 * extra, .8, .26, PALE, .12)
        q.box(k / 2, 12.8, k, .4, .85, ATTIC, -.18, top=PALE)
    for i, s in enumerate((1.45, 5.07)):
        sash(m, w, s, 2.55, 1.15, 1.95, i == 0)
        sash(m, w, s, 5.85, 1.15, 2.35, i == 1)
        sash(m, w, s, 10.2, 1.15, 1.5)
        extrude(w, [(s - .95, 8.45), (s + .95, 8.45), (s, 9.05)], 0, .3, TRIM)
        if m.detail:
            w.box(s, 5.2, 1.5, .5, .38, TRIM, .2)
            for t in (-.82, .82):
                w.box(s + t, 5.75, .2, .2, 2.7, PALE, .06)
    sash(m, side, 2.7, 5.85, 1.1, 2.3)
    sash(m, side, 2.7, 2.55, 1.1, 1.9)
    sash(m, side, 2.7, 10.2, 1.1, 1.5, True)
    # The tall chimney rises from the middle of the Front Street face.
    s = w.length / 2
    w.box(s, 0, 1.7, .7, 13.65, STONE, .15)
    w.box(s, 13.65, 1.45, 1.0, 3.9, ATTIC, -.05)
    w.box(s, 13.65, 1.75, 1.25, .5, TRIM, -.05)
    w.box(s, 17.25, 1.7, 1.25, .25, TRIM, -.05)
    w.box(s, 17.5, 1.95, 1.5, .28, PALE, -.05, top=COPING)
    if m.detail:
        for t in (-.42, .42):
            w.box(s + t, 14.3, .3, 1.12, 2.8, PALE, -.05)
        for z in (4.75, 9.55, 12.5):
            w.box(s, z, 1.95, .9, .28, TRIM, .18)
    for q in (.4, w.length - .4):
        x, y = w.xy(q, -.2)
        finial(m, x, y, 13.65, 1.45)


def octagon(r, x=2.61, y=-.41):
    return circle(x, y, r / cos(pi / 8), 8, pi / 8)


def roof(m):
    """Glazed octagon with its raised lantern, plus the small roof units."""
    m.prism(octagon(4.7), 14.1, 14.55, PALE)
    low, high = octagon(4.5), octagon(2.23)
    m.sides(low, 14.55, high, 16.35, SKY)
    m.prism(high, 16.35, 17.15, glass("4e5a5d"), cap=False)
    m.prism(octagon(2.5), 17.15, 17.4, metal("8c9291"), bottom=True)
    m.prism(octagon(2.5), 17.4, 17.7, metal("a5aaa7"), roof=octagon(.5))
    bar = "c3cac8"
    for i in range(8):
        a, b, c, d = low[i], low[(i + 1) % 8], high[(i + 1) % 8], high[i]
        m.beam((*a, 14.6), (*d, 16.4), .07, bar, 4 if m.detail else 3)
        if m.detail:
            for t in (.2, .4, .6, .8):
                p = [a[j] + (b[j] - a[j]) * t for j in (0, 1)]
                q = [d[j] + (c[j] - d[j]) * t for j in (0, 1)]
                m.beam((*p, 14.58), (*q, 16.38), .035, bar, 3)
            for t in (.34, .67):
                p = [a[j] + (d[j] - a[j]) * t for j in (0, 1)]
                q = [b[j] + (c[j] - b[j]) * t for j in (0, 1)]
                m.beam((*p, 14.58 + 1.8 * t), (*q, 14.58 + 1.8 * t), .035, bar, 3)
            m.beam((*d, 16.35), (*d, 17.15), .06, bar, 4)
    # Placed by eye on the lower west deck.
    for x, y, a, b, h in ((-14.3, 7.6, 3.6, 2.6, 1.3), (-9.6, 5.2, 1.2, 1.2, .5), (-8.9, 1.0, 1.1, 1.3, .5),
                          (-9.4, -2.4, 1.2, 1.2, .5), (-12.6, 1.6, 1.2, 1.2, .45)):
        m.box(x, y, 13.1, a, b, h, "c4c6c2", top="e4e5e1", bottom=False)
    if m.detail:
        m.column(-8, -5.3, 13.1, .22, .8, metal("9aa09f"), 8)
        m.column(-11.2, -4.6, 13.1, .18, .7, metal("9aa09f"), 8)


def fence(m):
    """Pale iron railing around the shallow area on Front Street."""
    path = [(-5.7, -12.55), (8.35, -12.55), (9.0, -11.0)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        k = w.length
        w.box(k / 2, 0, k, .3, .22, BASE)
        for z in (.32, 1.08):
            w.box(k / 2, z, k, .06, .06, FENCE)
        if m.detail:
            n = max(1, round(k / 1.55))
            for i in range(n + 1):
                w.box(k * i / n, .2, .1, .1, 1.0, FENCE)
            for i in range(n * 5):
                if (i + 1) % 5:
                    w.box(k * (i + 1) / (n * 5), .36, .035, .035, .74, FENCE, top=False)
        else:
            w.box(k / 2, .36, k, .03, .72, "c9c1a8")


def build(m):
    south, chamfer, east = [m.wall(a, b) for a, b in zip(STREET, STREET[1:])]
    core = offset(STREET, GLAZE - .02) + [(-6.25, 9.53)]
    m.prism(core, 0, ORDER, REAR, cap=False)
    plinth = offset(STREET, .1) + [(-6.25, 9.53)]
    m.prism(plinth, 0, PLINTH, BASE, cap=False)
    m.prism(offset(STREET, .2) + [(-6.25, 9.53)], PLINTH, SHAFT, TRIM, bottom=True)
    if m.detail:
        for w in m.walls(plinth)[:3]:
            for z in (.7, 1.42):
                w.panel(w.length / 2, z, w.length, .06, SHADE, .012)
    # Window and pilaster centers along each front, from the City massing.
    fronts = ((south, 6.25, (-4.04, -.97, 2.1, 5.17), (-5.57, -2.5, .57, 3.64, 6.7), (1,), (0, 2)),
              (east, 6.37, (-3.34, -.27, 2.81, 5.88), (-4.88, -1.8, 1.27, 4.35, 7.42), (0, 2), (3,)))
    for w, o, windows, orders, lit, low in fronts:
        ends = (0, w.length)
        for i, s in enumerate(windows):
            bay(m, w, s + o, i in lit, i in low)
        a, b = windows[0] + o - BAY / 2, windows[-1] + o + BAY / 2
        for e, f in ((ends[0], a), (b, ends[1])):
            if f - e > .02:
                w.panel((e + f) / 2, SHAFT, f - e, ORDER - SHAFT, STONE, WALL)
        for i, s in enumerate(orders):
            outer = i == 0 if w is south else i == 4
            pilaster(m, w, s + o, front=-.25 if outer else 0., drop=not outer)
    # Solid stone from the last pilaster to the chamfer and party wall.
    south.box(13.85, SHAFT, 1.33, .6, ORDER - SHAFT, STONE, -.31)
    east.box(.47, SHAFT, .93, .6, ORDER - SHAFT, STONE, -.31)
    corner(m, chamfer)
    entablature(m)
    for w, s in ((south, 2.1 + 6.25), (east, -.27 + 6.37)):
        pediment(m, w, s)
        w.box(s, 10.16, 5.6, .12, .62, SIGN, .0)       # blank name panel
        if m.detail:
            w.box(s, 10.1, 5.76, .1, .74, TRIM, -.02)
    attic(m)
    wing(m)
    roof(m)
    fence(m)
    x, y = chamfer.xy(chamfer.length / 2, 1.9)
    m.light(x, y, 2.9, 4.5, "ffc987")
