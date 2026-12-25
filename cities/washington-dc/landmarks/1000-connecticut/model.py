"""1000 Connecticut Avenue: a granite K Street front, a glass corner and eleven steel pleats."""
from math import hypot
from art import (ashlar, clear_glass, edges, glass, leaf, metal, pavers,
                 warm)
from details import flag

PLACE = dict(
    name='1000 Connecticut Avenue',
    at=[-77.04029, 38.9029],
    angle=0,
    group='building',
    detail=60,
    replace=[[(-42, -16), (42, -16), (50, -12), (36, 20), (10, 9),
              (-18, 12), (-24, 26), (-42, 26)]],
    view=[14, -2, 20, 18.05, 60, -52],
)

ROOF = 40.76                 # median surveyed roof
RIM = 41.75
BASE = -3
FLOORS = [5.0 + 3.25*i for i in range(12)]   # floors 2 to 12, then the roof slab

granite = ashlar("d9d5cb")
white = ashlar("e4e2da")
steel = metal("b0b8bd")
panel = "e2e2dd"
dark_steel = metal("7d878c")
blue = glass("466f80")
deep = glass("2f4c58")
shop = glass("38525b")
rooms = [warm("587580"), warm("60797f"), warm("4f6c78")]
sedum = "66645a"
paving = pavers("d8d6cd")

SOUTH = -16.6
# Outside wall line, counterclockwise. The pleats and K Street bays sit in front.
PLAN = [(-42.2, SOUTH), (42.4, SOUTH), (43.5, -15.7), (49.9, -12.7),
        (50.92, -12.78), (35.5, 21.4), (9.52, 9.89), (1.71, 12.75),
        (-17.9, 12.69), (-17.94, 14.55), (-23.98, 14.55), (-23.97, 26.78),
        (-42.29, 26.73)]


def inset(ring, d):
    """Offset each edge inward and join the neighbouring lines."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % n]
        u = ((x-a[0]), (y-a[1]))
        v = ((b[0]-x), (b[1]-y))
        lu, lv = hypot(*u), hypot(*v)
        p, q = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        k = d/max(.3, 1+p[0]*q[0]+p[1]*q[1])
        out.append((x+(p[0]+q[0])*k, y+(p[1]+q[1])*k))
    return out


def occupied(face, bay, floor):
    """A fixed scatter of rooms, identical in the near and far models."""
    k = (face*73+bay*37+floor*101+bay*floor*17+face*floor*29) % 97
    return rooms[k % 3] if k < 17 else None


def grid(w, s, e, bays, face, *, stone=white, pier=.5, band=1.05, first=0,
         ground=True, vents=True, proud=.3):
    """Windows between continuous floor bands and full-height piers."""
    m = w.model
    c, width, step = (s+e)/2, e-s, (e-s)/bays
    low = .3 if ground else FLOORS[first]
    w.panel(c, low, width, ROOF-low, blue, .07)
    if ground:
        w.panel(c, .3, width, 3.7, shop, .1)
        w.panel(c, 4.0, width, 1.0+band*.5, stone, .2)
    for j in range(first, 11):
        z = FLOORS[j]
        if j != first or not ground:
            w.panel(c, z-band*.5, width, band, stone, .2)
        for i in range(bays):
            light = occupied(face, i, j)
            if light:
                w.panel(s+step*(i+.5), z+band*.5, step-pier, 3.25-band, light, .13)
        if m.detail and vents:
            w.panel(c, z+band*.5+.52, width, .09, dark_steel, .16)
    w.panel(c, ROOF-band*.35, width, band*.35, stone, .2)
    for i in range(bays+1):
        x = min(max(s+step*i, s+pier/2), e-pier/2)
        if m.detail:
            w.box(x, 0, pier*.72, proud, ROOF, stone, proud/2+.06)
        else:
            w.panel(x, 0, pier*.8, ROOF, stone, .3)


def k_street(m):
    """Three shallow projecting bays, each with a canted sunshade at the roof."""
    front = -17.3
    for k, (a, b) in enumerate(((-33.9, -12.55), (-6.5, 14.83), (20.96, 42.27))):
        ring = [(a, front), (b, front), (b, SOUTH+.05), (a, SOUTH+.05)]
        m.prism(ring, BASE, ROOF+.15, white, "cfcfc8")
        w = m.wall((a, front), (b, front))
        grid(w, 0, w.length, 7, k)
        # A folded roof blade rises outward over the top windows.
        y0, y1, z0, z1 = front+.1, -18.15, ROOF+.1, ROOF+1.3
        A, B = (a, y0), (b, y0)
        C, D = (b, y1), (a, y1)
        m.quad((*A, z0), (*D, z1-.16), (*C, z1-.16), (*B, z0), steel)
        m.quad((*D, z1-.16), (*D, z1), (*C, z1), (*C, z1-.16), steel)
        m.quad((*D, z1), (*A, z1), (*B, z1), (*C, z1), "e9ebe8")
        for p, q, flip in ((A, D, 0), (B, C, 1)):
            t = [(*p, z0), (*p, z1), (*q, z1), (*q, z1-.16)]
            m.quad(*(t[::-1] if flip else t), steel)
        m.quad((*B, z0), (*B, z1), (*A, z1), (*A, z0), steel)
    w = m.wall((-42.2, SOUTH), (42.4, SOUTH))
    for k, (a, b) in enumerate(((-41.2, -34.1), (-12.35, -6.7), (15.03, 20.76))):
        grid(w, a+42.2, b+42.2, 2, 5+k, vents=False)


def corner(m):
    """Glass lantern framed by a thin stone portal at Farragut Square."""
    w = m.wall((43.5, -15.7), (49.9, -12.7))
    n = w.length
    w.panel(n/2, 8.25, n, ROOF-8.25, blue, .06)
    w.panel(n/2, 0, n, 8.25, deep, .06)
    w.panel(n-.35, 0, .7, ROOF, deep, .1)
    a, b = .35, 6.05
    c = (a+b)/2
    for s in (a, b):
        w.box(s, BASE, .5, .85, 46.9, white, .3)
    w.box(c, 43.3, b-a-.5, .85, .6, white, .3)
    # Two-storey stone entrance surround and its recessed door.
    w.box(a+.95, 0, 1.4, .5, 8.25, white, .25)
    w.box(b-.95, 0, 1.4, .5, 8.25, white, .25)
    w.box(c, 6.7, b-a-3.3, .5, 1.55, white, .25)
    w.panel(c, .1, b-a-3.3, 3.2, warm("5f7376"), .1)
    for j in range(1, 11):
        z = FLOORS[j]
        w.panel(c, z-.2, b-a-.5, .42, steel, .13)
        for i in range(2):
            light = occupied(9, i, j)
            if light:
                w.panel(c+(i-.5)*2.6, z+.95, 2.45, 2.05, light, .1)
        if m.detail:
            w.panel(c, z+.85, b-a-.5, .1, steel, .13)
            for i in range(4):
                w.panel(a+.25+(b-a-.5)*(i+.5)/4, z+.2, .11, .66, steel, .14)
    w.panel(c, 8.25, .14, ROOF-8.25, steel, .16)
    if m.detail:
        w.box(c, 3.75, 4.3, 2.0, .12, clear_glass("a9c9cd"), 1.4)
        for s in (c-2.1, c, c+2.1):
            w.box(s, 3.6, .1, 2.0, .16, steel, 1.4)
    flag(m, 45.0, -11.6, ROOF, 9.3, 1.25)


def pleats(m):
    """Eleven folded bays over a flat two-storey base, between stone blades."""
    w = m.wall((50.92, -12.78), (35.5, 21.4))
    start, pitch, out = 2.12, 3.05, .74
    end = start+11*pitch
    flat = FLOORS[1]
    w.panel((start+end)/2, .25, end-start, flat-.25, blue, .06)
    w.panel((start+end)/2, .25, end-start, 3.85, shop, .09)
    w.panel((start+end)/2, 4.1, end-start, 1.2, steel, .15)
    for i in range(12):
        s = start+i*pitch
        if m.detail:
            w.box(s, 0, .36, .34, RIM, steel, .16)
        else:
            w.panel(s, 0, .36, RIM, steel, .2)
    if m.detail:
        w.panel((start+end)/2, 5.95, end-start, .09, dark_steel, .12)
        for i in range(11):
            w.panel(start+(i+.5)*pitch, 5.3, .13, .65, steel, .14)
    for i in range(11):
        a, b = start+i*pitch+.16, start+(i+1)*pitch-.16
        mid = (a+b)/2
        p, q, r = w.xy(a, .06), w.xy(mid, out), w.xy(b, .06)
        m.tri((*r, flat), (*q, flat), (*p, flat), dark_steel)
        m.tri((*p, RIM), (*q, RIM), (*r, RIM), "d0d2cc")
        for side, f in enumerate((m.wall(p, q), m.wall(q, r))):
            c = f.length/2
            f.panel(c, flat, f.length, RIM-flat, blue, 0)
            f.panel(c, flat, f.length, .55, steel, .055)
            for j in range(1, 11):
                z = FLOORS[j]
                if j > 1:
                    f.panel(c, z-.45, f.length, 1.0, steel, .055)
                light = occupied(11+side, i, j)
                if light:
                    f.panel(c, z+.55, f.length-.26, 2.25, light, .03)
                if m.detail:
                    f.panel(c, z+1.03, f.length, .08, dark_steel, .055)
            f.panel(c, ROOF-.65, f.length, RIM-ROOF+.65, white, .06)
            if m.detail:
                s = f.length-.06 if side == 0 else .06
                f.panel(s, flat, .12, RIM-flat, steel, .07)
    # Solid granite blades close the folded wall at either end.
    for a, b in ((0, start-.2), (end+.2, w.length)):
        w.box((a+b)/2, BASE, b-a, .5, RIM+.75-BASE, granite, 0)


def back(m):
    """The alley walls are not well documented. Keep their openings restrained."""
    walls = m.walls(PLAN)
    for k, bays in ((5, 8), (6, 2), (7, 6), (10, 3), (11, 5), (12, 13)):
        w = walls[k]
        grid(w, .8, w.length-.8, bays, 20+k, stone=granite, pier=.95,
             band=1.35, ground=False, vents=False, proud=.16)


def fan(m, x, y, z):
    m.column(x, y, z, 1.85, .7, "a9b1b3", 16 if m.detail else 8, cap="39454b")
    if m.detail:
        for k in range(3):
            m.box(x, y, z+.73, 3.2, .4, .06, "c4cbcb", k*1.0472, bottom=False)
        m.column(x, y, z+.8, .4, .14, "8b9698", 8)


def roof(m):
    inner = inset(PLAN, .42)
    m.cap(PLAN, RIM, "dcd9d0", holes=[inner])
    for a, b in edges(inner):
        m.quad((*b, ROOF), (*a, ROOF), (*a, RIM), (*b, RIM), granite)
    m.cap(inner, ROOF, sedum)

    # Planted penthouse with an open cooling yard at its west end.
    house = [(-24.2, -6.2), (16.2, -6.2), (16.2, 7.8), (-1.5, 7.8), (-1.5, 9.8), (-24.2, 9.8)]
    m.prism(house, ROOF, 45.3, panel, "deddd6")
    m.cap(inset(house, .9), 45.34, sedum)
    yard = [(-36.4, -6.2), (-24.2, -6.2), (-24.2, 9.8), (-36.4, 9.8)]
    core = inset(yard, .35)
    m.sides(yard, ROOF, yard, 46.38, panel)
    m.cap(yard, 46.38, "e6e6e1", holes=[core])
    for a, b in edges(core):
        m.quad((*b, 43.6), (*a, 43.6), (*a, 46.38), (*b, 46.38), "9ca4a5")
    m.cap(core, 43.6, "4d565a")
    for y in (-3.35, 1.8, 6.95):
        m.box(-30.3, y, 43.6, 8.2, 4.5, 1.15, "929c9f", top="adb5b6", bottom=False)
        fan(m, -30.3, y, 44.75)
    # Lower lift and service well at the east end of the penthouse.
    m.box(18.7, .8, ROOF, 5.0, 14, 3.1, panel, top="4c5557", bottom=False)

    # K Street terrace, stepping onto the timber corner deck.
    m.cap([(-9.5, -16.0), (32.5, -16.0), (28.5, -6.8), (-9.5, -6.8)], ROOF+.05, paving)
    m.cap([(32.5, -16.0), (42.0, -16.0), (48.6, -11.8), (44.4, -2.2),
           (35.6, -4.6), (28.5, -6.8)], ROOF+.05, "85796c")
    m.box(1.8, -8.6, ROOF, 13.5, 1.2, .75, "cbc8be", top=leaf("6f7f4f"), bottom=False)
    m.box(14.2, -11.2, ROOF, 4.2, 5.4, .8, "d6d3ca", top=leaf("66764b"), bottom=False)
    if m.detail:
        spots = [(-6, -12.8), (-1.5, -12.8), (2.5, -12.8), (7, -12.8), (19, -10), (22, -10),
                 (20, -13.8), (23.5, -13.8), (28, -8.8), (29.5, -13.6), (36, -13.4),
                 (36, -8.4), (40.5, -11), (43, -7.2)]
        for i, (x, y) in enumerate(spots):
            m.box(x, y, ROOF+.72, 1.05, 1.05, .08, "b88663", i*.4)
            m.box(x, y, ROOF+.05, .14, .14, .67, "685c50", top=False, bottom=False)
            for d in (-.95, .95):
                m.box(x+d, y, ROOF+.05, .46, .46, .46, "57504a", bottom=False)
        for x, y in ((-28, -11.5), (-12.5, -12.5), (27, 3.5), (31, 9.5), (-33, 18)):
            m.box(x, y, ROOF, .9, .9, .16, "aaa89f", bottom=False)


def entrance(m):
    """The glazed K Street canopy has a triangulated steel frame."""
    a, b, y0, y1, z = -4.0, 12.3, -17.55, -21.0, 4.35
    m.quad((a, y1, z), (b, y1, z), (b, y0, z), (a, y0, z), clear_glass("a9cfd0"))
    m.box((a+b)/2, y1, z-.16, b-a, .16, .24, steel)
    if m.detail:
        n = 6
        for i in range(n):
            u, v = a+(b-a)*i/n, a+(b-a)*(i+1)/n
            c = (u+v)/2
            m.beam((u, y0, z-.12), (c, y1, z-.12), .06, steel, 4)
            m.beam((c, y1, z-.12), (v, y0, z-.12), .06, steel, 4)
    w = m.wall((a, -17.3), (b, -17.3))
    w.panel(w.length/2, .15, 5.2, 3.5, warm("5f7376"), .14)


def build(m):
    m.prism(PLAN, BASE, RIM, granite, cap=False)
    k_street(m)
    corner(m)
    pleats(m)
    back(m)
    roof(m)
    entrance(m)
