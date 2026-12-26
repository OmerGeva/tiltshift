"""Liberty's Tudor building and its Kingly Street bridge, London, 1924-25.

Local X runs west along Great Marlborough Street, which lies on the -Y side.
"""
from math import cos, hypot, sin, tau
from art import (ashlar, brass, brick, glass, metal,
                 shingle, standing_seam, warm)

# Ground outline, generalised. Carnaby Street corner first, then westward.
OUTLINE = [(-40.05, -14.23), (8.15, -14.23), (37.52, -12.18), (36.97, -4.9),
           (33.81, 8.94), (32.04, 17.64), (-40.06, 8.28)]
BRIDGE = [(36.97, -4.9), (44.36, -3.86), (41.78, 10.05), (33.81, 8.94)]

PLACE = dict(name="Liberty London", at=[-0.1401, 51.51382809], group="attraction",
             angle=204.385, view=[0, -5, 9, 18.75, 57, 128], detail=60,
             anchor=[0, -8, 26],
             replace=[OUTLINE, BRIDGE],
             lot=dict(ground=[(-41, -15.2), (8.2, -15.2), (38.4, -13.1), (37.9, -5.7),
                              (45.2, -4.7), (42.6, 11), (34.5, 10), (32.9, 18.7), (-41, 9.2)],
                      surface="plaza"))

PLASTER = "ebe6da"
OAK = "2b2a2b"
FRAME = metal("29292b")
STONE = ashlar("cfc4ad")
TRIM = ashlar("e0d6c0")
TILE = shingle("70503f")
SLATE = shingle("595a55")
LEAD = standing_seam("7b8083")
TERRACOTTA = brick("a5573a")
WHITE_BRICK = brick("d9d4c6")
PANE = glass("4b5a63")
SHOP = glass("55636a")
GOLD = brass("c99b45")
LAMP = warm("a08a68")

STOREYS = (4.6, 8.25, 11.8)
EAVES = 15.2
RIDGE = 20.2


class Front:
    """A straight frontage. s runs along it, out is towards the street."""

    def __init__(self, m, a, b):
        self.m, self.wall = m, m.wall(a, b)

    def slab(self, s0, s1, back, out, z0, z1, tint, cap=LEAD, bottom=False):
        w = self.wall
        self.m.prism([w.xy(s0, out), w.xy(s1, out), w.xy(s1, back), w.xy(s0, back)],
                     z0, z1, tint, cap=cap, bottom=bottom)

    def face(self, out):
        w = self.wall
        return self.m.wall(w.xy(0, out), w.xy(w.length, out))


def lights_on(seed, i, floor):
    return (seed*7+i*5+floor*11+i*floor*3) % 13 < 3


def casement(m, w, s, z, wide, h, cols, on, out=0.):
    """Leaded mullion and transom window. Occupied rooms keep both levels."""
    w.panel(s, z-.1, wide+.24, h+.2, FRAME, out+.09)
    w.panel(s, z, wide, h, LAMP if on else PANE, out+.12)
    if m.detail:
        for i in range(1, cols):
            w.panel(s-wide/2+wide*i/cols, z, .11, h, FRAME, out+.15)
        w.panel(s, z+h*.56, wide, .1, FRAME, out+.16)


def oriel(m, w, s, z, wide, h, on):
    """Shallow canted bay window on brackets."""
    d, n = .72, .5
    def ring(k=0.):
        return [w.xy(s-wide/2-k, 0), w.xy(s-wide/2+n-k, d+k),
                w.xy(s+wide/2-n+k, d+k), w.xy(s+wide/2+k, 0)]
    m.prism(ring(), z-.55, z+h+.3, FRAME, cap=LEAD, bottom=True)
    r = ring()
    for i in range(3):
        f = m.wall(r[i], r[i+1])
        lit = on and i == 1
        f.panel(f.length/2, z, f.length-.16, h, LAMP if lit else PANE, .04)
        if m.detail:
            f.panel(f.length/2, z-.42, f.length-.3, .27, PLASTER, .04)
            f.panel(f.length/2, z+h*.55, f.length-.1, .1, FRAME, .07)
            if i == 1:
                for k in (1, 2):
                    f.panel(f.length*k/3, z, .1, h, FRAME, .07)


def studs(m, w, s0, s1, z0, z1, holes=(), out=0., pitch=.86):
    """Close studding between rails. The overview merges alternate timbers."""
    width = .27
    if not m.detail:
        pitch, width = pitch*2, width*2
    n = max(1, round((s1-s0)/pitch))
    for i in range(n+1):
        s = s0+width/2+(s1-s0-width)*i/n
        cuts = [(z0, z1)]
        for c, z, wide, h in holes:
            if abs(s-c) < (wide+width)/2:
                cuts = [q for a, b in cuts for q in ((a, min(b, z)), (max(a, z+h), b))
                        if q[1]-q[0] > .3]
        for a, b in cuts:
            w.panel(s, a, width, b-a, OAK, out+.045)


def rail(w, s0, s1, z, h=.3, out=0.):
    w.panel((s0+s1)/2, z-h/2, s1-s0, h, OAK, out+.065)


def timbered(m, w, s0, s1, floors, windows, seed, z1=EAVES):
    """windows holds (floor, centre, width, height, columns, projecting)."""
    levels = list(floors)+[z1]
    for f, (a, b) in enumerate(zip(levels, levels[1:])):
        here = [v for v in windows if v[0] == f]
        sill = a+1.05
        studs(m, w, s0, s1, a, b, [(v[1], sill-.1, v[2]+.2, v[3]+.2) for v in here])
        for i, v in enumerate(here):
            on = lights_on(seed, i, f)
            if v[5]:
                oriel(m, w, v[1], sill, v[2], v[3], on)
            else:
                casement(m, w, v[1], sill, v[2], v[3], v[4], on)
        rail(w, s0, s1, a+.12)
        if m.detail:
            rail(w, s0, s1, sill-.22, .16)
    rail(w, s0, s1, z1-.17, .34)


def pitched(m, a, b, half, z, top, tint=TILE, ends=(PLASTER, PLASTER)):
    """Closed gabled roof along a-b. The end triangles are jettied gables."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = hypot(dx, dy)
    u, v = -dy/n*half, dx/n*half
    al, ar = (a[0]+u, a[1]+v, z), (a[0]-u, a[1]-v, z)
    bl, br = (b[0]+u, b[1]+v, z), (b[0]-u, b[1]-v, z)
    at, bt = (*a, top), (*b, top)
    m.quad(ar, br, bt, at, tint)
    m.quad(bl, al, at, bt, tint)
    if ends[0]:
        m.tri(al, ar, at, ends[0])
    if ends[1]:
        m.tri(br, bl, bt, ends[1])
    m.quad(al, bl, br, ar, OAK)


def gable(m, w, s, out, half, z, top, back, seed, window=True, vane=True, rear=TILE):
    """Street gable with bargeboards, tie beam, studs and an attic window."""
    over = half+.32
    front = w.xy(s, out+.3)
    pitched(m, front, w.xy(s, back), over, z, top, ends=(PLASTER, rear))
    rise = top-z
    o = out+.36
    for d in (-1, 1):
        foot, peak = w.pt(s+d*(over+.06), z-.06, o), w.pt(s, top+.1, o)
        low, high = w.pt(s+d*(over-.42), z-.06, o), w.pt(s, top-.62, o)
        q = (foot, low, high, peak)
        m.quad(*(q if d < 0 else q[::-1]), OAK)
    w.panel(s, z-.1, 2*over-.3, .36, OAK, o+.01)
    wide = min(2.5, half*.72)
    if window:
        casement(m, w, s, z+.75, wide, 1.12, 4, lights_on(seed, 1, 3), out+.3)
    step = .72 if m.detail else 1.44
    k = int((over-.6)/step)
    for i in range(-k, k+1):
        x = i*step
        h = rise*(1-abs(x)/over)-.55
        base = z+2.05 if window and abs(x) < wide/2+.18 else z+.2
        if z+h-base > .2:
            w.panel(s+x, base, .22 if m.detail else .44, z+h-base, OAK, out+.33)
    if m.detail:
        w.panel(s, z+.45, 2*over*(1-.75/rise), .16, OAK, out+.345)
        if vane:
            m.column(*front, top, .07, .75, FRAME, 5, .02)


def chimney(m, x, y, z, top, cols, rows=1, angle=0., base=TERRACOTTA):
    """A stack of moulded brick shafts with corbelled caps."""
    c, s = cos(angle), sin(angle)
    m.box(x, y, z, cols*.82+.3, rows*.82+.3, top-3.4-z, base, angle, top=TRIM)
    for i in range(cols):
        for j in range(rows):
            u, v = (i-(cols-1)/2)*.82, (j-(rows-1)/2)*.82
            px, py = x+u*c-v*s, y+u*s+v*c
            n = 8 if m.detail else 4
            m.column(px, py, top-3.4, .35, 2.9, TERRACOTTA, n, cap=False, phase=tau/16)
            m.column(px, py, top-.5, .47, .5, TERRACOTTA, n, phase=tau/16)
            if m.detail:
                m.column(px, py, top-3.4, .46, .3, TERRACOTTA, 8, .36, cap=False)


def balcony(m, w, s0, s1, z, out):
    w.panel((s0+s1)/2, z+.86, s1-s0, .17, OAK, out)
    if not m.detail:
        w.panel((s0+s1)/2, z+.3, s1-s0, .24, OAK, out)
        return
    w.panel((s0+s1)/2, z+.02, s1-s0, .14, OAK, out)
    for i in range(round((s1-s0)/.34)):
        w.panel(s0+.17+i*.34, z+.16, .15, .7, OAK, out)
    n = max(1, round((s1-s0)/2.6))
    for i in range(n+1):
        w.box(s0+(s1-s0)*i/n, z, .2, .2, 1.25, OAK, out-.05)


def flag(m, w, s, z, out):
    """Union flag on an angled pole."""
    a, b = w.pt(s, z, out), w.pt(s, z+1.9, out+2.5)
    m.beam(a, b, .055, TRIM, 5)
    def at(u, v, e=0.):
        x, y = w.xy(s+e, out+1.0+1.35*u)
        return (x, y, z+.76+1.03*u-2.1*v)
    def cloth(u0, u1, v0, v1, tint, e):
        q = [at(u0, v1, e), at(u1, v1, e), at(u1, v0, e), at(u0, v0, e)]
        r = [at(u, v, -e) for u, v in ((u0, v1), (u1, v1), (u1, v0), (u0, v0))]
        m.quad(*q, tint)
        m.quad(*r[::-1], tint)
    cloth(0, 1, 0, 1, "26365f", .02)
    if m.detail:
        for v0, v1 in ((0, 1), (1, 0)):
            for e in (.03, -.03):
                h = .11
                q = [at(0, v0-h, e), at(1, v1-h, e), at(1, v1+h, e), at(0, v0+h, e)]
                m.quad(*(q if e < 0 else q[::-1]), "eeeae0")
    for t, tint, e in ((.17, "eeeae0", .035), (.09, "b03434", .05)):
        cloth(.5-t, .5+t, 0, 1, tint, e)
        cloth(0, 1, .5-t*.7, .5+t*.7, tint, e+.005)


def shopfront(m, w, s0, s1, seed, pitch=2.7):
    """Dark oak bays with display windows, transom lights and a stone plinth."""
    w.panel((s0+s1)/2, 0, s1-s0, .5, STONE, .05)
    n = max(1, round((s1-s0)/pitch))
    step = (s1-s0)/n
    for i in range(n):
        c = s0+(i+.5)*step
        on = (i*5+seed*3) % 7 < 3
        w.panel(c, .62, step-.42, 2.25, LAMP if on else SHOP, .06)
        w.panel(c, 3.06, step-.42, .84, LAMP if on and i % 2 else PANE, .06)
        if m.detail:
            for k in (1, 2, 3):
                w.panel(c-step/2+step*k/4, 3.06, .08, .84, FRAME, .09)
            w.panel(c-step/2, .5, .26, 3.6, OAK, .12)
            w.panel(c, 4.12, step-.5, .2, metal("4a4338"), .06)


def ship(m, x, y, z):
    """Small gilded three-masted weathervane."""
    m.column(x, y, z, .09, 1.5, FRAME, 5)
    h = z+1.5
    m.prism([(x-.75, y-.14), (x+.75, y-.14), (x+.75, y+.14), (x-.75, y+.14)], h, h+.42, GOLD,
            roof=[(x-1, y-.2), (x+.9, y-.2), (x+.9, y+.2), (x-1, y+.2)], bottom=True)
    for d, k in ((-.55, 1.05), (0, 1.5), (.55, 1.15)):
        m.box(x+d, y, h+.42, .07, .07, k, GOLD)
        m.box(x+d, y, h+.62, .46, .12, k*.6, GOLD)


def masses(m):
    m.prism(OUTLINE, 0, 4.6, OAK, cap=LEAD)
    core = [(-39.2, -12.5), (8.2, -12.5), (37.3, -10.5), (36.97, -4.9),
            (33.81, 8.94), (32.04, 17.64), (-39.2, 8.39)]
    m.prism(core, 4.6, EAVES, PLASTER, cap=LEAD)

    # Attic ranges around three top-lit wells.
    pitched(m, (-38.6, -7.9), (8.45, -7.9), 4.75, EAVES, RIDGE, ends=(TILE, None))
    pitched(m, (7.9, -7.92), (35.2, -6), 4.75, EAVES, RIDGE, ends=(None, TILE))
    pitched(m, (-38.6, 4.6), (32.6, 13.85), 3.9, EAVES, 19.1, ends=(TILE, PLASTER))
    pitched(m, (-35.2, -7.9), (-35.2, 5), 4.1, EAVES, 19.8, ends=(None, None))
    pitched(m, (-10.8, -7.9), (-10.8, 8.2), 3.1, EAVES, 18.6, ends=(None, None))
    pitched(m, (11.6, -7.7), (11.6, 11.1), 3.1, EAVES, 18.6, ends=(None, None))
    pitched(m, (32.4, -6.2), (29.2, 13.4), 3.5, EAVES, 19.4, ends=(None, None))

    # Glazed lantern roofs over the wells, with dark ribs.
    sky = glass("4f6067")
    for x0, x1, y0, y1 in ((-30.6, -14.4, -2.7, 1.6), (-7.2, 8, -2.7, 4.6), (15.2, 27.4, -1.5, 7.6)):
        y = (y0+y1)/2
        pitched(m, (x0, y), (x1, y), (y1-y0)/2, EAVES+.25, EAVES+1.9, sky, (FRAME, FRAME))
        if m.detail:
            for i in range(9):
                x = x0+(x1-x0)*i/8
                for e in (y0, y1):
                    m.wire((x, e, EAVES+.3), (x, y, EAVES+1.98), .05, FRAME)


def great_marlborough(m):
    f = Front(m, OUTLINE[0], OUTLINE[1])
    g = Front(m, OUTLINE[1], OUTLINE[2])
    fw, gw = f.face(0), g.face(0)
    shopfront(m, fw, .2, 30.8, 1)
    shopfront(m, fw, 46.2, 48.15, 2)
    shopfront(m, gw, .05, 20.7, 4)

    def bay(front, s0, s1, windows, seed, top, back=-7, eaves=EAVES, z=4.6, vane=True):
        front.slab(s0, s1, -2, -.12, z, eaves, PLASTER)
        w = front.face(-.12)
        levels = [q for q in STOREYS if q >= z-.01] or [z]
        timbered(m, w, s0, s1, levels, windows, seed, eaves)
        for s, d in ((s0, 1), (s1, -1)):
            a, b = front.wall.xy(s, -1.75), front.wall.xy(s, -.12)
            side = m.wall(a, b) if d == 1 else m.wall(b, a)
            studs(m, side, 0, side.length, z, eaves, pitch=.8)
            for q in levels:
                rail(side, 0, side.length, q+.12)
        gable(m, front.wall, (s0+s1)/2, -.12, (s1-s0)/2, eaves, top, back, seed, vane=vane)

    # Carnaby Street corner, then west to the stone entrance.
    bay(f, .4, 7.7, [(0, 4.05, 2.9, 1.9, 4, 0), (1, 4.05, 1.7, 1.85, 3, 0), (1, 1.7, .6, 1.7, 1, 0),
                     (1, 6.4, .6, 1.7, 1, 0), (2, 4.05, 2.7, 1.75, 4, 1)], 2, 20.5)
    bay(f, 12.5, 19.7, [(0, 14.3, 1.8, 1.9, 3, 0), (0, 18, 1.8, 1.9, 3, 0), (1, 13.8, .9, 1.7, 2, 0),
                        (1, 16.1, 1.6, 1.8, 3, 0), (1, 18.4, .9, 1.7, 2, 0), (2, 16.1, 2.8, 1.75, 4, 1)], 5, 20.3)

    recess = f.face(-1.73)
    timbered(m, recess, 7.7, 12.5, STOREYS, [(0, 9.1, 1.4, 1.8, 2, 0), (0, 11.2, 1.4, 1.8, 2, 0),
             (1, 9, 1, 1.2, 2, 0), (1, 11.2, 1, 1.2, 2, 0), (2, 9.4, 1.9, 1.7, 3, 0), (2, 11.6, .7, 1.7, 1, 0)], 3)
    timbered(m, recess, 19.7, 31, STOREYS,
             [(k, s, wide, 1.75, cols, 0) for k in range(3)
              for s, wide, cols in ((21, .9, 2), (24.2, 2.3, 4), (27.2, 1, 2), (29.6, 1, 2))], 6)
    gable(m, f.wall, 25.4, -2.05, 2.1, EAVES+.2, 18.6, -7, 1)
    balcony(m, fw, 7.7, 12.5, 4.6, -.08)
    balcony(m, fw, 19.7, 31, 4.6, -.08)
    # Slate pent roof above the first loggia.
    a, b = f.wall.pt(7.7, 8.25, .1), f.wall.pt(12.5, 8.25, .1)
    c, d = f.wall.pt(12.5, 9.55, -1.66), f.wall.pt(7.7, 9.55, -1.66)
    m.quad(a, b, c, d, SLATE)
    m.quad(d, c, b, a, OAK)
    if m.detail:
        for s in (7.85, 10.1, 12.35):
            fw.box(s, 4.6, .18, .18, 3.65, OAK, -.12)

    # Stone entrance flanks beneath timber gables.
    for k, (s0, s1) in enumerate(((31, 35.8), (41.3, 46.1))):
        f.slab(s0, s1, -2, .1, 0, 11.6, STONE)
        w = f.face(.1)
        c = (s0+s1)/2
        for z, wide, h in ((1.5, 1.1, 1.7), (5.5, 1.9, 1.95), (9, 1.2, 1.5)):
            casement(m, w, c, z, wide, h, 3 if wide > 1.5 else 2, lights_on(k, 1, int(z)))
        if m.detail:
            for z in (4.7, 8.35, 11.3):
                w.panel(c, z, s1-s0, .22, TRIM, .06)
        f.slab(s0-.15, s1+.15, -2, .55, 11.6, EAVES, PLASTER, bottom=True)
        w = f.face(.55)
        studs(m, w, s0-.15, s1+.15, 11.6, EAVES, [(c, 12.5, 3.2, 1.95)])
        rail(w, s0-.15, s1+.15, 11.75)
        rail(w, s0-.15, s1+.15, EAVES-.17, .34)
        for a, b in ((w.xy(s0-.15, -2), w.xy(s0-.15, 0)), (w.xy(s1+.15, 0), w.xy(s1+.15, -2))):
            side = m.wall(a, b)
            studs(m, side, 0, side.length, 11.6, EAVES, pitch=.8)
            for z in (11.75, 13.4, EAVES-.17):
                rail(side, 0, side.length, z)
        for t in (-.85, .85):
            if k == 0:
                oriel(m, w, c+t, 12.65, 1.55, 1.7, t > 0)
        if k:
            casement(m, w, c, 12.6, 3, 1.75, 5, True)
        gable(m, f.wall, c, .55, (s1-s0)/2+.15, EAVES, 19.3, -7, 7+k, vane=bool(k))
    # Entrance recess. The fascia is deliberately blank.
    w = f.face(-1.73)
    timbered(m, w, 35.8, 41.3, STOREYS, [(0, 38.55, 2.6, 1.6, 4, 0), (1, 37, 1.5, 1.9, 2, 0),
             (1, 40.1, 1.5, 1.9, 2, 0), (2, 38.55, 3.4, 1.7, 5, 0)], 4)
    w.panel(38.55, 7.62, 5, .55, metal("353330"), .19)
    gable(m, f.wall, 38.55, -1.9, 2.2, EAVES, 18.4, -7, 3)
    fw.panel(38.55, .1, 4.7, 3.5, LAMP, .05)
    for s in (36.6, 37.9, 39.2, 40.5):
        fw.panel(s, .1, .24, 3.5, OAK, .1)
    q = [f.wall.pt(s, z, o) for s, z, o in ((35.8, 4.35, 1.0), (41.3, 4.35, 1.0), (41.3, 5.35, -.1), (35.8, 5.35, -.1))]
    m.quad(*q, SLATE)
    m.quad(*q[::-1], OAK)
    m.light(*fw.xy(38.55, 1.3), 3.3, 6, "ffd29a")
    ship(m, *f.wall.xy(33.4, .4), 19.3)

    # Open upper loggia between the entrance and the double gable.
    w = g.face(-1.73)
    timbered(m, w, -1.9, 4.5, STOREYS, [(0, -.2, 1.7, 1.8, 3, 0), (0, 2.8, 1.7, 1.8, 3, 0),
             (1, -.2, 1.7, 1.8, 3, 0), (1, 2.8, 1.7, 1.8, 3, 0), (2, 1.3, 3.4, 1.7, 5, 0)], 8)
    g.slab(-1.9, 4.5, -1.8, -.35, 11.55, 11.85, OAK, cap=LEAD, bottom=True)
    g.slab(-1.9, 4.5, -1.8, -.2, 14.75, 15.15, OAK, cap=LEAD, bottom=True)
    e = g.face(-.38)
    balcony(m, e, -1.9, 4.5, 11.85, 0)
    for s in (-1.7, .4, 2.4, 4.4):
        e.box(s, 11.85, .2, .2, 2.95, OAK, -.05)
    balcony(m, gw, -1.9, 4.5, 4.6, -.08)

    # Double gable with stacked oriels.
    for k, s0 in enumerate((4.5, 11)):
        c = s0+3.25
        t = -.5 if k else .5
        bay(g, s0, s0+6.5, [(0, c+t, 2.3, 1.8, 3, 1), (1, c-1.5, 1.4, 1.8, 2, 0),
                            (1, c+1.5, 1.4, 1.8, 2, 0), (2, c, 2.6, 1.75, 4, 1)], 9+k, 19.9)
    w = g.face(-1.73)
    timbered(m, w, 17.5, 20.9, STOREYS, [(k, 19.2, 1.9, 1.75, 3, 0) for k in range(3)], 12)
    balcony(m, gw, 17.5, 20.9, 4.6, -.08)

    # Western entrance tower. Gilded heraldry is reduced to a blank panel.
    bay(g, 20.9, 29.2, [(0, 25.05, 4.4, 2, 6, 0), (1, 25.05, 3.5, 2, 4, 1),
                        (2, 25.05, 3.3, 1.85, 4, 1), (2, 22.5, .7, 1.2, 1, 0), (2, 27.6, .7, 1.2, 1, 0)], 5, 21)
    w = g.face(-.12)
    w.panel(25.05, 11.35, 2.4, .8, GOLD, .8)
    gw.panel(25.05, 0, 8.2, 4.5, PLASTER, .05)
    gw.panel(25.05, 3.65, 8.2, .8, metal("49443a"), .1)
    gw.panel(25.05, 0, 5.4, 3.4, OAK, .1)
    for i in range(4):
        gw.panel(23.1+i*1.3, .3, 1.02, 2.7, LAMP if i in (1, 2) else PANE, .14)
    for s in (21.1, 29):
        gw.box(s, 0, .4, .4, 4.6, OAK, .1)
    m.light(*gw.xy(25.05, 1.2), 3, 6, "ffd29a")

    flag(m, f.face(-.12), 5.6, 8.7, .1)
    flag(m, f.face(.1), 34.6, 8.5, .1)
    flag(m, g.face(-.12), 25.05, 8.5, .1)


def carnaby(m):
    side = Front(m, OUTLINE[6], OUTLINE[0])
    shopfront(m, side.face(0), .2, 22.3, 3)
    for k, (s0, s1, top) in enumerate(((.1, 7.4, 19.9), (10.2, 18.6, 20.4))):
        side.slab(s0, s1, -1, -.1, 4.6, EAVES, PLASTER)
        w = side.face(-.1)
        c = (s0+s1)/2
        timbered(m, w, s0, s1, STOREYS, [(0, c, 3, 1.9, 4, 1), (1, c, 3.8, 1.85, 5, 0), (2, c, 4.1, 1.8, 6, 0)], 15+k)
        gable(m, side.wall, c, -.1, (s1-s0)/2, EAVES, top, -5, 11+k)
    w = side.face(-.86)
    timbered(m, w, 7.4, 10.2, STOREYS, [(k, 8.8, 1.3, 1.7, 2, 0) for k in range(3)], 18)
    timbered(m, w, 18.6, 20.8, STOREYS, [], 19)


def kingly(m):
    # Stone return and the tall stack at the western gable.
    front = m.wall(OUTLINE[2], OUTLINE[3])
    front.box(front.length/2+.4, 0, front.length-1.1, .5, 15.4, STONE, 0, top=LEAD)
    for z in (5.8, 9.4, 12.6):
        casement(m, front, 5.6, z, 1.1, 1.6, 2, z == 9.4, .25)
    x, y = front.xy(2.4, -.75)
    m.box(x, y, 15.2, 2.3, 2.9, 6.8, STONE, top=TRIM)
    chimney(m, x, y, 21.9, 27, 2, 3, base=TRIM)
    # Two timber bays beyond the bridge.
    w = m.wall(OUTLINE[4], OUTLINE[5])
    timbered(m, w, .1, w.length-.1, STOREYS, [(k, s, 2.2, 1.8, 3, 0) for k in range(3) for s in (2.4, 6.4)], 21)
    shopfront(m, w, .1, w.length-.1, 2)
    e = m.wall((33.1, 9.98), (32.1, 17.72))
    for d in (-1, 1):
        foot, peak = e.pt(3.9+d*3.9, EAVES, .06), e.pt(3.9, 19.1, .06)
        low, high = e.pt(3.9+d*3.45, EAVES, .06), e.pt(3.9, 18.65, .06)
        q = (foot, low, high, peak)
        m.quad(*(q if d < 0 else q[::-1]), OAK)
    casement(m, e, 3.9, EAVES+.55, 1.8, 1.2, 3, False)
    # Plain white brick on the service side.
    r = m.wall(OUTLINE[5], OUTLINE[6])
    r.panel(r.length/2, 0, r.length-.02, EAVES-.02, WHITE_BRICK, .03)
    for f, z in enumerate((1.3, 5.6, 9.2, 12.5)):
        for i in range(17):
            s = 2.6+i*4.2
            on = lights_on(2, i, f)
            if m.detail or on or f:
                r.panel(s, z, 1.7, 1.75, LAMP if on else PANE, .07)
            if m.detail:
                r.panel(s, z-.17, 1.9, .16, TRIM, .09)
                r.panel(s, z, .09, 1.75, "e3e0d7", .1)


def bridge(m):
    """Three-storey clock bridge, with the plain later link behind it."""
    a, b, c, d = BRIDGE
    w = m.wall(a, b)
    n, half, spring = (14 if m.detail else 8), 3.0, 3.6
    mid = w.length/2
    curve = [(mid-half*cos(tau/2*i/n), spring+2.1*sin(tau/2*i/n)) for i in range(n+1)]
    path = [(mid-half, 0)]+curve+[(mid+half, 0)]
    back = m.wall(d, c)
    k = back.length/w.length
    top = 11.4

    def end(face, scale, flip, z1, tint):
        def q(p0, p1, z):
            s0, s1 = p0[0]*scale, p1[0]*scale
            v = [face.pt(s0, p0[1]), face.pt(s1, p1[1]), face.pt(s1, z), face.pt(s0, z)]
            m.quad(*(v[::-1] if flip else v), tint)
        for p0, p1 in zip(curve, curve[1:]):
            q(p0, p1, z1)
        q((0, 0), (mid-half, 0), z1)
        q((mid+half, 0), (w.length, 0), z1)
    end(w, 1, False, top, STONE)
    end(back, k, True, top, WHITE_BRICK)
    for (s0, z0), (s1, z1) in zip(path, path[1:]):
        m.quad(w.pt(s1, z1), w.pt(s0, z0), back.pt(s0*k, z0), back.pt(s1*k, z1), STONE)
    m.cap(BRIDGE, top, LEAD)

    # Timber storey over the front half only.
    ring = [w.xy(0, 0), w.xy(w.length, 0), w.xy(w.length, -5.4), w.xy(0, -5.4)]
    m.prism(ring, top, 14.4, PLASTER, cap=LEAD)
    studs(m, w, 0, w.length, top, 14.4)
    rail(w, 0, w.length, top+.12)
    rail(w, 0, w.length, 14.25)
    f = Front(m, a, b)
    f.slab(mid-2.1, mid+2.1, -.2, .75, top, 14.4, PLASTER, bottom=True)
    e = f.face(.75)
    studs(m, e, mid-2.1, mid+2.1, top, 14.4, [(mid, 12.8, 3.9, 1.1)])
    rail(e, mid-2.1, mid+2.1, top+.12)
    casement(m, e, mid, 12.9, 3.6, .95, 6, True)
    gable(m, f.wall, mid, .75, 2.1, 14.4, 17.1, -5.4, 2, window=False, rear=PLASTER)

    # Canted stone bay around a simplified blue and gilt dial.
    bay = [w.xy(mid-1.75, 0), w.xy(mid-1.15, .7), w.xy(mid+1.15, .7), w.xy(mid+1.75, 0)]
    m.prism(bay, 6.35, top, TRIM, bottom=True)
    e = f.face(.7)
    e.panel(mid, 8.95, 1.6, .85, OAK, .05)
    for i in range(3):
        e.panel(mid-.7+.7*i, 10.15, .55, .95, LAMP if i != 1 else PANE, .05)
    e.panel(mid, 9.85, 2.3, .16, STONE, .08)
    count = 24 if m.detail else 12
    centre = 7.72
    def at(t, r, o):
        return e.pt(mid+r*sin(t), centre+r*cos(t), o)
    for i in range(count):
        t0, t1 = tau*i/count, tau*(i+1)/count
        m.tri(at(0, 0, .05), at(t1, .98, .05), at(t0, .98, .05), metal("263a63"))
        m.quad(at(t0, .98, .08), at(t0, 1.08, .08), at(t1, 1.08, .08), at(t1, .98, .08), GOLD)
    for t, r, wide in [(tau*10.16/12, .5, .07), (tau*10/60, .8, .055)]:
        m.beam(at(t, 0, .12), at(t, r, .12), wide, GOLD, 4)
    if m.detail:
        for i in range(12):
            m.beam(at(tau*i/12, .74, .09), at(tau*i/12, .92, .09), .03, GOLD, 4)
    for s in (1.05, w.length-1.05):
        casement(m, w, s, 6.9, 1.1, 1.6, 2, s < 3)
        casement(m, w, s, 9.7, .55, 1.15, 1, s > 3)
    m.light(*w.xy(mid, 1.4), 6.2, 5, "ffd7a0")


def build(m):
    masses(m)
    great_marlborough(m)
    carnaby(m)
    kingly(m)
    bridge(m)
    for x, y, cols, rows, top in ((-29.6, -5.2, 3, 2, 24), (-18.4, -5.4, 4, 1, 24.2),
                                  (-6.8, -5.2, 5, 1, 23.8), (17.6, -4.9, 4, 2, 23.8),
                                  (-22, 9.2, 3, 1, 22.4), (20, 14.4, 3, 1, 22.4)):
        chimney(m, x, y, EAVES, top, cols, rows)
