"""MaRS Centre heritage building, 1913, the former College Street Wing.

The origin is under the cupola. College Street is on the negative Y side, so
local +X runs west. Plan and tier heights follow the City of Toronto massing.
"""
from art import ashlar, brick, glass, leaf, metal, warm

PLACE = dict(
    name="MaRS Centre Heritage Building",
    at=[-79.38867374, 43.65993616],
    angle=196.77,
    group="attraction",
    view=[0, -1, 13, 18.2, 56, 196],
    detail=60,
    replace=[[[-68.5, -2.1], [-52.6, -2.1], [-52.6, -4.6], [-45.4, -4.6], [-45.4, -2.1],
              [-4.7, -2.1], [-4.7, -7.0], [4.7, -7.0], [4.7, -2.1], [45.4, -2.1], [45.4, -4.6], [52.6, -4.6], [52.6, -2.1], [68.5, -2.1],
              [68.5, 13.4], [-68.5, 13.4]]],
    lot=dict(ground=[-69.8, -13, 69.8, 13.9]),
)

BRICK = brick("8c755b")
DARK = brick("76624c")
STONE = ashlar("cfbd9f")
TRIM = "cdbb9d"
ROOF = "a0968a"
PANE = glass("34424d")
LAMP = warm("34424d")
SASH = "2f3a42"
BLUE = glass("7f9fae")
IRON = metal("272b2e")
COPPER = "709a88"
LEAD = metal("8d969d")

PARAPET, TOWER, CENTRE = 20.8, 24.6, 24.6     # survey tiers
LIFT = 28.6                                   # survey, cupola base
BELT, TERRACE = 8.7, 9.05
REAR = 13.4
INNER = [6.9, 9.8, 12.7, 15.6]                # surveyed window axes
LINK = [19.6, 22.5, 25.4, 28.3]
WING = [35.4, 38.3, 41.2, 44.1, 54.0, 56.9, 59.8, 62.7]


def occupied(i, floor, side):
    return (i * 7 + floor * 11 + (5 if side > 0 else 0)) % 9 in (1, 5)


def offset(ring, d):
    """Move every edge of a counterclockwise right-angled ring outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        dx = dy = 0
        for (px, py), (qx, qy) in ((a, (x, y)), ((x, y), b)):
            if abs(qx - px) > abs(qy - py):
                dy = -d if qx > px else d
            else:
                dx = d if qy > py else -d
        out.append((x + dx, y + dy))
    return out


def rect(a, s, b, n):
    a, b = min(a, b), max(a, b)
    return [(a, s), (b, s), (b, n), (a, n)]


def mass(m, ring, z, top, tint=BRICK, drop=.9, lip=.4):
    """Walls, a stone coping and a roof sunk behind the parapet."""
    m.prism(ring, z, top, tint, cap=False)
    inner = offset(ring, -lip)
    for i in range(len(ring)):
        j = (i + 1) % len(ring)
        a, b, c, d = ring[i], ring[j], inner[j], inner[i]
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), STONE)
        m.quad((*c, top - drop), (*d, top - drop), (*d, top), (*c, top), DARK)
    m.cap(inner, top - drop, ROOF)


def course(m, ring, z, h, out, tint=STONE, cap=None):
    m.prism(offset(ring, out), z, z + h, tint, cap=cap, bottom=out > .3)


def cornice(m, ring, z, k=1.0):
    if m.detail:
        course(m, ring, z, .3, .28 * k)
    course(m, ring, z + .3, .45, .7 * k)


def orders(m, ring, jog=0.0):
    """Raised base, belt course, terra cotta frieze and main cornice."""
    course(m, ring, 0, 2.3, .16, DARK)
    if m.detail:
        course(m, ring, 2.3, .22, .24)
    course(m, ring, BELT + jog, .4, .22)
    course(m, ring, 17.45, 1.05, .1)
    cornice(m, ring, 18.5 + jog)


def front(m, a, b, y):
    a, b = min(a, b), max(a, b)
    return m.wall((a, y), (b, y)), -a


def sash(m, w, s, z, wide, h, lit=False, head="flat", out=.05):
    """Six-over-six sash with its stone head and sill."""
    tint = LAMP if lit else PANE
    if head in ("arch", "segment"):
        n = 8 if m.detail else 4
        if m.detail:
            w.arch(s, z - .05, wide + .5, h + .35, STONE if head == "segment" else DARK, out - .02, n)
        w.arch(s, z, wide, h, tint, out, n)
    else:
        w.panel(s, z, wide, h, tint, out)
    if not m.detail:
        return
    w.panel(s, z + h * .48, wide, .09, SASH, out + .03)
    rise = h - (wide / 2 if head != "flat" else 0)
    for t in (-1 / 6, 1 / 6):
        w.panel(s + wide * t, z, .045, rise, SASH, out + .03)
    for t in (.24, .74):
        w.panel(s, z + h * t, wide, .045, SASH, out + .025)
    w.box(s, z - .24, wide + .4, .34, .2, STONE)
    if head == "flat":
        for t in (-.42, 0, .42):
            w.panel(s + wide * t, z + h, .27, .55, TRIM, out + .02)
    elif head == "arch":
        w.panel(s, z + h - .05, .28, .5, TRIM, out + .04)
        for t in (-1, 1):
            w.panel(s + t * (wide / 2 + .2), z + rise - .15, .4, .28, TRIM, out + .02)


def glazed(m, w, s, z, wide, h, cols=3, rows=2, lit=(), out=.06):
    """Contemporary glazed bay with only a few occupied panes."""
    w.panel(s, z, wide, h, BLUE, out)
    for c, r in lit:
        w.panel(s - wide / 2 + wide * (c + .5) / cols, z + h * r / rows + .08,
                wide / cols - .12, h / rows - .16, LAMP, out + .03)
    if m.detail:
        for i in range(cols + 1):
            w.panel(s - wide / 2 + wide * i / cols, z, .09, h, SASH, out + .05)
        for i in range(rows + 1):
            w.panel(s, z + h * i / rows - .04, wide, .09, SASH, out + .055)


def balcony(m, w, s, z, wide):
    w.box(s, z - .2, wide, .8, .2, IRON, out=.4)
    if m.detail:
        w.box(s, z + .95, wide, .07, .06, IRON, out=.77)
        for i in range(14):
            w.panel(s - wide / 2 + wide * (i + .5) / 14, z, .05, .95, IRON, .77)


def quoins(m, w, spots):
    if m.detail:
        for s in spots:
            for i in range(11):
                if abs(2.9 + i * 1.3 - BELT) > .6:
                    w.panel(s, 2.9 + i * 1.3, .85, .34, TRIM, .04)


def gable(m, x, half, y, z, rise, back, tint=BRICK):
    """Solid triangular pediment with raking stone cornices."""
    a, b, c = (x - half, y, z), (x + half, y, z), (x, y, z + rise)
    m.tri(a, b, c, tint)
    e, f, g = [(p[0], back, p[2]) for p in (a, b, c)]
    m.tri(f, e, g, tint)
    m.quad(b, f, g, c, LEAD)
    m.quad(e, a, c, g, LEAD)
    r = .3
    for p in (a, b):
        m.beam((p[0], y - .1, z + .05), (x, y - .1, z + rise), r, TRIM, 4)


def centre(m):
    # Centre block with the shallow entrance frontispiece.
    y, f = -2.2, -3.1
    ring = [(-18.3, y), (-4.6, y), (-4.6, f), (4.6, f), (4.6, y), (18.3, y), (18.3, REAR), (-18.3, REAR)]
    mass(m, ring, 0, CENTRE)
    orders(m, ring, .02)
    cornice(m, ring, 22.5, .75)
    for side in (-1, 1):
        w, o = front(m, side * 4.6, side * 18.3, y)
        for i, x in enumerate(INNER):
            s = side * x + o
            sash(m, w, s, 4.0, 1.25, 3.5, occupied(i, 0, side), "arch")
            sash(m, w, s, 10.3, 1.2, 2.9, occupied(i, 1, side))
            sash(m, w, s, 14.1, 1.2, 2.55, occupied(i, 2, side))
            sash(m, w, s, 19.95, 1.25, 1.9, occupied(i, 3, side), "segment")
        for x in (5.4, 8.35, 11.25, 14.15, 17.2):
            s = side * x + o
            w.panel(s, 9.15, .95, 8.3, DARK if m.detail else BRICK, .1)
            if m.detail:
                w.panel(s, 9.15, 1.1, .45, TRIM, .14)
                w.panel(s, 16.95, 1.1, .45, TRIM, .14)
                w.box(s, 20.0, .42, .24, 2.1, TRIM)
                w.box(s, 21.5, .66, .34, .55, TRIM)
        # The exposed return, one bay deep.
        w = m.wall((18.3, y), (18.3, REAR)) if side > 0 else m.wall((-18.3, REAR), (-18.3, y))
        s = 3.1 if side > 0 else w.length - 3.1
        for k, (z, h) in enumerate(((10.3, 2.9), (14.1, 2.55), (19.95, 1.9))):
            sash(m, w, s, z, 1.3, h, k == (1 if side > 0 else 2), "segment" if k == 2 else "flat")

    w, o = front(m, -4.6, 4.6, f)
    glazed(m, w, o, 9.6, 3.3, 3.6, lit=((1, 0),))
    glazed(m, w, o, 13.7, 3.3, 3.6, lit=((0, 0), (1, 0)))
    balcony(m, w, o, 13.6, 3.9)
    for i in (-1, 0, 1):
        w.panel(o + i * 1.25, 19.9, .95, 1.7, LAMP if i == 1 else PANE, .06)
        if m.detail:
            w.panel(o + i * 1.25, 20.7, .95, .07, SASH, .09)
            w.panel(o + i * 1.25, 19.9, .06, 1.7, SASH, .09)
    for s in (-3.9, -2.6, 2.6, 3.9):
        w.panel(o + s, 9.15, .85, 8.3, DARK if m.detail else BRICK, .1)
        if m.detail:
            w.panel(o + s, 16.95, 1, .45, TRIM, .14)
            w.box(o + s, 20.0, .42, .26, 2.1, TRIM)
    gable(m, 0, 4.7, f - .12, 23.3, 2.75, -2.85)
    porch(m, f)


def porch(m, f):
    """Tuscan entrance porch, stair and the two long ramps."""
    m.box(0, -5.6, 0, 8.4, 5.0, 1.5, STONE)
    n = 10 if m.detail else 5
    for x in (-2.55, -1.65, 1.65, 2.55):
        m.column(x, -4.05, 1.5, .3, 5.6, STONE, n, .25, cap=False)
        if m.detail:
            m.box(x, -4.05, 1.5, .78, .78, .55, STONE)
            m.box(x, -4.05, 6.95, .68, .68, .2, STONE)
    m.box(0, (f - 4.6) / 2, 7.1, 6.5, 1.6, .9, STONE)
    m.box(0, (f - 4.75) / 2, 8.0, 6.9, 1.85, .3, STONE)
    m.box(0, (f - 4.4) / 2, 8.3, 6.1, 1.4, .8, STONE)
    w = m.wall((-3.2, f), (3.2, f))
    w.panel(3.2, 1.5, 5.6, 5.6, STONE, .08)
    w.panel(3.2, 1.5, 2.2, 5.0, SASH, .14)
    w.panel(3.2, 4.4, 1.9, 1.9, LAMP, .18)
    for s in (2.7, 3.7):
        w.panel(s, 1.9, .75, 2.1, LAMP, .18)
    m.light(0, -4.6, 5.8, 5, "ffcb8a")
    steps = 6 if m.detail else 3
    for i in range(steps):
        h = 1.5 * (steps - i - 1) / steps
        if h:
            m.box(0, -8.1 - (i + .5) * 2.0 / steps, 0, 5.4, 2.0 / steps, h, STONE, bottom=False)
    for side in (-1, 1):
        a, b, s, n = side * 4.2, side * 22, -7.0, -5.2
        top = [(a, s, 1.5), (b, s, .1), (b, n, .1), (a, n, 1.5)]
        m.quad(*(top if side > 0 else top[::-1]), "b8b1a5")
        for y, flip in ((s, side < 0), (n, side > 0)):
            p = [(a, y, 0), (b, y, 0), (b, y, .1), (a, y, 1.5)]
            m.quad(*(p[::-1] if flip else p), STONE)
        if m.detail:
            m.beam((a, s, 2.45), (b, s, 1.05), .05, metal("aeb4b5"), 4)
            for i in range(10):
                t = i / 9
                z = 1.5 - 1.4 * t
                m.beam((a + (b - a) * t, s, z), (a + (b - a) * t, s, z + .95), .035, metal("aeb4b5"), 4)


def links(m, side):
    a, b = side * 18.3, side * 29.5
    y = -1.8
    ring = rect(a, y, b, 4.3)
    m.prism(ring, 0, TERRACE, BRICK, cap=ROOF)
    course(m, ring, 0, 2.3, .16, DARK)
    w, o = front(m, a, b, y)
    mid = w.length / 2
    w.box(mid, BELT, w.length, .5, .35, STONE)
    # Terra cotta balustrade over the first floor.
    w.box(mid, 9.9, w.length, .4, .2, TRIM, out=-.2)
    w.box(mid, 9.05, w.length, .4, .14, TRIM, out=-.2)
    if m.detail:
        for i in range(5):
            w.box(.35 + i * (w.length - .7) / 4, 9.05, .7, .44, 1.05, TRIM, out=-.2)
        for i in range(32):
            if i % 8 not in (0, 7):
                w.panel((i + .5) * w.length / 32, 9.19, .16, .71, TRIM, 0)
    else:
        w.panel(mid, 9.19, w.length, .71, "b5a58a", 0)
    # Set-back upper storeys and the contemporary glass roof storey.
    back = rect(a, 4.3, b, REAR)
    m.prism(back, 0, 17, BRICK, cap=ROOF)
    course(m, back, 16.4, .5, .2)
    glassy = rect(side * 18.4, 5.0, side * 28.8, REAR - .3)
    m.prism(glassy, 17, 21.6, BLUE, cap=ROOF)
    course(m, glassy, 21.4, .25, .12, metal("b9c2c5"), ROOF)
    u, p = front(m, a, b, 4.3)
    g, q = front(m, side * 18.4, side * 28.8, 5.0)
    for i in range(5 if m.detail else 0):
        g.panel(g.length * i / 4, 17, .1, 4.4, metal("b9c2c5"), .05)
    g.panel(side * 25.4 + q, 17.3, 2.3, 1.9, LAMP, .04)
    for i, x in enumerate(LINK):
        sash(m, w, side * x + o, 4.0, 1.2, 2.9, occupied(i + 2, 0, side))
        if i < 3 or side < 0:
            sash(m, u, side * x + p, 10.1, 1.35, 2.7, occupied(i + 1, 1, side), "arch")
            sash(m, u, side * x + p, 14.2, 1.2, 1.35, occupied(i + 3, 2, side))


def pavilion(m, side, a, b, back, end):
    """Tall quoined corner block with niches in its attic."""
    y = -2.1
    ring = rect(side * a, y, side * b, back)
    mass(m, ring, 0, TOWER, drop=.6)
    orders(m, ring, .04)
    cornice(m, ring, 23.0, .65)
    w, o = front(m, side * a, side * b, y)
    s = w.length / 2
    key = 7 if end else 4
    sash(m, w, s, 4.0, 1.3, 3.5, occupied(key, 0, side), "arch")
    sash(m, w, s, 10.3, 1.25, 2.9, occupied(key, 1, side))
    sash(m, w, s, 14.1, 1.25, 2.55, occupied(key, 2, side))
    sash(m, w, s, 20.5, .75, 1.7, False, "arch")
    quoins(m, w, (.5, w.length - .5))
    if m.detail:
        for t in (-1.45, 1.45):
            w.panel(s + t, 20.4, .62, 1.7, TRIM, .05)
            w.arch(s + t, 20.6, .36, 1.2, DARK, .08, 5)
    # Side of the attic, and the full end wall on the outer blocks.
    x = side * b if end else side * a
    outward = side if end else -side
    u = m.wall((x, y), (x, back)) if outward > 0 else m.wall((x, back), (x, y))
    at = (lambda v: v) if outward > 0 else (lambda v: u.length - v)
    if end:
        for i, v in enumerate((2.2, 5.6)):
            for k, (z, h) in enumerate(((4.0, 3.2), (10.3, 2.9), (14.1, 2.55))):
                sash(m, u, at(v), z, 1.25, h, occupied(i + 2, k, side))
        sash(m, u, at(1.9), 20.5, .75, 1.7, False, "arch")
        for v in (6.0, 8.6, 11.2):
            u.arch(at(v), 19.7, 1.8, 2.9, "2b2f31", .06, 8 if m.detail else 4)
    else:
        for v in (2.0, 4.4):
            sash(m, u, at(v), 20.5, .75, 1.7, False, "arch")


def wing(m, side):
    y, f = -.95, -4.55
    a, b, c, d = 34.1, 45.4, 52.6, 64.0
    if side > 0:
        ring = [(a, y), (b, y), (b, f), (c, f), (c, y), (d, y), (d, REAR), (a, REAR)]
    else:
        ring = [(-d, y), (-c, y), (-c, f), (-b, f), (-b, y), (-a, y), (-a, REAR), (-d, REAR)]
    mass(m, ring, 0, PARAPET)
    orders(m, ring)
    pavilion(m, side, 29.5, 34.1, 4.1 if side > 0 else 7.7, False)
    pavilion(m, side, 64.0, 68.5, REAR, True)
    # Stair towers behind the inner corner blocks.
    lo, top = (4.1, 29.7) if side > 0 else (7.7, 29.0)
    shaft = rect(side * 28.9, lo, side * 34.2, 11.5)
    mass(m, shaft, 0, top, drop=.5)
    course(m, shaft, top - 1.4, .3, .22)
    m.prism(rect(side * 29.5, 11.5, side * 34.1, REAR), 0, 20.3, BRICK, cap=ROOF)
    w = m.wall((shaft[0][0], lo), (shaft[1][0], lo))
    for s in (1.5, 3.8):
        sash(m, w, s, 25.8, .75, 1.5, False, "arch")

    for p, q, bays in ((a, b, WING[:4]), (c, d, WING[4:])):
        w, o = front(m, side * p, side * q, y)
        for x in bays:
            i = WING.index(x)
            s = side * x + o
            sash(m, w, s, 4.0, 1.25, 3.4, occupied(i, 0, side), "arch")
            sash(m, w, s, 10.3, 1.2, 2.9, occupied(i, 1, side))
            sash(m, w, s, 14.1, 1.2, 2.55, occupied(i, 2, side))
    w, o = front(m, side * b, side * c, f)
    s = w.length / 2
    if side > 0:
        # West: tripartite windows under a pediment.
        for k, (z, h) in enumerate(((4.0, 3.4), (10.3, 2.9), (14.1, 2.7))):
            sash(m, w, s, z, 2.1, h, k == 1)
            if m.detail:
                for t in (-.62, .62):
                    w.panel(s + t, z, .12, h, TRIM, .1)
        gable(m, 49.0, 3.7, f - .1, 19.3, 2.3, f + .9)
        quoins(m, w, (.5, w.length - .5))
    else:
        # East: three glazed bays between brick piers, below a raised parapet.
        for z, lit in ((3.4, ((0, 0),)), (9.6, ((1, 0),)), (13.7, ())):
            glazed(m, w, s, z, 3.7, 4.9 if z < 4 else 3.5, 2, 2, lit)
        balcony(m, w, s, 9.4, 4.2)
        balcony(m, w, s, 13.6, 4.2)
        m.box(-49.0, f + .3, PARAPET, 3.4, .6, .75, BRICK, top=STONE)
    for e, face in ((b, -side), (c, side)):
        x = side * e
        u = m.wall((x, f), (x, y)) if face > 0 else m.wall((x, y), (x, f))
        for k, (z, h) in enumerate(((4.0, 3.4), (10.3, 2.9), (14.1, 2.55))):
            sash(m, u, u.length / 2, z, 1.15, h, k == 2 and e == b, "arch" if k == 0 else "flat")


def cupola(m):
    n = 24 if m.detail else 12
    base = rect(-3.8, -2.8, 3.8, 5.0)
    m.prism(base, CENTRE - .9, LIFT, BRICK, cap=ROOF)
    course(m, base, LIFT - .1, .35, .22, cap=ROOF)
    m.prism(rect(-3.45, 5.0, 3.45, 12.8), CENTRE - .9, LIFT - .1, BRICK, cap=ROOF)
    course(m, rect(-3.45, 5.0, 3.45, 12.8), LIFT - .3, .28, .12, cap=ROOF)
    if m.detail:
        m.box(1.4, 11.3, LIFT - .05, 1.4, 1.4, .45, metal("d6dad8"), top=BLUE)
        m.box(-1.3, 9.8, LIFT - .05, 1.3, 1.6, .45, metal("d6dad8"), top=BLUE)
    z = LIFT + .25
    # Four doorway bays around an octagonal drum, with columns on the diagonals.
    m.column(0, 0, z, 2.75, 6.1, STONE, 8, phase=.3927, cap=False)
    for (dx, dy) in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        px, py = -dy, dx
        w = m.wall((dx * 3.15 - px * 1.25, dy * 3.15 - py * 1.25), (dx * 3.15 + px * 1.25, dy * 3.15 + py * 1.25))
        m.box(dx * 2.4, dy * 2.4, z, 1.5 if dx else 2.5, 2.5 if dx else 1.5, 6.1, STONE)
        w.panel(1.25, z + .1, 1.25, 4.0, LAMP if dy < 0 else PANE, .05)
        w.panel(1.25, z + 4.75, 1.25, .75, COPPER, .05)
        if m.detail:
            w.panel(1.25, z + 2.7, 1.25, .1, SASH, .08)
            w.panel(1.25, z + .1, .08, 2.6, SASH, .08)
            for t in (.94, 1.56):
                w.panel(t, z + .1, .05, 4.0, SASH, .08)
            for t in (.3, 2.2):
                w.panel(t, z, .42, 6.1, TRIM, .07)
            w.box(1.25, z + .95, 2.0, .06, .07, IRON, out=.5)
            for i in range(9):
                w.panel(.33 + i * .23, z, .04, .95, IRON, .5)
        # Entablature breaks forward over each doorway.
        for h0, h1, e, tint in ((6.1, .75, .1, STONE), (6.85, .4, .45, STONE), (7.25, 1.3, -.05, COPPER)):
            r = 3.15 + e
            m.box(dx * r / 2, dy * r / 2, z + h0, r if dx else 2.5 + 2 * e, 2.5 + 2 * e if dx else r, h1, tint)
    k = 8 if m.detail else 5
    for sx in (-1, 1):
        for sy in (-1, 1):
            for x, y in ((2.55, 1.75), (1.75, 2.55)):
                m.column(sx * x, sy * y, z, .27, 6.1, STONE, k, .23, cap=False)
            m.box(sx * 2.25, sy * 2.25, z + 6.1, 1.25, 1.25, 1.1, STONE)
            m.box(sx * 2.25, sy * 2.25, z + 7.2, 1.0, 1.0, .7, COPPER)
            # Copper-capped scroll buttresses on the brick base.
            m.box(sx * 3.35, sy * 2.35, z, .9, .9, .8, BRICK, top=COPPER)
    m.column(0, 0, z + 6.1, 3.0, 2.3, COPPER, 8, phase=.3927)
    m.column(0, 0, z + 8.4, 3.15, .4, LEAD, n, 2.85)
    m.dome(0, 0, z + 8.8, 2.75, 3.0, LEAD, n, 7 if m.detail else 4)
    if m.detail:
        from math import cos, pi, sin, tau
        for i in range(8):
            a = tau * (i + .5) / 8
            path = [(2.78 * cos(t) * cos(a), 2.78 * cos(t) * sin(a), z + 8.8 + 3.02 * sin(t))
                    for t in (pi * j / 10 for j in range(6))]
            m.rail(path, .06, metal("a4acb1"), 4)


def rear(m):
    """Plain windows on the courtyard side, now facing a glazed atrium."""
    w = m.wall((68.5, REAR), (-68.5, REAR))
    axes = [x * s for s in (-1, 1) for x in INNER + LINK[:3] + WING[::2] + [2.3, 49.0]]
    for i, x in enumerate(sorted(axes)):
        for k, (z, h) in enumerate(((4.0, 2.9), (10.3, 2.7), (14.1, 2.4))):
            w.panel(68.5 - x, z, 1.25, h, LAMP if occupied(i, k, 1) else PANE, .05)
            if m.detail:
                w.panel(68.5 - x, z + h * .48, 1.25, .08, SASH, .08)
                w.panel(68.5 - x, z - .2, 1.6, .2, TRIM, .08)


def rooftop(m):
    unit = metal("adb1b0")
    for x, y, a, b, h in ((40.2, 3.0, 2.4, 2.0, 1.5), (44.0, 10.4, 7.5, .7, 1.1), (-37.8, 1.6, 2.6, 2.2, 1.5),
                          (-46.5, 9.6, 8.0, .7, 1.1), (56.5, 6.0, 2.6, 2.6, .5)):
        m.box(x, y, PARAPET - .9, a, b, h, unit)
    for x in (-9.5, 8.6):
        m.box(x, 11.2, CENTRE - .9, 1.7, 1.7, 1.2, unit)


def garden(m):
    paving, hedge = "b5afa4", leaf("4e6b3c")
    m.box(0, -11.5, 0, 6.4, 2.9, .06, paving, bottom=False)
    for side in (-1, 1):
        m.box(side * 45.5, -7.6, 0, 47, 1.7, .05, paving, bottom=False)
        m.box(side * 13.2, -9.6, 0, 17.5, .9, .95, hedge, bottom=False)
        for x in (28.5, 40.0, 58.0):
            m.box(side * x, -6.1, 0, 9.0, .9, .85, hedge, bottom=False)
        for x in (4.0, 26.0, 48.0):
            if m.detail:
                m.beam((side * x, -9.0, 0), (side * x, -9.0, 3.3), .06, IRON, 5)
            m.dome(side * x, -9.0, 3.3, .24, .26, warm("eee5d0"), 6, 2)
            m.light(side * x, -9.0, 3.4, 3.4, "ffd6a0", True)


def build(m):
    centre(m)
    for side in (-1, 1):
        links(m, side)
        wing(m, side)
    cupola(m)
    rear(m)
    rooftop(m)
    garden(m)
