"""Breach Candy Club clubhouse, Mumbai. The pool front is on the negative Y side."""
from art import glass, metal, pavers, rectangle, warm


PLACE = dict(name="Breach Candy Club Clubhouse", at=[72.8032259, 18.97144187], angle=139.01,
             group="attraction", view=[0, -2, 3.4, 20.15, 69, 196], detail=70,
             replace=[[-10.35, -15.28, 10.35, 15.28]],
             lot=dict(ground=[-15.5, -22, 16, 20], surface="lawn"))

WHITE = "f2f0e8"
SOFFIT = "a9c3cc"
ROOF = "b9b2a4"
SLAB = "c9c2b3"
BUFF = "cdbd9f"
TEAL = "5aa39d"
RAIL = "d3d8d6"
FRAME = "e6e1d4"
DARK = glass("35474c")
SHADE = "6d6a60"
TILE = pavers("b9a78e")
BENCHES = ("c8402f", "e2b33a", "3f7fb0", "4c9160", "d9772f")

FLOOR = 3.55      # upper floor, top of slab
EAVE = 7.0        # top of the broad roof
CROWN = 8.45      # top of the raised roof


def slab(m, x0, y0, x1, y1, top, deep, paint=ROOF):
    """A thin floating slab with a white fascia and shaded underside."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, top-deep, w, d, deep, WHITE, top=paint, bottom=False)
    m.quad(*[(*p, top-deep) for p in rectangle(x, y, w, d)[::-1]], SOFFIT)
    if m.detail:
        # A raised kerb around the flat roof.
        for a, b, u, v in ((x, y0+.11, w, .22), (x, y1-.11, w, .22),
                           (x0+.11, y, .22, d-.44), (x1-.11, y, .22, d-.44)):
            m.box(a, b, top, u, v, .13, WHITE, bottom=False)


def rail(m, a, b, z):
    f = m.wall(a, b)
    for h in ((.3, .52, .74, .99) if m.detail else (.55, .96)):
        f.box(f.length/2, z+h, f.length, .06, .06, RAIL)
    n = max(1, round(f.length/(1.42 if m.detail else 4)))
    for i in range(n+1):
        f.box(f.length*i/n, z, .07, .07, 1.02, RAIL)


def glazing(m, a, b, z, h, bays, lights=()):
    """Deep-set screens behind the verandah, with a few occupied bays."""
    f = m.wall(a, b)
    step = f.length/bays
    if m.detail:
        for i in range(bays):
            s = (i+.5)*step
            f.panel(s, z+.12, step-.34, h-.5, warm("d3a469") if i in lights else DARK, .05)
            f.box(s, z+.12, .07, .06, h-.5, FRAME, .07)
            f.box(s, z+h*.68, step-.34, .06, .07, FRAME, .07)
    else:
        f.panel(f.length/2, z+.12, f.length-.34, h-.5, DARK, .05)
        for i in lights:
            f.panel((i+.5)*step, z+.12, step-.34, h-.5, warm("d3a469"), .1)


def main_block(m):
    # The floors sit well back from the edge of the two broad slabs.
    m.box(0, 0, 0, 20.7, 30.56, .16, TILE, bottom=False)
    m.box(.35, -1.9, .16, 13.9, 18.4, FLOOR-.7, BUFF, top=False, bottom=False)
    m.box(.35, -1.7, FLOOR, 13.9, 18.8, EAVE-FLOOR-.4, BUFF, top=False, bottom=False)
    slab(m, -9.2, -15.28, 10.35, 9.6, FLOOR, .62, SLAB)
    slab(m, -9.2, -15.28, 10.35, 9.6, EAVE, .56)

    # Pool front, sea side and garden side.
    glazing(m, (-6.6, -11.1), (7.3, -11.1), .16, 2.75, 5, (1,))
    glazing(m, (-6.6, -11.1), (7.3, -11.1), FLOOR, 2.9, 5, (0, 3))
    glazing(m, (7.3, -11.1), (7.3, 7.3), .16, 2.75, 6, (4,))
    glazing(m, (7.3, -11.1), (7.3, 7.7), FLOOR, 2.9, 6, (1, 2, 5))
    glazing(m, (-6.6, 1.2), (-6.6, -11.1), .16, 2.75, 4)
    glazing(m, (-6.6, 1.2), (-6.6, -11.1), FLOOR, 2.9, 4, (2,))

    # Slim white posts below and teal posts to the restaurant verandah.
    front = [(-8.35+i*3.57, -14.25) for i in range(6)]
    sea = [(9.5, -14.25+i*4.45) for i in range(1, 6)]
    garden = [(-8.35, -14.25+i*4.45) for i in range(1, 4)]
    for x, y in front+sea+garden:
        m.box(x, y, .16, .42, .42, FLOOR-.78, WHITE, top=False, bottom=False)
        m.box(x, y, FLOOR, .36, .36, EAVE-FLOOR-.56, TEAL, top=False, bottom=False)
    rail(m, (-9.0, -15.08), (10.15, -15.08), FLOOR)
    rail(m, (10.15, -15.08), (10.15, 9.4), FLOOR)
    rail(m, (-9.0, 1.6), (-9.0, -15.08), FLOOR)

    # Raised central roof over a recessed clerestory.
    m.box(-.5, -2.5, EAVE, 13.6, 18.4, CROWN-EAVE-.4, BUFF, top=False, bottom=False)
    for f in m.walls(rectangle(-.5, -2.5, 13.6, 18.4)):
        n = round(f.length/2.3)
        f.panel(f.length/2, EAVE+.34, f.length-.6, .5, DARK, .04)
        if m.detail:
            for i in range(1, n):
                f.box(f.length*i/n, EAVE+.34, .18, .07, .5, FRAME, .05)
    slab(m, -8.3, -12.9, 7.3, 7.9, CROWN, .5)


def service_wing(m):
    """Stair and kitchen wing on the landward side, below a separate roof."""
    m.box(-7.35, 5.7, .16, 5.1, 8.1, EAVE-.84, WHITE, top=False, bottom=False)
    slab(m, -10.35, 1.7, -4.6, 10.6, EAVE-.42, .42)
    slab(m, -10.35, 1.7, -8.9, 10.6, FLOOR-.16, .4, SLAB)
    rail(m, (-10.2, 10.4), (-10.2, 1.9), FLOOR-.16)
    f = m.wall((-9.9, 9.75), (-9.9, 1.65))
    for z in (.95, FLOOR+.75):
        for i in range(3):
            f.panel(1.5+i*2.55, z, 1.3, 1.45,
                    warm("cfa777") if z > 2 and i == 1 else DARK, .05)
            if m.detail:
                f.box(1.5+i*2.55, z-.09, 1.5, .16, .09, FRAME, .05)
                f.box(1.5+i*2.55, z, .06, .06, 1.45, FRAME, .07)


def terrace(m):
    """The ribbed light strip and lower open terrace at the far end."""
    m.box(1.3, 12.1, .16, 17.4, 5.6, FLOOR-.78, WHITE, top=False, bottom=False)
    slab(m, -10.35, 9.6, 10.35, 15.28, FLOOR, .62, SLAB)
    for a, b, w, d in ((0, 15.16, 20.7, .24), (10.23, 12.4, .24, 5.3), (-10.23, 12.9, .24, 4.4)):
        m.box(a, b, FLOOR, w, d, .82, WHITE, bottom=False)
    # Ribbed cover next to the raised roof.
    m.box(2.6, 10.6, EAVE-.5, 14.9, 2.1, .2, DARK, bottom=True)
    n = 19 if m.detail else 9
    for i in range(n):
        m.box(-4.65+14.5*i/(n-1), 10.65, EAVE-.5, .3, 2.3, .38, WHITE)
    for x in (-4.4, .3, 5, 9.7):
        m.box(x, 11.55, FLOOR, .26, .26, EAVE-FLOOR-.5, WHITE, top=False, bottom=False)
    f = m.wall((10, 14.9), (-7.4, 14.9))
    for i in range(6):
        f.panel(1.75+i*2.78, .85, 1.7, 1.55, warm("cfa777") if i == 4 else DARK, .05)
        if m.detail:
            f.box(1.75+i*2.78, .76, 1.9, .16, .09, FRAME, .05)
            f.box(1.75+i*2.78, .85, .07, .06, 1.55, FRAME, .07)
    f = m.wall((10, 9.3), (10, 14.9))
    f.panel(2.8, .3, 3.6, 2.2, DARK, .05)


def rooftop(m):
    m.box(-4.7, 3.9, CROWN, 2.1, 1.7, .85, WHITE, top=ROOF, bottom=False)
    m.box(3.6, -7.6, CROWN, .9, .9, .5, SLAB, bottom=False)
    if m.detail:
        m.column(-1.2, 4.4, CROWN, .28, .7, metal("9aa3a3"), 8)
        for y in (-9.5, -4.6, .3, 5.2):
            m.box(-.5, y, CROWN, 15.1, .06, .025, SHADE, bottom=False)


def bench(m, x, y, a, paint):
    from math import cos, sin
    m.box(x, y, .2, 1.5, .52, .28, paint, a)
    m.box(x-.25*sin(a), y+.25*cos(a), .48, 1.5, .09, .48, paint, a, bottom=False)


def grounds(m):
    m.box(0, -17.3, .02, 19.5, 4, .1, TILE, bottom=False)
    # The painted garden seats face the pool.
    for i in range(10 if m.detail else 5):
        k = i if m.detail else i*2
        bench(m, -11.7+k*2.62, -19.9-(k*7 % 3)*.5, ((k*5) % 4-1.5)*.13, BENCHES[k % 5])
    if m.detail:
        for i in range(5):
            m.box(-7.1+i*3.57, -15.75, .1, 2.3, .55, .5, "8f7760", top="5f8a4a", bottom=False)
        # Verandah tables and chairs behind the rail.
        for i in range(5):
            x = -6.6+i*3.57
            m.box(x, -13.0, FLOOR+.7, .95, .95, .07, "ece5d4")
            m.box(x, -13.0, FLOOR, .12, .12, .7, SHADE, top=False, bottom=False)
            for t in (-1, 1):
                m.box(x+t*.82, -13.0, FLOOR, .45, .45, .45, "8a5c3b", bottom=False)
                m.box(x+t*1.02, -13.0, FLOOR+.45, .06, .45, .45, "8a5c3b", bottom=False)
    for x, y, h in ((-13.1, 3.4, 11.8), (-13.9, 8.9, 10.2), (-12.9, 14.4, 12.6), (13.9, 16.9, 7.4)):
        m.tree(x, y, 0, h, "palm")


def build(m):
    main_block(m)
    service_wing(m)
    terrace(m)
    rooftop(m)
    grounds(m)
    for x in (-4.8, 2.3, 7.7):
        m.light(x, -13.2, FLOOR+1.2, 2.15, "ffc98c")
    m.light(8.8, -3.4, FLOOR+1.2, 2.15, "ffc98c")
    m.light(.5, -13.2, 1.3, 2.1, "ffc98c")
