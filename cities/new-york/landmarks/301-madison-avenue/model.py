"""301 Madison Avenue. A five-storey pilastered front between two party walls.

Local west (-x) faces Madison. Local north (+y) abuts One Grand Central Place.
"""
from art import ashlar, glass, metal, warm, window, standing_seam

PLACE = dict(name="301 Madison Avenue", at=[-73.9793691, 40.7521903], angle=-29.05,
             group="building", detail=70, replace=[[0, 0, 4, 4]],
             view=[-13, 0, 11, 20.3, 42, 168], anchor=[-6, 0, 21.4])

WEST, FACE, EAST, SOUTH, NORTH = -14.57, -14.2, 14.55, -3.66, 3.54
SHOP, ORDER, ATTIC, CORNICE, CREST = 5.2, 5.55, 15.25, 18.5, 20.24
DECK = 18.75
STONE = ashlar("d3cab9")
TRIM = "ded6c6"
SHADE = "a39b8d"
IRON = metal("4b4e51")
IRON_DARK = metal("35383c")
PANE = glass("3f4d57")
BLIND = glass("8d9c9c")
BRASS = metal("a8823f")
BLACK = glass("1d2226")
ROOF = "77756f"
DUCT = metal("a9afb0")
# Occupied rooms, by floor and pane. The same few light up at both scales.
ROOMS = {(0, 1): warm("56595a"), (2, 3): window("596064"), (3, 1): warm("56595a")}


def sash(m, w, s, z, width, height, paint):
    w.panel(s, z, width, height, paint, .06)
    if m.detail:
        w.panel(s, z+height*.5, width, .09, IRON_DARK, .1)


def bays(m, w):
    """Three iron-framed storeys within one tall stone order."""
    mid = w.length/2
    step = (14.35-ORDER)/3
    w.panel(mid, ORDER, 5.5, 14.35-ORDER, IRON_DARK, .03)
    for f in range(3):
        z = ORDER+f*step
        tall = step-.95
        # Narrow sashes flank a wide middle light, paired on the third floor.
        parts = [(-2.03, 1.12), (2.03, 1.12)]
        parts[1:1] = [(-.66, 1.22), (.66, 1.22)] if f == 1 else [(0, 2.56)]
        for k, (u, width) in enumerate(parts):
            blind = (3*k+5*f) % 4 == 1
            paint = ROOMS.get((f, k), BLIND if blind else PANE)
            if width > 2:
                w.panel(mid+u, z+.12, width, tall, paint, .06)
            else:
                sash(m, w, mid+u, z+.12, width, tall, paint)
        if f < 2:
            w.panel(mid, z+tall+.22, 5.5, .73, IRON, .09)
            if m.detail:
                for u, width in ((-2.03, .98), (0, 2.4), (2.03, .98)):
                    w.panel(mid+u, z+tall+.36, width, .43, IRON_DARK, .115)
                w.box(mid, z+tall+.9, 5.5, .2, .1, IRON, .12)
                a = z+tall+.575
                m.quad(w.pt(mid-.3, a, .16), w.pt(mid, a-.24, .16),
                       w.pt(mid+.3, a, .16), w.pt(mid, a+.24, .16), IRON)
        if m.detail:
            for u in (-1.38, 1.38):
                w.box(mid+u, z, .16, .16, step, IRON, .1)


def order(m, w):
    for s in (.43, w.length-.43):
        w.box(s, ORDER, .86, .37, 14.35-ORDER, STONE, .185)
        w.box(s, ORDER, 1, .5, .4, TRIM, .25)
        w.box(s, 13.72, 1, .5, .63, TRIM, .25)
        if m.detail:
            for k in range(4):
                w.panel(s+(k-1.5)*.18, ORDER+.62, .07, 7.4, SHADE, .385)
            for u in (-.27, .27):
                w.box(s+u, 13.92, .22, .12, .28, STONE, .54)
    mid = w.length/2
    w.box(mid, SHOP, w.length, .55, ORDER-SHOP, TRIM, .27)
    w.box(mid, 14.35, w.length, .42, .55, STONE, .21)
    w.box(mid, 14.9, w.length, .85, ATTIC+.1-14.9, TRIM, .42)
    if m.detail:
        w.box(mid, 14.7, w.length, .6, .2, SHADE, .3)


def attic(m, w):
    """Four equal sashes between fluted blocks below a small cornice."""
    mid = w.length/2
    for s in (.43, w.length-.43):
        w.box(s, ATTIC, .86, .3, CORNICE-ATTIC, STONE, .15)
        if m.detail:
            for k in range(3):
                w.panel(s+(k-1)*.22, ATTIC+.45, .09, 2.1, SHADE, .315)
    w.panel(mid, ATTIC+.25, 5.4, 2.1, IRON_DARK, .03)
    for k in range(4):
        paint = ROOMS.get((3, k), BLIND if k != 2 else PANE)
        sash(m, w, mid+(k-1.5)*1.34, ATTIC+.35, 1.18, 1.9, paint)
    w.box(mid, ATTIC+2.4, 5.5, .28, CORNICE-ATTIC-2.4, STONE, .14)
    w.box(mid, CORNICE, w.length, .62, .32, TRIM, .31)


def shop(m):
    """Projecting dark glazed front with brass bars and a recessed side door."""
    x0, y0 = WEST-.62, SOUTH+1.45
    ring = [(x0, y0), (FACE, y0), (FACE, NORTH-.05), (x0, NORTH-.05)]
    m.prism(ring, -.8, SHOP-.12, BLACK, cap=IRON_DARK)
    f = m.wall(ring[3], ring[0])
    side = m.wall(ring[0], ring[1])
    n = f.length
    # Two separate displays stay lit after hours. The high panels stay dark.
    f.panel(1.35, .85, 2.15, 2.1, warm("6d6a60"), .04)
    f.panel(3.55, .85, 1.85, 2.1, PANE, .04)
    f.panel(5.1, .12, .95, 2.55, warm("5e5d56"), .04)
    for z, h in ((.42, .12), (3.1, .1), (3.55, .08), (4.95, .16)):
        f.panel(n/2, z, n, h, BRASS, .08)
        side.panel(side.length/2, z, side.length, h, BRASS, .08)
    for s in (.08, 2.52, 4.54, n-.08):
        f.panel(s, .1, .13, SHOP-.3, BRASS, .1)
    if m.detail:
        f.panel(n/2, 4.35, n, .06, BRASS, .08)
        for s in (.62, n-.62):
            f.panel(s, 4.41, .06, .54, BRASS, .1)
        f.panel(5.1, 2.67, .95, .08, BRASS, .1)
        f.panel(5.42, 1, .05, .5, BRASS, .12)
    # The office entrance sits behind the shop line, beside the hotel.
    w = m.wall((FACE, y0), (FACE, SOUTH))
    w.panel(w.length/2, 0, w.length, SHOP, STONE, .04)
    w.panel(.72, .1, 1, 2.6, PANE, .08)
    w.box(w.length/2, 3.05, w.length, .75, .16, BRASS, .37)
    if m.detail:
        w.panel(.72, 2.7, 1.12, .1, BRASS, .1)
        w.panel(.72, .1, .06, 2.6, BRASS, .11)


def crown(m):
    """Metal slope between stone cheeks. Its crest is the surveyed height."""
    z = CORNICE+.32
    foot, top, back = -14.25, -13.45, -13.15
    for y0, y1, lift, paint, cap in ((SOUTH, SOUTH+.3, 0, STONE, TRIM),
                                    (NORTH-.3, NORTH, 0, STONE, TRIM),
                                    (SOUTH+.3, NORTH-.3, -.14, standing_seam("50565d"), SHADE)):
        up = CREST+lift
        m.quad((foot-lift, y1, z), (foot-lift, y0, z), (top-lift, y0, up), (top-lift, y1, up), paint)
        m.quad((top-lift, y0, up), (back, y0, up), (back, y1, up), (top-lift, y1, up), cap)
        m.quad((back, y0, DECK), (back, y1, DECK), (back, y1, up), (back, y0, up), SHADE)
        if not lift:
            m.quad((foot, y0, z), (back, y0, z), (back, y0, up), (top, y0, up), paint)
            m.quad((back, y1, z), (foot, y1, z), (top, y1, up), (back, y1, up), paint)


def rooftop(m):
    length = EAST+13.15
    mid = (EAST-13.15)/2
    for y in (SOUTH+.13, NORTH-.13):
        m.box(mid, y, DECK, length, .26, .55, SHADE, top=TRIM, bottom=False)
    m.box(EAST-.13, (SOUTH+NORTH)/2, DECK, .26, NORTH-SOUTH-.52, .55, SHADE,
          top=TRIM, bottom=False)
    # Stair bulkhead toward the northeast, then hatch, condensers and duct.
    m.box(9.6, 1.45, DECK, 4.3, 2.9, 2.55, metal("b5b6b1"), top="c5c4bd", bottom=False)
    m.box(-6.8, -.9, DECK, 2.5, 1.8, .5, metal("8d9496"), top=glass("64747c"), bottom=False)
    for x, y, a, b, h in ((-9.8, 1.5, 1.3, 1.1, 1.05), (.8, -1.9, 1.7, 1.2, 1.15),
                          (3.4, -1.9, 1.7, 1.2, 1.15)):
        m.box(x, y, DECK+.2, a, b, h, DUCT, top="c4c8c7", bottom=False)
        if m.detail:
            m.column(x, y, DECK+.2+h, .42, .08, IRON_DARK, 10)
    if m.detail:
        m.box(4, .55, DECK+.25, 6.9, .45, .4, DUCT)
        m.box(.8, -.7, DECK+.25, .45, 2.1, .4, DUCT)
        m.column(-2.6, 2.2, DECK, .13, .9, DUCT, 7)
        m.column(12.7, -2.3, DECK, .13, .9, DUCT, 7)
        w = m.wall((7.45, 2.9), (7.45, 0))
        w.panel(2.1, DECK+.1, .85, 2, IRON_DARK, .03)
        for y in (SOUTH+.3, NORTH-.3):
            for k in range(1, 4):
                m.box(-13.15+k*length/4, y, DECK, .1, .1, .5, TRIM, bottom=False)


def build(m):
    plan = [(FACE, SOUTH), (EAST, SOUTH), (EAST, NORTH), (FACE, NORTH)]
    m.prism(plan, -1, DECK, STONE, cap=ROOF)
    front = m.wall(plan[3], plan[0])
    shop(m)
    bays(m, front)
    order(m, front)
    attic(m, front)
    crown(m)
    rooftop(m)
