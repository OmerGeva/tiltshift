"""The 1924 stone bank on the old Apollo Street, joined to the Horniman Circle crescent.

Local -Y is the street front (west), -X is the Horniman Circle end (north).
"""
from math import cos, sin, atan2, sqrt, tau
from art import ashlar, glass, metal, shingle, warm

# Centre from the ring of outlines. Radius cuts the same area as the stepped outline here.
CX, CY, ARC = -100.7, 51.9, 81.7


def arc_x(y, r=ARC):
    return CX + sqrt(r*r-(y-CY)**2)


NORTH = -43.7
END = CY-sqrt(ARC*ARC-(NORTH-CX)**2)      # where the curve meets the north end
BAYS = 10
_a0 = atan2(12.9-CY, arc_x(12.9)-CX)
_a1 = atan2(END-CY, NORTH-CX)
CURVE = [(CX+ARC*cos(_a0+(_a1-_a0)*i/BAYS), CY+ARC*sin(_a0+(_a1-_a0)*i/BAYS))
         for i in range(BAYS+1)]
INNER = [(-21.1, 7.9), (-25.9, 0), (-32.4, END)]
HIGH = [(NORTH, -14), (43.7, -14), (43.7, 14.4), (29.6, 14.4), (29.6, 7.9), (9.1, 7.9),
        (9.1, -5), (2.4, -5), (2.4, 7.9)] + INNER + [(NORTH, END)]
CRESCENT = [(-16.7, 7.9), (-16.7, 12.9)] + CURVE + INNER[::-1]
OUTLINE = HIGH[:9] + [(-16.7, 7.9), (-16.7, 12.9)] + CURVE

PLACE = dict(name="State Bank of India, Mumbai Main Branch", at=[72.834458, 18.93119],
             group="attraction", angle=-98.16, view=[-4, -4, 11, 18.95, 58, 128],
             detail=95, replace=[[list(p) for p in OUTLINE]],
             lot=dict(ground=[[-44.7, -15], [44.7, -15], [44.7, 15.4], [28.6, 15.4], [28.6, 8.9],
                              [-15.7, 8.9], [-15.7, 13.9]] +
                             [[CX+(x-CX)*.989, CY+(y-CY)*.989] for x, y in CURVE] + [[-44.7, END]],
                      surface="plaza"))

STONE = ashlar("c4a679")
PALE = ashlar("d3b88b")
DARKER = ashlar("a88b62")
RUST = ashlar("b39468")
CREAM = "ddcfad"
CIRCUS = ashlar("d9c7a0")
CIRCUS_EDGE = ashlar("e8dabb")
PAINT = "e4e0d4"
PANE = glass("3b4a55")
DOOR = metal("35322f")
TILE = shingle("7c6656")
FLAT = "a0978a"
AWNING = "dedbd1"
STEEL = metal("a9adab")

BASE, ENT, UPPER, CORNICE, ATTIC, EAVE = 4.4, 15.4, 17.1, 20.7, 21.6, 24.0
WALL = -12.75                              # plane behind the columns
COLUMNS = [s*x for s in (-1, 1) for x in (2.46, 4.54, 8.8, 12.95, 17.1, 21.25, 25.4, 29.55)]
BAY = [s*x for s in (-1, 1) for x in (6.67, 10.875, 15.025, 19.175, 23.325, 27.475)]


def pane(key):
    """One stable set of occupied rooms, shared by the near and far versions."""
    return warm("5b5a55") if (key*37+key*key*11) % 29 < 4 else PANE


def opening(m, f, s, z, w, h, key, out=.05, awning=False, sill=PALE):
    f.panel(s, z, w, h, pane(key), out)
    if m.detail:
        for u in (-w/2, 0, w/2):
            f.panel(s+u, z, .11, h, PAINT, out+.05)
        for v in (0, h*.52, h-.1):
            f.panel(s, z+v, w, .1, PAINT, out+.05)
        f.box(s, z-.24, w+.5, .3, .2, sill, out)
        if awning:
            a, b = f.pt(s-w/2-.12, z+h+.12, out+.08), f.pt(s+w/2+.12, z+h+.12, out+.08)
            c, d = f.pt(s+w/2+.12, z+h-.3, out+.85), f.pt(s-w/2-.12, z+h-.3, out+.85)
            m.quad(d, c, b, a, AWNING)


def arched(m, f, s, z, w, h, key, out=.05, trim=PALE):
    n = 8 if m.detail else 3
    if m.detail:
        f.arch(s, z-.12, w+.5, h+.4, trim, out, n)
    f.arch(s, z, w, h, pane(key), out+.05, n)
    if m.detail:
        f.panel(s, z, .1, h-.05, PAINT, out+.1)
        for v in (.32, .64):
            f.panel(s, z+h*v, w, .1, PAINT, out+.1)
        f.box(s, z-.3, w+.7, .34, .22, trim, out)


def quoin(m, f, s, w, z, top, out=0):
    """A pier of rock-faced courses."""
    if not m.detail:
        f.panel(s, z, w, top-z, RUST, out+.06)
    else:
        f.box(s, z, w, .5, top-z, RUST, out-.15)
        n = round((top-z)/.72)
        step = (top-z)/n
        for i in range(n):
            f.box(s, z+i*step+.07, w+(.16 if i % 2 else -.12), .3, step-.14, STONE, out+.12)


def column(m, x):
    y = -13.32
    if m.detail:
        m.box(x, y, BASE, 1.5, 1.3, .35, PALE, bottom=False)
        m.column(x, y, BASE+.35, .68, .25, PALE, 14, .6)
        n = 32
        low = [(x+(.58 if i % 2 else .5)*cos(tau*i/n), y+(.58 if i % 2 else .5)*sin(tau*i/n)) for i in range(n)]
        high = [(x+(a-x)*.87, y+(b-y)*.87) for a, b in low]
        m.sides(low, BASE+.6, high, ENT-.8, STONE)
        for u in (-.56, .56):
            m.beam((x+u, y-.62, ENT-.62), (x+u, y+.5, ENT-.62), .33, PALE, 10)
            ring = [(x+u+.33*cos(tau*i/10), y-.62, ENT-.62+.33*sin(tau*i/10)) for i in range(10)]
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.tri((x+u, y-.68, ENT-.62), a, b, PALE)
        m.box(x, y, ENT-.45, 1.25, 1.12, .3, PALE)
    else:
        m.column(x, y, BASE, .57, ENT-.95-BASE, STONE, 6, .5, cap=False)
        m.box(x, y, ENT-.95, 1.7, 1.2, .95, PALE, top=False)
    if m.detail:
        m.box(x, y, ENT-.15, 1.45, 1.25, .15, PALE)


def band(m, ring, z, h, out, tint):
    """Projecting course on the public sides of the tall block."""
    for f in ring:
        if not m.detail and z < CORNICE-1:
            f.panel(f.length/2, z, f.length, h, tint, .08)
            continue
        f.box(f.length/2, z, f.length+2*out, .3+out, h, tint, (out-.3)/2)


def body(m):
    m.prism(HIGH, -.4, BASE, DARKER, PALE)
    recess = [(NORTH, -14), (-31.4, -14), (-31.4, WALL), (31.4, WALL), (31.4, -14)] + HIGH[1:]
    m.prism(recess, BASE, ENT, STONE, cap=False)
    m.prism(HIGH, ENT, CORNICE, STONE, PALE)
    m.quad((-31.4, WALL, ENT), (31.4, WALL, ENT), (31.4, -14, ENT), (-31.4, -14, ENT), DARKER)
    inset = [(NORTH+.7, -13.1), (43, -13.1), (43, 13.7), (30.3, 13.7), (30.3, 7.2), (9.8, 7.2),
             (9.8, -5.7), (1.7, -5.7), (1.7, 7.2), (-20.6, 7.2), (-25.3, -.5), (-32.1, END-.7), (NORTH+.7, END-.7)]
    m.prism(inset, CORNICE, EAVE-.1, CREAM, FLAT)
    walls = m.walls(HIGH)
    show = [walls[0], walls[1], walls[-1]]
    band(m, show, 4.2, .3, .16, PALE)
    band(m, show, ENT+.05, .5, .1, PALE)
    band(m, show, UPPER-.55, .4, .3, PALE)
    band(m, show, CORNICE-.12, .3, .45, PALE)
    band(m, show, CORNICE+.18, .5, .85, ashlar("dcc398"))
    if m.detail:
        for f in show:
            n = round(f.length/1.15)
            for i in range(n):
                f.box((i+.5)*f.length/n, CORNICE-.62, .3, .85, .5, PALE, .3)
        f = walls[0]
        for i in range(108):                # studs on the frieze below the upper storey
            s = f.length*(i+.5)/108
            f.box(s, UPPER-.95, .36, .12, .3, PALE, .1)


def front(m):
    f = m.wall((NORTH, -14), (43.7, -14))
    r = m.wall((NORTH, WALL), (43.7, WALL))
    t = m.wall((NORTH, -13.1), (43.7, -13.1))
    mid = f.length/2
    for x in COLUMNS:
        column(m, x)
        if m.detail:
            f.box(mid+x, ENT+.58, .75, .2, .36, PALE, .12)
    for i, x in enumerate(BAY):
        s = mid+x
        f.panel(s, 1.25, 1.25, 1.75, PANE, .05)
        arched(m, r, s, 5.15, 1.75, 4.5, 3+i)
        opening(m, r, s, 12.1, 1.65, 2.25, 21+i, awning=True)
        opening(m, f, s, 17.55, 2.15, 2.25, 40+i, awning=True)
        opening(m, t, s, 21.95, 2.1, 1.5, 63+i, out=.06, sill=CREAM)
        if m.detail:
            r.panel(s, 10.35, 1.9, 1.05, DARKER, .05)
            for v in (1.7, 2.2):
                f.panel(s, v, 1.25, .08, DOOR, .1)
    # The upper order continues as flat piers above each column.
    for x in COLUMNS:
        if m.detail:
            f.box(mid+x, UPPER-.1, 1.0, .26, CORNICE-UPPER, PALE, .06)
            t.box(mid+x, ATTIC, .9, .3, EAVE-ATTIC-.15, CREAM, .06)
    # End pavilions with rock-faced piers around single window bays.
    for side in (-1, 1):
        for x, w in ((42.55, 2.1), (38.0, 1.7), (32.3, 1.7)):
            quoin(m, f, mid+side*x, w, BASE+.1, ENT, .05)
            quoin(m, f, mid+side*x, w, UPPER, CORNICE-.12, .05)
        for j, (x, w) in enumerate(((40.25, 1.25), (35.95, 1.05), (34.25, 1.05))):
            for k, (z, h) in enumerate(((5.6, 3.0), (11.4, 2.7), (17.6, 2.3))):
                opening(m, f, mid+side*x, z, w, h, 80+j*5+k*9+(side > 0)*31)
            opening(m, t, mid+side*x, 21.95, w, 1.5, 130+j+(side > 0)*7, out=.06, sill=CREAM)
            f.panel(mid+side*x, 1.25, 1.05, 1.75, PANE, .05)
    # Middle bay, blank tablet and pedimented entrance.
    f.panel(mid, UPPER+.55, 7.3, 2.25, PALE, .06)
    if m.detail:
        f.panel(mid, UPPER+.85, 6.7, 1.65, STONE, .12)
    opening(m, r, mid, 11.8, 1.65, 2.75, 151)
    opening(m, r, mid, 9.75, .95, 1.2, 152)
    for i, x in enumerate((-2.55, 0, 2.55)):
        opening(m, t, mid+x, 21.95, 1.5, 1.5, 154+i, out=.06, sill=CREAM)
    m.box(0, -13.55, 0, 5.1, 2.5, 7.7, STONE, bottom=False)
    p = m.wall((-2.55, -14.8), (2.55, -14.8))
    p.panel(2.55, .1, 3.5, 3.55, DOOR, .05)
    p.box(2.55, 3.75, 4.1, .9, .22, PAINT, .35)
    p.panel(2.55, 4.1, 3.5, 1.8, warm("a99473"), .05)
    if m.detail:
        for i in range(6):
            p.panel(.8+i*.7, 4.1, .08, 1.8, PAINT, .1)
        for z in (4.1, 5.0, 5.82):
            p.panel(2.55, z, 3.5, .08, PAINT, .1)
        for s in (.42, 4.68):
            p.box(s, 0, .6, .3, 6.7, PALE, .08)
        for i in range(5):
            p.panel(1.15+i*.7, .1, .07, 3.5, STEEL, .1)
    m.box(0, -13.65, 7.3, 6.0, 2.95, .42, PALE)
    a, b, c = (-3, -15.12, 7.72), (3, -15.12, 7.72), (0, -15.12, 9.25)
    d, e, g = (-3, -12.7, 7.72), (3, -12.7, 7.72), (0, -12.7, 9.25)
    m.tri(a, b, c, STONE)
    m.quad(b, e, g, c, PALE)
    m.quad(d, a, c, g, PALE)
    if m.detail:
        for q, w in ((a, c), (c, b)):
            m.beam((q[0], -15.16, q[2]), (w[0], -15.16, w[2]), .14, PALE, 4)
        for x in (-2.85, 2.85):
            m.dome(x, -14.8, 7.9, .27, .5, PALE, 8, 3)
        m.dome(0, -14.85, 9.2, .32, .65, PALE, 8, 3)
    for x in (-29, -15, 0, 15, 29):
        m.light(x, -15.2, 5.5, 8, "ffcf93")


def ends(m):
    """North end on the circle. The other returns are deliberately plain."""
    n = m.wall((NORTH, END), (NORTH, -14))
    nt = m.wall((NORTH+.7, END-.7), (NORTH+.7, -13.1))
    for z, top in ((BASE+.1, ENT), (UPPER, CORNICE-.12)):
        quoin(m, n, .9, 1.6, z, top, .05)
        quoin(m, n, n.length-.9, 1.6, z, top, .05)
    for k, (z, h) in enumerate(((6.2, 2.4), (11.6, 2.4), (17.6, 2.2))):
        opening(m, n, n.length/2, z, 1.1, h, 171+k)
    opening(m, nt, nt.length/2, 21.95, 1.0, 1.5, 177, out=.06, sill=CREAM)
    south = m.wall((43.7, -14), (43.7, 14.4))
    for i in range(7):
        s = 2.9+i*3.77
        for k, (z, h) in enumerate(((1.25, 1.75), (5.6, 3.0), (11.4, 2.7), (17.6, 2.3))):
            if k:
                opening(m, south, s, z, 1.5, h, 190+i*5+k*3)
            else:
                south.panel(s, z, 1.2, h, PANE, .05)
        south.panel(s, 21.95, 1.5, 1.5, pane(240+i), -.64)
    for s in (.95, 27.45):
        quoin(m, south, s, 1.8, BASE+.1, ENT, .05)
        quoin(m, south, s, 1.8, UPPER, CORNICE-.12, .05)
    for j, f in enumerate(m.walls(HIGH)[2:9]):
        bays = int(f.length/3.9)
        for i in range(bays):
            for k, z in enumerate((1.6, 5.8, 11.6, 17.6)):
                f.panel(f.length*(i+.5)/bays, z, 1.4, 2.2, pane(260+j*19+i*7+k*3), .05)


def crescent(m):
    """The first bays of the older arcaded circle, fused with the bank."""
    top = 16.4
    m.prism(CRESCENT, -.4, top, CIRCUS, FLAT)
    back = [(CX+(x-CX)*1.017, CY+(y-CY)*1.017) for x, y in CURVE]
    attic = [(-17.2, 7.9), (-17.2, 12.2)] + back + INNER[::-1]
    m.prism(attic, top, 19.3, CREAM, TILE)
    faces = [m.wall(a, b) for a, b in zip(CURVE, CURVE[1:])]
    for i, f in enumerate(faces):
        end = i == len(faces)-1
        s, w = f.length/2, 2.2 if end else 1.4
        f.arch(s, .1, 2.5 if end else 1.7, 4.1, DOOR, .05, 8 if m.detail else 3)
        arched(m, f, s, 6.3, w, 3.5, 300+i, trim=CIRCUS_EDGE)
        arched(m, f, s, 11.3, w, 3.7, 320+i*3, trim=CIRCUS_EDGE)
        for z, h, out in ((5.05, .4, .2), (10.35, .35, .16), (15.75, .65, .45)):
            if m.detail or z > 15:
                f.box(s, z, f.length+.12, .3+out, h, CIRCUS_EDGE, (out-.3)/2)
            else:
                f.panel(s, z, f.length, h, CIRCUS_EDGE, .06)
        for u in ((0, f.length) if end else (f.length,)) if m.detail else ():
            f.box(u, .1, .55, .4, 15.6, CIRCUS_EDGE, .02)
        if m.detail:
            f.box(s, top+.85, f.length, .24, .17, CIRCUS_EDGE, -.05)
        else:
            f.panel(s, top+.55, f.length, .47, CIRCUS_EDGE, 0)
        a = m.wall(back[i], back[i+1])
        a.panel(a.length/2, top+1.0, a.length*.62, 1.5, pane(350+i), .05)
        if m.detail:
            for k in range(6):
                f.box(f.length*(k+.5)/6, top, .15, .15, .86, CIRCUS_EDGE, -.05)
            for k in range(4):
                a.panel(a.length*(.2+k*.2), top+1.0, .1, 1.5, PAINT, .1)
    m.wire((-35.5, -4, 19.3), (-35.5, -4, 22.7), .08, STEEL)


def hip(m, x0, y0, x1, y1, z, rise):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    w, d = x1-x0, y1-y0
    k = min(w, d)/2-.05
    top = [(x0+k, y0+k), (x1-k, y0+k), (x1-k, y1-k), (x0+k, y1-k)]
    m.prism(ring, z-.14, z, PAINT, cap=False, bottom=True)
    m.prism(ring, z, z+rise, TILE, roof=top)


def roof(m):
    hip(m, NORTH-.1, -13.95, -3.75, END+.35, EAVE, 1.5)
    hip(m, 3.75, -13.95, 43.8, -5.7, EAVE, 1.5)
    wing = [(-32.3, END+.4), (2.2, END+.4), (2.2, 7.8), (-21.2, 7.8)]
    m.prism(wing, EAVE-.14, EAVE, PAINT, cap=False, bottom=True)
    m.prism(wing, EAVE, EAVE+1.75, TILE, roof=[(-22.5, .3), (-4.5, .3), (-4.5, .4), (-22.5, .4)])
    hip(m, 9.3, -5.65, 29.8, 7.8, EAVE, 1.75)
    hip(m, 29.85, -5.65, 43.6, 14.3, EAVE, 1.75)
    # Raised block over the entrance. Its face stays blank.
    m.box(0, -8.95, EAVE-.1, 7.3, 6.1, 3.4, CREAM, top=FLAT, bottom=False)
    f = m.wall((-3.65, -12), (3.65, -12))
    f.box(3.65, EAVE+3.2, 7.5, .3, .2, PAINT, 0)
    f.panel(6.3, EAVE+1.8, .8, .6, PANE, .05)
    m.box(0, -13.05, EAVE-.1, 7.4, 1.9, .16, PAINT)
    if m.detail:
        for z in (.5, .95):
            m.beam((-3.6, -13.85, EAVE+z), (3.6, -13.85, EAVE+z), .045, PAINT, 4)
        for i in range(9):
            m.beam((-3.6+i*.9, -13.85, EAVE), (-3.6+i*.9, -13.85, EAVE+.95), .04, PAINT, 4)
    m.beam((0, -12.6, EAVE), (0, -12.6, 29.7), .085, PAINT, 5)
    for x, y, w in ((-1.7, -7.6, 1.6), (1.4, -7.5, 1.3)):
        m.box(x, y, EAVE+3.3, w, 1.1, .8, STEEL, bottom=False)


def build(m):
    body(m)
    front(m)
    ends(m)
    crescent(m)
    roof(m)
