"""10 Downing Street: the black street range, the red garden range and the
east wing around a small court.

Metres from the middle of the site. The street is on the negative Y side and
z = 0 is the Downing Street pavement. Storey heights, bay spacing and wall
lines are estimates, set within a generalised location outline.
"""
from math import cos, pi, sin

from art import ashlar, brass, brick, glass, lit, metal, shingle, warm, washed

FRONT = [(-10, -17), (10, -17), (10, -2.6), (-10, -2.6)]
EAST = [(10, -12.6), (21.5, -12.6), (21.5, 14.4), (16.6, 14.4), (17.05, 7.6), (10, 7.1)]
WING = [(10, -9.6), (21.5, -9.6), (21.5, 14.4), (10, 14.4)]
GARDEN = [(-9.6, 5.6), (17, 7.6), (15.8, 23.6), (-10.8, 21.6)]
LINK = [(-3.4, -2.6), (1.4, -2.6), (1.4, 6.5), (-3.4, 6.15)]
LOW = [(10, -17), (10.2, -17.45), (10.75, -17.8), (11.6, -18.05), (12.6, -18.15), (21.5, -18.15), (21.5, -12.6), (10, -12.6)]

PLACE = dict(
    name="10 Downing Street",
    at=[-0.12762278, 51.50347584],
    angle=-0.45,
    group="attraction",
    view=[1.5, -5, 7, 19.3, 47, -31],
    detail=58,
    replace=[FRONT, EAST, GARDEN, LINK, LOW],
    lot=dict(ground=[[-10.6, -19.1], [22.2, -19.1], [22.2, 15], [17.2, 15], [16.5, 24.4],
                     [-11.6, 22.4], [-10.6, 5]], surface="plaza"),
)

BLACK = brick("393b40")
GAUGED = brick("2e3034")
RED = brick("93513f")
RUBBED = brick("a9604a")
STONE = ashlar("ddd6c6")
CREAM = washed("eee7d6")
WHITE = "f2efe8"
SLATE = shingle("596069")
TILE = shingle("7b4b40")
LEAD = metal("858b90")
IRON = metal("1d1f22")
DOOR = metal("17191b")
PANE = glass("4a5862")
ROOM = warm("5b625f")
GOLD = brass("d9ad4a")
POT = "b5674a"

DECK, PARAPET = 12.7, 13.45         # street range
BAYS = [-8.65, -5.95, -2.85, .15, 3.1, 6.05, 8.65]
MAIN, OLD = 3, 1                    # the famous door, and the disused one
EAVES = 9.75                        # garden range cornice


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward by d."""
    out, n = [], len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u, v = (bx-ax, by-ay), (cx-bx, cy-by)
        p, q = (u[0]**2+u[1]**2)**.5, (v[0]**2+v[1]**2)**.5
        u, v = (u[0]/p, u[1]/p), (v[0]/q, v[1]/q)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((bx-k*(u[1]+v[1]), by+k*(u[0]+v[0])))
    return out


def body(m, ring, top, deck, wall, coping=STONE, t=.36, floor=LEAD):
    """Walls that rise past a sunken roof deck, with a coped parapet."""
    inner = inset(ring, t)
    n = len(ring)
    m.prism(ring, 0, top, wall, cap=False)
    for i in range(n):
        j = (i+1) % n
        m.quad((*ring[i], top), (*ring[j], top), (*inner[j], top), (*inner[i], top), coping)
        m.quad((*inner[j], deck), (*inner[i], deck), (*inner[i], top), (*inner[j], top), wall)
    m.cap(inner, deck, floor)


def hip(m, ring, z, top, tint, pitch):
    """A hipped roof on four corners, the first edge being a long one."""
    a, b, c, d = ring
    w, e = [((p[0]+q[0])/2, (p[1]+q[1])/2) for p, q in ((a, d), (b, c))]
    n = ((e[0]-w[0])**2+(e[1]-w[1])**2)**.5
    k = pitch/n
    r = (w[0]+(e[0]-w[0])*k, w[1]+(e[1]-w[1])*k, top)
    s = (e[0]-(e[0]-w[0])*k, e[1]-(e[1]-w[1])*k, top)
    a, b, c, d = [(*p, z) for p in ring]
    m.quad(a, b, s, r, tint)
    m.tri(b, c, s, tint)
    m.quad(c, d, r, s, tint)
    m.tri(d, a, r, tint)
    if m.detail:
        for p, q in ((a, r), (d, r), (b, s), (c, s), (r, s)):
            m.beam(p, q, .09, LEAD, 4)


def sash(m, w, s, z, width, h, on=False, head=GAUGED, sill=True, minor=False):
    """A white box sash with glazing bars under a flat gauged arch."""
    if minor and not (m.detail or on):
        return
    w.panel(s, z-.06, width+.2, h+.14, WHITE, .05)
    w.panel(s, z, width, h, ROOM if on else PANE, .08)
    if m.detail:
        w.panel(s, z+h/2-.035, width, .07, WHITE, .11)
        for i in (-1, 1):
            w.panel(s+i*width/6, z, .035, h, WHITE, .1)
        for i in (1, 3):
            w.panel(s, z+h*i/4-.017, width, .035, WHITE, .1)
        m.quad(w.pt(s-width/2-.1, z+h+.08, .05), w.pt(s+width/2+.1, z+h+.08, .05),
               w.pt(s+width/2+.24, z+h+.4, .05), w.pt(s-width/2-.24, z+h+.4, .05), head)
        if sill:
            w.box(s, z-.2, width+.34, .26, .14, STONE)


def dormer(m, w, s, z, out, on=False, roof=SLATE, gable=False, width=1.25):
    """A lead-topped dormer window that sits on a slope."""
    w.box(s, z, width, 1.7, 1.45, WHITE, out-.85, top=LEAD)
    w.panel(s, z+.28, width-.38, .98, ROOM if on else PANE, out+.03)
    if m.detail:
        w.panel(s, z+.28, .045, .98, WHITE, out+.05)
        w.panel(s, z+.75, width-.38, .05, WHITE, out+.05)
        for t in (-1, 1):
            a, b = w.pt(s+t*(width/2+.012), z, out-.1), w.pt(s+t*(width/2+.012), z, out-1.7)
            a, b = (a, b) if t > 0 else (b, a)
            m.quad(a, b, (*b[:2], z+1.4), (*a[:2], z+1.4), roof)
    if gable:
        p = [w.pt(s-width/2-.12, z+1.45, out+.1), w.pt(s+width/2+.12, z+1.45, out+.1), w.pt(s, z+1.95, out+.1)]
        q = [w.pt(s-width/2-.12, z+1.45, out-1.7), w.pt(s+width/2+.12, z+1.45, out-1.7), w.pt(s, z+1.95, out-1.7)]
        m.tri(*p, WHITE)
        m.quad(p[1], q[1], q[2], p[2], LEAD)
        m.quad(q[0], p[0], p[2], q[2], LEAD)
    else:
        w.box(s, z+1.45, width+.3, 1.95, .14, WHITE, out-.82, top=LEAD)


def stack(m, x, y, z, top, w, d, tint, pots, angle=0):
    m.box(x, y, z, w, d, top-z, tint, angle, bottom=False)
    m.box(x, y, top, w+.24, d+.24, .24, tint, angle)
    along = d > w
    for i in range(pots):
        t = ((i+.5)/pots-.5)*(max(w, d)-.2)
        u, v = (0, t) if along else (t, 0)
        px, py = x+u*cos(angle)-v*sin(angle), y+u*sin(angle)+v*cos(angle)
        if m.detail:
            m.column(px, py, top+.24, .15, .72, POT, 7, .12)
        elif i % 3 == 0:
            m.box(px, py, top+.24, .26, .26, .72, POT, bottom=False)


def street(m):
    body(m, FRONT, PARAPET, DECK, BLACK)
    # The three bays around the door step forward a little.
    m.box(.02, -17.02, 0, 8.9, .24, PARAPET, BLACK, top=STONE, bottom=False)
    w = m.wall((-10, -17), (10, -17))
    out = [.14 if abs(x) < 4 else 0 for x in BAYS]
    for z, h, d in ((4.55, .34, .1), (5.6, .17, .13)):
        m.box(0, -17-d/2, z, 20, d, h, STONE)
        m.box(.02, -17.14-d/2, z, 8.94, d, h, STONE)
    for x, width in ((-7.2, 5.55), (7.25, 5.5)):
        m.box(x, -17.1, 12.45, width, .2, .17, STONE)
    m.box(.02, -17.3, 12.35, 9.3, .4, .3, STONE)
    m.box(.02, -17.22, 12.2, 9.05, .22, .15, STONE)
    for i, x in enumerate(BAYS):
        f = w if not out[i] else m.wall((-10, -17.14), (10, -17.14))
        if i not in (MAIN, OLD):
            sash(m, f, 10+x, 1.25, 1.2, 2.25, i == 0)
        sash(m, f, 10+x, 5.77, 1.2, 2.6, i in (2, 5), sill=False)
        sash(m, f, 10+x, 9.65, 1.2, 1.85, i in (1, 4))
    entrance(m, BAYS[OLD], -17, .9, False)
    entrance(m, BAYS[MAIN], -17.14, 1.12, True)
    if m.detail:
        for x in (-9.85, 4.72, 9.8):
            m.beam((x, -17.12, .1), (x, -17.12, 12.4), .07, IRON, 5)

    # Slate mansard with a lead flat, hipped at the open east end.
    low, high = [(-10, -16.2), (9.3, -16.2), (9.3, -3.4), (-10, -3.4)], \
                [(-10, -14.2), (8.6, -14.2), (8.6, -5.4), (-10, -5.4)]
    m.prism(low, DECK, 15.5, SLATE, cap=False, roof=high)
    top = [(-10, -11), (6.4, -11), (6.4, -8.6), (-10, -8.6)]
    m.prism(high, 15.5, 16.75, SLATE, cap=LEAD, roof=top)
    for i, x in enumerate((-8.65, -5.95, -3.1, -.4, 2.3, 5, 7.7)):
        dormer(m, w, 10+x, 13.25, -1.15, i == 2)
    back = m.wall((10, -2.6), (-10, -2.6))
    for i, x in enumerate((-8, -4.9, -1.8, 1.3, 4.4, 7.6)):
        s = 10-x
        dormer(m, back, s, 13.25, -1.15, i == 4)
        for k, (z, h) in enumerate(((1.25, 2.2), (5.75, 2.4), (9.65, 1.85))):
            if k or abs(x+1) > 3.2:
                sash(m, back, s, z, 1.15, h, (i, k) in ((1, 1), (3, 2)), minor=True)
    stack(m, -9.2, -9.8, 15, 19.3, 1.3, 4.5, BLACK, 8)
    stack(m, 5.6, -6.2, 14.6, 17.9, 2.3, 1.05, BLACK, 4)
    if m.detail:
        for x, y in ((-5.5, -9.8), (-.6, -9.8)):
            m.box(x, y, 16.72, 1.5, 1.2, .28, glass("7f959d"))
    flag(m)


def flag(m):
    """Flagpole over the third bay, with a plain rendering of the Union Flag."""
    x, y, z = BAYS[2]-1.35, -15.3, 21.1
    m.beam((x, y, 12.8), (x, y, 23.2), .085, WHITE, 6 if m.detail else 4, .05)
    if m.detail:
        m.dome(x, y, 23.15, .13, .16, GOLD, 6, 2)

    def cloth(a, b, z0, z1, tint, off):
        for s in (-1, 1):
            p = [(x+.08+a, y+s*off, z0), (x+.08+b, y+s*off, z0), (x+.08+b, y+s*off, z1), (x+.08+a, y+s*off, z1)]
            m.quad(*(p if s < 0 else p[::-1]), tint)

    def band(p, q, t, tint, off):
        for s in (-1, 1):
            r = [(x+.08+p[0], y+s*off, z+p[1]-t), (x+.08+q[0], y+s*off, z+q[1]-t),
                 (x+.08+q[0], y+s*off, z+q[1]+t), (x+.08+p[0], y+s*off, z+p[1]+t)]
            m.quad(*(r if s < 0 else r[::-1]), tint)

    navy, white, red = "26386f", "efece6", "b72b35"
    cloth(0, 3, z, z+1.6, navy, .02)
    if m.detail:
        for a, b in (((.2, .12), (2.8, 1.48)), ((.2, 1.48), (2.8, .12))):
            band(a, b, .12, white, .03)
            band(a, b, .045, red, .04)
    cloth(1.22, 1.78, z, z+1.6, white, .05)
    cloth(0, 3, z+.52, z+1.08, white, .05)
    cloth(1.33, 1.67, z, z+1.6, red, .06)
    cloth(0, 3, z+.63, z+.97, red, .06)
    if m.detail:
        for dx in (-1.9, 1.9):
            m.wire((x, y, 18.5), (x+dx, y+1, 14.2), .02, IRON)


def entrance(m, x, y, width, main):
    """Panelled door, fanlight, cream case and a bracketed hood."""
    w = m.wall((x-2, y), (x+2, y))
    n = 12 if m.detail else 6
    base, h, side = .32, 2.15, .3
    full = width+2*side+.12
    w.panel(2, 0, full, 3.75, CREAM, .05)
    w.arch(2, base, width+.06, h+.1+width/2, IRON, .08, n)
    w.panel(2, base, width-.04, h, DOOR, .11)
    w.arch(2, base+h+.05, width-.08, width/2, ROOM if main else PANE, .12, n)
    w.panel(2, base+h-.02, width+.04, .1, CREAM, .13)
    for t in (-1, 1):
        w.box(2+t*(width/2+side/2+.05), 0, side, .3, 3.6, CREAM, .1)
        w.box(2+t*(width/2+side/2+.05), 3.25, side, .5, .45, CREAM, .2)
    w.box(2, 3.7, full+.3, .75, .2, STONE, .3)
    w.box(2, 3.9, full+.44, .85, .1, LEAD, .33)
    if m.detail:
        for t in (-1, 1):
            for z, k in ((.5, .55), (1.18, .68), (1.98, .36)):
                w.panel(2+t*width*.23, z, width*.34, k, metal("2c2f33"), .125)
        r = width/2-.05
        for i in range(1, 6):
            a = pi*i/6
            m.beam(w.pt(2, base+h+.08, .15), w.pt(2+r*cos(a), base+h+.05+r*sin(a), .15), .018, CREAM, 3)
        if main:
            w.panel(2, 1.62, .13, .17, IRON, .15)
            w.panel(2, 1.33, .34, .09, GOLD, .15)
            w.panel(2+width*.38, 1.36, .07, .07, GOLD, .15)
    m.box(x, y-.85, 0, full+.2, 1.5, .16, STONE, bottom=False)
    m.box(x, y-.42, .16, full-.1, .75, .15, STONE, bottom=False)


def railings(m):
    y = -18.72
    main, half = BAYS[MAIN], .98
    for a, b in ((-10, main-half), (main+half, 9.8)):
        m.box((a+b)/2, y, 0, b-a, .24, .16, STONE, bottom=False)
        for z in (.34, 1.24):
            m.box((a+b)/2, y, z, b-a, .05, .05, IRON)
        n = round((b-a)/(.17 if m.detail else 1.7))
        for i in range(n+1):
            x = a+(b-a)*i/n
            post = i % 14 == 0
            if m.detail:
                m.beam((x, y, .16), (x, y, 1.55 if post else 1.42), .036 if post else .017, IRON, 3, .02 if post else .004)
            else:
                m.box(x, y, .16, .07, .05, 1.2, IRON, top=False, bottom=False)
    for t in (-1, 1):
        x = main+t*half
        if m.detail:
            for i in range(8):
                v = y+.16+i*.17
                m.beam((x, v, .16), (x, v, 1.42), .017, IRON, 3, .004)
        m.box(x, y+.72, 1.24, .05, 1.44, .05, IRON)
        m.beam((x, y, 0), (x, y, 1.9), .06, IRON, 5)
    # The overthrow and its lantern.
    n = 10 if m.detail else 5
    for r in (0, .17) if m.detail else (0,):
        arc = [(main+(half-r)*cos(pi*i/n), y, 1.9+(1.36-r)*sin(pi*i/n)) for i in range(n+1)]
        m.rail(arc, .028, IRON, 4)
    if m.detail:
        for i in range(1, n):
            a = pi*i/n
            m.beam((main+half*cos(a), y, 1.9+1.36*sin(a)), (main+(half-.17)*cos(a+.16), y, 1.9+1.19*sin(a+.16)), .014, IRON, 3)
        for t in (-1, 1):
            for r in (.15, .3):
                ring = [(main+t*(half+.04+r)+r*cos(pi*i/4), y, 1.62+r*sin(pi*i/4)) for i in range(8)]
                m.rail(ring, .016, IRON, 3, True)
    m.column(main, y, 3.0, .13, .42, lit("ffdca0"), 6, .21, cap=IRON)
    m.column(main, y, 3.42, .26, .17, IRON, 6, .07)
    if m.detail:
        m.dome(main, y, 3.59, .08, .13, GOLD, 6, 2)
    m.light(main, y-.05, 3.15, 5.2, "ffc983")


def east(m):
    # A lower terrace steps up to the four-storey wing beside the passage.
    body(m, LOW, 4.75, 4.3, BLACK)
    m.prism(inset(LOW, -.12), 4.4, 4.6, STONE, cap=False, bottom=True)
    w = m.wall((12.6, -18.15), (21.5, -18.15))
    for s in (2.2, 6.4):
        sash(m, w, s, 1.2, 1.2, 2.3)
    m.prism([(10, -12.6), (21.5, -12.6), (21.5, -9.6), (10, -9.6)], 0, 9.6, BLACK, cap=LEAD)
    f = m.wall((10, -12.6), (21.5, -12.6))
    for s in (2.6, 5.9, 9.1):
        sash(m, f, s, 5.9, 1.15, 2.1, s == 5.9)
    m.box(15.75, -12.45, 9.6, 11.4, .2, .16, STONE)
    if m.detail:
        for z in (10.1, 10.6):
            m.beam((10.1, -12.45, z), (21.4, -12.45, z), .025, IRON, 4)
        for i in range(12):
            m.beam((10.15+i*1.02, -12.45, 9.7), (10.15+i*1.02, -12.45, 10.6), .022, IRON, 3)
    ring = [(10, -9.6), (21.5, -9.6)] + EAST[2:]
    m.prism(ring, 0, 13.1, BLACK, cap=LEAD)
    m.prism(inset(ring, -.14), 12.95, 13.2, STONE, bottom=True)
    # South of the garden range the roof is hipped. The narrow end is flat.
    hip(m, [(21.4, -9.5), (21.4, 7.4), (10.1, 7.1), (10.1, -9.5)], 13.2, 16.1, SLATE, 4.6)
    hip(m, [(21.4, 7.4), (21.4, 14.3), (16.7, 14.3), (17.1, 7.6)], 13.2, 15, SLATE, 2.2)
    face = m.wall((21.5, -9.6), (21.5, 14.4))
    for i in range(7):
        for k, (z, h) in enumerate(((1.1, 2.1), (4.5, 2.1), (7.7, 1.9), (10.6, 1.65))):
            sash(m, face, 1.9+i*3.37, z, 1.15, h, (i*5+k*3) % 13 == 4)
    top = m.wall((10, -9.6), (21.5, -9.6))
    for s in (2.4, 5.75, 9.1):
        sash(m, top, s, 10.6, 1.1, 1.65, s == 9.1)
    court = m.wall((10, 7.1), (10, -2.6))
    for i in range(3):
        for k, (z, h) in enumerate(((1.1, 2.1), (4.5, 2.1), (7.7, 1.9), (10.6, 1.65))):
            sash(m, court, 1.7+i*3.1, z, 1.1, h, (i, k) == (1, 2), minor=True)
    stack(m, 15.7, 4.9, 15, 17.7, 2.2, .95, BLACK, 4)


def garden(m):
    """The house at the back: red brick under a hipped tile roof."""
    body(m, GARDEN, 10.85, 10.3, RED)
    a = .0752
    north, west, south = (m.wall(GARDEN[i], GARDEN[(i+1) % 4]) for i in (2, 3, 0))
    n = north.length
    mid = n/2
    north.box(mid, 0, 9.7, .26, 10.85, RED, .12, top=STONE)
    for w in (north, west):
        for z, h, d in ((4.6, .2, .12), (EAVES, .18, .22), (EAVES+.18, .24, .42)):
            w.box(w.length/2, z, w.length, d, h, WHITE if z > 9 else STONE, d/2)
    for z, h, d in ((4.6, .2, .12), (EAVES, .18, .22), (EAVES+.18, .24, .42)):
        north.box(mid, z, 9.7+2*(d if z > 9 else .02), d, h, WHITE if z > 9 else STONE, .25+d/2)
    # Seven bays, with the wide middle bay group stepping forward.
    seven = [2.7, 6.1, mid-3.2, mid, mid+3.2, n-6.1, n-2.7]
    for i, s in enumerate(seven):
        f = north if abs(s-mid) > 4 else m.wall(north.xy(0, .25), north.xy(n, .25))
        sash(m, f, s, 1.05, 1.25, 2.75, i in (4, 5), RUBBED)
        long = i > 4
        sash(m, f, s, 5.35 if long else 5.95, 1.25, 3.4 if long else 2.7, i in (1, 6), RUBBED, not long)
        if long and m.detail:
            for z in (5.35, 6.25):
                f.box(s, z, 1.6, .05, .05, IRON, .24)
            for j in range(9):
                f.panel(s-.76+j*.19, 5.35, .025, .95, IRON, .24)
    for i in range(5):
        s = 1.9+i*3.05
        sash(m, west, s, 1.05, 1.2, 2.75, i == 3, RUBBED)
        sash(m, west, s, 5.95, 1.2, 2.7, i == 1, RUBBED)
    for s in (2.4, 5.1, 12.8, 15.6, 18.3):
        for z in (1.2, 5.95):
            sash(m, south, s, z, 1.1, 2.3, (s, z) == (12.8, 5.95), RUBBED, minor=True)
    # The steep outer slopes meet a lead flat, hidden from the ground.
    eave = inset(GARDEN, .75)
    crown = inset(GARDEN, 5.1)
    m.prism(eave, 10.3, 14.9, TILE, cap=LEAD, roof=crown)
    if m.detail:
        for p, q in zip(eave, crown):
            m.beam((*p, 10.35), (*q, 14.93), .1, RUBBED, 4)
        m.edge(crown, 14.93, .1, RUBBED, 4)
        m.box(2.6, 14.5, 14.9, 5.2, 1.3, .4, glass("7f959d"), a)
    for i, s in enumerate((2.9, 6.9, 11.0, mid+2.3, n-6.9, n-2.9)):
        dormer(m, north, s, 10.65, -1.0, i == 3, TILE, True)
    for i, s in enumerate((3.4, 8, 12.6)):
        dormer(m, west, s, 10.65, -1.0, i == 0, TILE, True)
    for x, y, top, k in ((-4.6, 14.1, 17.1, 4), (5.1, 14.9, 16.7, 3), (11.2, 14.4, 17.3, 4)):
        stack(m, x, y, 12, top, 2.1, .95, RED, k, a)
    if m.detail:
        for s in (mid-5.1, mid+5.1):
            m.beam(north.pt(s, .1, .12), north.pt(s, EAVES, .12), .06, IRON, 5)


def link(m):
    """The low corridor that joins the two houses across the court."""
    m.prism(LINK, 0, 4.5, BLACK, cap=LEAD)
    m.box(-1, 1.8, 4.5, 2.2, 4, .35, WHITE, top=False, bottom=False)
    hip(m, [(.1, -.2), (.1, 3.8), (-2.1, 3.8), (-2.1, -.2)], 4.85, 5.4, glass("8ba1a9"), 1)
    side = m.wall((1.4, -2.6), (1.4, 6.5))
    for i, s in enumerate((2, 4.7, 7.3)):
        sash(m, side, s, 1.2, 1.05, 2.1, i == 1, minor=True)


def build(m):
    street(m)
    railings(m)
    east(m)
    garden(m)
    link(m)
