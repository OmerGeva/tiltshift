"""King Street Station, Seattle. An L-shaped brick depot under a green tile roof,
with a campanile in the inner corner, platform canopies and a raised north terrace.

Heights are metres above the lower, King Street grade (5.3 m NAVD88).
"""
from math import cos, sin, tau
from art import (ashlar, brick, edges, glass, metal, rectangle, shingle,
                 standing_seam, warm, washed, window)

PLACE = dict(name="King Street Station", at=[-122.3299, 47.5984], angle=-1.05,
             group="attraction", view=[-5, 4, 27, 18.1, 58, 38], anchor=[-10, 2.6, 77],
             detail=95,
             replace=[[(-25, -26.1), (18.3, -26.1), (18.3, 31), (-6.7, 31), (-6.7, 7.5),
                       (-15, 7.5), (-15, -.5), (-25, -.5)]])

BRICK = brick("80503f")
DARK_BRICK = brick("6c4136")
STONE = ashlar("ddd7c8")
TRIM = ashlar("e8e3d6")
GRANITE = ashlar("a9a59c")
TILE = shingle("667052")
RIDGE = "737d5f"
CANOPY = standing_seam("b4b9b8")
FASCIA = metal("6d7473")
IRON = metal("38433f")
MARQUEE = metal("6b3a34")
GLASS = glass("3a4850")
ROOM = warm("8d8069")
CONCRETE = ashlar("b7b2a6")
SPIRE = window("574463")

TERRACE = 6.4
EAVE, PARAPET = 15.4, 16.85
TX, TY = -10.06, 2.62                       # tower axis
WALLS = [(-24.35, -25.4), (17.6, -25.4), (17.6, 30.4), (-5.95, 30.4), (-5.95, -1.15), (-24.35, -1.15)]


def grow(d):
    """The L outline moved outward. Its fifth corner is the concave one."""
    return [(x+d*a, y+d*b) for (x, y), (a, b) in
            zip(WALLS, [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, 1), (-1, 1)])]


def ring_top(m, outer, inner, z, tint):
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def opening(m, w, s, z, width, h, occupied, surround=.24):
    """A sash window. Its small lit pane is the same at both levels."""
    if m.detail:
        w.panel(s, z-.16, width+2*surround, h+.5, TRIM, .05)
    w.panel(s, z, width, h, ROOM if occupied else GLASS, .09)
    if m.detail:
        w.panel(s, z, .12, h, TRIM, .13)
        w.panel(s, z+h*.52, width, .1, TRIM, .13)
        w.box(s, z+h-.02, width+.75, .3, .42, TRIM, .1)
        w.box(s, z+h-.1, .34, .42, .68, TRIM, .14)


def facade(m, side, w, ends, n, start=0, stop=None, upper=TERRACE):
    """Paired rows of windows between tall stone-framed end bays."""
    stop = stop or w.length
    for s in ends:
        # A recessed two-storey slot at each corner pavilion.
        w.panel(s, upper+.2, 2.25, 13.2-upper, TRIM, .07)
        w.panel(s, upper+.5, 1.3, 3, GLASS, .12)
        w.panel(s, 10.75, 1.3, 2.25, ROOM if (side+int(s)) % 5 == 1 else GLASS, .12)
        if m.detail:
            w.panel(s, 9.75, 1.3, .8, DARK_BRICK, .12)
            w.box(s, 12.98, .4, .4, .62, TRIM, .16)
            w.panel(s, 11.9, 1.3, .1, TRIM, .16)
    for i in range(n):
        s = start+(stop-start)*(i+.5)/n
        opening(m, w, s, 10.85, 1.75, 2.1, (i*7+side*5) % 11 in (2, 6))
        opening(m, w, s, 7.05, 1.75, 2.45, (i*5+side*3) % 13 in (1, 8))
        if m.detail and i:
            # Shallow brick pilasters mark the bays.
            w.box(start+(stop-start)*i/n, 6.4, .8, .2, 7, BRICK, .06, top=False)


def street_front(m, w, start, stop, n, side):
    """The storey that sits in the shade of the canopies."""
    for i in range(n):
        s = start+(stop-start)*(i+.5)/n
        if m.detail:
            w.panel(s, .3, 2.7, 3.95, IRON, .05)
        w.panel(s, .45, 2.3, 3.5, warm("a8895d") if (i*3+side) % 5 == 1 else GLASS, .1)
        if m.detail:
            w.panel(s, 2.75, 2.3, .14, IRON, .14)
            w.panel(s, .45, .14, 3.5, IRON, .14)


def headhouse(m):
    m.prism(WALLS, 0, EAVE, BRICK, cap=False)
    sides = m.walls(WALLS)
    if m.detail:
        m.prism(grow(.14), 0, 1.15, GRANITE, cap=False)
        ring_top(m, grow(.14), grow(0), 1.15, GRANITE)
    # Terracotta entablature, projecting cornice and a set-back brick parapet.
    m.prism(grow(.16), 13.45, 14.5, STONE, cap=False)
    if m.detail:
        ring_top(m, grow(0), grow(.16), 13.45, STONE)
        for w in sides:
            count = int(w.length/1.05)
            for i in range(count):
                w.box(w.length*(i+.5)/count, 14.5, .4, .5, .33, TRIM, .38, top=False)
        m.prism(grow(.3), 14.32, 14.5, TRIM, cap=False)
    m.prism(grow(.78), 14.83, EAVE, TRIM, cap=False)
    ring_top(m, grow(.16), grow(.78), 14.83, TRIM)
    ring_top(m, grow(.78), grow(.25), EAVE, TRIM)
    m.prism(grow(.25), EAVE, PARAPET, BRICK, cap=False)
    ring_top(m, grow(.25), grow(-.2), PARAPET, STONE)

    facade(m, 0, sides[0], (2.1, 39.85), 7, 4.6, 37.35)
    facade(m, 1, sides[1], (2.1, 53.7), 11, 4.4, 51.4)
    facade(m, 2, sides[2], (2.1, 21.45), 3, 4.2, 19.35)
    facade(m, 3, sides[3], (2.1,), 4, 4.2, 22.4)
    facade(m, 4, sides[4], (16.3,), 1, 9.5, 14)
    facade(m, 5, sides[5], (2.1, 22.15), 3, 4.2, 20.05)
    street_front(m, sides[0], 1.5, 40.5, 8, 0)
    street_front(m, sides[1], 1.5, 54.3, 11, 2)
    street_front(m, sides[4], 9.5, 17.5, 2, 1)
    street_front(m, sides[5], 1.5, 22.7, 5, 4)

    # Hipped tile roof. The west wing joins the main ridge at a single hip.
    e = 16.6
    p, q, r, s, t, u = [(*v, e) for v in grow(-.2)]
    a, b, c = (5.85, 18.6, 22.85), (5.85, -13.3, 22.85), (-12.4, -13.3, 22.85)
    m.quad(q, r, a, b, TILE)
    m.tri(r, s, a, TILE)
    m.quad(s, t, b, a, TILE)
    m.quad(t, u, c, b, TILE)
    m.tri(u, p, c, TILE)
    m.quad(p, q, b, c, TILE)
    if m.detail:
        for f, g in ((a, b), (b, c), (q, b), (r, a), (s, a), (u, c), (p, c)):
            m.beam(f, g, .13, RIDGE, 4)

    # Open frame of the rooftop sign, left blank.
    for z in (17.15, 18.35) if m.detail else (18.35,):
        m.box(5.8, 30.35, z, 18.4, .12, .12, IRON)
    for i in range(9 if m.detail else 5):
        m.box(-3.3+18.2*i/(8 if m.detail else 4), 30.35, 15.4, .12, .12, 3, IRON, top=False, bottom=False)


def clock(m, w, z, r):
    """A dark dial with a pale rim, chapter ring and plain hour marks."""
    n = 24 if m.detail else 12
    s = w.length/2

    def at(a, d, out):
        return w.pt(s+d*sin(a), z+d*cos(a), out)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.quad(at(b, r*.82, .2), at(a, r*.82, .2), at(a, r, .2), at(b, r, .2), washed("efe9d8"))
        m.tri(at(0, 0, .16), at(b, r*.82, .16), at(a, r*.82, .16), washed("59676a"))
        if m.detail:
            m.quad(at(b, r*.4, .21), at(a, r*.4, .21), at(a, r*.5, .21), at(b, r*.5, .21), washed("efe9d8"))
    for i in range(12 if m.detail else 0):
        m.beam(at(tau*i/12, r*.56, .22), at(tau*i/12, r*.78, .22), .05, washed("efe9d8"), 3)
    for a, d in ((tau*10.15/12, r*.45), (tau*9/60, r*.72)):
        m.beam(at(a, -.2, .27), at(a, d, .27), .075, washed("f7f2e4"), 3)


def tower(m):
    def box(z, top, half, tint, cap=False):
        m.box(TX, TY, z, 2*half, 2*half, top-z, tint, top=cap, bottom=False)

    def cornice(z, top, half, tint=TRIM):
        m.box(TX, TY, z, 2*half, 2*half, top-z, tint)

    base = rectangle(TX, TY, 9.7, 9.7)
    m.prism(base, 0, 42.8, BRICK, roof=rectangle(TX, TY, 9.46, 9.46), cap=False)
    if m.detail:
        cornice(0, 1.3, 4.98, GRANITE)
    for j, w in enumerate(m.walls(rectangle(TX, TY, 9.62, 9.62))):
        c = w.length/2
        low = 24 if j in (0, 1) else 12
        for t in (-2.45, 0, 2.45):
            # Tall blind arches, darker than the corner piers.
            if m.detail:
                w.arch(c+t, low, 1.85, 40.9-low, DARK_BRICK, .06, 8)
                w.box(c+t, 40.55, .42, .3, .95, TRIM, .1)
            else:
                w.panel(c+t, low, 1.85, 40.5-low, DARK_BRICK, .06)
        for i, z in enumerate((12.6, 19.1, 25.6, 31.4, 36.5)):
            if z < low:
                continue
            w.panel(c, z, .52, 1.5, ROOM if (i+j) % 4 == 1 else GLASS, .14)
            if m.detail:
                w.panel(c, z-.16, .78, .16, TRIM, .14)
                w.panel(c, z+1.5, .78, .2, TRIM, .14)
    cornice(42.05, 42.3, 4.86)
    cornice(42.95, 43.65, 5.15)
    # Arcaded belfry.
    box(43.65, 49.9, 4.66, BRICK)
    for j, w in enumerate(m.walls(rectangle(TX, TY, 9.32, 9.32))):
        c = w.length/2
        w.panel(c, 44.45, 6.5, .85, TRIM, .12)
        for i, t in enumerate((-2, 0, 2)):
            w.arch(c+t, 45.3, 1.5, 3.35, glass("2b2f33"), .05, 8 if m.detail else 4)
            w.panel(c+t, 45.35, .75, 1.35, ROOM if (i+j) % 3 == 0 else GLASS, .1)
            if m.detail:
                w.box(c+t, 48.55, .34, .4, .62, TRIM, .12)
                for k in range(6):
                    w.panel(c+t-.75+.3*k, 44.6, .1, .5, DARK_BRICK, .16)
        for t in (-3, -1, 1, 3):
            if m.detail:
                m.column(*w.xy(c+t, .14), 45.3, .21, 2.4, TRIM, 7, cap=False)
                w.box(c+t, 47.62, .56, .5, .28, TRIM, .12)
            else:
                w.panel(c+t, 45.3, .42, 2.55, TRIM, .12)
        for t in (-4, 4):
            w.panel(c+t, 47.65, 1.3, .24, TRIM, .07)
    # Main cornice.
    if m.detail:
        cornice(49.45, 49.65, 4.8)
        for w in m.walls(rectangle(TX, TY, 9.6, 9.6)):
            for i in range(14):
                w.box(w.length*(i+.5)/14, 49.95, .32, .45, .3, TRIM, .2, top=False)
    cornice(49.65, 50.05, 4.88, STONE)
    cornice(50.25, 50.9, 5.33)
    # Clock stage on a broad plinth, with stone shoulders at the corners.
    box(50.9, 52.7, 4.42, BRICK, STONE)
    box(52.7, 58.8, 4.02, BRICK)
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(TX+4*a, TY+4*b, 52.7, 1.05, 1.05, .55, TRIM, bottom=False)
            if m.detail:
                m.box(TX+3.98*a, TY+3.98*b, 53.25, .7, .7, 1.1, TRIM, bottom=False)
    for w in m.walls(rectangle(TX, TY, 8.04, 8.04)):
        clock(m, w, 55.55, 2.05)
        if m.detail:
            for t in (-3.25, 3.25):
                w.panel(w.length/2+t, 57.5, 1.4, .3, TRIM, .08)
    cornice(58.75, 59.15, 4.4)
    box(59.15, 60.4, 3.8, BRICK, STONE)
    if m.detail:
        # Guard rail around the roof walk.
        rail = rectangle(TX, TY, 7.3, 7.3)
        for z in (60.95, 61.45):
            for a, b in edges(rail):
                m.wire((*a, z), (*b, z), .035, IRON)
        for a, b in edges(rail):
            for i in range(4):
                x, y = a[0]+(b[0]-a[0])*i/4, a[1]+(b[1]-a[1])*i/4
                m.wire((x, y, 60.4), (x, y, 61.45), .035, IRON)
    # Glass tile spire between pale ribs.
    box(60.4, 61.65, 2.85, STONE, STONE)
    foot, head = rectangle(TX, TY, 5.4, 5.4), rectangle(TX, TY, .8, .8)
    m.prism(foot, 61.65, 72.1, SPIRE, roof=head, cap=False)
    for (x, y), (u, v) in zip(foot, head):
        m.beam((x, y, 61.6), (u, v, 72.1), .24, TRIM, 4, .15)
    if m.detail:
        for w in m.walls(rectangle(TX, TY, 5.5, 5.5)):
            w.box(w.length/2, 61.4, 1.15, .8, 1.5, TRIM, -.2)
            w.panel(w.length/2, 61.7, .62, .85, GLASS, .24)
    m.lathe(TX, TY, [(.62, 72), (.62, 72.35), (.27, 72.6), (.5, 73.15), (.27, 73.6),
                     (.36, 73.95), (.07, 74.4), (.04, 75.45)], TRIM, 8 if m.detail else 5)
    m.light(TX, TY-4.6, 55.5, 7, "ffe2b0")
    m.light(TX-4.6, TY, 55.5, 7, "ffe2b0")


def roofing(m, outer, inner, low, high, posts=True):
    """A sloping canopy, given matching outer and inner lines."""
    spans = list(zip(zip(outer, outer[1:]), zip(inner, inner[1:])))
    for (a, b), (c, d) in spans:
        m.quad((*a, low), (*b, low), (*d, high), (*c, high), CANOPY)
        m.quad((*a, low-.38), (*b, low-.38), (*b, low), (*a, low), FASCIA)
        if m.detail:
            m.quad((*c, high-.38), (*d, high-.38), (*b, low-.38), (*a, low-.38), "7e7a70")
        length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
        n = max(1, round(length/(5.2 if m.detail else 10.4)))
        for i in range(n if posts else 0):
            # Set the line of columns back under the edge.
            x, y = (p+(q-p)*(i+.5)/n for p, q in zip(a, b))
            u, v = (p+(q-p)*(i+.5)/n for p, q in zip(c, d))
            x, y = x+(u-x)*.2, y+(v-y)*.2
            m.box(x, y, 0, .28, .28, low, IRON, top=False, bottom=False)
            if m.detail and i % 3 == 1:
                m.light(x, y, 1.5, 3, "ffcd8c")


def canopies(m):
    # From the west side, round the entrance corner, along the platforms and north.
    roofing(m,
            [(-17, 62.3), (-17, 14.5), (-19.8, 10.3), (-22.8, 6.3), (-25.5, 3.9), (-30.6, 3.4),
             (-30.6, -33.6)],
            [(-11, 62.3), (-11, 14.5), (-13.6, 7.5), (-15.2, 5.4), (-20.5, 1.2), (-24.35, -1.15),
             (-24.35, -25.4)], 4.65, 6.25)
    roofing(m, [(-30.6, -33.6), (26, -33.6), (26, 49.5), (17.6, 65.3)],
            [(-24.35, -25.4), (17.6, -25.4), (17.6, 49.5), (17.6, 65.3)], 4.7, 6.25)
    m.cap([(-24.35, -1.15), (-14.9, -1.15), (-14.9, 5.4), (-15.2, 5.4), (-20.5, 1.2)], 6.25, CANOPY)
    m.cap([(-13.6, 7.5), (-11, 7.5), (-11, 14.5)], 6.25, CANOPY)
    # Gabled baggage canopy at the southwest corner.
    for x, side in ((-30.6, -1), (-19.5, 1)):
        a, b = ((x, -33.6), (x, -42.8)) if side < 0 else ((x, -42.8), (x, -33.6))
        c, d = (-25.05, a[1]), (-25.05, b[1])
        roofing(m, [a, b], [c, d], 4.6, 6.3)
    m.quad((-30.6, -42.8, 4.22), (-19.5, -42.8, 4.22), (-19.5, -42.8, 4.6), (-30.6, -42.8, 4.6), FASCIA)
    m.tri((-30.6, -42.8, 4.6), (-19.5, -42.8, 4.6), (-25.05, -42.8, 6.3), FASCIA)
    # Marquee over the upper entrance, wrapping the northwest corner.
    m.prism([(-11.1, 15.9), (-5.95, 15.9), (-5.95, 30.4), (17.55, 30.4), (17.55, 35.9), (-11.1, 35.9)],
            10.2, 10.6, MARQUEE, cap=standing_seam("8d928f"), bottom=True)
    if m.detail:
        for x in (-4, .8, 5.8, 10.8, 15.6):
            m.wire((x, 30.6, 14), (x, 35.6, 10.65), .06, IRON)
        for y in (18.4, 23.2, 28):
            m.wire((-6.1, y, 14), (-10.8, y, 10.65), .06, IRON)
    for x in (-2, 5.8, 13.6):
        m.light(x, 33.4, 7.3, 2.8, "ffd08e")


def terrace(m):
    """The Jackson Street level: a paved deck with a solid parapet and globe lamps."""
    deck = [(-11, 7.5), (-5.95, 7.5), (-5.95, 30.4), (17.6, 30.4), (17.6, 65.3), (13.5, 73), (-11, 73)]
    m.prism(deck, 0, TERRACE, CONCRETE, cap=brick("9c6c5a"))
    m.box(4.2, 53.5, TERRACE, 19, 28, .06, "c6b592", bottom=False)
    for a, b in (((-10.85, 73), (-10.85, 7.6)), ((17.45, 30.6), (17.45, 65.3)), ((17.45, 65.3), (13.4, 73))):
        w = m.wall(a, b)
        w.box(w.length/2, TERRACE, w.length, .34, 1, CONCRETE)
        n = max(1, round(w.length/8.2))
        for i in range(n+1):
            s = .3+(w.length-.6)*i/n
            if m.detail:
                w.box(s, TERRACE, .7, .62, 1.18, CONCRETE)
            if i == n and w.length < 40:
                continue
            x, y = w.xy(s)
            m.column(x, y, 7.5, .16, 2.2, IRON, 6 if m.detail else 3, .1, cap=False)
            if m.detail:
                m.ellipsoid(x, y, 10, .3, .3, .3, warm("fff0d0"), 6, 4)
                for t in (-.45, .45):
                    p = w.xy(s+t)
                    m.ellipsoid(*p, 9.55, .2, .2, .2, warm("fff0d0"), 5, 3)
                    m.beam((x, y, 9.1), (*p, 9.4), .05, IRON, 3)
            else:
                m.box(x, y, 9.7, .5, .5, .55, warm("fff0d0"))
            m.light(x, y, 9.8, 5, "ffdca2")


def build(m):
    headhouse(m)
    tower(m)
    terrace(m)
    canopies(m)
