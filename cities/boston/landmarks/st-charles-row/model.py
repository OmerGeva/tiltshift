"""Six attached brick bowfronts on a short South End street.

Local X runs south along the row and Y runs from the street to the yards.
The two southern houses are a storey taller and reach farther back.
"""
from math import acos, cos, pi, sin
from art import ashlar, brick, circle, glass, metal, rectangle, shingle, warm

PLACE = dict(name="1–11 St. Charles Street", at=[-71.0718497, 42.3471836], angle=-69.987,
             group="building", order=140, detail=74, view=[-1, -3, 7, 19.85, 50, 46],
             anchor=[-1, 0, 17.2],
             replace=[[(-16.5, -6.5), (14.8, -6.5), (14.8, 8.8), (4.7, 8.8), (4.7, 5.7), (-16.5, 5.7)]])

FRONT, FLOOR = -6.52, 2.4
RED, REAR, STUCCO = brick("ad705c"), brick("a87460"), "b5a793"
SLATE, ROOF, COPING = shingle("596168"), "7f8689", "d3d2ca"
IRON, STONE, ZINC = metal("30363a"), ashlar("9a8a7c"), "737d80"
DARK, LIT = glass("38464f"), warm("766052")
CHARCOAL, CREAM, BUFF = "4b4e51", "ded8ca", "bdac93"

# number, north and south party lines, bow centre and half width, door, eave,
# roof, rear wall, trim, door color
HOUSES = [
    (11, -16.50, -10.72, -12.30, 1.45, -15.12, 10.8, 13.35, 5.72, CHARCOAL, "a8693c"),
    (9, -10.72, -5.40, -6.95, 1.45, -9.60, 10.8, 13.35, 5.72, CREAM, "4b3a35"),
    (7, -5.40, -.55, -2.12, 1.42, -4.50, 10.8, 13.35, 5.72, CREAM, "3d5f7d"),
    (5, -.55, 4.70, 3.08, 1.45, .55, 10.8, 13.35, 5.72, BUFF, "5d3c2d"),
    (3, 4.70, 9.68, 6.22, 1.32, 8.62, 13.1, 15.60, 8.87, BUFF, "35453f"),
    (1, 9.68, 14.82, 12.45, 1.36, 10.58, 13.1, 15.60, 8.87, CHARCOAL, "3a3f45"),
]


def occupied(number, floor, bay):
    return (number*7 + floor*5 + bay*3 + number*floor) % 9 < 2


def profile(x0, x1, c, half, out=0., deep=1.1):
    """The street line of one house. The bow has three window facets and
    four narrow brick returns."""
    r = (half*half + deep*deep)/(2*deep)
    reach = acos((r-deep)/r)
    pier = reach*.14
    pane = (2*reach-4*pier)/3
    turns = [-reach]
    for step in (pier, pane, pier, pane, pier, pane, pier):
        turns.append(turns[-1]+step)
    y = FRONT-deep+r
    return ([(x0, FRONT-out)] + [(c+(r+out)*sin(t), y-(r+out)*cos(t)) for t in turns] +
            [(x1, FRONT-out)])


def ledge(m, house, z, h, out, tint):
    """A continuous molding that follows the wall and the bow."""
    _, x0, x1, c, half = house[:5]
    inner, outer = profile(x0, x1, c, half), profile(x0, x1, c, half, out)
    for a, b, p, q in zip(inner, inner[1:], outer, outer[1:]):
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
        m.quad((*p, z+h), (*q, z+h), (*b, z+h), (*a, z+h), tint)
        if m.detail:
            m.quad((*a, z), (*b, z), (*q, z), (*p, z), tint)
    m.quad((*inner[0], z), (*outer[0], z), (*outer[0], z+h), (*inner[0], z+h), tint)
    m.quad((*outer[-1], z), (*inner[-1], z), (*inner[-1], z+h), (*outer[-1], z+h), tint)


def sash(w, s, z, width, h, trim, on, stone=True):
    m = w.model
    if m.detail:
        w.panel(s, z-.07, width+.17, h+.14, IRON, .035)
        w.panel(s, z, width, h, LIT if on else DARK, .06)
        w.panel(s, z+h*.49, width, .065, IRON, .085)
        if stone:
            w.box(s, z-.2, width+.3, .22, .15, trim, .06)
            w.box(s, z+h+.06, width+.3, .16, .24, trim, .04)
    else:
        w.panel(s, z, width, h, LIT if on else DARK, .06)


def chimney(m, x, y, z, top, w=.55, d=.9):
    m.box(x, y, z, w, d, top-z, RED, bottom=False)
    m.box(x, y, top, w+.18, d+.18, .16, STONE)
    if m.detail:
        for k in (-.22, .22):
            m.column(x, y+k, top+.16, .11, .28, "a9644c", 8)


def stoop(m, x, trim):
    """Ten risers between sloping brownstone cheek walls."""
    n, tread = 10, .235
    start = FRONT-.3
    foot = start-n*tread
    if m.detail:
        for i in range(n):
            z, y = FLOOR*(i+1)/n, foot+tread*i
            m.quad((x-.68, y, z-FLOOR/n), (x+.68, y, z-FLOOR/n), (x+.68, y, z), (x-.68, y, z), STONE)
            m.quad((x-.68, y, z), (x+.68, y, z), (x+.68, y+tread, z), (x-.68, y+tread, z), STONE)
        m.quad((x-.68, start, FLOOR), (x+.68, start, FLOOR), (x+.68, FRONT, FLOOR), (x-.68, FRONT, FLOOR), STONE)
    else:
        m.quad((x-.68, foot, .1), (x+.68, foot, .1), (x+.68, FRONT, FLOOR), (x-.68, FRONT, FLOOR), STONE)
    for side in (-1, 1):
        a, b = sorted((x+side*.68, x+side*.93))
        shape = [(foot-.12, -1.2), (foot-.12, .42), (start, FLOOR+.26), (FRONT, FLOOR+.26), (FRONT, -1.2)]
        for u, flip in ((a, False), (b, True)):
            p = [(u, y, z) for y, z in shape]
            for i in (1, 2, 3):
                m.tri(p[0], *((p[i+1], p[i]) if flip else (p[i], p[i+1])), STONE) if not flip else \
                    m.tri(p[0], p[i+1], p[i], STONE)
        for (y, z), (v, t) in zip(shape, shape[1:4]):
            m.quad((a, y, z), (b, y, z), (b, v, t), (a, v, t), STONE)
        if m.detail:
            u = x+side*.8
            low, high = (u, foot, .47+.88), (u, FRONT-.12, FLOOR+1.18)
            m.beam(low, high, .035, IRON, 4)
            for t in (0, .5, 1):
                p = [i+(j-i)*t for i, j in zip(low, high)]
                m.beam((p[0], p[1], p[2]-.98), tuple(p), .027, IRON, 4)


def entrance(m, house, w):
    number, x0, door, trim, tint = house[0], house[1], house[5], house[9], house[10]
    s = door-x0
    w.panel(s, FLOOR, 1.78, 3.3, trim, .05)
    w.panel(s, FLOOR+.08, 1.3, 2.35, tint, .09)
    fan = LIT if number in (11, 7, 1) else DARK
    if m.detail:
        w.arch(s, FLOOR+2.5, 1.3, .65, fan, .1, 6)
        w.panel(s, FLOOR+.08, .045, 2.35, IRON, .12)
        for side in (-1, 1):
            w.box(s+side*.78, FLOOR, .22, .24, 3.05, trim, .1)
            w.box(s+side*.78, FLOOR+2.75, .2, .62, .55, trim, .34)
            w.panel(s+side*.32, FLOOR+.95, .36, 1.2, DARK, .13)
            w.panel(s+side*.32, FLOOR+.25, .4, .45, trim if number == 11 else IRON, .13)
    else:
        w.panel(s, FLOOR+2.5, 1.2, .5, fan, .1)
    w.box(s, FLOOR+3.3, 2.05, .95, .2, trim, .47)
    w.box(s, FLOOR+3.5, 2.2, 1.08, .12, trim, .53)
    stoop(m, door, trim)


def bay(m, house):
    """A faceted dormer continues each bow through the slate mansard."""
    number, x0, x1, c, half, _, eave, roof, _, trim, _ = house
    a, b, y = half*.93, half*.5, FRONT-.98
    top = roof-.3
    ring = [(c-a, FRONT+.7), (c-a, FRONT-.12), (c-b, y), (c+b, y), (c+a, FRONT-.12), (c+a, FRONT+.7)]
    for i, (p, q) in enumerate(zip(ring, ring[1:])):
        w = m.wall(p, q)
        w.panel(w.length/2, eave, w.length, top-eave, trim, 0)
        if 0 < i < 4:
            sash(w, w.length/2, eave+.48, w.length*.66, 1.42, trim, occupied(number, 5, i), False)
    lip = [(c+(x-c)*1.13, y-.16 if y < FRONT else y) for x, y in ring]
    m.prism(lip, top, top+.13, trim, cap=False, bottom=True)
    m.cap(lip, top+.13, ROOF)


def terrace(m, house):
    number, x0, x1, c, half, door, eave, roof, rear, trim, _ = house
    line = profile(x0, x1, c, half)
    walls = [m.wall(a, b) for a, b in zip(line, line[1:])]
    for w in walls:
        w.panel(w.length/2, -1.5, w.length, eave+1.5, RED, 0)
    # Mansard slope, flat roof and rear wall. Neighbors share the party lines.
    m.quad((x0, FRONT, eave), (x1, FRONT, eave), (x1, FRONT+.72, roof), (x0, FRONT+.72, roof), SLATE)
    m.quad((x0, FRONT+.72, roof), (x1, FRONT+.72, roof), (x1, rear, roof), (x0, rear, roof), ROOF)
    back = m.wall((x1, rear), (x0, rear))
    back.panel(back.length/2, -1.5, back.length, roof+1.5, REAR, 0)

    tall = eave > 12
    # Window sill and height at each full storey.
    storeys = [(3.05, 2.25), (6.55, 2.15)] + ([(9.75, 1.95)] if tall else [])
    if not tall:
        storeys[1] = (6.75, 2.3)
    for i in (2, 4, 6):
        w = walls[i]
        sash(w, w.length/2, .55, .72, 1.25, trim, occupied(number, 0, i), False)
        for f, (z, h) in enumerate(storeys, 1):
            sash(w, w.length/2, z, w.length*.86, h, trim, occupied(number, f, i))
    # Nos. 5 to 11 have their doors on the north side of the bow.
    w = m.wall((x0, FRONT), (x1, FRONT))
    for f, (z, h) in enumerate(storeys[1:], 2):
        sash(w, door-x0, z, .96, h, trim, occupied(number, f, 1))
    entrance(m, house, w)

    ledge(m, house, FLOOR-.16, .28, .09, STONE)
    ledge(m, house, eave-.62, .34, .13, trim)
    ledge(m, house, eave-.2, .24, .38, trim)
    m.cap(line[1:-1], eave+.03, trim)  # Close the shoulder around the narrower dormer.
    if m.detail:
        ledge(m, house, 5.72, .26, .07, trim)
        if tall:
            ledge(m, house, 9.0, .24, .07, trim)
        for a, b in zip(line, line[1:]):
            w = m.wall(a, b)
            n = max(1, round(w.length/.42))
            for i in range(n):
                w.box(w.length*(i+.5)/n, eave-.3, .15, .3, .16, trim, .18)
        m.beam((x0, FRONT+.7, roof+.03), (x1, FRONT+.7, roof+.03), .085, trim, 4)
    bay(m, house)

    for f in range(5 if tall else 4):
        z = .5 if not f else FLOOR+.75+(f-1)*(3.0 if tall else 3.55)
        for i in (0, 1):
            sash(back, back.length*(.3+.4*i), z, 1.0, 1.65 if f else 1.5, STONE, occupied(number+2, f, i))


def gable(m, x, rear, eave, roof, parapet, tint, sign, z=-1.5):
    """An exposed end wall with its raised, pale coping."""
    ring = [(FRONT, z), (rear, z), (rear, parapet), (FRONT+.72, parapet), (FRONT-.02, eave)]
    p = [(x, y, t) for y, t in ring]
    for i in (1, 2, 3):
        a, b = p[i], p[i+1]
        m.tri(p[0], a, b, tint) if sign > 0 else m.tri(p[0], b, a, tint)
    inside = x-sign*.3
    m.box((x+inside)/2, (FRONT+.72+rear)/2, roof, .34, rear-FRONT-.72, parapet-roof+.03, tint, top=COPING, bottom=False)


def railing(m, path, z, h=1.02):
    m.rail([(x, y, z+h) for x, y in path], .045, "8a6748", 4)
    if m.detail:
        for a, b in zip(path, path[1:]):
            n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/1.5))
            for i in range(n+1):
                x, y = (u+(v-u)*i/n for u, v in zip(a, b))
                m.beam((x, y, z), (x, y, z+h), .035, IRON, 4)
            for k in (.25, .5, .75):
                m.wire((*a, z+h*k), (*b, z+h*k), .012, IRON)


def boards(m, x0, x1, y0, y1, z, top, tint, seam):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, bottom=False)
    if m.detail:
        for i in range(1, round((y1-y0)/.8)):
            y = y0+.8*i
            m.quad((x0, y-.02, top+.025), (x1, y-.02, top+.025), (x1, y+.02, top+.025), (x0, y+.02, top+.025), seam)


def skylight(m, x, y, z, w, d, h=.42):
    m.box(x, y, z, w, d, h, "d9dad4", bottom=False)
    m.quad(*[(*p, z+h+.03) for p in rectangle(x, y, w-.28, d-.28)], DARK)


def rooftop(m):
    low, high = 13.35, 15.6
    # No. 11's rear terrace, stair house and planters.
    boards(m, -15.0, -10.95, -1.6, 5.35, low, 13.72, "bea27f", "8f7658")
    railing(m, [(-15.0, -1.6), (-10.95, -1.6), (-10.95, 5.35), (-16.15, 5.35)], 13.72)
    ring = [(-2.9, low), (.55, low), (.55, 15.65), (-.65, 15.65)]
    for x, sign in ((-16.15, -1), (-15.05, 1)):
        p = [(x, y, z) for y, z in ring]
        for i in (1, 2):
            m.tri(p[0], p[i], p[i+1], ZINC) if sign > 0 else m.tri(p[0], p[i+1], p[i], ZINC)
    for (y, z), (v, t) in zip(ring[1:], ring[2:]+ring[:1]):
        m.quad((-15.05, y, z), (-16.15, y, z), (-16.15, v, t), (-15.05, v, t), ZINC)
    if m.detail:
        m.quad((-15.2, .59, 13.75), (-16.0, .59, 13.75), (-16.0, .59, 15.45), (-15.2, .59, 15.45), DARK)
        for x, y, w, d in ((-15.75, 3.1, .5, 3.2), (-12.7, 5.0, 2.8, .45)):
            m.box(x, y, 13.72, w, d, .5, "6d5b49", top="667f4d", bottom=False)
        m.box(-12.1, -.9, 13.72, 1.9, .65, .42, "c98458", bottom=False)
    # The gray deck and pale roof hatches on No. 9.
    boards(m, -10.6, -6.6, 0, 4.9, low, 13.62, "a09c93", "7f7c75")
    skylight(m, -9.9, .1, low, 1.0, .7, .5)
    m.box(-7.35, 1.15, low, 1.0, .9, .85, "e0e0da", bottom=False)
    m.box(-6.15, 2.65, low, .85, 1.0, 1.75, "e0e0da", bottom=False)
    skylight(m, -4.75, .2, low, .95, .75)
    skylight(m, .8, .25, low, 1.0, .8)
    m.box(1.75, .55, low, 1.15, .6, 1.1, "dcdcd6", bottom=False)
    # The hatch on No. 3 and the terrace on No. 1.
    skylight(m, 7.45, -1.45, high, 1.35, 1.6, .5)
    skylight(m, 6.65, 1.7, high, .8, .8, .5)
    boards(m, 10.15, 13.1, -5.0, 1.1, high, 16.02, "a87862", "815845")
    railing(m, [(10.15, 1.1), (13.1, 1.1), (13.1, -5.0), (10.15, -5.0)], 16.02, .95)
    skylight(m, 11.9, 1.9, high, .8, .8, .3)
    for x, y, z, top in ((-10.72, 4.55, low, 14.55), (-5.4, -4.4, low, 14.8), (-5.4, -2.6, low, 14.5),
                         (-.55, -3.9, low, 14.5), (-.55, 3.0, low, 14.5),
                         (4.98, -4.45, high, 16.7), (4.98, 5.9, high, 16.7),
                         (14.45, -3.7, high, 16.65), (14.45, 5.1, high, 16.45)):
        chimney(m, x, y, z, top)
    if m.detail:
        for x, y, z in ((-5.1, .6, low), (2.7, -2.9, low), (3.4, 3.2, low), (-2.7, 3.7, low),
                        (7.1, 4.3, high), (11.4, 5.3, high), (8.3, 6.7, high)):
            m.column(x, y, z, .07, .55, "c9ccca", 6)


def build(m):
    for house in HOUSES:
        terrace(m, house)
    gable(m, -16.5, 5.72, 10.8, 13.35, 13.68, STUCCO, -1)
    # Only the part above No. 5 is visible from the street.
    gable(m, 4.7, 8.87, 13.1, 15.6, 16.3, REAR, -1)
    gable(m, 14.82, 8.87, 13.1, 15.6, 15.95, RED, 1)
    m.box(9.68, 1.5, 15.6, .34, 14.4, .67, REAR, top=COPING, bottom=False)
    side = m.wall((14.82, FRONT), (14.82, 8.87))
    for f, z in enumerate((3.2, 6.5, 9.7, 12.75)):
        for i, s in enumerate((4.6, 11.4)):
            sash(side, s, z, .85, 1.65, STONE, occupied(4, f+i, 2*i))
    end = m.wall((-16.5, 5.72), (-16.5, FRONT))
    if m.detail:
        # Movement joints and the foundation in the stuccoed north wall.
        for z in (4.4, 8.5):
            end.panel(end.length/2, z, end.length, .06, "8f8372", .03)
        for s in (4.1, 8.4):
            end.panel(s, 1.1, .06, 11.6, "8f8372", .03)
    end.panel(end.length/2, -1.5, end.length, 2.5, "85827b", .05)
    rooftop(m)
