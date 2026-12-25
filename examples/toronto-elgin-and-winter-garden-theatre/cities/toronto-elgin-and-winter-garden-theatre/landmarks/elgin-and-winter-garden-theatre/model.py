"""Elgin and Winter Garden Theatre, Yonge Street to Victoria Street, Toronto.

Local -Y faces Yonge Street, +Y faces Victoria Street and +X points south
along the block. The plan follows the City's building shapes. Heights are
estimates built up from the published stage grid heights and storey counts.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, ceramic, glass, lit, metal, warm

# Survey plan, in metres.
WEST, EAST = 8.23, 19.53                    # north and south party walls of the lobby wing
FRONT, SEG2, SEG3, SEG4, HALL = -49.52, -46.4, -37.2, -28.2, 1.8
VICTORIA = 30.46
AUDITORIUM = [(-7.21, HALL), (EAST, HALL), (EAST, 15.95), (20.15, 15.95), (20.15, VICTORIA), (-7.21, VICTORIA)]
STAGE = [(-15.09, 5.7), (-7.21, 5.7), (-7.21, VICTORIA), (-15.09, VICTORIA)]
LINK = [(-15.09, HALL), (-7.21, HALL), (-7.21, 5.7), (-15.09, 5.7)]
BACK = [(-25.2, 4.83), (-25.13, 4.14), (-24.55, 2.95), (-23.52, 2.12), (-22.2, HALL), (-15.09, HALL),
        (-15.09, VICTORIA), (-25.2, VICTORIA)]
REAR = [(-41.05, 8.9), (-40.67, 7.45), (-40.03, 6.47), (-39.01, 5.58), (-37.75, 5.01), (-36.47, 4.83),
        (-25.2, 4.83), (-25.2, VICTORIA), (-41.05, VICTORIA)]
OUTLINE = [(WEST, FRONT), (EAST, FRONT), (EAST, 15.95), (20.15, 15.95), (20.15, VICTORIA), (-41.05, VICTORIA),
           (-41.05, 8.9), (-40.03, 6.47), (-37.75, 5.01), (-25.2, 4.83), (-24.55, 2.95), (-22.2, HALL), (WEST, HALL)]
CANOPY = [(WEST, -52.5), (EAST, -52.5), (EAST, FRONT-.05), (WEST, FRONT-.05)]   # hangs over the sidewalk
GROUND = [(WEST-.4, -52.8), (EAST+.4, -52.8), (EAST+.4, 15.5), (20.6, 15.5), (20.6, VICTORIA+1),
          (-41.5, VICTORIA+1), (-41.5, 8.5), (-40.5, 6), (-38.2, 4.5), (-25.6, 4.3), (-25.0, 2.6),
          (-22.5, HALL-.5), (WEST-.4, HALL-.5)]

PLACE = dict(name="Elgin and Winter Garden Theatre", at=[-79.378836093, 43.653256106], angle=-73.1,
             group="attraction", view=[4, -14, 12, 18.65, 56, 84], detail=54,
             replace=[OUTLINE, CANOPY], lot=dict(ground=GROUND, surface="plaza"))

TERRACOTTA = ceramic("e9dfc6")
CREAM = ashlar("f3ead4")
SHADE = ashlar("c9bd9f")
FRAME = "8b4630"
GLASS = glass("33434c")
LAMP = warm("9a8a6c")
BULB = lit("ffd27a")
CLAD = "a6abaa"
SEAM = "8d9392"
BUFF = brick("bca172")
WORN = brick("a1885c")
COPING = "8c5645"
TAN = brick("cda766")
TANTRIM = "b89255"
ROOF = "c6c3b8"
MEMBRANE = "9a9990"
DUCT = "cfd1cd"
UNIT = metal("a9adab")
IRON = metal("33363a")
BRONZE = metal("37534a")
VERDIGRIS = metal("6f9c80")
DARK = "2b2927"


def block(m, x0, y0, x1, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def pipe(m, path, w, h, tint):
    """Square roof duct through [x, y, z] corners, one box per straight run."""
    for (x0, y0, z), (x1, y1, _) in zip(path, path[1:]):
        a, b = sorted((x0, x1)), sorted((y0, y1))
        block(m, a[0]-w/2, b[0]-w/2, a[1]+w/2, b[1]+w/2, z, z+h, tint)


def parapet(m, x0, y0, x1, y1, z, top, tint, cap=COPING):
    block(m, x0, y0, x1, y1, z, top, tint, cap)


def yonge_front(m):
    """Two-storey terracotta front with a deep open entry below."""
    f = m.wall((WEST, FRONT), (EAST, FRONT))
    mid = f.length/2
    m.box((WEST+EAST)/2, (FRONT+SEG2)/2, 5.3, EAST-WEST, SEG2-FRONT, 7.9, TERRACOTTA, top=MEMBRANE)
    for x in (WEST+.75, EAST-.75):
        m.box(x, (FRONT+SEG2)/2, 0, 1.5, SEG2-FRONT, 5.3, CREAM, top=False, bottom=False)
    for s in (.75, f.length-.75):
        f.box(s, 0, 1.62, .2, 1.15, SHADE, .1)
        if m.detail:
            m.column(*f.xy(s, .28), 1.15, .26, 3.85, CREAM, 10, cap=False)
    # Lobby doors at the back of the entry, and the little box office in front.
    back = m.wall((WEST+1.5, SEG2), (EAST-1.5, SEG2))
    back.panel(back.length/2, 0, back.length, 5.2, "5a2f25", .03)
    for i in range(5):
        s = back.length*(i+.5)/5
        back.panel(s, .35, 1.25, 2.3, LAMP if i in (1, 3) else GLASS, .07)
        back.panel(s, 3.15, 1.35, 1.1, warm("a37b52") if i in (0, 2, 4) else glass("5b6a55"), .07)
    m.column((WEST+EAST)/2, FRONT+.9, 0, 1.15, 2.35, CREAM, 8, phase=pi/8, cap=False)
    m.column((WEST+EAST)/2, FRONT+.9, 2.35, 1.35, .75, warm("9d5a44"), 8, upper=.25, phase=pi/8)

    # Three round-headed windows behind a balustrade.
    f.box(mid, 6.1, f.length, .34, .35, CREAM, .17)
    for i, s in enumerate((2.55, 5.65, 8.75)):
        f.arch(s, 7.35, 2.62, 4.3, CREAM, .05, 10 if m.detail else 6)
        f.arch(s, 7.35, 2.12, 4.02, FRAME, .11, 10 if m.detail else 6)
        pane = LAMP if i != 1 else GLASS
        for t in (-.62, 0, .62):
            f.panel(s+t, 7.6, .44, 2.25, pane, .16)
        if m.detail:
            f.arch(s, 10.05, 1.5, 1.02, pane, .16, 8)
            f.arch(s, 10.05, .72, .55, FRAME, .2, 6)
            f.box(s, 11.5, .34, .3, .5, CREAM, .15)
        f.box(s, 7.2, 2.5, .3, .14, CREAM, .2)
        f.panel(s, 6.45, 2.3, .75, SHADE, .05)
        if m.detail:
            for j in range(7):
                f.box(s-1.02+j*.34, 6.45, .15, .15, .75, CREAM, .22, top=False)
    for s in (1.12, 3.98, 4.22, 7.08, 7.32, 10.18):
        f.box(s, 6.45, .46 if m.detail else .4, .4, .9, CREAM, .2)
        if m.detail:
            m.column(*f.xy(s, .22), 7.35, .17, 2.3, CREAM, 8, .145, cap=False)
            f.box(s, 9.65, .44, .4, .26, CREAM, .2)
        else:
            f.panel(s, 7.35, .32, 2.5, CREAM, .22)
    for s in (.35, f.length-.35):
        f.box(s, 6.45, .62, .22, 5.35, CREAM, .11)
    for s in (4.1, 7.2):
        a, b = f.pt(s, 11.05, 0), f.pt(s, 11.05, .14)
        m.beam(a, b, .36, VERDIGRIS, 10 if m.detail else 6)
        if m.detail:
            c = f.pt(s, 11.05, .15)
            for k in range(10):
                p, q = (f.pt(s+.34*cos(tau*n/10), 11.05+.34*sin(tau*n/10), .15) for n in (k, k+1))
                m.tri(c, p, q, VERDIGRIS)
    f.box(mid, 11.8, f.length, .34, .3, CREAM, .17)
    f.box(mid, 12.1, f.length+.1, .66, .26, SHADE, .33, top=CREAM)
    f.box(mid, 13.2, f.length, .5, .2, CREAM, -.2)
    if m.detail:
        for i in range(24):
            f.box(.35+i*(f.length-.7)/23, 11.92, .16, .2, .18, SHADE, .42, top=False)

    # Bronze canopy. Bulbs, no lettering.
    y0, y1 = -52.5, FRONT
    m.box((WEST+EAST)/2, (y0+y1)/2, 5.35, EAST-WEST+.3, y1-y0, .6, BRONZE)
    c = m.wall((WEST-.15, y0), (EAST+.15, y0))
    c.box(c.length/2, 5.95, c.length, .12, .2, VERDIGRIS, -.08)
    for i in range(7 if m.detail else 4):
        n = 7 if m.detail else 4
        c.box(c.length*(i+.5)/n, 6.1, .7, .14, .32, VERDIGRIS, -.08)
    n = 24 if m.detail else 12
    for i in range(n):
        c.panel(c.length*(i+.5)/n, 5.4, .17 if m.detail else .24, .17, BULB, .04)
    for wall in (m.wall((WEST-.15, y1), (WEST-.15, y0)), m.wall((EAST+.15, y0), (EAST+.15, y1))):
        k = 7 if m.detail else 3
        for i in range(k):
            wall.panel(wall.length*(i+.5)/k, 5.4, .17 if m.detail else .24, .17, BULB, .04)
    if m.detail:
        for i in range(14):
            for j in range(4):
                x, y = WEST+.4+i*.8, y0+.4+j*.7
                m.quad((x, y+.16, 5.33), (x+.16, y+.16, 5.33), (x+.16, y, 5.33), (x, y, 5.33), BULB)
    for x in (WEST+.8, 13.88, EAST-.8):
        m.wire((x, y0+.25, 5.95), (x, FRONT, 11.6), .035, IRON)
    for x in (10.8, 16.9):
        m.light(x, -51.4, 4.7, 6.5, "ffcf85")

    # Blank banners on the two outer piers.
    for x in (WEST+.35, EAST-.35):
        m.box(x, FRONT-.85, 7.9, .06, 1.1, 3.9, "8f323b")
        if m.detail:
            for z in (7.85, 11.85):
                m.beam((x, FRONT, z), (x, FRONT-1.5, z), .045, IRON, 4)


SIGN = [(0, -2.75), (.55, -2.5), (.8, -2.1), (1.45, -2.1), (1.55, -1.55), (2.1, -1.45), (2.1, 1.45),
        (1.55, 1.55), (1.45, 2.1), (.8, 2.1), (.55, 2.5), (0, 2.75), (-.55, 2.5), (-.8, 2.1), (-1.45, 2.1),
        (-1.55, 1.55), (-2.1, 1.45), (-2.1, -1.45), (-1.55, -1.55), (-1.45, -2.1), (-.8, -2.1), (-.55, -2.5)]


def hanging_sign(m):
    """Two blank shaped faces in a V, held off the metal wall behind."""
    z, tip = 17.5, (13.88, -52.4)
    for a, b in (((10.55, -49.75), tip), (tip, (17.21, -49.75))):
        w = m.wall(a, b)
        s = w.length/2
        for k, out, tint in ((1, 0, BULB), (.86, .07, "2c3230")):
            for (p, q), (u, v) in zip(SIGN, SIGN[1:]+SIGN[:1]):
                m.tri(w.pt(s, z, out), w.pt(s+p*k, z+q*k, out), w.pt(s+u*k, z+v*k, out), tint)
        for (p, q), (u, v) in zip(SIGN, SIGN[1:]+SIGN[:1]):
            m.tri(w.pt(s, z, -.06), w.pt(s+u, z+v, -.06), w.pt(s+p, z+q, -.06), IRON)
    for h in (15.9, 19.1):
        m.beam((13.88, SEG2, h), (13.88, -52, h), .12, IRON, 4)
        m.beam((12.0, -50.2, h), (15.76, -50.2, h), .09, IRON, 4)
    for x in (9.2, 18.6):
        m.wire((x, SEG2, 21), (13.88, -51.8, 19.6), .05, IRON)
    m.light(13.88, -52.4, 17.5, 5.5, "ffc968")


def lobby_wing(m):
    """Metal-clad lobby wing. It climbs in three steps toward the theatres."""
    steps = [(SEG2, SEG3, 21.4), (SEG3, SEG4, 23.8), (SEG4, HALL, 26.2)]
    for i, (y0, y1, top) in enumerate(steps):
        roof = top-.8
        block(m, WEST, y0, EAST, y1, 0, roof, CLAD, MEMBRANE)
        for x in (WEST, EAST-.3):
            block(m, x, y0, x+.3, y1, roof, top, CLAD)
        block(m, WEST+.3, y0, EAST-.3, y0+.3, roof, top, CLAD)
    f = m.wall((WEST, SEG2), (EAST, SEG2))
    f.panel(f.length/2+.6, 13.75, 7.6, 1.35, GLASS, .05)
    f.panel(f.length/2-1.95, 13.8, 2.3, 1.25, LAMP, .08)
    if m.detail:
        for i in range(4):
            f.panel(f.length/2+.6-3.8+i*2.53, 13.75, .12, 1.35, SEAM, .1)
        for i in range(1, 8):
            f.panel(f.length*i/8, 15.4, .06, 5.9, SEAM, .03)
        for x, a, b in ((EAST, FRONT, HALL), (WEST, HALL, FRONT)):
            w = m.wall((x, a), (x, b))
            for i in range(1, 25):
                s = w.length*i/25
                y = a+(b-a)*i/25
                if y < SEG2+.4:
                    continue
                top = next(t for p, q, t in steps if y <= q)
                w.panel(s, 8, .07, top-8.1, SEAM, .03)
    # Roof plant between the parapets.
    roof = 25.4
    for y in (-24.6, -21.2):
        block(m, 10.2, y-1.2, 13, y+1.2, roof, roof+1.7, UNIT)
    block(m, 14.8, -25.5, 17.7, -21, roof, roof+1.5, UNIT)
    pipe(m, [(11, -19, roof), (11, -9, roof), (14.4, -9, roof), (14.4, -3, roof)], 1, 1, DUCT)
    pipe(m, [(17.2, -18, roof), (17.2, -.4, roof)], 1.1, 1.1, DUCT)
    block(m, 10, -5.5, 12.4, -2.6, roof, roof+1.6, UNIT)
    for y, r in ((-41.5, 20.6), (-32.6, 23)):
        block(m, 12.4, y-1, 15, y+1, r, r+1.2, UNIT)


def auditorium(m):
    """Both theatres stacked behind one buff brick wall."""
    roof = 30.2
    m.prism(AUDITORIUM, 0, roof, BUFF, cap=ROOF)
    # The south parapet steps down toward Yonge Street.
    n, y0 = 6, HALL
    cuts = [HALL, 6.5, 11.2, 15.95, 20.8, 25.6, VICTORIA]
    for i in range(n):
        x = EAST if cuts[i+1] < 16 else 20.15
        parapet(m, x-.45, cuts[i], x, cuts[i+1], roof, 30.75+i*.25, BUFF)
    parapet(m, EAST-.45, 15.95, 19.7, 16.4, roof, 31.5, BUFF)      # closes the jog in the wall
    parapet(m, -7.21, VICTORIA-.45, 19.7, VICTORIA, roof, 32, BUFF)
    parapet(m, -7.21, HALL, EAST-.45, HALL+.45, roof, 30.75, BUFF)
    # Low raised roof and the supply ducts that reach it from the wing.
    block(m, -.4, 13.2, 11, 19.4, roof, roof+1.3, ROOF, "d2cfc4")
    for x, y in ((8.6, 3.6), (10.3, 5.4)):
        pipe(m, [(x-2, 13, roof), (x-2, y, roof), (17-(5.4-y), y, roof)], 1.05, 1.1, DUCT)

    south = m.wall((20.15, 15.95), (20.15, VICTORIA))
    south.panel(7.0, 23.4, 13.2, 6.3, "cfc4a2", .05)       # old painted panel, left blank
    south.panel(1.2, 20.4, 1.1, 1.8, DARK, .05)
    west = m.wall((EAST, HALL), (EAST, 15.95))
    west.panel(10.6, 22.4, 1.9, 2, DARK, .05)
    for s, z in ((5.2, 14.5), (12.6, 11.2)):
        west.panel(s, z, .8, 1.5, GLASS, .05)

    v = m.wall((20.15, VICTORIA), (-7.21, VICTORIA))
    victoria_wall(m, v)


def victoria_wall(m, v):
    main, wide = 14.9, 17.4
    v.box(3.0, 0, 5.8, .36, 32, BUFF, .18, top=COPING)      # end pavilion
    v.panel(main, 10.6, wide, 18.2, WORN, .04)
    v.box(main, 10.1, wide+.2, .3, .32, "77664a", .15)
    v.box(main, 3.9, wide+.2, .24, .25, "77664a", .12)
    # Brick panels with round reliefs. Patterned masonry, no lettering.
    for i in range(4):
        s = 8.6+i*4.2
        v.panel(s, 4.6, 3.7, 4.9, WORN, .05)
        if m.detail:
            for z in (4.6, 9.3):
                v.box(s, z, 3.7, .12, .2, BUFF, .09)
            for t in (-1.75, 1.75):
                v.box(s+t, 4.8, .2, .12, 4.5, BUFF, .09, top=False)
            ring = [v.pt(s+1.05*cos(tau*k/14), 7.05+1.05*sin(tau*k/14), .12) for k in range(14)]
            for p, q in zip(ring, ring[1:]+ring[:1]):
                m.beam(p, q, .13, BUFF, 4)
    # Doors, stair windows and the group of three high in the end bay.
    for s, w in ((1.7, 1.7), (4.4, 2.2), (9.4, 1.3)):
        v.panel(s, 0, w, 2.9, DARK, .39 if s < 6 else .1)
        if m.detail:
            v.box(s, 2.95, w+.4, .2, .3, SHADE, .42 if s < 6 else .1)
    for i, (s, z, w, h) in enumerate(((3, 7.2, .75, 1.8), (6.9, 10.8, .7, 1.6), (8.4, 10.8, .85, 2.5), (10.2, 10.8, .85, 2.5),
                                      (3.3, 26.2, .7, 1.9), (4.2, 26.2, .7, 1.9), (5.1, 26.2, .7, 1.9))):
        v.panel(s, z, w, h, LAMP if i in (2, 5) else GLASS, .41 if s < 6 else .1)
    # Corbelled arcade under the coping.
    v.box(main+1.5, 30.95, 20.3, .26, .3, BUFF, .13)
    if m.detail:
        for i in range(27):
            v.box(6.5+i*.77, 29.9, .28, .22, 1.05, BUFF, .11, top=False)

    # Iron escapes. Two long galleries feed a stair in a dark recess.
    v.panel(25.55, 0, 3.4, 29.2, DARK, .05)
    gallery(m, v, main, 25.6, wide)
    gallery(m, v, main+1.2, 21.2, wide+2.4)
    v.box(main, 28.5, wide+.4, 1.7, .14, IRON, .85)
    for z in (23.4, 16.2, 10.9, 5.4):
        gallery(m, v, 25.45, z, 3.6)
    if m.detail:
        flights = (5.4, 10.9, 16.2, 21.2, 25.6)
        for k, (a, b) in enumerate(zip(flights, flights[1:])):
            s, t = (24.1, 26.9) if k % 2 else (26.9, 24.1)
            m.beam(v.pt(s, a, .55), v.pt(t, b, .55), .13, IRON, 4)
    for s in (2, 9, 16, 23):
        m.light(*v.xy(s, .7), 3.7, 3.4, "ffca86")


def gallery(m, v, s, z, w):
    v.box(s, z, w, 1.4, .16, IRON, .75)
    v.box(s, z+1.1, w, .08, .09, IRON, 1.42)
    if not m.detail:
        v.panel(s, z+.5, w, .1, IRON, 1.42)
        return
    v.box(s, z+.55, w, .05, .06, IRON, 1.42)
    n = max(3, round(w/.62))
    for i in range(n+1):
        a = s-w/2+w*i/n
        m.wire(v.pt(a, z+.1, 1.42), v.pt(a, z+1.12, 1.42), .025, IRON)
    for a in (s-w/2, s+w/2):
        m.wire(v.pt(a, z+1.13, .05), v.pt(a, z+1.13, 1.42), .04, IRON)
    k = max(2, round(w/1.9))
    for i in range(k):
        a = s-w/2+w*(i+.5)/k
        m.wire(v.pt(a, z-1.35, .06), v.pt(a, z, 1.35), .05, IRON)


def stage_house(m):
    roof = 34.3
    m.prism(STAGE, 0, roof, BUFF, cap=ROOF)
    m.prism(LINK, 0, 22, BUFF, cap=MEMBRANE)
    x0, x1, y0, y1 = -15.09, -7.21, 5.7, VICTORIA
    for a, b, c, d in ((x0, y0, x0+.4, y1), (x1-.4, y0, x1, y1), (x0+.4, y0, x1-.4, y0+.4), (x0+.4, y1-.4, x1-.4, y1)):
        parapet(m, a, b, c, d, roof, 35.2, BUFF)
    # Copper-green smoke vent over the stage.
    cx, cy = -11.2, 13.2
    m.box(cx, cy, roof, 4.7, 8.4, .8, VERDIGRIS, top=False, bottom=False)
    base = [(cx-2.6, cy-4.45), (cx+2.6, cy-4.45), (cx+2.6, cy+4.45), (cx-2.6, cy+4.45)]
    ridge = [(cx-.06, cy-2.2), (cx+.06, cy-2.2), (cx+.06, cy+2.2), (cx-.06, cy+2.2)]
    m.prism(base, roof+.8, roof+2.3, VERDIGRIS, roof=ridge)
    m.column(-13, 21.6, roof, .14, 1, IRON, 6)              # satellite dish, tilted south
    m.beam((-13, 21.6, roof+1), (-12.65, 21.6, roof+1.4), .2, DUCT, 12, 1.1)
    m.beam((-12.65, 21.6, roof+1.4), (-12.66, 21.6, roof+1.39), 1.1, "b9bcb8", 12, .1)
    v = m.wall((x1, VICTORIA), (x0, VICTORIA))
    v.box(v.length/2, 30.9, v.length, .24, .3, BUFF, .12)
    v.panel(5.2, 0, 1.5, 2.6, DARK, .05)


def backstage(m):
    """Smooth tan eight-storey pavilion of dressing rooms and rehearsal halls."""
    m.prism(BACK, 0, 25.4, TAN, cap=MEMBRANE)
    m.prism(REAR, 0, 27.7, TAN, cap=ROOF)
    # Parapets hide the low roof from Victoria Street.
    parapet(m, -25.2, VICTORIA-.4, -19, VICTORIA, 25.4, 28.4, TAN, TANTRIM)
    parapet(m, -22.2, HALL, -15.09, HALL+.35, 25.4, 26.3, TAN, TANTRIM)
    parapet(m, -41.05, VICTORIA-.4, -25.2, VICTORIA, 27.7, 28.4, TAN, TANTRIM)
    parapet(m, -41.05, 8.9, -40.65, VICTORIA-.4, 27.7, 28.4, TAN, TANTRIM)
    for (a, b), (c, d) in zip(REAR[:6], REAR[1:7]):
        w = m.wall((a, b), (c, d))
        w.box(w.length/2, 27.7, w.length, .35, .7, TAN, -.175, TANTRIM)
    block(m, -19, 23.5, -15.09, VICTORIA, 25.4, 31, TAN, ROOF)       # stair head
    block(m, -29.3, 23.3, -25.2, VICTORIA-.4, 27.7, 29.6, TAN, ROOF)
    # Rooftop plant.
    block(m, -35.2, 13, -29.8, 20.2, 27.7, 28.2, COPING, MEMBRANE)
    for y in (15, 18):
        block(m, -34.3, y-1.25, -31, y+1.25, 28.2, 29.9, UNIT)
        if m.detail:
            m.column(-32.65, y, 29.9, .95, .22, IRON, 12)
    pipe(m, [(-24, 21, 25.4), (-18.5, 21, 25.4), (-18.5, 7, 25.4)], 1.1, 1.2, DUCT)
    pipe(m, [(-24, 17, 25.4), (-21, 17, 25.4), (-21, 5.6, 25.4)], 1.1, 1.2, DUCT)

    v = m.wall((-15.09, VICTORIA), (-41.05, VICTORIA))
    if m.detail:
        for f in range(1, 8):
            v.panel(v.length/2, f*3.5, v.length, .09, TANTRIM, .03)
        for i in range(1, 6):
            v.panel(v.length*i/6, 3.5, .08, 24.4, TANTRIM, .03)
    for i, (s, z) in enumerate(((22.7, 18), (22.7, 21.5), (22.7, 14.5))):
        v.panel(s, z, .8, 2, LAMP if i == 1 else GLASS, .06)
    v.panel(4.2, 0, 2, 2.8, DARK, .06)
    v.panel(4.2, .2, 1.5, 2.2, LAMP, .1)
    v.box(4.2, 3, 2.8, 1.1, .2, IRON, .55)
    for s in (11.5, 17):
        v.panel(s, 0, 4, 4.2, "6d6a63", .06)
        if m.detail:
            for z in (.9, 1.8, 2.7, 3.5):
                v.panel(s, z, 4, .06, "55534e", .1)
    m.light(*v.xy(4.2, .8), 2.7, 3.6, "ffd094")

    # Dressing rooms look onto the rear lane. A few are occupied.
    w = m.wall((-36.47, 4.83), (-25.2, 4.83))
    for f in range(1, 8):
        for i in range(4):
            on = (f*5+i*3) % 11 < 2
            if m.detail or on:
                w.panel(1.6+i*2.7, f*3.5+.9, 1.3, 1.5, LAMP if on else GLASS, .05)
        if not m.detail:
            w.panel(w.length/2, f*3.5+.9, 9.4, 1.5, GLASS, .03)


def build(m):
    yonge_front(m)
    hanging_sign(m)
    lobby_wing(m)
    auditorium(m)
    stage_house(m)
    backstage(m)
