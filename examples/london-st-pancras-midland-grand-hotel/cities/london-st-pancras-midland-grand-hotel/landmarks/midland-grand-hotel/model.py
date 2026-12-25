"""Former Midland Grand Hotel, St Pancras, by George Gilbert Scott, 1868-76.

The origin is the middle of the long front, at Euston Road level. +X runs along
the front toward the clock tower and -Y faces the forecourt. The outline follows
one generalized Ordnance Survey polygon. Heights and roofs are estimates.
"""
from math import cos, hypot, pi, sin, tau

from art import brick, circle, glass, metal, pavers, setts, washed, window

# The concave wing, drawn as a smooth curve through the surveyed corners.
P, Q, R = (-71.95, -24.3), (-71.95, -7.6), (-59.25, 0)
CURVE = [tuple((1-t)**2*a+2*t*(1-t)*b+t*t*c for a, b, c in zip(P, Q, R))
         for t in [i/8 for i in range(9)]]
SW, SE, KINK, NW = (-90.55, -39.3), (-70.75, -37), (-92.35, -21.6), (-81.75, 14)
WING = [SW, SE, *CURVE, (-59.25, 14), NW, KINK]
NORTH = [NW, (-59.25, 14), (-58.3, 40.7), (-72.5, 45)]
OUTLINE = [SW, SE, *CURVE, (59.25, 0), (59.25, 26), (44, 26), (44, 16), (-59.1, 16),
           (-58.3, 40.7), (-72.5, 45), KINK]

PLACE = dict(
    name="St Pancras Midland Grand Hotel",
    at=[-0.1252405, 51.5299418],
    angle=25.94,
    group="attraction",
    view=[-8, 2, 24, 17.55, 60, -44],
    detail=70,
    replace=[OUTLINE],
    lot=dict(ground=[(-91.7, -40.5), (-69.6, -38.2), (-69.6, -20), (60.5, -20), (60.5, 27.2),
                     (42.8, 27.2), (42.8, 17.2), (-20, 17.2), (-57.6, 29.6), (-57, 41.6), (-73.2, 46.4), (-93.6, -21.6)],
             surface="plaza"),
)

RED = brick("ad5540")
DARK = brick("8c4133")
STONE = "d9c3a0"
BAND = "c9a683"
SLATE = "5f6d74"
LEAD = "7f979f"
GUTTER = metal("78848a")
IRON = "5a2a2a"
PANE = glass("33414a")
ROOM = window("6d5b45")
VOID = "2a2224"
EAVES, TOP = 26.2, 27.4   # cornice and balustrade top
RIDGE = 37.5
EDGE = -19.0             # estimated outer edge of the raised forecourt
# Sill, height and width of the openings on the four main floors.
FLOORS = [(5.9, 4.5, 2.1), (12.1, 4.2, 1.9), (17.8, 3.4, 1.7), (22.5, 2.5, 1.7)]


def lamp(*key):
    """The same scattered rooms are lit at both scales."""
    n = 17
    for k in key:
        n = (n*131+int(k)*37+11) % 7919
    return n % 100 < 24


def inset(ring, d):
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u, v = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        p, q = (-(by-ay)/u, (bx-ax)/u), (-(cy-by)/v, (cx-bx)/v)
        k = d/max(.35, 1+p[0]*q[0]+p[1]*q[1])
        out.append((bx+(p[0]+q[0])*k, by+(p[1]+q[1])*k))
    return out


def opening(m, w, s, z, width, h, key, frame=STONE, out=0):
    paint = ROOM if lamp(*key) else PANE
    if m.detail:
        w.arch(s, z-.2, width+.85, h+.65, frame, .06+out, 4)
        w.arch(s, z, width, h, paint, .13+out, 4)
        if width > 1.75:
            w.panel(s, z, .16, h-.25, STONE, .18+out)
    else:
        w.panel(s, z, width, h-.3, paint, .1+out)


def bays(m, w, n, tag, floors=FLOORS, margin=0, skip=()):
    step = (w.length-2*margin)/n
    for i in range(n):
        for f, (z, h, width) in enumerate(floors):
            if (i, f) not in skip:
                opening(m, w, margin+(i+.5)*step, z, min(width, step*.6), h, (tag, i, f))


def trim(m, w, eaves=EAVES, balcony=True):
    """Cornice, balustrade, string courses and the long iron balcony."""
    mid = w.length/2
    w.box(mid, eaves-.7, w.length, .9, .7, STONE, .2)
    if m.detail:
        w.panel(mid, eaves, w.length, 1.2, STONE, .06)
        w.panel(mid, eaves+.25, w.length, .6, DARK, .1)
        for z in (9.1, 20.2):
            w.panel(mid, z, w.length, .28, BAND, .045)
        if balcony:
            w.box(mid, 11.2, w.length, .9, .3, STONE, .45)
            w.panel(mid, 11.5, w.length, .85, IRON, .85)
    else:
        w.panel(mid, 11.2, w.length, .45, STONE, .12)


def dormer(m, w, s, z, width, h, out, back):
    """Glazed gable with a lead roof running back into the slates."""
    a, b, peak = s-width/2, s+width/2, h+width*.75
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z+h, out), w.pt(a, z+h, out), LEAD)
    m.tri(w.pt(a-.2, z+h, out), w.pt(b+.2, z+h, out), w.pt(s, z+peak, out), LEAD)
    w.panel(s, z+.3, width*.55, h-.2, ROOM if lamp(s*3, z) else PANE, out+.06)
    for e, flip in ((a-.2, False), (b+.2, True)):
        q = [w.pt(e, z+h-.1, out+.15), w.pt(s, z+peak+.1, out+.15),
             w.pt(s, z+peak+.1, back), w.pt(e, z+h-.1, back)]
        m.quad(*(q[::-1] if flip else q), LEAD)
    m.quad(w.pt(a, z, back), w.pt(a, z, out), w.pt(a, z+h, out), w.pt(a, z+h, back), LEAD)
    m.quad(w.pt(b, z, out), w.pt(b, z, back), w.pt(b, z+h, back), w.pt(b, z+h, out), LEAD)


def dormers(m, w, n, skip=(), margin=0):
    step = (w.length-2*margin)/n
    for i in range(n):
        if i in skip:
            continue
        s = margin+(i+.5)*step
        if m.detail:
            dormer(m, w, s, 27.6, 1.7, 1.9, -1.3, -3.6)
            dormer(m, w, s, 31.7, 1.3, 1.2, -3.6, -5.2)
        else:
            m.tri(w.pt(s-1.1, 28, -1.2), w.pt(s+1.1, 28, -1.2), w.pt(s, 31.6, -2.3), LEAD)


def mansard(m, ring, z, top, d, paint=SLATE):
    m.prism(ring, z, top, paint, cap=GUTTER, roof=inset(ring, d))


def chimney(m, x, y, z, top, w=2.4, d=1.1, angle=0):
    m.box(x, y, z, w, d, top-z, RED, angle, bottom=False)
    m.box(x, y, top-1.3, w+.35, d+.35, .45, BAND if m.detail else DARK, angle, bottom=m.detail)
    if m.detail:
        m.box(x, y, top, w*.7, d*.55, .7, DARK, angle, bottom=False)


def stepped(m, w, s, z, width, h, depth, steps=4, out=0, rose=True):
    """Crow-stepped gable in brick with stone copings."""
    for i in range(steps):
        k = width*(1-i/steps)
        w.box(s, z+h*i/steps, k, depth, h/steps, RED, out-depth/2, STONE)
        if m.detail:
            for e in (-1, 1):
                w.box(s+e*(k/2-.2), z+h*(i+1)/steps-.1, .5, depth+.15, .7, STONE, out-depth/2)
    w.box(s, z+h, width*.12, depth, 1.7, STONE, out-depth/2)
    if rose:
        opening(m, w, s, z+h*.13, min(2.5, width*.34), h*.42, (s, z, 5), out=out)
    m.beam(w.pt(s, z+h+1.5, out-depth/2), w.pt(s, z+h+4, out-depth/2), .13, IRON, 3)


def spire(m, x, y, z, r, tip, paint=LEAD, n=8, vane=2.5):
    m.column(x, y, z, r, tip-vane-z, paint, n if m.detail else 6, .08, cap=False, phase=pi/n)
    m.beam((x, y, tip-vane-.5), (x, y, tip), .14, IRON, 3)


def turret(m, x, y, z, r, top, tip, n=8):
    """Octagonal corner turret with a pale arcaded head and lead spire."""
    k = n if m.detail else 6
    m.column(x, y, z, r, top-z-3.6, RED, k, phase=pi/n)
    m.column(x, y, top-3.6, r*.9, 3.6, STONE, k, phase=pi/n)
    m.column(x, y, top-.7, r*1.18, .7, STONE, k, phase=pi/n)
    if m.detail:
        for z1 in (z+(top-z)*.4,):
            m.column(x, y, z1, r+.08, .35, BAND, n, phase=pi/n)
        for i in range(n):
            a = tau*(i+.5)/n+pi/n
            m.box(x+cos(a)*r*.86, y+sin(a)*r*.86, top-3, .16, r*.36, 2, VOID, a, bottom=False)
    spire(m, x, y, top, r*1.02, tip, n=n)


def oriel(m, w, s, base=10.2):
    """Canted bay that rises to a gable above the balustrade."""
    a, b, c, d = w.xy(s-2.9), w.xy(s-1.7, 1.35), w.xy(s+1.7, 1.35), w.xy(s+2.9)
    ring = [a, b, c, d]
    m.prism(ring, base, TOP, RED, STONE)
    if m.detail:
        m.prism([w.xy(s-.9), w.xy(s-.5, .5), w.xy(s+.5, .5), w.xy(s+.9)], base-2.4, base, STONE, roof=ring)
        for z in (11.2, 16.6, EAVES-.7):
            m.prism([w.xy(s-3.2), w.xy(s-1.9, 1.75), w.xy(s+1.9, 1.75), w.xy(s+3.2)], z, z+.45, STONE,
                    bottom=True)
    for i, (p, q) in enumerate(((a, b), (b, c), (c, d))):
        f = m.wall(p, q)
        for j, (z, h, width) in enumerate(FLOORS[1:]):
            opening(m, f, f.length/2, z, 2 if i == 1 else .8, h, (s, i, j))
    stepped(m, w, s, TOP, 5.8, 8.3, 1, out=.6)
    # Cross roof behind the gable.
    e, f = w.pt(s-2.5, 27.4, -.4), w.pt(s+2.5, 27.4, -.4)
    r, g, h = w.pt(s, 34.6, -.4), w.pt(s, 34.6, -6.6), 31
    m.quad(e, r, g, w.pt(s-2.5, 27.4, -6.6), SLATE)
    m.quad(r, f, w.pt(s+2.5, 27.4, -6.6), g, SLATE)


def portal(m, w, s, z, width, h):
    """Deep carriage arch, shown as a dark recess with a stone ring."""
    n = 10 if m.detail else 6
    w.arch(s, z, width+2, h+1, STONE, .12, n)
    w.arch(s, z, width, h, VOID, .2, n)
    if m.detail:
        w.arch(s, z+.1, width*.45, h*.45, window("7c5c3c"), .26, 6)


def clock(m, w, s, z, r):
    n = 20 if m.detail else 12

    def at(a, d, out):
        return w.pt(s+d*sin(a), z+d*cos(a), out)
    for radius, out, paint in ((r*1.18, .12, STONE), (r, .22, washed("f4ead0"))):
        for i in range(n):
            m.tri(at(0, 0, out), at(tau*(i+1)/n, radius, out), at(tau*i/n, radius, out), paint)
    if m.detail:
        hands = [(tau*i/12, r*.76, r*.94, .11) for i in range(12)]
        hands += [(tau*10.15/12, -.3, r*.5, .17), (tau*9/60, -.3, r*.76, .12)]
    else:
        hands = [(tau*10.15/12, -.3, r*.5, .22), (tau*9/60, -.3, r*.76, .18)]
    for a, lo, hi, k in hands:
        p, q = k*cos(a), k*sin(a)

        def pt(d, e):
            return w.pt(s+d*sin(a)+e*p, z+d*cos(a)-e*q, .3)
        m.quad(pt(lo, 1), pt(lo, -1), pt(hi, -1), pt(hi, 1), "2f3038")


def wall_ring(m, ring, z, top, skip=()):
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        if i not in skip:
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), RED)


def front(m):
    x0, x1 = -41.25, 48.25
    ring = [(x0, 0), (x1, 0), (x1, 16), (x0, 16)]
    wall_ring(m, ring, 0, TOP, skip=(1, 3))
    m.cap(ring, 26.8, GUTTER)
    w = m.wall((x0, 0), (x1, 0))
    step = w.length/23
    gables = {4: 0, 11: 1}
    gate = 18*step          # the carriage arch sits between two bays
    skip = {(i, f) for i in gables for f in (1, 2, 3)} | {(17, 0), (18, 0)}
    bays(m, w, 23, 1, skip=skip)
    trim(m, w)
    if m.detail:
        # Upper balconies belong to single bays.
        for i in range(23):
            if i not in gables:
                w.box((i+.5)*step, 17.1, 2.5, .8, .25, STONE, .4)
                w.panel((i+.5)*step, 17.35, 2.5, .8, IRON, .82)
    mansard(m, [(x0, .9), (x1, .9), (x1, 15.1), (x0, 15.1)], 26.8, RIDGE, 5.6)
    for i in gables:
        oriel(m, w, (i+.5)*step)
    portal(m, w, gate, 5, 5, 6)
    stepped(m, w, gate, TOP, 7, 8.3, 1, out=.2)
    m.quad(w.pt(gate-3, 27.4, -.7), w.pt(gate, 35, -.7), w.pt(gate, 35, -6.6), w.pt(gate-3, 27.4, -6.6), SLATE)
    m.quad(w.pt(gate, 35, -.7), w.pt(gate+3, 27.4, -.7), w.pt(gate+3, 27.4, -6.6), w.pt(gate, 35, -6.6), SLATE)
    # Upper rear windows, seen above the train shed's end screen.
    back = m.wall((x1, 16), (x0, 16))
    for i in range(12):
        for f, z in enumerate((17.6, 22.4)):
            back.panel((i+.5)*back.length/12, z, 1.5, 2.8, ROOM if lamp(2, i, f) else PANE, .06)
    dormers(m, w, 23, skip=(4, 11, 17, 18))
    for i in range(1, 23):
        if i % 2 and i not in (11, 17):
            chimney(m, x0+i*step, 5.6, 34, 41, 1.1, 2.5)
        if i % 3 == 1:
            chimney(m, x0+(i+.5)*step, 11.5, 33, 41.4, 1.1, 2.7)


def west_wing(m):
    wall_ring(m, WING, 0, TOP, skip=(len(CURVE)+1, len(CURVE)+2))
    # Eight curved bays, then the straight end pavilion.
    for i, (a, b) in enumerate(zip(CURVE, CURVE[1:])):
        w = m.wall(a, b)
        bays(m, w, 1, 20+i)
        trim(m, w)
        dormers(m, w, 1)
    side = m.wall(SE, P)
    bays(m, side, 3, 31, margin=.5)
    trim(m, side)
    dormers(m, side, 1, margin=6.6)
    corner, road = m.wall(KINK, SW), m.wall(NW, KINK)
    bays(m, corner, 4, 32, margin=.6)
    trim(m, corner, balcony=False)
    dormers(m, corner, 2, margin=6)
    bays(m, road, 9, 33)
    trim(m, road, balcony=False)
    dormers(m, road, 9, skip=(6,))
    stepped(m, road, road.length*.72, TOP, 7, 9, 1, out=.3)
    m.cap(WING, 26.8, GUTTER)
    roof = inset(WING, .9)
    mansard(m, roof, 26.8, 36, 5)
    for x, y, a in ((-79.5, -23, 1.5), (-78.5, -15, 1.4), (-75, -7, 1.1), (-69, -1, .7),
                    (-85, -14, 1.3), (-82, -5, 1.3), (-79, 4, 1.3), (-66, 7, .2)):
        chimney(m, x, y, 32, 40.5, 2.6, 1.2, a)

    # Euston Road end: three tall gabled bays between two spired towers.
    end = m.wall(SW, SE)
    trim(m, end, balcony=False)
    for t, s in enumerate((2.6, end.length-2.6)):
        for f, (z, h, width) in enumerate(FLOORS):
            opening(m, end, s, z, 1.3, h, (40+t, f))
        x, y = end.xy(s, -2.8)
        a = end.angle
        m.box(x, y, TOP-.6, 4.7, 4.7, 7, RED, a, bottom=False)
        ring = [end.xy(s+u, -2.8+v) for u, v in ((-2.35, 2.35), (2.35, 2.35), (2.35, -2.35), (-2.35, -2.35))]
        for p, q in zip(ring, ring[1:]+ring[:1]):
            f = m.wall(p, q)
            m.tri(f.pt(0, 33.8, .1), f.pt(4.7, 33.8, .1), f.pt(2.35, 38.6, .1), RED)
            f.arch(2.35, 28.8, 2.1, 6, STONE, .14, 4)
            f.arch(2.35, 29, 1.4, 5.5, VOID, .2, 4)
        m.prism(ring, 33.8, 47.3, LEAD, cap=False, roof=[(x+(u-x)*.03, y+(v-y)*.03) for u, v in ring])
        m.box(x, y, 47, .7, .7, 1.2, STONE, a)
    mid = end.length/2
    for i in (-1, 0, 1):
        s = mid+i*3.1
        opening(m, end, s, 12, 2, 6.8, (45, i+1))
        opening(m, end, s, 20.2, 1.9, 4.8, (46, i+1))
        if m.detail:
            m.tri(end.pt(s-1.6, 18.4, .3), end.pt(s+1.6, 18.4, .3), end.pt(s, 21.2, .3), STONE)
    stepped(m, end, mid, TOP, 9, 10.5, 1, steps=5, out=-.6)
    # Entrance porch, kept inside the surveyed outline as a projecting face.
    end.box(mid, 9.7, 13, 1, .6, STONE, .45)
    if m.detail:
        end.panel(mid, 10.3, 13, 1.1, IRON, .9)
    for i in (-1, 0, 1):
        end.arch(mid+i*4, 0, 3.9, 8.6, STONE, .1, 6)
        end.arch(mid+i*4, 0, 2.9, 7.7, VOID, .18, 6)


def north_range(m):
    """Plainer Midland Road return with the crow-stepped stair gable."""
    m.prism(NORTH, 0, 24, RED, cap=False)
    road, end, court = m.wall(NORTH[3], NORTH[0]), m.wall(NORTH[2], NORTH[3]), m.wall(NORTH[1], NORTH[2])
    low = [(2.2, 2.6, 1.6), (7, 3.4, 1.6), (12.6, 3.4, 1.6), (18, 3.6, 1.6)]
    bays(m, road, 8, 50, low)
    bays(m, end, 3, 51, low[1:])
    bays(m, court, 4, 52, low[2:])
    for w in (road, end, court):
        w.box(w.length/2, 23.3, w.length, .7, .7, STONE, .15)
    mansard(m, inset(NORTH, .3), 24, 31.5, 4.6)
    stepped(m, road, 25.5, 24, 9, 9.5, 1, steps=5, out=.3)
    stepped(m, end, end.length/2, 24, 8, 7, 1, out=.1)
    for x, y in ((-75, 22), (-72, 32), (-64, 24), (-62, 35)):
        chimney(m, x, y, 27, 35.5, 1.2, 2.6, .28)


def west_tower(m):
    x0, x1, y0, y1 = -59.25, -41.25, -1.2, 16.5
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    cx, cy = (x0+x1)/2, (y0+y1)/2
    m.prism(ring, 0, 45.5, RED, STONE)
    w = m.wall(ring[0], ring[1])
    portal(m, w, 9, 1.8, 6.6, 10.4)
    for s in (2.2, 15.8):
        for f, (z, h) in enumerate(((11.4, 1.8), (17, 1.9), (22, 1.9), (28.4, 1.9))):
            w.panel(s, z-.3, 1.7, h+.6, STONE, .06)
            w.panel(s, z, 1, h, ROOM if lamp(60, s, f) else PANE, .12)
        if m.detail:
            w.arch(s, 1.8, 2.7, 6.6, STONE, .06, 6)
            w.arch(s, 1.8, 2, 6, VOID, .12, 6)
    for i in (-1, 0, 1):
        for f, (z, h) in enumerate(((15.2, 3.6), (20.2, 4.6), (28.2, 3.8))):
            opening(m, w, 9+i*3.1, z, 2.1, h, (61, i+1, f))
    for z in (14.3, 27.2):
        w.box(9, z, 10.6, 1, .35, STONE, .45)
        if m.detail:
            w.panel(9, z+.35, 10.6, .9, IRON, .96)
    for j, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        f = m.wall(a, b)
        half = f.length/2
        for i in (-1, 0, 1):
            opening(m, f, half+i*3.4, 36.6, 2.4, 5.6, (62, j, i+1))
    for z, k, h in ((33.4, .75, 1.7), (44.2, .65, 1.6)):
        m.box(cx, cy, z, x1-x0+2*k, y1-y0+2*k, h, STONE, top=STONE)
        if m.detail:
            m.box(cx, cy, z+.55, x1-x0+2*k+.1, y1-y0+2*k+.1, .55, DARK, top=False, bottom=False)
    if m.detail:
        for z in (24.8, 40):
            m.box(cx, cy, z, x1-x0+.12, y1-y0+.12, .3, BAND, top=False, bottom=False)
    # Steep pavilion roof with a narrow leaded crest.
    base = [(x0+1.6, y0+1.6), (x1-1.6, y0+1.6), (x1-1.6, y1-1.6), (x0+1.6, y1-1.6)]
    crest = [(cx-3.4, cy-1.5), (cx+3.4, cy-1.5), (cx+3.4, cy+1.5), (cx-3.4, cy+1.5)]
    m.prism(base, 45.6, 56, SLATE, GUTTER, roof=crest)
    for s in (-3.4, 3.4):
        spire(m, cx+s, cy, 55.8, .8, 59.6, n=6, vane=1.6)
    if m.detail:
        m.edge(crest, 56.4, .1, IRON, 3)
    for s in (-3, 3):
        dormer(m, w, 9+s, 46.6, 1.5, 1.4, -2, -4)
    dormer(m, w, 9, 50.4, 1.3, 1.1, -4.2, -6)
    for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        turret(m, x, y, 34, 1.55, 49.8, 60)
    # Tall clustered flues on the two flanks.
    for x in (x0+1, x1-1):
        m.box(x, cy+2, 45, 2, 4.4, 5.2, RED)
        m.column(x, cy+2, 50, 1, 5.4, RED, 8)
        m.column(x, cy+2, 55.4, 1.15, 2.2, STONE, 8, .6)
    for s in (.5, 17.5):
        w.box(s, 0, 1.9, 1.4, 12.6, RED, .5)
        x, y = w.xy(s, .6)
        m.column(x, y, 12.6, 1, 4.4, STONE, 6, .1)


def clock_tower(m):
    x0, x1, y0, y1 = 48.25, 59.25, 0, 11
    cx, cy = (x0+x1)/2, (y0+y1)/2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 0, 50, RED, STONE)
    for j, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        w = m.wall(a, b)
        if j < 2:
            for i in (-1, 1):
                for f, (z, h, width) in enumerate(FLOORS):
                    opening(m, w, 5.5+i*1.55, z, 1.8, h, (70+j, i+1, f))
                if j:
                    w.panel(5.5+i*1.55, 1.2, 1.1, 2.4, PANE, .1)
        if j != 2:
            for i in (-1, 1):
                opening(m, w, 5.5+i*1.45, 30.2, 1.8, 7.2, (72+j, i+1, 0))
            w.box(5.5, 28.9, 6.4, 1, .4, STONE, .45)
            if m.detail:
                w.panel(5.5, 29.3, 6.4, .8, STONE, .96)
        clock(m, w, 5.5, 46.6, 2.35)
        # Clock gable, with its lead roof returning to the spire.
        m.tri(w.pt(1.1, 49.4, .25), w.pt(9.9, 49.4, .25), w.pt(5.5, 55.6, .25), RED)
        for s, flip in ((.9, False), (10.1, True)):
            q = [w.pt(s, 49.4, .4), w.pt(5.5, 56, .4), w.pt(5.5, 56, -4.4), w.pt(s, 49.4, -4.4)]
            m.quad(*(q[::-1] if flip else q), LEAD)
    if m.detail:
        for z in (11.2, 21.7, 26.9):
            m.box(cx, cy, z, 11.14, 11.14, .32, BAND, top=False, bottom=False)
    m.box(cx, cy, 39.8, 12.2, 12.2, .8, DARK)
    m.box(cx, cy, 40.6, 12.9, 12.9, 1.4, STONE)
    if m.detail:
        m.box(cx, cy, 41.1, 13, 13, .5, DARK, top=False, bottom=False)
    m.prism([(x0+.8, .8), (x1-.8, .8), (x1-.8, 10.2), (x0+.8, 10.2)], 49.8, 64, SLATE,
            roof=[(cx-1.9, cy-1.9), (cx+1.9, cy-1.9), (cx+1.9, cy+1.9), (cx-1.9, cy+1.9)])
    # Open lantern under the needle spire.
    m.box(cx, cy, 64, 4.5, 4.5, .5, LEAD)
    m.box(cx, cy, 64.5, 2.6, 2.6, 3.2, VOID)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(cx+u*1.75, cy+v*1.75, 64.5, .5, .5, 3.2, LEAD)
            m.column(cx+u*1.95, cy+v*1.95, 67.6, .35, 2.3, LEAD, 4, .02, cap=False)
            if m.detail:
                m.box(cx+u*.62, cy+v*1.75, 64.5, .28, .3, 3.2, LEAD)
                m.box(cx+u*1.75, cy+v*.62, 64.5, .3, .28, 3.2, LEAD)
    m.box(cx, cy, 67.6, 4.3, 4.3, .5, LEAD)
    spire(m, cx, cy, 68.1, 2.1, 82, vane=3.4)
    for x, y in ring:
        k = 8 if m.detail else 5
        m.column(x, y, 39.4, 1.25, 11.4, RED, k)
        m.column(x, y, 50.8, 1.05, 2.4, STONE, k)
        m.column(x, y, 53.2, 1.25, 5.6, BAND, k, .06, cap=False)


def east_return(m):
    ring = [(44, 11), (59.25, 11), (59.25, 26), (44, 26)]
    m.prism(ring, 0, TOP, RED, cap=False)
    w, back = m.wall(ring[1], ring[2]), m.wall(ring[2], ring[3])
    bays(m, w, 3, 80, [(1.2, 2.4, 1.2), *FLOORS], margin=1.6)
    bays(m, back, 3, 81, FLOORS[1:], margin=1)
    trim(m, w)
    trim(m, back, balcony=False)
    stepped(m, w, 7, TOP, 12.5, 10, 1, steps=6, out=.1)
    m.quad((58.6, 12.4, 27), (58.6, 18, 36), (45, 18, 36), (45, 12.4, 27), SLATE)
    m.quad((58.6, 18, 36), (58.6, 23.6, 27), (45, 23.6, 27), (45, 18, 36), SLATE)
    m.cap(ring, 27, SLATE)
    m.tri((45, 23.6, 27), (45, 12.4, 27), (45, 18, 36), RED)
    turret(m, 58.6, 25.4, 0, 2, 35.5, 46.5)
    for y in (15, 21):
        chimney(m, 50, y, 28, 39.5, 2.6, 1.2)


def forecourt(m):
    """The carriage road climbs from the west tower to the raised east end."""
    xs = [(-59, 1.8), (-41, 2.6), (-20, 3.9), (0, 4.8), (58.6, 4.8)]
    for (a, z), (b, q) in zip(xs, xs[1:]):
        s = t = EDGE
        m.quad((a, s, z), (b, t, q), (b, -.1, q), (a, -.1, z), setts("a19a8f"))
        m.quad((a, s, 0), (b, t, 0), (b, t, q), (a, s, z), RED)
        m.quad((a, s-.05, z-.5), (b, t-.05, q-.5), (b, t-.05, q+.6), (a, s-.05, z+.6), STONE)
        m.quad((b, t+.15, q-.1), (a, s+.15, z-.1), (a, s+.15, z+.6), (b, t+.15, q+.6), STONE)
        m.quad((a, -4.2, z+.08), (b, -4.2, q+.08), (b, -1.3, q+.08), (a, -1.3, z+.08), pavers("c4b8a4"))
    y = EDGE
    m.quad((58.6, y, 0), (58.6, 0, 0), (58.6, 0, 4.8), (58.6, y, 4.8), RED)
    m.quad((-59, 0, 0), (-59, EDGE, 0), (-59, EDGE, 1.8), (-59, 0, 1.8), STONE)
    wall = m.wall((0, y), (58.6, y))
    for i in range(9):
        s = 3.5+i*6.4
        wall.arch(s, 0, 4.2, 3.7, STONE, .08, 5 if m.detail else 3)
        wall.arch(s, 0, 3.3, 3.2, window("6d5b45") if i in (2, 6) else VOID, .15, 5 if m.detail else 3)
    if m.detail:
        for x, z in ((-33, 3.1), (-15, 4.1), (3, 4.8), (21, 4.8), (39, 4.8)):
            m.beam((x, -5.4, z), (x, -5.4, z+4.6), .1, IRON, 5)
            m.light(x, -5.4, z+4.9, 9, "ffbf84", True)
        for x, z in ((-28, 3.4), (-8, 4.4), (14, 4.8), (34, 4.8)):
            m.tree(x, -14.5, z, 7.5, "plane")


def build(m):
    forecourt(m)
    north_range(m)
    west_wing(m)
    front(m)
    east_return(m)
    west_tower(m)
    clock_tower(m)
