"""801 G Street NW, a brick and stone office building with an open corner tower."""
from math import cos, sin, pi, hypot, radians
from art import ashlar, brick, circle, edges, glass, metal, warm

PLACE = dict(
    name='801 G Street NW',
    at=[-77.0232947, 38.8987129],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[1.5, -2, 13.5, 19.15, 56, -34],
)

red = brick("a9614a")
pale = brick("bd7f64")
stone = ashlar("ddd3bf")
trim = "e6dcc8"
panel = "c3b69f"
cornice = "9b9080"
granite = "56524f"
recess = "3b2b27"
gravel = "b3a083"
dark = glass("33485c")
room = warm("3f4b58")

BASE, SHELF, SIXTH, ATTIC, DECK, RIM = 8.4, 18.7, 20.3, 22.6, 23.46, 24.7
FLOOR = 3.4
TOP = 29.9
CX, CY, R = 11.05, -7.8, 3.8

# Counterclockwise plan. The corner notch receives the tower, and the north
# notch is the light well against the neighboring office block.
PLAN = [(-15.1, -11.2), (-10.0, -11.2), (-10.0, -11.5), (7.9, -11.5),
        (7.9, -9.8), (13, -9.8), (13, -4.7), (14.7, -4.7), (14.7, 12.62),
        (2.8, 12.62), (2.8, 7.65), (-2.65, 7.65), (-2.65, 12.62), (-15.1, 12.62)]
SOUTH = [(-15.1, -10.5), (-15.1, -11.2), (-10.0, -11.2), (-10.0, -11.5),
         (7.9, -11.5), (7.9, -9.9)]
EAST = [(13.1, -4.7), (14.7, -4.7), (14.7, 12.6)]


def shift(path, out, loop=False):
    """Offset a path to its right, keeping square mitres."""
    n = len(path)
    norm = []
    for a, b in edges(path):
        d = hypot(b[0]-a[0], b[1]-a[1])
        norm.append(((b[1]-a[1])/d, (a[0]-b[0])/d))
    pts = []
    for i, (x, y) in enumerate(path):
        p, q = norm[i-1], norm[i]
        if not loop and i == 0:
            p = q
        if not loop and i == n-1:
            q = p
        k = out/(1+p[0]*q[0]+p[1]*q[1])
        pts.append((x+(p[0]+q[0])*k, y+(p[1]+q[1])*k))
    return pts


def sweep(m, path, profile, tint):
    """Run a cornice section of (projection, elevation) along open frontage."""
    rows = [[(*p, z) for p in shift(path, out)] for out, z in profile]
    for low, high in zip(rows, rows[1:]):
        for i in range(len(path)-1):
            m.quad(low[i], low[i+1], high[i+1], high[i], tint)


def rib(w, s, z, width, h, out, tint, cap=True):
    """A pier with only its visible faces."""
    m = w.model
    a, b = s-width/2, s+width/2
    w.panel(s, z, width, h, tint, out)
    m.quad(w.pt(a, z, 0), w.pt(a, z, out), w.pt(a, z+h, out), w.pt(a, z+h, 0), tint)
    m.quad(w.pt(b, z, out), w.pt(b, z, 0), w.pt(b, z+h, 0), w.pt(b, z+h, out), tint)
    if cap:
        m.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h, 0), w.pt(a, z+h, 0), tint)


def pair(w, s, z, width, h, on, out=.05):
    """Two sashes. Lit rooms stay in the same place at both scales."""
    if on is None and not w.model.detail:
        w.panel(s, z, width, h, dark, out)
        return
    for j in (0, 1):
        x = s+(j-.5)*width/2
        w.panel(x, z, width/2, h, room if on == j or on == 2 else dark, out)
        if w.model.detail:
            w.panel(x, z+h*.74, width/2, .09, trim, out+.03)


# (facade, bay, floor): 0 or 1 lights one sash, 2 lights the room.
OCCUPIED = {
    ('s', 0, 1): 2, ('s', 1, 3): 0, ('s', 1, 0): 2, ('s', 2, 2): 1,
    ('s', 3, 1): 0, ('s', 3, 3): 2, ('s', 2, 4): 2, ('s', 0, 4): 1,
    ('e', 0, 2): 2, ('e', 1, 0): 1, ('e', 1, 3): 2, ('e', 2, 1): 0,
    ('e', 0, 4): 0, ('t', 1, 1): 2, ('t', 2, 3): 0, ('t', 3, 0): 2,
    ('t', 2, 4): 1, ('t', 3, 2): 1,
}


def bay(m, w, c, side, i):
    """Slender side lights around a paired window, repeated on both streets."""
    on = lambda floor: OCCUPIED.get((side, i, floor))
    # Three brick storeys. Dark side slots run through the spandrels.
    for sx in (-1, 1):
        w.panel(c+sx*1.66, BASE+.45, .6, 9.7, recess, .03)
        rib(w, c+sx*1.17, BASE+.2, .36, 10.1, .13, red, False)
        for k in range(3):
            w.panel(c+sx*1.66, BASE+.75+k*FLOOR, .5, 2.2, dark, .06)
        w.panel(c+sx*1.66, SIXTH+.3, .54, 1.95, dark, .05)
        rib(w, c+sx*1.17, SIXTH+.1, .36, ATTIC-SIXTH-.1, .1, red, False)
        w.panel(c+sx*1.66, 5.7, .52, 1.95, dark, .05)
    for k in range(3):
        z = BASE+.75+k*FLOOR
        pair(w, c, z, 1.94, 2.2, on(k))
        if m.detail:
            if k:
                w.panel(c, z-1.2, 1.94, .95, pale, .04)
            w.box(c, z-.2, 1.94, .2, .18, trim, .1)
    pair(w, c, SIXTH+.3, 1.94, 1.95, on(3))
    pair(w, c, 5.7, 1.94, 1.95, on(4))
    rib(w, c, BASE+.3, .15, 9.9, .15, trim, False)
    if m.detail:
        w.panel(c, SIXTH+.2, .13, 2.15, trim, .11)
        w.panel(c, 5.7, .13, 1.95, trim, .1)
        for sx in (-1, 1):
            w.panel(c+sx*1.17, 5.4, .36, 2.5, trim, .1)
        w.box(c, 5.42, 4, .2, .2, trim, .1)


def street(m, w, side, start, widths):
    """Set the bays and the broader piers between them."""
    s = start
    for i, width in enumerate(widths):
        c = s+width/2
        bay(m, w, c, side, i)
        for x, sx in ((s, 1), (s+width, -1)):
            half = width/2-2.03
            rib(w, x+sx*half/2, BASE+.2, half, SHELF-BASE-.2, .19, red, False)
            rib(w, x+sx*half/2, SIXTH, half, ATTIC-SIXTH, .14, red, False)
            rib(w, x+sx*half/2, 0, half, BASE-.35, .17, stone, False)
            if m.detail:
                rib(w, x+sx*half/2, SHELF-.5, half+.06, .5, .25, trim, False)
        s += width


def tower(m):
    """Round corner with brick piers, glazed bays and an open arched drum."""
    at = lambda a, r=R: (CX+r*cos(radians(a)), CY+r*sin(radians(a)))
    face = R-.14
    for i in range(5):
        mid = -135+45*i
        a, b = mid-14, mid+14
        w = m.wall(at(a, face), at(b, face))
        c = w.length/2
        w.panel(c, -1.2, w.length, RIM+1.2, stone, 0)
        # Recess sides at the neighboring piers.
        for t, flip in ((a, False), (b, True)):
            p, q = at(t, R), at(t, face)
            if flip:
                p, q = q, p
            for z, top, paint in ((-1.2, BASE, stone), (BASE, 22.5, red), (22.5, RIM, stone)):
                m.quad((*q, z), (*p, z), (*p, top), (*q, top), paint)
        if i in (0, 4) and not m.detail:
            continue
        for k in range(4):
            z = BASE+.55+k*FLOOR
            pair(w, c, z, 1.6, 2.35, OCCUPIED.get(('t', i, k)), .04)
        pair(w, c, 5.7, 1.5, 1.95, OCCUPIED.get(('t', i, 4)), .04)
        w.panel(c, .7, 1.5, 2.65, dark, .04)
        w.panel(c, 3.75, 1.4, 1.25, panel, .04)
        rib(w, c, BASE+.2, .16, 15.9, .15, trim, False)
        if m.detail:
            for k in range(4):
                w.panel(c, BASE+.4+k*FLOOR, 1.72, .14, trim, .08)
            w.panel(c, .7, .1, 2.65, trim, .09)
            w.panel(c, 3.36, 1.6, .15, trim, .09)
            # A plain sunk border stands in for the carved panel.
            w.panel(c, 3.95, 1.02, .85, "b3a58e", .06)
    for i in range(4):
        a = -121+45*i
        for j in range(2):
            p, q = at(a+j*8.5), at(a+j*8.5+8.5)
            for z, top, paint in ((-1.2, BASE, stone), (BASE, 22.5, red), (22.5, RIM, stone)):
                m.quad((*p, z), (*q, z), (*q, top), (*p, top), paint)
    n = 32 if m.detail else 24
    m.lathe(CX, CY, [(R-.1, 8), (R+.14, 8.12), (R+.14, 8.36), (R-.1, 8.5)], trim, n)
    m.lathe(CX, CY, [(R-.1, 24.4), (R+.13, 24.55), (R+.13, 24.8), (R-.5, 24.8)], trim, n)
    m.cap(circle(CX, CY, R-.45, n), 24.82, gravel)
    # Eight real openings let sky through the drum.
    inner = R-.5
    sill, spring, head = 24.8, 26.55, 27.35
    for i in range(8):
        mid = 45*i
        for j in range(2):
            p = mid+14+8.5*j
            a, b, c, d = at(p), at(p+8.5), at(p+8.5, inner), at(p, inner)
            m.quad((*a, sill), (*b, sill), (*b, 28.8), (*a, 28.8), stone)
            m.quad((*c, sill), (*d, sill), (*d, 28.8), (*c, 28.8), stone)
        for t, flip in ((mid+14, True), (mid+31, False)):
            p, q = at(t), at(t, inner)
            if flip:
                p, q = q, p
            m.quad((*p, sill), (*q, sill), (*q, spring), (*p, spring), stone)
        steps = 6 if m.detail else 4
        rise = lambda u: spring+(head-spring)*(max(0, 1-u*u))**.5
        for j in range(steps):
            u, v = -1+2*j/steps, -1+2*(j+1)/steps
            a, b = at(mid+14*u), at(mid+14*v)
            c, d = at(mid+14*v, inner), at(mid+14*u, inner)
            m.quad((*a, rise(u)), (*b, rise(v)), (*b, 28.8), (*a, 28.8), stone)
            m.quad((*c, rise(v)), (*d, rise(u)), (*d, 28.8), (*c, 28.8), stone)
            m.quad((*d, rise(u)), (*c, rise(v)), (*b, rise(v)), (*a, rise(u)), panel)
        if m.detail:
            # Slender pilasters mark the drum piers.
            w = m.wall(at(mid+19), at(mid+26))
            rib(w, w.length/2, 24.8, w.length, 3.1, .08, trim)
    if m.detail:
        m.lathe(CX, CY, [(R, 27.85), (R+.1, 27.9), (R+.1, 28.08), (R, 28.12)], trim, n)
    m.lathe(CX, CY, [(R, 28.75), (R+.12, 28.9), (R+.18, 29.2), (R+.4, 29.62),
                     (R+.4, TOP), (inner, TOP), (inner, 28.75)], cornice, n)


def roof(m):
    rim = shift(PLAN, -.36, True)
    for (a, b), (c, d) in zip(edges(PLAN), edges(rim)):
        m.quad((*a, RIM), (*b, RIM), (*d, RIM), (*c, RIM), cornice)
        m.quad((*d, DECK), (*c, DECK), (*c, RIM), (*d, RIM), panel)
    m.cap(rim, DECK, gravel)
    # Stair and lift house, cut back where it meets the open drum.
    house = [(-3.5, -6.7), (7.67, -6.7), (8.54, -5.29), (9.7, -4.52), (9.7, .1),
             (6.4, .1), (6.4, 2.2), (3.9, 2.2), (3.9, .1), (-3.5, .1)]
    lip = shift(house, -.3, True)
    m.prism(house, DECK, 27.1, stone, False)
    for (a, b), (c, d) in zip(edges(house), edges(lip)):
        m.quad((*a, 27.1), (*b, 27.1), (*d, 27.1), (*c, 27.1), trim)
        m.quad((*d, 26.85), (*c, 26.85), (*c, 27.1), (*d, 27.1), panel)
    m.cap(lip, 26.85, gravel)
    m.box(-.1, -3.8, 26.85, 2.1, 1.9, .95, metal("9da3a7"))
    # Screened equipment yard beside the lift house.
    m.box(8.05, 3.2, DECK, 3, 6, .05, "4b4a49", bottom=False)
    m.box(9.58, 3.35, DECK, .25, 6.5, 2.4, stone, bottom=False)
    m.box(8.05, 6.5, DECK, 3.3, .25, 2.4, stone, bottom=False)
    m.box(7.85, 3.4, DECK, 1.2, 2.9, 1.5, metal("cdbf9f"), bottom=False)
    # The long white air handler carries eight condenser fans.
    m.box(-3.55, 2.95, 24.1, 10.8, 3.75, 2.45, "dcdfdc")
    for x in (-8.3, -3.5, 1.2):
        m.box(x, 2.95, DECK, .25, 3.4, .64, "5d6163", bottom=False, top=False)
    for x in (-7.35, -5.75):
        for j in range(4):
            y = 1.6+.9*j
            m.column(x, y, 26.55, .38, .1, "3c4144", 10 if m.detail else 6)
    if m.detail:
        for j in range(5):
            m.box(-3.6+j*1.05, 2.95, 26.55, .06, 3.65, .05, "c7ccca", bottom=False)
        for x, y, h in ((-6.9, -4, .8), (-6, -3.2, 1), (-4.9, -1.1, 1.2), (6, 3.6, .9)):
            m.column(x, y, DECK, .3, h, metal("a9adad"), 8)
        # Small dishes, turned to the south.
        for x, y in ((-5.6, -6.2), (.9, -9.3)):
            m.column(x, y, DECK, .06, .9, "777b7c", 5)
            m.beam((x, y, 24.4), (x+.06, y-.2, 24.5), .15, "d9dad4", 9, .48)


def pole(m, w, s, us):
    """An angled facade staff and draped flag, with no emblem on the second."""
    a, b = w.pt(s, 6.4, .15), w.pt(s, 9.2, 2.95)
    m.beam(a, b, .055, "e8e2d2", 6 if m.detail else 4)
    if m.detail:
        m.column(b[0], b[1], b[2]-.05, .1, .18, metal("d9b45f"), 6)
    along = lambda t: tuple(p+(q-p)*t for p, q in zip(a, b))
    drop = 2.1
    # Local flag frame: along the staff, then down.
    def at(u, v):
        x, y, z = along(.97-.5*u)
        return x+.13*sin(u*5+v*3), y, z-drop*v
    rows = 13 if us and m.detail else 1
    for i in range(4):
        for j in range(rows):
            u, U, v, V = i/4, (i+1)/4, j/rows, (j+1)/rows
            tint = "c8564e" if us else "e7e5dd"
            if us and m.detail and j % 2:
                tint = "f3ecdf"
            if us and i < 2 and j < 7 and m.detail:
                tint = "3c5080"
            p = at(u, v), at(U, v), at(U, V), at(u, V)
            m.quad(*p, tint)
            m.quad(*p[::-1], tint)


def build(m):
    m.prism(PLAN, -1.2, BASE, stone, False)
    m.prism(PLAN, BASE, ATTIC, red, False)
    m.prism(PLAN, ATTIC, RIM, stone, False)

    end = m.wall((-15.1, -11.2), (-10.0, -11.2))
    south = m.wall((-10.0, -11.5), (7.9, -11.5))
    east = m.wall((14.7, -4.7), (14.7, 12.62))
    street(m, end, 's', .1, [4.9])
    # Continue the bay numbers across the slightly projecting centre.
    bays = [(south, 's', 1, .15+2.75), (south, 's', 2, .15+8.25), (south, 's', 3, .15+13.75)]
    for w, side, i, c in bays:
        bay(m, w, c, side, i)
    for k in range(4):
        x, width = [(.55, 1), (5.65, 1.4), (11.15, 1.4), (17.05, 1.6)][k]
        rib(south, x, BASE+.2, width, SHELF-BASE-.2, .19, red, False)
        rib(south, x, SIXTH, width, ATTIC-SIXTH, .14, red, False)
        rib(south, x, 0, width, BASE-.35, .17, stone, False)
        if m.detail:
            rib(south, x, SHELF-.5, width+.06, .5, .25, trim, False)
    street(m, east, 'e', .35, [5.5, 5.5, 5.5])

    for path in (SOUTH, EAST):
        sweep(m, path, [(0, -1.2), (.24, -1.2), (.24, .75), (0, .82)], granite)
        sweep(m, path, [(0, 8), (.29, 8.1), (.29, 8.38), (0, 8.5)], trim)
        sweep(m, path, [(0, SHELF), (.23, SHELF), (.23, 19.55), (.31, 19.62), (.5, 19.98)], trim)
        sweep(m, path, [(.5, 19.98), (.5, 20.18), (0, 20.34)], cornice)
        sweep(m, path, [(0, ATTIC), (.18, ATTIC), (.18, 24.35), (.4, 24.52), (.4, RIM), (0, RIM)], stone)
        if m.detail:
            sweep(m, path, [(.18, 22.95), (.23, 22.97), (.23, 23.1), (.18, 23.12)], trim)

    # Ground openings and plain panels above them.
    for w, c in ((end, 2.55), (south, 2.9), (south, 13.9), (east, 3.1)):
        w.panel(c, .8, 2, 2.6, dark, .05)
        w.panel(c, 3.85, 2, 1.2, panel, .05)
        if m.detail:
            w.panel(c, .8, .12, 2.6, trim, .1)
            w.panel(c, 2.8, 2, .1, trim, .1)
            w.panel(c, 3.42, 2.3, .16, trim, .1)
            w.panel(c, 4.05, 1.6, .8, "b3a58e", .07)
    # Main entrance below the taller stone centre panel.
    rib(south, 8.4, 0, 3.6, 5.1, .22, trim)
    south.panel(8.4, .1, 2.5, 3.1, room, .26)
    south.panel(8.4, 3.45, 2.5, 1.05, dark, .26)
    if m.detail:
        for x in (-.62, 0, .62):
            south.panel(8.4+x, .1, .09, 3.1, granite, .3)
    m.light(*south.xy(8.4, 1.2), 3.4, 5, "ffd29a", False)
    # Service door and louver on 8th Street.
    east.panel(8.6, .15, 2.4, 3.7, "a89e8d", .05)
    east.panel(14.1, .1, 3.6, 3.5, "786f66", .05)
    east.panel(14.1, 3.95, 3.2, 1.05, "4e4b48", .05)
    if m.detail:
        for j in range(6):
            east.panel(14.1, .65+j*.5, 3.6, .05, "5d564f", .08)
        for j in range(5):
            east.panel(14.1, 4.05+j*.19, 3.2, .06, "8a857c", .08)
    pole(m, south, 5.65, True)
    pole(m, south, 11.15, False)

    # Light well floor and its restrained office windows.
    m.box(.07, 10.13, 5.4, 5.4, 4.9, .1, "4a4a47", bottom=False)
    well = m.wall((2.8, 7.65), (-2.65, 7.65))
    for k in range(4):
        pair(well, well.length/2, BASE+.75+k*FLOOR, 3.4, 2, 0 if k == 2 else None)

    tower(m)
    roof(m)
