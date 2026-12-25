"""Baker Library, Dartmouth. An H of brick ranges around the clock tower.

Axes follow the building: +Y runs from the front door to the back. Heights
are written from the front court, then set onto the local terrain by GRADE.
"""
from math import cos, pi, tau
from art import (brick, glass, warm, metal, standing_seam, lit_stone, washed,
                 rectangle, circle, edges)

PLACE = dict(name="Baker Library", at=[-72.28870411, 43.7051282], angle=1.2,
             group="civic", view=[0, -4, 19, 18.6, 62, -24], detail=70, replace=[])

GRADE = .45
FOOT = -5.2            # the ground falls away to the north and east
CLAY = brick("a5604c")
DEEP = brick("8d4e3f")
WHITE = "f3efe4"
STONE = "d9cfba"
LAMP = lit_stone("f3efe4")
ROOF = standing_seam("6c5e57")
BRONZE = metal("6f5b50")
DECK = "e6e7e2"
INK = glass("3f4a55")
ROOM = warm("5b5347")
LOUVRE = "343b3d"


class Bays:
    """The same rooms stay lit in both detail levels."""
    def __init__(self): self.n = 0

    def __call__(self):
        self.n += 1
        return ROOM if (self.n*37+self.n*self.n*11) % 17 in (0, 5, 9, 14) else INK


def rect(u0, u1, v0, v1):
    return [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]


def flat(m, r, z, top, deck, paint=CLAY, lip=.42):
    """Brick block, stone coping and a white roof set behind the parapet."""
    u0, u1, v0, v1 = r
    outer, inner = rect(*r), rect(u0+lip, u1-lip, v0+lip, v1-lip)
    m.sides(outer, z, outer, top, paint)
    m.cap(outer, top, STONE, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, DEEP)
    m.cap(inner, deck, DECK)


def cornice(m, r, z, out=.55):
    u0, u1, v0, v1 = r
    x, y, w, d = (u0+u1)/2, (v0+v1)/2, u1-u0, v1-v0
    m.box(x, y, z, w+out*1.1, d+out*1.1, .4, WHITE)
    m.box(x, y, z+.4, w+out*2, d+out*2, .3, WHITE)


def sash(w, s, z, wide, high, tint, arch=False, cols=4, rows=6):
    m = w.model
    if arch:
        n = 10 if m.detail else 4
        w.arch(s, z-.13, wide+.34, high+.3, WHITE, .06, n)
        w.arch(s, z, wide, high, tint, .11, n)
    else:
        w.panel(s, z-.13, wide+.34, high+.26, WHITE, .06)
        w.panel(s, z, wide, high, tint, .11)
    if not m.detail:
        return
    for i in range(1, cols):
        x = (i/cols-.5)*wide
        top = high-wide/2+((wide/2)**2-x*x)**.5 if arch else high
        w.panel(s+x, z, .07, top, WHITE, .14)
    for j in range(1, rows):
        h = j*high/rows
        over = h-(high-wide/2) if arch else -1
        half = ((wide/2)**2-over*over)**.5 if over > 0 else wide/2
        w.panel(s, z+h-.035, half*2, .07, WHITE, .145)


def disc(w, s, z, a, b, tint, out, n=12):
    for i in range(n):
        p, q = tau*i/n, tau*(i+1)/n
        w.model.tri(w.pt(s, z, out), w.pt(s+a*cos(p), z+b*cos(p-pi/2), out),
                    w.pt(s+a*cos(q), z+b*cos(q-pi/2), out), tint)


def octagon(m, z0, z1, a0, a1, tint, cap=None):
    """An octagon by its flat-to-centre distance, one face square to the front."""
    k = 1/cos(pi/8)
    lo, hi = circle(0, 0, a0*k, 8, pi/8), circle(0, 0, a1*k, 8, pi/8)
    m.sides(lo, z0, hi, z1, tint)
    if cap:
        m.cap(hi, z1, cap)
    return lo


def urn(m, x, y, z, h):
    if not m.detail:
        return
    m.lathe(x, y, [(h*.2, z), (h*.2, z+h*.2), (h*.08, z+h*.28), (h*.23, z+h*.52),
                   (h*.1, z+h*.7), (.01, z+h)], WHITE, 8)


def bays(w, count, room, margin, low=True, arched=True, floor=0):
    for i in range(count):
        s = margin+(w.length-2*margin)*(i+.5)/count
        if low:
            if arched:
                w.arch(s, .75, 2.45, 4.75, DEEP, .03, 10 if w.model.detail else 4)
            sash(w, s, 1.05, 1.65, 3.3, room())
        sash(w, s, 8.1, 1.65, 2.7, room(), rows=4)
        if floor and i % 2 == 0:
            sash(w, s, floor, 1.5, .8, room(), rows=2)


def wing(m, r, room, counts, basement=()):
    flat(m, r, FOOT, 13.35, 13.0)
    cornice(m, r, 11.5)
    for i, w in enumerate(m.walls(rect(*r))):
        if not counts[i]:
            continue
        w.box(w.length/2, 6.75, w.length, .12, .28, DEEP)
        court = i == (1 if r[0] < 0 else 3) and r[2] > 0
        bays(w, counts[i], room, 1.1, low=not court, floor=-1.35 if i in basement else 0)
        if m.detail and i in (0, 2):
            for j in range(15):
                k = .95 if j % 2 else .6
                for s in (k/2, w.length-k/2):
                    w.panel(s, .1+j*.76, k, .62, DEEP, .05)


def pavilion(m, side, room):
    """Gabled cross range between the flat wings. Its ends face west and east."""
    a, b, end = side*22.9, side*37.0, side*37.6
    r = (min(a, b), max(a, b), -5.6, 5.3)
    m.sides(rect(*r), FOOT, rect(*r), 12.2, CLAY)
    cornice(m, r, 11.5, .5)
    y0, y1, yr, e, t = -6.05, 5.75, -.15, 12.2, 15.65
    p, q = sorted((a, end))
    m.quad((p, y0, e), (q, y0, e), (q, yr, t), (p, yr, t), ROOF)
    m.quad((q, y1, e), (p, y1, e), (p, yr, t), (q, yr, t), ROOF)
    tri = [(b, -5.6, 12.2), (b, 5.3, 12.2), (b, yr, 15.35)]
    m.tri(*(tri if side > 0 else tri[::-1]), CLAY)
    # Rooflight across the ridge, where the survey passes through the glass.
    x = side*28.85
    for y, z, y2, z2 in ((-1.65, 14.92, yr, 15.8), (yr, 15.8, 1.35, 14.92)):
        m.quad((x-2.4, y, z), (x+2.4, y, z), (x+2.4, y2, z2), (x-2.4, y2, z2), glass("8496a0"))
        if m.detail:
            for i in range(7):
                u = x-2.4+i*.8
                m.beam((u, y, z+.03), (u, y2, z2+.03), .05, WHITE, 3)
    w = m.wall((b, -5.6), (b, 5.3)) if side > 0 else m.wall((b, 5.3), (b, -5.6))
    s = w.length/2
    if m.detail:
        for y in (y0, y1):
            m.beam((b+side*.35, y, e), (b+side*.35, yr, t-.1), .2, WHITE, 4)
    sash(w, s, 7.6, 1.9, 3.7, room(), True)
    for d in (-3.5, 3.5):
        sash(w, s+d, 8.1, 1.5, 2.7, room(), rows=4)
        sash(w, s+d, 1.05, 1.5, 3.3, room())
    portal(w, s, 3.1, 4.3, .5)
    low = -2.0 if side < 0 else -2.6
    for i in range(6 if m.detail else 2):
        n = 6 if m.detail else 2
        w.box(s, low+(0-low)*(n-1-i)/n-.05, 3.6, .9+(i+1)*2.4/n, -low/n+.06, STONE,
              (.9+(i+1)*2.4/n)/2)


def portal(w, s, wide, high, depth):
    """White timber door case with a fanlight and a plain pediment."""
    m = w.model
    w.panel(s, 0, wide, high, WHITE, .1)
    for d in (-1, 1):
        w.box(s+d*(wide/2-.22), 0, .46, depth, high, WHITE, depth/2)
    w.box(s, high, wide+.45, depth+.2, .45, WHITE, depth/2)
    a, b = s-wide/2-.35, s+wide/2+.35
    z, t, o = high+.45, high+.45+wide*.27, depth+.25
    m.tri(w.pt(a, z, o), w.pt(b, z, o), w.pt(s, t, o), WHITE)
    m.quad(w.pt(a, z, 0), w.pt(a, z, o), w.pt(s, t, o), w.pt(s, t, 0), BRONZE)
    m.quad(w.pt(b, z, o), w.pt(b, z, 0), w.pt(s, t, 0), w.pt(s, t, o), BRONZE)
    r = wide*.29
    w.arch(s, high-r-.35, r*2, r+.12, ROOM, .16, 10 if m.detail else 4)
    if m.detail:
        w.panel(s, .08, r*2, high-r-.5, "e2ddd0", .15)
        w.panel(s, .08, .05, high-r-.5, "8f8b80", .18)
        for d in (-1, 1):
            for z, h in ((.35, 1.0), (1.55, high-r-2.2)):
                w.panel(s+d*r*.5, z, r*.62, h, "cbc5b7", .18)
    m.light(*w.xy(s, 2.2), 2.6, 7, "ffbf84")


def hall(m, room):
    """The two-storey main range. A tall front roof hides a flat deck behind."""
    u = 23.1
    front, back = (-u, u, -5.2, 1.4), (-u, u, 1.4, 15.7)
    m.sides(rect(*front), FOOT, rect(*front), 15.0, CLAY)
    m.sides(rect(*back), FOOT, rect(*back), 14.0, CLAY)
    m.box(0, -5.35, 14.45, 2*u, .8, .42, WHITE)
    m.box(0, -5.45, 14.87, 2*u, 1.1, .36, WHITE)
    m.box(0, 15.85, 13.4, 2*u, .8, .55, WHITE)
    # Front pitch and its short back slope.
    m.quad((-u, -5.95, 15.24), (u, -5.95, 15.24), (u, -.1, 19.35), (-u, -.1, 19.35), ROOF)
    m.quad((u, 1.3, 17.8), (-u, 1.3, 17.8), (-u, -.1, 19.35), (u, -.1, 19.35), ROOF)
    deck = rect(-19.7, 19.7, 1.3, 10.9)
    m.cap(deck, 17.8, DECK)
    eave = rect(-u-.1, u+.1, 1.3, 16.15)
    m.quad((*eave[2], 14.0), (*eave[3], 14.0), (*deck[3], 17.8), (*deck[2], 17.8), ROOF)
    for a, b, c, d in ((1, 2, 2, 1), (3, 0, 0, 3)):
        za, zb = (15.0, 14.0) if a == 1 else (14.0, 15.0)
        m.quad((*eave[a], za), (*eave[b], zb), (*deck[c], 17.8), (*deck[d], 17.8), ROOF)
    # Close the wedge between the end walls and the sloping hip eaves.
    p = [(u, 1.4, 14.0), (u, 15.7, 14.0), (u, 1.4, 15.05)]
    m.tri(*p, CLAY)
    m.tri(*[(-x, y, z) for x, y, z in p[::-1]], CLAY)
    # Fifteen narrow roof monitors along the north slope.
    for i in range(-7, 8):
        x = i*2.76-.06
        if abs(x) > 19.4:
            continue
        m.box(x, 13.1, 14.4, .95, 4.6, 2.85, BRONZE, bottom=False)
        if m.detail:
            m.quad((x+.36, 15.43, 15.0), (x-.36, 15.43, 15.0),
                   (x-.36, 15.43, 17.0), (x+.36, 15.43, 17.0), INK)
    # Parapet gables with a chimney at each end of the ridge.
    for side in (-1, 1):
        a, b = sorted((side*22.65, side*23.4))
        line = [(-5.6, 14.9), (1.5, 14.9), (1.5, 18.3), (-.1, 19.8), (-5.6, 15.95)]
        for (y, z), (y2, z2) in edges(line):
            m.quad((b, y, z), (a, y, z), (a, y2, z2), (b, y2, z2), STONE if z2 > 15.9 and z > 15 else CLAY)
        for x, ring in ((b, line), (a, line[::-1])):
            for i in range(1, 4):
                m.tri(*[(x, *ring[k]) for k in (0, i, i+1)], CLAY)
        m.box(side*23.05, .1, 15, 1.1, 2.6, 5.75, CLAY)
        m.box(side*23.05, .1, 20.75, 1.35, 2.85, .35, STONE)
    for a, b in ((-22.6, -5.7), (5.7, 22.6)):
        w = m.wall((a, -5.2), (b, -5.2))
        w.box(w.length/2, 6.75, w.length, .12, .28, DEEP)
        for i in range(5):
            s = w.length*(i+.5)/5
            sash(w, s, .95, 1.85, 3.7, room())
            if m.detail:
                w.arch(s, 7.75, 2.7, 6.2, DEEP, .03)
            sash(w, s, 8.0, 1.95, 5.6, room(), True, rows=8)
    for a, b in ((22.6, 8.9), (-8.6, -22.6)):
        w = m.wall((a, 15.7), (b, 15.7))
        for i in range(4):
            sash(w, w.length*(i+.5)/4, 7.6, 1.75, 3.6, room())
    r = (-8.3, 8.6, 15.7, 26.6)
    flat(m, r, FOOT, 15.7, 15.05)
    for i, w in enumerate(m.walls(rect(*r))):
        if i:
            w.box(w.length/2, 13.9, w.length+.3, .3, .4, WHITE)
            for j in range(5 if i == 2 else 3):
                n = 5 if i == 2 else 3
                sash(w, w.length*(j+.5)/n, 7.6, 1.5, 4.4, room())


def tower(m, room):
    shaft = (-5.7, 5.7, -5.75, 6.5)
    m.sides(rect(*shaft), FOOT, rect(*shaft), 19.7, CLAY)
    cornice(m, shaft, 19.7, .65)
    upper = rectangle(0, 0, 10.5, 10.5)
    m.sides(upper, 20.4, upper, 25.8, CLAY)
    for i, w in enumerate(m.walls(upper)):
        w.box(5.25, 20.4, 10.8, .3, 1.3, DEEP)
        w.box(5.25, 21.7, 10.95, .45, .2, STONE)
        for s in (.45, 3.0, 7.5, 10.05):
            w.box(s, 21.9, .85, .24, 3.9, CLAY, .06)
        sash(w, 5.25, 22.1, 1.9, 3.1, room(), rows=5)
    m.box(0, 0, 25.8, 10.95, 10.95, .35, WHITE)
    m.box(0, 0, 26.15, 11.5, 11.5, .37, WHITE, top=BRONZE)
    for x in (-5.1, 5.1):
        for y in (-5.1, 5.1):
            m.box(x, y, 26.5, .7, .7, .45, WHITE)
            urn(m, x, y, 26.95, 1.65)
    if m.detail:
        for k in (-2.4, 2.4):
            for x, y in ((k, -5.2), (k, 5.2), (-5.2, k), (5.2, k)):
                urn(m, x, y, 26.5, 1.3)
    # White clock stage.
    m.box(0, 0, 26.5, 7.7, 7.7, 2.9, LAMP, bottom=False)
    m.box(0, 0, 29.4, 8.0, 8.0, .25, WHITE)
    body = rectangle(0, 0, 7.0, 7.0)
    m.sides(body, 29.65, body, 34.2, LAMP)
    for w in m.walls(body):
        for s in (.36, 1.1, 5.9, 6.64):
            w.box(s, 29.65, .56, .22, 4.55, WHITE, .08)
            if m.detail:
                w.box(s, 33.55, .72, .36, .5, STONE, .1)
        if m.detail:
            w.clock(3.5, 31.85, 1.62, .1, face=washed("f8f0dc"), ink="2f3337", hour=10, minute=9)
        else:
            disc(w, 3.5, 31.85, 1.72, 1.72, "2f3337", .1, 12)
            disc(w, 3.5, 31.85, 1.55, 1.55, washed("f8f0dc"), .16, 12)
    m.box(0, 0, 34.2, 7.4, 7.4, .4, WHITE)
    m.box(0, 0, 34.6, 8.0, 8.0, .45, WHITE)
    # Balustrade around the belfry's square foot.
    for x in (-3.65, 3.65):
        for y in (-3.65, 3.65):
            m.box(x, y, 35.05, .5, .5, 1.15, WHITE)
            urn(m, x, y, 36.2, 1.35)
    for w in m.walls(rectangle(0, 0, 7.3, 7.3)):
        w.box(3.65, 35.95, 6.8, .24, .16, WHITE)
        w.box(3.65, 35.08, 6.8, .24, .14, WHITE)
        if m.detail:
            for i in range(17):
                w.box(.55+i*.3875, 35.2, .13, .13, .76, WHITE, top=False)
    m.box(0, 0, 35.05, 5.6, 5.6, 2.75, LAMP, bottom=False)
    m.box(0, 0, 37.8, 5.85, 5.85, .25, WHITE)
    if m.detail:
        for w in m.walls(rectangle(0, 0, 5.6, 5.6)):
            sash(w, 2.8, 36.0, 1.0, 1.4, INK, cols=3, rows=3)
    # Open-looking octagonal belfry with louvred arches.
    ring = octagon(m, 38.05, 42.6, 2.35, 2.35, LAMP)
    for w in m.walls(ring):
        s = w.length/2
        w.arch(s, 38.3, 1.42, 4.05, WHITE, .06, 10 if m.detail else 4)
        w.arch(s, 38.35, 1.16, 3.85, LOUVRE, .1, 10 if m.detail else 4)
        if m.detail:
            for i in range(9):
                w.panel(s, 38.6+i*.33, 1.12, .07, "59615f", .13)
            w.box(0, 38.05, .34, .3, 4.5, WHITE)
    octagon(m, 42.55, 42.85, 2.55, 2.6, WHITE)
    octagon(m, 42.85, 43.2, 2.85, 2.85, WHITE, WHITE)
    m.cap(circle(0, 0, 2.85/cos(pi/8), 8, pi/8)[::-1], 42.85, WHITE)
    for z0, z1, a, b in ((43.2, 43.9, 2.7, 2.5), (43.9, 44.45, 2.5, 2.05), (44.45, 44.8, 2.05, 1.5)):
        octagon(m, z0, z1, a, b, BRONZE)
    ring = octagon(m, 44.75, 47.1, 1.42, 1.42, LAMP)
    for w in m.walls(ring):
        disc(w, w.length/2, 46.0, .42, .68, WHITE, .05, 12 if m.detail else 6)
        disc(w, w.length/2, 46.0, .32, .56, INK, .09, 12 if m.detail else 6)
    octagon(m, 47.1, 47.45, 1.62, 1.62, WHITE, WHITE)
    for z0, z1, a, b in ((47.45, 48.05, 1.5, 1.3), (48.05, 48.6, 1.3, .8), (48.6, 50.2, .72, .62),
                         (50.2, 50.6, .95, .95)):
        octagon(m, z0, z1, a, b, BRONZE, BRONZE)
    octagon(m, 50.6, 55.5, .5, .15, BRONZE)
    m.ellipsoid(0, 0, 55.95, .48, .48, .48, metal("9a7b52"), 10 if m.detail else 6, 6 if m.detail else 4)
    # The real vane carries figures. This is a plain pointer.
    m.beam((0, 0, 56.3), (0, 0, 59.4), .07, BRONZE, 4)
    m.beam((-1.15, 0, 57.4), (1.15, 0, 57.4), .06, BRONZE, 4)
    for s in (1, -1):
        p = [(-.95, 0, 57.45), (-.15, 0, 57.45), (-.35, 0, 58.7)]
        m.tri(*p[::s], BRONZE)
    front(m, room)


def front(m, room):
    w = m.wall((-5.7, -5.75), (5.7, -5.75))
    s = 5.7
    w.box(s, 6.95, 11.4, .14, .28, DEEP)
    portal(w, s, 4.3, 5.3, .75)
    m.box(0, -7.2, -1, 5.2, 2.9, 1.0, STONE)
    m.box(0, -7.6, -1, 6.2, 3.8, .82, STONE)
    # Three-part window over the door.
    w.box(s, 7.75, 7.3, .5, .24, STONE)
    sash(w, s, 8.05, 2.0, 5.5, room(), True, rows=8)
    for d in (-1, 1):
        sash(w, s+d*2.45, 8.05, .95, 3.7, ROOM if d < 0 else INK, cols=2)
        w.box(s+d*2.45, 11.95, 2.3, .5, .85, WHITE)
        for x in (1.45, 3.3):
            w.box(s+d*x, 8.0, .32, .34, 3.95, WHITE)
    if m.detail:
        for i in range(10):
            a, b = pi*i/10, pi*(i+1)/10
            pts = [w.pt(s+r*cos(t), 12.55+r*cos(t-pi/2), .22)
                   for r, t in ((1.12, a), (1.5, a), (1.5, b), (1.12, b))]
            m.quad(*pts, WHITE)
        w.box(s, 13.6, .42, .5, .85, WHITE)
    # Stone panel over the window, left blank.
    w.box(s, 15.2, 2.5, .3, .28, STONE)
    w.box(s, 15.48, 2.05, .2, 2.2, STONE)
    w.box(s, 17.68, 2.6, .5, .28, STONE)
    if m.detail:
        w.arch(s, 17.9, 2.3, 1.15, STONE, .2, 10)


def build(m):
    room = Bays()
    for side in (-1, 1):
        a, b = sorted((side*22.6, side*35.0))
        west = side < 0
        # Walls run south, east, north, west.
        wing(m, (a, b, -26.4, -5.4), room, (3, 6, 0, 6), () if west else (1,))
        wing(m, (a, b, 5.2, 26.4), room, (0, 6, 3, 6), (3,) if west else (1, 2))
        pavilion(m, side, room)
    hall(m, room)
    tower(m, room)

    def up(p): return (p[0], p[1], p[2]+GRADE)
    m.faces = [(up(a), up(b), up(c), t) for a, b, c, t in m.faces]
    m.lights = [(x, y, z+GRADE, *rest) for x, y, z, *rest in m.lights]
