"""Orchard Gateway, 277 Orchard Road, Singapore.

Local frame: +X runs east along Somerset Road, +Y runs north to Orchard Road.
A tall gridded tower crosses the site from road to road. Its Orchard Road face
is a sail, full width at street level and closing to a point at the roof. A
long hotel slab stands on columns over the retail podium behind it.
"""
from math import cos, hypot, pi, sin, tau

from art import (ashlar, curtain, glass, metal, pavers, rectangle, warm,
                 washed, water)

# Plan, metres. Estimated, see source.json.
TW, TE = -10.0, 10.0                    # tower sides, two rows of rooms
NOTCH = 4.8                             # the recessed bay of the south end
FRONT_W, FRONT_E = (TW, 6.0), (TE, 17.5)  # skewed Orchard Road face
HINGE = (TE, -29.0)                     # where the twisted east face starts
SOUTH = -55.0
WEST, EAST = -30.0, 92.0
POD_S, POD_N = -53.0, -29.0
HOT_S, HOT_N = -51.0, -31.0              # two rows of rooms and a corridor
TOP, POD, SOFFIT, SLAB = 109.6, 43.0, 57.5, 92.0
FLOORS = 25
BASE = 9.0                              # first tower grid line
STEP = (TOP-1.6-BASE)/FLOORS

L_PLAN = [(WEST, POD_S), (TW, POD_S), (TW, SOUTH), (TE, SOUTH), (TE, POD_S), (EAST, POD_S),
          (EAST, POD_N), (TE, POD_N), FRONT_E, FRONT_W, (TW, POD_N), (WEST, POD_N)]
L_LOT = [(WEST-1, POD_S-1), (TW-1, POD_S-1), (TW-1, SOUTH-1), (TE+1, SOUTH-1), (TE+1, POD_S-1),
         (EAST+1, POD_S-1), (EAST+1, POD_N+1), (TE+1, POD_N+1), (TE+1, 19.6), (TW-1, 7),
         (TW-1, POD_N+1), (WEST-1, POD_N+1)]

PLACE = dict(name="Orchard Gateway", at=[103.8388923, 1.3009594], angle=-12,
             group="attraction", view=[14, -20, 48, 17.85, 60, 166],
             detail=62, replace=[L_PLAN],
             lot=dict(ground=L_LOT, surface="plaza"))

SILVER = metal("cfd4d3")
WHITE = ashlar("e3e5e1")
GREY = ashlar("a6abaa")
SHADE = metal("7e8584")
TEAL = glass("5d9a9a")
TEAL_2 = glass("77b0ac")
BLUE = glass("5c86a4")
DARK = glass("33434d")
SMOKE = glass("27323a")
LOUVRE = metal("4d5455")
LAMP = warm("b7a37e")
ROOF = ashlar("b9bcb6")
GREEN = washed("5d7f4c")


def sail(z):
    """Share of the Orchard Road face still in the sail at height z."""
    s = min(1, max(0, (z-6)/(TOP-6)))
    return max(.004, 1-s**1.9)


def crest(z):
    t = sail(z)
    return (FRONT_W[0]+t*(FRONT_E[0]-FRONT_W[0]), FRONT_W[1]+t*(FRONT_E[1]-FRONT_W[1]))


class Skin:
    """A vertical ruled face whose two ends may move with height."""
    def __init__(self, m, a, b):
        self.m, self.a, self.b = m, a, b

    def pt(self, t, z, out=0):
        (ax, ay), (bx, by) = self.a(z), self.b(z)
        dx, dy = bx-ax, by-ay
        n = hypot(dx, dy) or 1
        return (ax+t*dx+out*dy/n, ay+t*dy-out*dx/n, z)

    def patch(self, t0, t1, z0, z1, tint, out):
        self.m.quad(self.pt(t0, z0, out), self.pt(t1, z0, out),
                    self.pt(t1, z1, out), self.pt(t0, z1, out), tint)

    def width(self, z):
        (ax, ay), (bx, by) = self.a(z), self.b(z)
        return hypot(bx-ax, by-ay)


def occupied(face, floor, bay):
    """A fixed scatter of lit rooms, the same at both detail levels."""
    n = (face*73856093) ^ ((floor+3)*19349663) ^ ((bay+5)*83492791)
    return (n ^ (n >> 7) ^ (n >> 13)) % 100 < 15


def grid(m, skin, bays, seed, z0=BASE, z1=TOP-1.6):
    """White frame, paired teal panes and a scatter of occupied rooms."""
    rows = [i for i in range(FLOORS)
            if BASE+i*STEP >= z0-.1 and BASE+(i+1)*STEP <= z1+.1]
    if m.detail and z0 == BASE:
        for j in range(bays):
            skin.patch((j+.06)/bays, (j+.94)/bays, .5, BASE-.7, DARK if j % 3 else BLUE, .12)
    for i in rows:
        z = BASE+i*STEP
        for j in range(bays):
            lit = occupied(seed, i, j)
            if not (lit or m.detail):
                continue
            t0, t1 = (j+.17)/bays, (j+.86)/bays
            tint = LAMP if lit else (BLUE if (i*5+j*3+seed) % 7 < 2 else TEAL_2 if (i+j) % 3 else DARK)
            skin.patch(t0, t1, z+.95, z+STEP-.45, tint, .12)
        if m.detail:
            w = .24/max(1, skin.width(z))
            for j in range(bays+1):
                t = min(1-w, max(w, j/bays))
                skin.patch(t-w, t+w, z, z+STEP, SILVER, .3)
        if m.detail or i % 2 == 0:
            skin.patch(0, 1, z-.22, z+.3, SILVER, .34)


def fixed(p):
    return lambda z: p


def tower(m):
    zs = [0, 6]+[BASE+i*STEP for i in range(FLOORS+1)]+[TOP]
    if not m.detail:
        zs = zs[:2]+zs[3::3]+([TOP] if zs[3::3][-1] != TOP else [])
    east = Skin(m, fixed(HINGE), crest)
    north = Skin(m, crest, fixed(FRONT_W))
    for a, b in zip(zs, zs[1:]):
        east.patch(0, 1, a, b, TEAL, 0)
        north.patch(0, 1, a, b, SMOKE if a < 30 else DARK, 0)
    corner, back = (TW, SOUTH), (TE, SOUTH)
    m.wall(FRONT_W, corner).panel((FRONT_W[1]-SOUTH)/2, 0, FRONT_W[1]-SOUTH, TOP, TEAL, 0)
    m.wall(back, HINGE).panel((HINGE[1]-SOUTH)/2, 0, HINGE[1]-SOUTH, TOP, TEAL, 0)

    # South end: one bay steps back where the hotel slab passes through.
    m.wall((TW, SOUTH), (NOTCH, SOUTH)).panel((NOTCH-TW)/2, 0, NOTCH-TW, TOP, TEAL, 0)
    for z0, z1 in ((0, 66), (79, TOP)):
        m.wall((NOTCH, SOUTH), (TE, SOUTH)).panel((TE-NOTCH)/2, z0, TE-NOTCH, z1-z0, TEAL, 0)
    m.quad((NOTCH, SOUTH+3, 66), (TE, SOUTH+3, 66), (TE, SOUTH+3, 79), (NOTCH, SOUTH+3, 79), LOUVRE)
    m.quad((NOTCH, SOUTH, 66), (TE, SOUTH, 66), (TE, SOUTH+3, 66), (NOTCH, SOUTH+3, 66), ROOF)
    m.quad((NOTCH, SOUTH+3, 79), (TE, SOUTH+3, 79), (TE, SOUTH, 79), (NOTCH, SOUTH, 79), WHITE)
    m.quad((NOTCH, SOUTH, 66), (NOTCH, SOUTH+3, 66), (NOTCH, SOUTH+3, 79), (NOTCH, SOUTH, 79), SILVER)

    roof = [(TW, SOUTH), (TE, SOUTH), HINGE, crest(TOP), FRONT_W]
    m.cap(roof[:4], TOP-1.1, ROOF)

    # Gridded faces. The east face twists with the sail, so it uses the same frame.
    grid(m, east, 9, 1)
    grid(m, Skin(m, fixed(back), fixed(HINGE)), 6, 2, 93)
    grid(m, Skin(m, fixed(FRONT_W), fixed((TW, POD_N))), 8, 3)
    grid(m, Skin(m, fixed((TW, POD_N)), fixed(corner)), 6, 4, 93)
    grid(m, Skin(m, fixed(corner), fixed((NOTCH, SOUTH))), 4, 5)
    side = Skin(m, fixed((NOTCH, SOUTH)), fixed(back))
    grid(m, side, 1, 6, BASE, 66)
    grid(m, side, 1, 6, 79)

    # Sail: deep silver sun bars, some broken, and a broad curved edge.
    for i in range(FLOORS):
        z = BASE+i*STEP
        w = north.width(z)
        if w < 1.5:
            continue
        bays = max(1, round(w/3.6))
        for j in range(bays):
            lit = occupied(8, i, j)
            if lit:
                north.patch((j+.12)/bays, (j+.88)/bays, z+.8, z+STEP-.7, LAMP, .1)
            if m.detail:
                north.patch(j/bays, j/bays+.12/w, z, z+STEP, LOUVRE, .14)
        if m.detail:
            stop = (1, 1, .72, 1, .86)[i % 5]
            sun_bar(m, north, 0, stop, z)
            if i % 4 == 2 and w > 12:
                sun_bar(m, north, .3, .62, z+STEP/2)
        elif i % 2 == 0:
            north.patch(0, 1, z-.2, z+.3, SILVER, .3)
    for a, b in zip(zs, zs[1:]):
        # The edge stays about 1.5 m wide while the face narrows.
        wa, wb = (min(.5, 1.5/max(.1, north.width(z))) for z in (a, b))
        m.quad(north.pt(0, a, .75), north.pt(wa, a, .75), north.pt(wb, b, .75), north.pt(0, b, .75), SILVER)
        m.quad(east.pt(1, a), north.pt(0, a, .75), north.pt(0, b, .75), east.pt(1, b), WHITE)
        m.quad(north.pt(1-wa, a, .75), north.pt(1, a, .75), north.pt(1, b, .75), north.pt(1-wb, b, .75), SILVER)
        if m.detail:
            m.quad(north.pt(wa, a, .75), north.pt(wa, a), north.pt(wb, b), north.pt(wb, b, .75), GREY)

    # Parapet, blank name panel and enclosed plant below the parapet line.
    for a, b in zip(roof[:4], roof[1:4]+roof[:1]):
        parapet(m, a, b, TOP-1.6, TOP, SILVER)
    east.patch(.12, .58, TOP-2*STEP-1.4, TOP-STEP-1.4, WHITE, .5)
    m.box(-1, -42, TOP-1.1, 11, 15, .95, SHADE, top=LOUVRE, bottom=False)
    m.box(-5, -21, TOP-1.1, 6, 10, .8, GREY, bottom=False)


def sun_bar(m, skin, t0, t1, z):
    a, b, c, d = skin.pt(t0, z), skin.pt(t1, z), skin.pt(t1, z, .8), skin.pt(t0, z, .8)
    up = lambda p: (p[0], p[1], z+.34)
    m.quad(d, c, up(c), up(d), SILVER)
    m.quad(up(d), up(c), up(b), up(a), WHITE)
    m.quad(a, b, c, d, SHADE)


def parapet(m, a, b, z0, z1, tint, thick=.35):
    w = m.wall(a, b)
    w.box(w.length/2, z0, w.length, thick, z1-z0, tint, -thick/2)


def hotel(m, x0, x1, z0, seed):
    """Hotel floors as dark recesses between thin, deep sun shelves."""
    y0, y1 = HOT_S, HOT_N
    n = round((SLAB-z0)/3.45)
    step = (SLAB-z0)/n
    ring = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    m.prism(ring, z0, SLAB, DARK, cap=ROOF, bottom=True)
    inner = x1 if seed == 9 else x0       # the end that meets the tower
    for i in range(n+1):
        z = z0+i*step
        shelf = 1.5 if i % 2 == 0 else 1.2
        a, b = (x0-shelf, x1) if inner == x1 else (x0, x1+shelf)
        if m.detail or i in (0, n) or i % 2 == 0:
            m.box((a+b)/2, (y0+y1)/2, z-.24, b-a, y1-y0+2*shelf, .48, GREY, top=WHITE)
    for f, wall in enumerate(m.walls(ring)):
        if (f == 1 and inner == x1) or (f == 3 and inner == x0):
            continue
        rooms = max(2, round(wall.length/4.1))
        for i in range(n):
            for j in range(rooms):
                lit = occupied(seed+f, i, j)
                s = wall.length*(j+.5)/rooms
                if lit:
                    wall.panel(s, z0+i*step+.55, 2.3, step-1.05, LAMP, .09)
                elif m.detail and (i*3+j*5+f) % 4 != 1:
                    wall.panel(s, z0+i*step+.4, 2.5, step-.8, BLUE if (i+j) % 3 else TEAL, .07)


def podium(m):
    for x0, x1, seed in ((WEST, TW, 11), (TE, EAST, 12)):
        mid, w, d = (x0+x1)/2, x1-x0, POD_N-POD_S
        # Recessed street level behind a colonnade.
        m.box(mid, POD_N-(d-5)/2, 0, w, d-5, 9.5, SMOKE, top=False, bottom=False)
        ring = rectangle(mid, (POD_S+POD_N)/2, w, d)
        m.prism(ring, 9.5, POD-1.1, WHITE, cap=ROOF, bottom=True)
        walls = m.walls(ring)
        south = walls[0]
        # Dark parking screens in a white surround, crossed by thin ledges.
        margin = 3.2
        south.panel(w/2, 13.2, w-2*margin, 24.4, LOUVRE, .1)
        for i in range(5):
            z = 13.2+i*4.88
            if m.detail:
                cells = round((w-2*margin)/3.1)
                for j in range(cells):
                    if (i*2+j*3) % 5 < 3:
                        u = (w-2*margin)/cells
                        south.panel(margin+(j+.5)*u, z+1.0, u*.92, 1.7+(j % 2)*.8, SHADE, .16)
                south.box(w/2, z+4.35, w-2*margin, 1.0, .42, SILVER, .5, WHITE)
            elif i % 2 == 0:
                south.panel(w/2, z+4.35, w-2*margin, .5, SILVER, .3)
        ribbons(m, south, margin, w-margin, seed)
        parapet(m, *[south.xy(s) for s in (0, w)], POD-1.1, POD, SILVER)
        # Columns, shopfronts and a few lit bays along the street.
        count = max(3, round(w/9))
        for j in range(count):
            x = x0+w*(j+.5)/count
            m.column(x, POD_S+1.4, 0, .8, 9.5, WHITE, 10 if m.detail else 6, cap=False)
        shop = m.wall((x0, POD_S+5), (x1, POD_S+5))
        for j in range(count*2):
            s = w*(j+.5)/(count*2)
            if j % 3 != 1:
                shop.panel(s, .5, w/(count*2)-.7, 4.1, warm("c3a273") if j % 3 == 0 else curtain("5f7f88"), .08)
            if m.detail:
                shop.panel(s, 5.1, w/(count*2)-.5, 3.7, TEAL, .08)
        shop.box(w/2, 4.75, w-1, 1.9, .3, SILVER, .95)
        # North side and exposed end.
        back = walls[2]
        back.panel(w/2, 1, w-1.2, POD-3, TEAL if seed == 11 else GREY, .08)
        for i in range(1, 9):
            if m.detail or i % 3 == 0:
                back.panel(w/2, 1+i*4.55, w-1.2, .3, SILVER, .16)
        if seed == 11 and m.detail:
            for j in range(8):
                back.panel(1+(w-2)*j/7, 1, .22, POD-3, SILVER, .18)
        end = walls[3] if seed == 11 else walls[1]
        if m.detail:
            for i in range(1, 8):
                end.panel(end.length/2, 9.5+i*4.1, end.length, .16, GREY, .06)
        parapet(m, ring[2], ring[3], POD-1.1, POD, SILVER)
        parapet(m, end.a, end.b, POD-1.1, POD, SILVER)


def ribbons(m, wall, s0, s1, seed):
    """Crossing pale bands over the parking screen, drawn from plain sine curves."""
    span = s1-s0
    curves = ([(0, 1, 34, -17, .5, 0)] if seed == 11 else
              [(0, .72, 15.5, 15, 1, 0), (.17, 1, 34, -17, .85, .1), (.5, 1, 16, 11, 1, 0)])
    n = 22 if m.detail else 9
    for k, (a, b, base, rise, turns, phase) in enumerate(curves):
        def at(t):
            return s0+span*(a+(b-a)*t), base+rise*sin(pi*(turns*t+phase))
        for i in range(n):
            (sa, za), (sb, zb) = at(i/n), at((i+1)/n)
            ha, hb = (1.1+1.5*sin(pi*t) for t in (i/n, (i+1)/n))
            out = 1.08+.05*k
            m.quad(wall.pt(sa, za, out), wall.pt(sb, zb, out),
                   wall.pt(sb, zb+hb, out), wall.pt(sa, za+ha, out), WHITE)


def sky_terrace(m):
    """Open level between podium roof and the raised hotel."""
    m.box(48, -35, POD-1.1, 66, 8, SOFFIT-POD+.9, SMOKE, top=False, bottom=False)
    lobby = m.wall((15, -39), (81, -39))
    for j in range(15):
        s = 66*(j+.5)/15
        if j % 5 in (0, 3):
            lobby.panel(s, POD+.3, 3.1, 4.6, LAMP, .1)
        if m.detail:
            lobby.panel(s, POD+6, 3.7, 6.7, TEAL, .1)
    rear = m.wall((81, -31), (15, -31))
    if m.detail:
        for j in range(12):
            rear.panel(66*(j+.5)/12, POD+1, 4.9, 12, TEAL if j % 3 else BLUE, .1)
    for x in (20, 36, 52, 68):
        m.column(x, -49.5, POD-1.1, 1.05, SOFFIT-POD+1, WHITE, 12 if m.detail else 6, cap=False)
    # Woven oval drum below the cantilevered end.
    m.column(84.5, -44, POD-1.1, 5.2, SOFFIT-POD+1, SHADE, 20 if m.detail else 10, cap=False)
    if m.detail:
        for i in range(6):
            m.column(84.5, -44, POD+.5+i*2.25, 5.4, .8, GREY, 20)
        for x in range(18, 90, 8):
            m.tree(x, -51.8, POD-1.1, 3)


def roof_garden(m):
    for x0, x1 in ((WEST, TW), (TE, EAST)):
        ring = rectangle((x0+x1)/2, (HOT_S+HOT_N)/2, x1-x0, HOT_N-HOT_S)
        for a, b in list(zip(ring, ring[1:]+ring[:1])):
            parapet(m, a, b, SLAB, SLAB+1.25, TEAL_2, .25)
    m.box(56, -47.8, SLAB+.2, 38, 4.4, .5, WHITE, top=water("62aebb"), bottom=False)
    m.box(38, -35.5, SLAB+.2, 26, 6, 3.1, GREY, top=ROOF, bottom=False)
    m.box(72, -35.5, SLAB+.2, 20, 5.5, 2.6, SHADE, top=LOUVRE, bottom=False)
    m.box(-20, -48, SLAB+.2, 17, 3.4, .7, WHITE, top=GREEN, bottom=False)
    m.box(-20, -36, SLAB+.2, 12, 6, 2.8, GREY, top=ROOF, bottom=False)
    for x in (-27, -22.5, -18, -13.5):
        m.tree(x, -48, SLAB+.7, 4.2)
    for x in (15, 21, 82, 88):
        m.tree(x, -47, SLAB+.3, 4)
    if m.detail:
        for i in range(8):
            m.box(27+i*3.1, -40.5, SLAB+2.9, .25, 5, .25, SILVER)
        for x in range(40, 75, 5):
            m.box(x, -43.8, SLAB+.25, .8, 2, .35, WHITE)


def street_front(m):
    """Orchard Road entrance, canopies and the landing of the tubular bridge."""
    w = m.wall(FRONT_E, FRONT_W)
    n = 7
    for j in range(n):
        s = w.length*(j+.5)/n
        if j != 3:
            w.panel(s, .3, w.length/n-.5, 4.2, warm("caa978") if j in (1, 5) else curtain("587781"), .1)
    w.panel(w.length/2, .1, 2.9, 4.1, SMOKE, .12)
    w.box(w.length/2, 5.0, w.length-3, 3.0, .28, SILVER, 1.5, TEAL_2)
    w.box(w.length/2, 5.9, 10, .35, 1.3, WHITE, .6)      # blank sign panel
    if m.detail:
        for j in range(8):
            s = 4+(w.length-8)*j/7
            m.beam(w.pt(s, 7.4, .2), w.pt(s, 5.3, 2.8), .09, SILVER, 4)
    # A round collar receives the bridge. The span itself crosses the public road.
    s, z, r = w.length*.6, 17.0, 3.3
    sides = 20 if m.detail else 10
    a, b, c = w.pt(s, z, -.2), w.pt(s, z, 1.6), w.pt(s, z, 3.2)
    m.beam(a, b, r+.55, SILVER, sides)
    m.beam(b, c, r, glass("4f8f78"), sides)
    for centre, radius, tint in ((b, r+.55, SILVER), (c, r, glass("3f7564"))):
        q = w.xy(0, 1)
        o = w.xy(0, 0)
        nx, ny = q[0]-o[0], q[1]-o[1]
        rim = [(centre[0]-ny*radius*cos(tau*i/sides), centre[1]+nx*radius*cos(tau*i/sides),
                centre[2]+radius*sin(tau*i/sides)) for i in range(sides)]
        for i in range(sides):
            m.tri(centre, rim[i], rim[(i+1) % sides], tint)
    m.light(*w.pt(w.length/2, 3.6, 3), 9, "ffd6a0")
    m.light(36, POD_S-1, 3.5, 11, "ffd6a0")
    m.light(66, POD_S-1, 3.5, 11, "ffd6a0")


def build(m):
    m.cap(L_LOT, .06, pavers("b3aea6"))
    podium(m)
    sky_terrace(m)
    hotel(m, WEST, TW, 47.0, 9)
    hotel(m, TE, EAST, SOFFIT, 14)
    tower(m)
    roof_garden(m)
    street_front(m)
