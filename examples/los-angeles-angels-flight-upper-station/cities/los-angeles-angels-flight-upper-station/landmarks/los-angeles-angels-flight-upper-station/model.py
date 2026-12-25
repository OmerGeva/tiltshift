"""Upper station house of the Angels Flight funicular, California Plaza, Los Angeles."""
from math import cos, pi, sin

from art import glass, lit, metal, shingle, warm


PLACE = dict(name="Angels Flight Upper Station", at=[-118.25059343, 34.05160876],
             group="attraction", angle=233.25, view=[-.1, 0, 2.7, 21.4, 60, 160],
             detail=54, replace=[[-4.85, -2.85, 4.7, 2.95]],
             lot=dict(ground=[-6, -4.35, 5.95, 4.15], surface="plaza"))

# The street side (negative Y) is the plaza front. The track leaves on positive Y.
ORANGE = "e8733a"
SHADE = "d0602e"
PALE = "f08c58"
BLACK = "2b2b2e"
GLASS = glass("46525a")
GLOW = warm("a08c6c")
BULB = lit("ffd79a")
ROOF = shingle("857f76")
DECK = "b4b2a8"
CREAM = "eadfbe"
IRON = metal("33363a")
POLE = metal("8d9092")

FRONT, REAR = -2.4, 2.4
COLUMNS = (-.6, 1.73, 4.1)
CORNICE = 4.24


def slab(m, x0, x1, y0, y1, z, h, tint, top=None, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=bottom)


def arch(m, wall, s, width, spring, rise, top, depth, tint, out=0, n=10):
    """Spandrel with a real opening: a face each way and the curved soffit."""
    def at(i, o):
        a = pi*(1-i/n)
        return wall.pt(s+width/2*cos(a), spring+rise*sin(a), o)

    def cap(i, o):
        return wall.pt(s-width/2*cos(pi*i/n), top, o)

    back = out-depth
    for i in range(n):
        m.quad(at(i, out), at(i+1, out), cap(i+1, out), cap(i, out), tint)
        m.quad(at(i+1, back), at(i, back), cap(i, back), cap(i+1, back), tint)
        m.quad(at(i+1, out), at(i, out), at(i, back), at(i+1, back), SHADE)


def opening(m, wall, s, z, w, h, pane, door=False):
    """Black surround, small pediment and margin lights."""
    wall.panel(s, z-(0 if door else .1), w+.32, h+(.12 if door else .22), BLACK, .05)
    if door:
        wall.panel(s, z+.12, w, h*.34, ORANGE, .08)
        z, h = z+h*.42, h*.55
    wall.panel(s, z, w, h, pane, .08)
    top = z+h+.11
    wall.box(s, top, w+.5, .2, .1, BLACK, .1)
    m.tri(wall.pt(s-w/2-.25, top+.1, .16), wall.pt(s+w/2+.25, top+.1, .16),
          wall.pt(s, top+.34, .16), BLACK)
    if m.detail:
        m.tri(wall.pt(s-w/4, top+.12, .18), wall.pt(s+w/4, top+.12, .18),
              wall.pt(s, top+.25, .18), ORANGE)
        for t in (-1, 1):
            wall.box(s+t*(w/2+.09), top-.34, .1, .16, .34, PALE, .1)
        for t in (-.27, .27):
            wall.panel(s+t*w, z+h*.5, .03, h*.5, SHADE, .1)
        for t in (.5, .82):
            wall.panel(s, z+h*t, w, .035, SHADE, .1)


def column(m, x, y):
    m.box(x, y, 0, .8, .8, .3, BLACK, bottom=False)
    n = 14 if m.detail else 8
    if m.detail:
        m.column(x, y, .3, .35, .12, ORANGE, n, .3)
    m.column(x, y, .3, .29, 2.72, ORANGE, n, .25, cap=False)
    m.box(x, y, 3.02, .66, .66, .1, ORANGE)
    m.box(x, y, 3.12, .82, .82, .13, BLACK)


def pier(m, x, y, side):
    """Parapet pier with stepped black caps, a dome and a plain pennant."""
    m.box(x, y, CORNICE, .8, .76, 1.36, ORANGE, bottom=False)
    m.box(x, y, 5.22, 1.05, 1.0, .12, BLACK)
    m.box(x, y, 5.49, .97, .92, .11, BLACK)
    if m.detail:
        m.box(x, y+side*.42, 4.46, .32, .12, .74, PALE)
        m.box(x, y+side*.45, 5.02, .38, .2, .17, PALE)
    m.dome(x, y, 5.6, .32, .34, PALE, 14 if m.detail else 6, 4 if m.detail else 2)
    m.wire((x, y, 5.92), (x, y, 7.3), .018, POLE)
    a, b, c = (x, y, 7.2), (x, y, 6.86), (x-.52, y+.1, 6.98)
    m.tri(a, b, c, CREAM)
    m.tri(a, c, b, CREAM)


def entablature(m, y, side):
    x0, x1 = -.98, 4.48
    inner, outer = y-side*.3, y+side*.36
    lo, hi = sorted((inner, outer))
    slab(m, x0, x1, lo, hi, 3.25, .74, ORANGE)
    lo, hi = sorted((inner, y+side*.9))
    slab(m, x0-.2, x1+.45, lo, hi, 3.99, .1, BLACK)
    lo, hi = sorted((inner, y+side*.94))
    slab(m, x0-.2, x1+.49, lo, hi, 4.09, CORNICE-4.09, BLACK)
    wall = m.wall((x0, outer), (x1, outer)) if side < 0 else m.wall((x1, outer), (x0, outer))
    if m.detail:
        wall.box(wall.length/2, 3.36, wall.length, .08, .05, SHADE, .04)
        for i in range(8):
            s = .5+i*(wall.length-1)/7
            ring = [wall.pt(s+.1*cos(2*pi*k/10), 3.68+.1*sin(2*pi*k/10), .05) for k in range(10)]
            for k in range(1, 9):
                m.tri(ring[0], ring[k], ring[k+1], BLACK)
        for i in range(9):
            s = .17+i*(wall.length-.34)/8
            wall.box(s, 3.42, .17, .06, .52, PALE, .03)
            wall.box(s, 3.9, .24, .4, .09, ORANGE, .2)


def balustrade(m, y, side, spans, count):
    for a, b in spans:
        slab(m, a, b, y-.08, y+.08, CORNICE, .7, ORANGE, bottom=False)
        slab(m, a, b, y-.14, y+.14, 4.94, .12, BLACK)
        if not m.detail:
            continue
        # Pierced rosettes, drawn as dark recesses crossed by the cast bars.
        wall = m.wall((a, y+side*.08), (b, y+side*.08)) if side < 0 else m.wall((b, y+side*.08), (a, y+side*.08))
        for i in range(count):
            s = wall.length*(i+.5)/count
            wall.panel(s, 4.41, .36, .36, "6d3320", .04)
            wall.panel(s, 4.41, .045, .36, PALE, .07)
            wall.panel(s, 4.567, .36, .045, PALE, .07)
            for t in (-1, 1):
                p = [wall.pt(s+t*u, 4.59+v, .07) for u, v in
                     ((-.17, -.14), (-.14, -.17), (.17, .14), (.14, .17))]
                m.quad(*(p if t > 0 else p[::-1]), PALE)


def house(m):
    west, east, front, back = -.86, 4.36, -2.2, 1.36
    # Enclosed operator's room. Its east side is recessed behind the loading porch.
    slab(m, west, east, front, back, 0, 3.99, ORANGE, bottom=False)
    walls = m.walls([(west, front), (east, front), (east, back), (west, back)])
    plaza, south, track, north = walls
    for wall in walls:
        wall.panel(wall.length/2, .02, wall.length, .24, BLACK, .07)

    bays = [(a+b)/2-west for a, b in zip(COLUMNS, COLUMNS[1:])]
    for s in bays:
        for t in (-1, 1):
            plaza.box(s+t*.99, 0, .27, .2, 3.25, ORANGE, .1)
        arch(m, plaza, s, 1.72, 2.3, .78, 3.25, .2, ORANGE, .2, 12 if m.detail else 6)
        if m.detail:
            plaza.box(s, 2.98, .2, .2, .29, BLACK, .24)
            for t in (-1, 1):
                plaza.box(s+t*.86, 2.24, .2, .12, .08, PALE, .22)
    opening(m, plaza, bays[0], 1.12, .66, 1.05, GLASS)
    opening(m, plaza, bays[1], .14, .66, 2.1, GLASS, door=True)
    if m.detail:
        plaza.box(bays[0], .86, 1.7, .08, .07, BLACK, .04)
        for i in range(1, 14):
            south.panel(south.length*i/14, .28, .035, 3.6, SHADE, .055)
        m.beam((east+.07, front+.35, .1), (east+.07, front+.35, 3.9), .045, SHADE, 5)

    # Four joined windows look down the track. The operator's bay stays lit.
    for i in range(4):
        opening(m, track, .75+i*1.24, 1.0, .74, 1.15, GLOW if i == 2 else GLASS)
    # The glazed door and window beneath the pavilion.
    opening(m, north, 1.0, .14, .74, 2.1, GLASS, door=True)
    opening(m, north, 2.15, 1.0, .74, 1.15, GLOW)

    for x in COLUMNS:
        column(m, x, FRONT)
    for x in (COLUMNS[0], COLUMNS[-1]):
        column(m, x, REAR)
    entablature(m, FRONT, -1)
    entablature(m, REAR, 1)
    # Porch ceiling and the shallow bulb-lined arch between the two rear columns.
    slab(m, west, east, back, REAR-.28, 3.6, .39, SHADE)
    porch = m.wall((COLUMNS[-1], REAR), (COLUMNS[0], REAR))
    mid, span = porch.length/2, porch.length-.56
    arch(m, porch, mid, span, 2.5, .62, 3.25, .26, ORANGE, .13, 14 if m.detail else 8)
    for i in range(12):
        a = pi*(i+.5)/12
        p = porch.pt(mid+(span/2-.05)*cos(a), 2.43+.62*sin(a), .16)
        if m.detail:
            m.box(*p, .075, .075, .075, BULB)
        elif i % 3 == 1:
            m.box(*p, .1, .1, .1, BULB)
    m.light(*porch.xy(mid, .1), 1.0, 2.5, "ffc98a")

    # Low gable with its ridge along the front.
    ridge, eave, rim = 4.87, 4.27, 2.12
    x0, x1 = -1.12, 4.62
    m.quad((x0, -rim, eave), (x1, -rim, eave), (x1, .12, ridge), (x0, .12, ridge), ROOF)
    m.quad((x1, rim, eave), (x0, rim, eave), (x0, .12, ridge), (x1, .12, ridge), ROOF)
    for x, out in ((x0, -1), (x1, 1)):
        inset = x-out*.1
        a, b, c = (inset, -rim, 3.95), (inset, rim, 3.95), (inset, .12, ridge-.04)
        e, f = (inset, -rim, eave-.03), (inset, rim, eave-.03)
        for tri in ((a, b, f), (a, f, c), (a, c, e)):
            m.tri(*(tri if out > 0 else tri[::-1]), ORANGE)
        for y in (-rim, rim):
            p = [(x, y, eave), (x, y, eave-.17), (x, .12, ridge-.17), (x, .12, ridge)]
            m.quad(*(p if (y < 0) == (out > 0) else p[::-1]), BLACK)
            m.quad(*(p[::-1] if (y < 0) == (out > 0) else p), BLACK)

    for x in COLUMNS:
        pier(m, x, FRONT+.06, -1)
    for x in (COLUMNS[0], COLUMNS[-1]):
        pier(m, x, REAR, 1)
    balustrade(m, FRONT+.03, -1, [(-.2, 1.33), (2.13, 3.7)], 3)
    balustrade(m, REAR, 1, [(-.2, 3.7)], 7)


def pavilion(m):
    x0, x1, y0, y1 = -4.8, -.9, -2.7, 2.9
    # Three parapet sides surround the flat deck. The house closes the fourth.
    t = .2
    for a, b, c, d in ((x0, x1, y0, y0+t), (x0, x1, y1-t, y1), (x0, x0+t, y0+t, y1-t)):
        slab(m, a, b, c, d, 2.48, 1.41, ORANGE)
    slab(m, x0+t, x1, y0+t, y1-t, 3.06, .25, SHADE, DECK)
    for z, h, r in ((2.76, .12, .14), (2.88, .14, .25)):
        slab(m, x0-r, x1-.12, y0-r, y0, z, h, BLACK)
        slab(m, x0-r, x1-.12, y1, y1+r, z, h, BLACK)
        slab(m, x0-r, x0, y0, y1, z, h, BLACK)
    for y in (y0+.33, y1-.33):
        m.box(x0+.33, y, 0, .64, .64, .16, BLACK, bottom=False)
        m.box(x0+.33, y, .16, .54, .54, 2.14, ORANGE)
        m.box(x0+.33, y, 2.3, .68, .68, .18, BLACK)
    # Blank sign board on the plaza side, with no lettering.
    sign = m.wall((x0, y0), (x1, y0))
    sign.panel(2.45, 3.3, 1.75, .29, BLACK, .04)
    sign.panel(2.45, 3.33, 1.69, .23, CREAM, .08)
    for y in (-1.1, 1.3):
        m.box(-2.95, y, 2.6, .26, .26, .1, BULB)
        if m.detail:
            m.column(-2.95, y, 2.68, .24, .14, BLACK, 8, .08)
            m.beam((-2.95, y, 2.8), (-2.95, y, 3.06), .02, BLACK, 4)
    m.light(-2.95, .1, .5, 2.7, "ffcf94")
    # Gate and rail across the track side.
    a, b = x0+.6, COLUMNS[0]-.4
    m.box((a+b)/2, y1-.33, 1.02, b-a, .06, .06, IRON)
    if m.detail:
        m.box((a+b)/2, y1-.33, .12, b-a, .05, .05, IRON)
        for i in range(17):
            m.box(a+(b-a)*(i+.5)/17, y1-.33, .17, .03, .03, .85, ORANGE, top=False, bottom=False)
        for x in (-2.7, -1.75):
            m.box(x, y1-.55, 0, .1, .5, 1.1, IRON, bottom=False)


def build(m):
    house(m)
    pavilion(m)
