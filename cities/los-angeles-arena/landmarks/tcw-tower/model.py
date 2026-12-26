"""TCW Tower, 865 South Figueroa Street, Los Angeles.

A granite slab with four one-metre steps folded into every face. Local +X
looks toward Figueroa Street. Levels come from the public airborne survey.
"""
from zlib import crc32

from art import ashlar, glass, metal, pavers, rectangle, warm


PLACE = dict(name="TCW Tower", at=[-118.2629237, 34.0468236], angle=-37.856,
             group="attraction", view=[0, 0, 80, 17.55, 57, -12], detail=62,
             replace=[[[-32.4, -5], [-29.4, -13.95], [-17, -17.95], [17, -17.95], [29.4, -13.95], [32.4, -5],
                       [32.4, 5], [29.4, 13.95], [17, 17.95], [-17, 17.95], [-29.4, 13.95], [-32.4, 5]],
                      [-33, -23.3, 15.4, -18]])

GRANITE = ashlar("c4957e")
CAP = ashlar("b8917f")
SHADE = ashlar("94695a")
BRONZE = glass("574247")
REVEAL = glass("3f3136")
ROOF = "a08479"
DECK = "857069"
DRUM = ashlar("c8ad92")
PAD = "d3bd9f"
FRAME = metal("6b4d42")
ROOM = warm("80645a")

BASE, RISE = 10.92, 3.94
# Each long face steps out a metre at a time: distance, half width, top.
SIDE = [(13.95, 29.4, 152.7), (14.95, 26, 146.35), (15.95, 23, 136.95),
        (16.95, 20, 129.1), (17.95, 17, 121.25)]
# The short faces do the same around a narrow central slot.
END = [(29.4, 13.95, 152.7), (30.4, 11, 140.9), (31.4, 8, 132.95), (32.4, 5, 125.1)]
SLOT = 1.3
EAVE, RIDGE = 152.7, 156.95
FLOORS = [(BASE+RISE*i, 1.93) for i in range(33)] + [(BASE+RISE*33, 2.95)]


def occupied(face, floor, bay):
    """The same few late workers at both levels of detail, clustered by floor."""
    n = crc32(f"{face}/{floor}/{bay}".encode()) % 1000
    busy = crc32(f"{face}:{floor}".encode()) % 6
    return n < (230 if busy == 0 else 140 if busy < 3 else 75)


def mass(m):
    x, y = END[0][0], SIDE[0][0]
    # Shaft with gabled end walls.
    for s in (-1, 1):
        m.quad((-s*x, s*y, 0), (-s*x, s*y, EAVE), (s*x, s*y, EAVE), (s*x, s*y, 0), GRANITE)
        a, b = (s*x, -s*y), (s*x, s*y)
        m.quad((*a, 0), (*b, 0), (*b, EAVE), (*a, EAVE), GRANITE)
        m.tri((*a, EAVE), (*b, EAVE), (s*x, 0, RIDGE), GRANITE)
    for (inner, _, _), (out, half, top) in zip(SIDE, SIDE[1:]):
        for s in (-1, 1):
            m.box(0, s*(inner+out-.1)/2, 0, 2*half, out-inner+.1, top, GRANITE, top=CAP, bottom=False)
    for (inner, _, _), (out, half, top) in zip(END, END[1:]):
        for s in (-1, 1):
            for t in (-1, 1):
                m.box(s*(inner+out-.1)/2, t*(SLOT+half)/2, 0, out-inner+.1, half-SLOT, top,
                      GRANITE, top=CAP, bottom=False)
    for s in (-1, 1):
        m.box(s*29.85, 0, 0, 1.1, 2*SLOT, 132.95, SHADE, top=CAP, bottom=False)
        m.box(s*30.85, 0, 0, 1.1, 2*SLOT, 125.1, SHADE, top=CAP, bottom=False)


def crown(m):
    x, y = END[0][0], SIDE[0][0]
    u, v, floor = 27.25, 13., 150.9
    slope = (RIDGE-EAVE)/y
    at = lambda q: RIDGE-abs(q)*slope
    m.quad((-u, -v, floor), (u, -v, floor), (u, v, floor), (-u, v, floor), DECK)
    for s in (-1, 1):
        # Parapets. The end walls follow the roof pitch.
        m.quad((-s*x, -s*y, EAVE), (s*x, -s*y, EAVE), (s*x, -s*v, EAVE), (-s*x, -s*v, EAVE), CAP)
        m.quad((s*u, -s*v, floor), (-s*u, -s*v, floor), (-s*u, -s*v, EAVE), (s*u, -s*v, EAVE), SHADE)
        for a, b in ((-y, 0), (0, y)):
            p, q = (min(u, x), max(u, x)) if s > 0 else (-x, -u)
            m.quad((p, a, at(a)+.02), (q, a, at(a)+.02), (q, b, at(b)+.02), (p, b, at(b)+.02), CAP)
        ring = [(-v, floor), (v, floor), (v, at(v)), (0, RIDGE), (-v, at(v))]
        pts = [(s*u, a, z) for a, z in ring]
        if s > 0:
            pts = pts[::-1]
        for i in range(1, 4):
            m.tri(pts[0], pts[i], pts[i+1], SHADE)
    # Low pitched roof held inside the cleaning gutter.
    u, v = 25.7, 10.5
    for s in (-1, 1):
        m.quad((-s*u, -s*v, at(v)), (s*u, -s*v, at(v)), (s*u, 0, RIDGE), (-s*u, 0, RIDGE), ROOF)
        m.quad((-s*u, -s*v, floor), (s*u, -s*v, floor), (s*u, -s*v, at(v)), (-s*u, -s*v, at(v)), SHADE)
        m.quad((s*u, -s*v, floor), (s*u, s*v, floor), (s*u, s*v, at(v)), (s*u, -s*v, at(v)), SHADE)
        m.tri((s*u, -s*v, at(v)), (s*u, s*v, at(v)), (s*u, 0, RIDGE), SHADE)
    # The pale mechanical block, with flat shoulders and rounded sides.
    half = [(10.6, -7.6), (10.6, 7.6), (8.6, 9.2), (4.6, 10.4)]
    ring = half + [(-a, b) for a, b in half[2:][::-1]] + [(-10.6, 7.6), (-10.6, -7.6)]
    ring += [(-8.6, -9.2), (-4.6, -10.4), (4.6, -10.4), (8.6, -9.2)]
    m.prism(ring, 152.8, 157.3, DRUM, PAD)
    m.column(0, 0, 157.3, 7.7, .3, DRUM, 28 if m.detail else 14, cap=PAD)
    if m.detail:
        # Unlettered landing circle and rails for the window rig.
        for r, tint in ((5.9, metal("a5674f")), (5.45, PAD)):
            m.column(0, 0, 157.6, r, .035 if r > 5.5 else .06, tint, 28)
        for s in (-1, 1):
            m.box(0, s*11.75, 150.9, 53, .18, .16, FRAME, bottom=False)


def pane(m, wall, s, width, face, bay, floors, out=.05):
    """One ordinary window per floor, warm where someone is in."""
    for i in floors:
        z, h = FLOORS[i]
        wall.panel(s, z+1., width, h, ROOM if occupied(face, i, bay) else BRONZE, out)


def below(top):
    return [i for i, (z, h) in enumerate(FLOORS) if z+h+1 < top]


def long_face(m, s, face):
    walls = [m.wall((-s*h, -s*d), (s*h, -s*d)) if s > 0 else m.wall((h, d), (-h, d)) for d, h, _ in SIDE]
    for k, (wall, (d, half, top)) in enumerate(zip(walls, SIDE)):
        mid = wall.length/2
        rows = below(top)
        if k < 4:
            # The three-metre shoulder stays visible all the way down.
            edge = (half+SIDE[k+1][1])/2
            covered = SIDE[k+1][2]
            for t in (-1, 1):
                pane(m, wall, mid+t*edge, 2.12, face, 20+k*2+(t > 0), rows)
                wall.panel(mid+t*edge, .55, 2.12, 7.7, BRONZE)
            if k:
                # Two storeys of single windows appear above the next step.
                n = round(2*SIDE[k+1][1]/3)
                for j in range(n):
                    u = (j-(n-1)/2)*2*SIDE[k+1][1]/n
                    pane(m, wall, mid+u, 2.12, face, 40+j, [i for i in rows if FLOORS[i][0]+1 > covered])
            # Dark glazed return beside each step.
            for t in (-1, 1):
                x, a, b = t*(SIDE[k+1][1]+.045), d+.06, SIDE[k+1][0]-.1
                p, q = (x, -s*a), (x, -s*b)
                if s*t > 0:
                    p, q = q, p
                m.quad((*p, .55), (*q, .55), (*q, covered-1.1), (*p, covered-1.1), REVEAL)
    wall, (_, half, top) = walls[-1], SIDE[-1]
    mid, rows = wall.length/2, below(SIDE[-1][2])
    small, wide = 14.95, 8.6
    for t in (-1, 1):
        pane(m, wall, mid+t*small, 2.2, face, 60+(t > 0), rows)
        wall.panel(mid+t*small, .55, 2.2, 7.7, BRONZE)
    for j in (-1, 0, 1):
        wall.panel(mid+j*wide*1.055, .55, wide-.6, 7.7, BRONZE)
        if m.detail:
            for g in (-1, 1):
                wall.panel(mid+j*wide*1.055+g*(wide-.6)/6, .55, .16, 7.7, FRAME, .1)
    for i in rows:
        z, h = FLOORS[i]
        if not m.detail:
            wall.panel(mid, z+1, 2*(wide*1.555-.3), h, BRONZE)
        for j in (-1, 0, 1):
            c = mid+j*wide*1.055
            if m.detail:
                wall.panel(c, z+1, wide-.6, h, BRONZE)
            for g in (-1, 0, 1):
                if occupied(face, i, 70+3*j+g):
                    wall.panel(c+g*(wide-.6)/3, z+1.06, (wide-.6)/3-.14, h-.12, ROOM, .1)
    if not m.detail:
        for t in (-1, 1):
            wall.panel(mid+t*wide*.5275, BASE, 1.07, top-BASE-1.05, GRANITE, .15)


def end_face(m, s, face):
    for k, (d, half, top) in enumerate(END):
        wall = m.wall((s*d, -s*half), (s*d, s*half))
        mid, rows = wall.length/2, below(top if k else 144)
        inner = END[k+1][1] if k < 3 else SLOT
        covered = END[k+1][2] if k < 3 else 0
        for t in (-1, 1):
            pane(m, wall, mid+t*(half+inner)/2, 2.12 if k < 3 else 2.8, face, 10+k*2+(t > 0), rows)
            wall.panel(mid+t*(half+inner)/2, .55, 2.12 if k < 3 else 2.8, 7.7, BRONZE)
            if k == 3:
                continue
            if k:
                # The step above the next setback.
                span = inner-SLOT
                n = round(span/3)
                for j in range(n):
                    u = SLOT+span*(j+.5)/n
                    pane(m, wall, mid+t*u, 2.12, face, 30+4*j+(t > 0),
                         [i for i in rows if FLOORS[i][0]+1 > covered])
            # Alternating stone and glass on the short returns.
            y, a, b = t*(inner+.045), d+.08, END[k+1][0]-.12
            p, q = (s*a, y), (s*b, y)
            if s*t > 0:
                p, q = q, p
            if m.detail:
                for i in below(covered):
                    z, h = FLOORS[i]
                    m.quad((*p, z+1), (*q, z+1), (*q, z+1+h), (*p, z+1+h), REVEAL)
    slot = m.wall((s*31.4, -s*SLOT), (s*31.4, s*SLOT))
    slot.panel(SLOT, 11.9, 1.45, 112, REVEAL)
    m.wall((s*30.4, -s*SLOT), (s*30.4, s*SLOT)).panel(SLOT, 125.5, 1.45, 6.4, REVEAL)


def street(m):
    # Paving within the property, cut around the separate west pavilion. Public pavements belong to the live map.
    m.prism([(-33.6, -23.6), (15.9, -23.6), (15.9, -18.6), (33.6, -18.6), (33.6, 18.8),
             (-24.2, 18.8), (-24.2, 14.5), (-33.6, 14.5)],
            0, .06, pavers("c4b1a3"))
    # Low rooms along the southwest side, open where the passage crosses.
    for a, b in ((-33, -11.4), (-8.6, 15.4)):
        m.box((a+b)/2, -20.55, 0, b-a, 5.4, 4.1, GRANITE, top=DECK, bottom=False)
        m.box((a+b)/2, -20.6, 4.1, b-a+.3, 5.6, .4, CAP, bottom=False)
        front = m.wall((a, -23.25), (b, -23.25))
        n = round((b-a)/3.6)
        front.row(n, .5, 2.9, (b-a)/n-.8, lambda i: ROOM if i % 5 == 2 else BRONZE)
    # Glazed doors at Figueroa under a plain bronze canopy.
    door = m.wall((31.4, -SLOT), (31.4, SLOT))
    door.panel(SLOT, .1, 2.2, 7.9, ROOM)
    m.box(32.6, 0, 4.1, 2.2, 5.2, .35, FRAME)
    back = m.wall((-31.4, SLOT), (-31.4, -SLOT))
    back.panel(SLOT, .1, 2.2, 3.7, ROOM)
    m.light(33.2, 0, 3.6, 7, "ffcf96")
    m.light(-33, 0, 3.4, 5, "ffcf96")
    m.light(-22, -24.6, 1.4, 4, "ffcf96")
    if m.detail:
        door.panel(SLOT, .1, .1, 3.9, FRAME, .1)
        # A thin polished course above the tall lobby windows.
        for d, half, _ in SIDE[1:]:
            for s in (-1, 1):
                m.box(0, s*(d-.02), 9.15, 2*half+.12, .16, .32, CAP)
        for d, half, _ in END[1:]:
            for s in (-1, 1):
                for t in (-1, 1):
                    m.box(s*(d-.02), t*(half+SLOT)/2, 9.15, .16, half-SLOT+.1, .32, CAP)


def build(m):
    mass(m)
    crown(m)
    for i, s in enumerate((-1, 1)):
        long_face(m, s, i)
        end_face(m, s, i+2)
    street(m)
