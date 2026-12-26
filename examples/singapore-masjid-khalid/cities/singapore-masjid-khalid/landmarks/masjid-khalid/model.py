"""Masjid Khalid, 130 Joo Chiat Road. +X follows the prayer hall's long cross axis.

The hall is turned about 24 degrees from the compass. Both streets run across
that frame, so at() converts street distances (toward Onan Road, along it).
"""
from math import cos, pi, sin

from art import (edges, glass, leaf, metal, pavers,
                 shingle, warm)

EAST, NORTH = .514, .856


def at(u, v):
    return (EAST*u - NORTH*v, NORTH*u + EAST*v)


STREET = 1.031  # street-square boxes, radians in the hall frame
HALL = [(-14.5, -22.3), (-1.5, -22.3), (-1.5, -13), (2.4, -13), (2.4, -5.6),
        (5.1, -5.6), (5.1, 5.4), (-14.5, 5.4), (-14.5, -1.8), (-17, -1.8),
        (-17, -13), (-14.5, -13)]
ANNEXE = [(-12, 8.2), (11.8, 8.2), (11.8, 12), (7.1, 12), (7.1, 14.8),
          (2.4, 14.8), (2.4, 17.6), (-4.2, 17.6), (-4.2, 13), (-12, 13)]
CANOPY = [at(-35.4, 13.6), at(-35.4, -8.4), at(-23, -8.4), at(-14, 9), at(-14, 13.6)]
LOT = [at(-37, 14.4), at(-37, -9.2), at(-24, -9.2), at(-20, -12), at(-8, -10.4),
       at(21.4, -10), at(21.4, 15.6), at(2, 18)]

PLACE = dict(
    name="Masjid Khalid",
    at=[103.89914, 1.31355],
    angle=-24.2,
    view=[0, 1, 6, 19.7, 58, 246],
    replace=[HALL, ANNEXE, CANOPY],
    lot=dict(ground=LOT, surface="plaza"),
)

CREAM = "e6d8bf"
STONE = "d8c4a4"
TRIM = "c9ab84"
LATTICE = "bfa583"
GREY = "a19d9c"
SCREEN = "e0cf9f"
PIER = "b08d66"
TILE = shingle("b9583c")
RIDGE = "d27a58"
GREEN = "1f6b4b"
DOME = metal("24784f")
PANE = glass("37505c")
LIT = warm("8b9a94")
FRAME = "8a9397"
DARK = "3b3a38"

LOW, PARAPET, TOP = 4.9, 17.7, 18.5


def inset(ring, d):
    """Offset a counterclockwise right-angled outline inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        for p, q in ((a, (x, y)), ((x, y), b)):
            dx, dy = q[0]-p[0], q[1]-p[1]
            if abs(dx) > abs(dy):
                yy = y + (d if dx > 0 else -d)
            else:
                xx = x - (d if dy > 0 else -d)
        out.append((xx, yy))
    return out


def sheet(m, wall, points, tint, out):
    """A convex panel in wall coordinates, counterclockwise from outside."""
    p = [wall.pt(s, z, out) for s, z in points]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def ogive(s, z, w, h, n=4):
    """A pointed arch, centred on s."""
    spring = z+h-w*sin(pi/3)
    side = [(s-w/2+w*cos(pi/3*i/n), spring+w*sin(pi/3*i/n)) for i in range(n+1)]
    return ([(s-w/2, z), (s+w/2, z)] + side
            + [(2*s-a, b) for a, b in side[-2::-1]])


def finial(m, x, y, z, k=1):
    m.column(x, y, z, .07*k, .75*k, "d9d3bd", 6)
    ring = [(x+.27*k*cos(a), y, z+(1.02+.27*sin(a))*k)
            for a in (pi/2+.65+i*(2*pi-1.3)/6 for i in range(7))]
    m.rail(ring, .055*k, "e6dfc6", 4)


# ------------------------------------------------------- conserved hall

def hip(m, ring, crest, eave, tint=TILE):
    """Four-sided roof. Corners run counterclockwise, crest holds one point each."""
    for i in range(4):
        j = (i+1) % 4
        a, b, c, d = (*ring[i], eave), (*ring[j], eave), crest[j], crest[i]
        if c == d:
            m.tri(a, b, c, tint)
        else:
            m.quad(a, b, c, d, tint)
        m.beam((*ring[i], eave+.05), (crest[i][0], crest[i][1], crest[i][2]+.05),
               .13, RIDGE, 4)


def hall(m):
    m.prism(HALL, 0, 4.75, CREAM, cap=False)
    m.prism(HALL, 4.75, 5.15, GREEN, cap=False)
    # East lean-to stays below the tiled eaves.
    m.cap([(2.3, -5.6), (5.1, -5.6), (5.1, 5.4), (2.3, 5.4)], 5.15, "9d9a92")
    base = 11.0
    cx, cy, r = -6, -3.9, 2.45
    top = [(cx-r, cy-r, base), (cx+r, cy-r, base), (cx+r, cy+r, base), (cx-r, cy+r, base)]
    hip(m, [(-15.1, -13.5), (3, -13.5), (3, 6), (-15.1, 6)], top, 5.1)
    a, b = (-8, -16.2, 9.9), (-8, -4, 9.9)
    hip(m, [(-15.1, -22.9), (-.9, -22.9), (-.9, -9), (-15.1, -9)], [a, a, b, b], 5.1)
    a, b = (-12.9, -7.4, 8.8), (-6, -7.4, 8.8)
    hip(m, [(-17.6, -13.5), (-9, -13.5), (-9, -1.3), (-17.6, -1.3)], [a, b, b, a], 5.1)
    m.beam((-8, -16.2, 9.95), (-8, -6, 9.95), .16, RIDGE, 4)
    m.beam((-12.9, -7.4, 8.85), (-8, -7.4, 8.85), .16, RIDGE, 4)
    # Cupola with its stepped cornice and pointed onion dome.
    m.box(cx, cy, base-.2, 4.7, 4.7, .75, CREAM)
    m.box(cx, cy, base+.55, 5.3, 5.3, .28, TRIM)
    z = base+.83
    m.column(cx, cy, z, 1.55, .35, CREAM, 16)
    m.lathe(cx, cy, [(1.5, z+.3), (2.02, z+.75), (2.15, z+1.25), (1.98, z+1.8),
                     (1.45, z+2.3), (.75, z+2.68), (.3, z+3.05), (.1, z+3.6)],
            DOME, 28 if m.detail else 12)
    finial(m, cx, cy, z+3.5)
    for wall, count in ((m.wall(HALL[0], HALL[1]), 3), (m.wall(HALL[1], HALL[2]), 2),
                        (m.wall(HALL[3], HALL[4]), 2), (m.wall(HALL[5], HALL[6]), 3),
                        (m.wall(HALL[8], HALL[7]), 0), (m.wall(HALL[9], HALL[10]), 3),
                        (m.wall(HALL[11], HALL[0]), 3), (m.wall(HALL[7], HALL[8]), 2)):
        for i in range(count):
            step = wall.length/count
            s = step*(i+.5)
            wall.panel(s, 1.25, step-.8, 2.9, LIT if (i+count) % 3 == 1 else PANE, .05)
            if m.detail:
                wall.box(s, 1.1, step-.7, .14, .14, TRIM, .07)
                for j in range(1, 3):
                    wall.box(s+(step-.8)*(j/3-.5), 1.25, .07, .06, 2.9, "5a4a3c", .08)
                for j in range(3):
                    w = (step-.8)/3
                    q = s+w*(j-1)
                    for a, b in (((q-w/2, 3.1), (q, 3.85)), ((q, 3.85), (q+w/2, 3.1))):
                        m.beam(wall.pt(*a, .1), wall.pt(*b, .1), .045, TRIM, 4)


# --------------------------------------------------------- 2022 annexe

def grid(m, wall, s0, s1, z0, z1, cols, rows, seed):
    """Glazed bay with a few occupied panes, the same ones at any distance."""
    m_s, w = (s0+s1)/2, s1-s0
    wall.panel(m_s, z0, w, z1-z0, PANE, .04)
    cw, rh = w/cols, (z1-z0)/rows
    for r in range(rows):
        for c in range(cols):
            if (r*7+c*5+seed*3) % 11 == 0:
                wall.panel(s0+cw*(c+.5), z0+rh*r+.06, cw-.12, rh-.12, LIT, .07)
    if m.detail:
        for c in range(cols+1):
            wall.box(s0+cw*c, z0, .09, .1, z1-z0, FRAME, .08)
        for r in range(1, rows):
            wall.box(m_s, z0+rh*r-.035, w, .08, .07, FRAME, .08)


def lattice(m, wall, s0, s1, z0, z1, tint, ink):
    """Pressed star pattern, kept as crossing ribs."""
    wall.panel((s0+s1)/2, z0, s1-s0, z1-z0, tint, .05)
    if not m.detail:
        return
    w = s1-s0
    n = max(1, round((z1-z0)/(w*1.15)))
    h = (z1-z0)/n
    t = .035
    for i in range(n):
        z = z0+h*i
        for a, b in (((s0, z), (s1, z+h)), ((s0, z+h), (s1, z))):
            sheet(m, wall, [(a[0], a[1]-t), (b[0], b[1]-t), (b[0], b[1]+t), (a[0], a[1]+t)],
                  ink, .07)


def bay(m, wall, seed):
    """Stone tooth with three stacked windows, the top one pointed."""
    n = wall.length
    mid, w = n*.55, n*.6
    lattice(m, wall, .22, mid-w/2-.12, LOW, TOP-.25, LATTICE, "e2d2b6")
    lattice(m, wall, mid+w/2+.12, n-.18, LOW, TOP-.25, LATTICE, "e2d2b6")
    for z, h, arched in ((LOW+.1, 3.35, False), (9.25, 3.35, False), (13.5, 4.3, True)):
        shape = ogive(mid, z, w, h) if arched else [
            (mid-w/2, z), (mid+w/2, z), (mid+w/2, z+h), (mid-w/2, z+h)]
        if arched:
            c = [(mid+(s-mid)*1.12, z+(y-z)*1.035) for s, y in shape]
            sheet(m, wall, c, TRIM, .06)
        sheet(m, wall, shape, PANE, .09)
        k = (int(z)+seed) % 3
        wall.panel(mid+w*(k-1)/3, z+.2, w/3-.14, 1.5, LIT if (seed+int(z)) % 2 else PANE, .12)
        if m.detail:
            for j in (-1, 1):
                wall.box(mid+j*w/6, z, .08, .08, h-(.55 if arched else 0), FRAME, .13)
            for j, y in ((-1, 1.0), (0, 1.75), (1, 1.1), (-1, 2.5), (1, 2.6)):
                wall.box(mid+j*w/3, z+y, w/3, .08, .07, FRAME, .13)
    for z in (8.4, 12.65):
        wall.box(mid+.1, z, w+.5, .75, .8, CREAM, .3)


def clock_face(m, wall):
    n = wall.length
    mid = n/2
    for s0, s1 in ((.3, 1.75), (n-1.75, n-.3)):
        lattice(m, wall, s0, s1, LOW, TOP-.25, GREY, "c5c1bd")
    lattice(m, wall, mid-.36, mid+.36, LOW, TOP-.4, GREY, "c5c1bd")
    # Tan spandrels leave half a pointed arch on either side.
    for sign in (-1, 1):
        def s(d):
            return mid + sign*d
        a = n/2-.3
        curve = [(s(a), 13.9), (s(a-.25), 15.2), (s(a-.75), 16.4), (s(a-1.45), 17.5),
                 (s(a-1.45), TOP-.25), (s(a), TOP-.25)]
        fan = curve[-1:] + curve[:-1]
        for p, q in zip(fan[1:], fan[2:]):
            tri = [fan[0], p, q] if sign < 0 else [fan[0], q, p]
            pts = [wall.pt(x, z, .085) for x, z in tri]
            m.tri(*pts, LATTICE)
        for x, z in ((s(a), 13.9),):
            m.rail([wall.pt(px, pz, .1) for px, pz in curve[:4]], .06, TRIM, 4)
        wall.box(s(a-1.5), LOW, .13, .16, TOP-LOW-.2, TRIM, .06)
    if m.detail:
        for i in range(1, 13):
            for sign in (-1, 1):
                wall.box(mid+sign*.95, LOW+i*1.02, 1.1, .025, .035, "b9a588", .02)
    # The name panel stays blank.
    wall.box(mid, 8.1, n+.1, .22, 1.35, GREEN, .16)
    wall.box(mid, 14.5, 1.5, .16, 1.5, "f1eee4", .16)
    for a, length in ((-.95, .38), (.7, .58)):
        m.beam(wall.pt(mid, 15.25, .27), wall.pt(mid+length*sin(a), 15.25+length*cos(a), .27),
               .04, DARK, 4)
    if m.detail:
        for i in range(12):
            c, d = sin(i*pi/6), cos(i*pi/6)
            m.beam(wall.pt(mid+.55*c, 15.25+.55*d, .26), wall.pt(mid+.66*c, 15.25+.66*d, .26),
                   .025, DARK, 4)


def annexe(m):
    m.prism(ANNEXE, 0, TOP, CREAM, cap=False)
    inner = inset(ANNEXE, .28)
    m.cap(ANNEXE, TOP, STONE, [inner])
    back = inner[::-1]
    m.sides(back, PARAPET, back, TOP, CREAM)
    m.cap(inner, PARAPET, "8f938b")
    walls = m.walls(ANNEXE)
    # Courtyard side: tall recessed lancets beside a plain stair corner.
    w = walls[0]
    for i in range(4):
        s = 7.2+i*4.4
        sheet(m, w, ogive(s, LOW, 2.5, 12.7), GREY, .05)
        for j, z in enumerate((5.5, 9.6, 13.4)):
            w.panel(s, z, 1.7, 2.4, LIT if (i*2+j) % 5 == 1 else PANE, .09)
            if m.detail:
                w.box(s, z, .07, .06, 2.4, FRAME, .11)
                w.box(s, z+1.2, 1.7, .06, .07, FRAME, .11)
    for z in (6.4, 10.4, 14.2):
        w.panel(2.4, z, 1.0, 1.3, PANE, .05)
    if m.detail:
        for z in (8.7, 12.8, 16.8):
            for s, d in ((2.6, 5.2),):
                w.box(s, z, d, .03, .05, "bda98a", .02)
    grid(m, walls[1], .55, 3.7, LOW, TOP-.15, 3, 9, 1)
    grid(m, walls[3], .1, 2.7, LOW, TOP-.15, 3, 9, 4)
    grid(m, walls[5], .1, 2.7, LOW, TOP-.15, 3, 9, 6)
    bay(m, walls[2], 1)
    bay(m, walls[4], 2)
    clock_face(m, walls[6])
    for wall, spots in ((walls[7], (2.3,)), (walls[8], (2, 5.6)), (walls[9], (2.4,))):
        for i, s in enumerate(spots):
            for j, z in enumerate((6, 10, 14)):
                wall.panel(s, z, 1.4, 1.5, LIT if (i+j) % 4 == 2 else PANE, .05)
    for a, b in edges(ANNEXE):
        m.beam((*a, TOP), (*b, TOP), .09, TRIM, 4)
    roof(m)


def roof(m):
    m.box(-6.6, 10.6, PARAPET, 4, 3.4, 2.5, CREAM, top="aaa69c")
    m.column(-10.9, 9.2, PARAPET, .06, 3, "d8d8d4", 6)
    for x in (1.2, 3.1):
        m.box(x, 11.2, PARAPET, 1.4, 1.1, 1.1, "b9bcba")
    x, y = -.9, 15.3
    m.column(x, y, PARAPET, 1.75, 1.15, CREAM, 18)
    m.column(x, y, PARAPET+1.15, 1.95, .2, TRIM, 18)
    z = PARAPET+1.35
    m.lathe(x, y, [(1.65, z), (1.92, z+.4), (1.85, z+.85), (1.45, z+1.3), (.75, z+1.6), (.08, z+1.72)],
            DOME, 28 if m.detail else 12)
    finial(m, x, y, z+1.65, .85)
    # Shrubs show above the parapet between the teeth.
    for i, (x, y) in enumerate([(4, 14), (5.7, 14), (8.5, 11.2), (10.3, 11.2), (10.9, 9.3),
                                (8, 9), (5, 9), (2, 9), (-1, 9)]):
        m.box(x, y, PARAPET, 1.35, .7, .5, "8e7f6c")
        m.dome(x, y, PARAPET+.45, .62, .75+.2*(i % 3), leaf("5b7f42"), 7, 2)


# -------------------------------------------------------------- grounds

def screen(m, wall, z, h):
    """Geometric cream fascia on a street canopy."""
    n = wall.length
    wall.box(n/2, z, n, .16, h, SCREEN, .02)
    if not m.detail:
        return
    count = round(n/(h*1.15))
    step = n/count
    for i in range(count):
        s = step*(i+.5)
        wall.box(s-step/2, z, .07, .08, h, "f0e4bf", .12)
        ring = [(s+h*.36*sin(k*pi/4), z+h/2+h*.36*cos(k*pi/4)) for k in range(8)]
        for k in range(8):  # two squares make the eight-pointed star
            m.beam(wall.pt(*ring[k], .14), wall.pt(*ring[(k+2) % 8], .14), .03, "a8925f", 3)
        for sx, sz in ((-1, 0), (1, 0), (-1, 1), (1, 1)):
            m.beam(wall.pt(s+sx*step/2, z+sz*h, .12), wall.pt(s+sx*h*.25, z+h/2+(sz-.5)*h*.5, .12),
                   .03, "a8925f", 3)


def fence(m, wall, spans, plain=()):
    """Plinth, railing and lantern piers. Gates are the gaps between spans."""
    for i, (a, b) in enumerate(spans):
        mid, n = (a+b)/2, b-a
        dark = i in plain
        wall.box(mid, 0, n, .22, 1.15, "373a3c" if dark else CREAM)
        wall.box(mid, 1.8, n, .07, .07, SCREEN)
        if m.detail:
            count = max(2, round(n/.62))
            for j in range(count):
                s = a+n*(j+.5)/count
                wall.box(s, 1.15, .03, .04, .68, SCREEN)
                sheet(m, wall, [(s+.08, 1.2), (s+.2, 1.42), (s, 1.72), (s-.2, 1.42), (s-.08, 1.2)],
                      SCREEN, .03)
        for s in (a, b):
            wall.box(s, 0, .5, .5, 2.05, PIER)
            wall.box(s, 2.05, .62, .62, .12, TRIM)
            if m.detail:
                m.column(*wall.xy(s), 2.17, .13, .36, warm("d8c69c"), 6, .17)
        m.light(*wall.xy(a), 2.4, 2.6, "ffc27a", True)


def grounds(m):
    m.cap(LOT, .04, pavers("b9b2a4"))
    # Joo Chiat Road canopy, tucked under the older eaves.
    m.prism(CANOPY, 3.62, 3.82, "c8cbc9", cap="b7bdbd", bottom=False)
    m.cap(CANOPY[::-1], 3.62, "d9d6cd")
    front = m.wall(at(-35.5, 13.6), at(-35.5, -8.4))
    screen(m, front, 3.65, 1.25)
    for v in (12.8, 7.6, 2.4, -2.8, -8):
        for u in (-34.6, -28.4):
            m.column(*at(u, v), 0, .13, 3.62, "8899a2", 8)
    if m.detail:
        for v in (10.2, 5, -.2, -5.4):
            m.box(*at(-28, v), 3.82, 13.4, .12, .1, "9aa3a5", STREET)
    fence(m, m.wall(at(-36.3, 13.8), at(-36.3, -8.8)),
          [(.4, 5.2), (8.8, 14), (14.4, 18), (19.4, 22.3)], (1,))
    # Onan Road undercroft: recessed openings below a second pierced screen.
    deck = [at(12, -8.2), at(18.4, -8.2), at(18.4, 14.4), at(12, 14.4)]
    m.prism(deck, 4.55, LOW, CREAM, cap="bdbab0")
    m.cap(deck[::-1], 4.55, "cfc6b4")
    street = m.wall(at(18.45, -8.2), at(18.45, 14.4))
    screen(m, street, 3.7, 1)
    n = street.length
    street.box(n/2, 4.7, n, .25, .32, "e9e7e0", .06)
    m.prism([at(13, -7.8), at(16.2, -7.8), at(16.2, 13.6), at(13, 13.6)], 0, 4.55, CREAM, cap=False)
    under = m.wall(at(16.2, -7.8), at(16.2, 13.6))
    for s, w, tint in ((4.8, 4.6, DARK), (10.3, 5, DARK), (16, 4.4, DARK), (20, 1.2, "6d5844")):
        under.panel(s, .1, w, 3.1 if w > 2 else 2.3, tint, .06)
    for v in (-5, 1, 7):
        m.light(*at(17.3, v), 3.4, 3.2, "ffd49a")
    fence(m, m.wall(at(20.8, -9.6), at(20.8, 15)),
          [(.4, 5.4), (5.8, 11.4), (15.8, 18.6), (20, 24)], (1,))
    m.tree(*at(19.5, -7.2), 0, 11, "palm")
    m.tree(*at(19.4, -3.4), 0, 8.5, "mango")
    for i, v in enumerate((-8.6, -5.4, -4.6, -1.6, .2)):
        m.dome(*at(19.8, v), 0, .75, .9+.25*(i % 2), leaf("5f8546"), 7, 3)


def build(m):
    hall(m)
    annexe(m)
    grounds(m)
