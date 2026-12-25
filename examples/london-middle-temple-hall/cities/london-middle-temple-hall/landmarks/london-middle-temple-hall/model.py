"""Middle Temple Hall, London. The hall of 1562-73, its entrance tower and low ranges.

Local X runs along the ridge towards Middle Temple Lane, Y towards Fountain
Court. The hall is 101 by 40 feet inside, in seven bays. Heights are estimates.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, brick, circle, glass, metal, rectangle,
                 shingle, standing_seam, warm)

PLACE = dict(
    name="Middle Temple Hall",
    at=[-0.11147, 51.5124],
    angle=18.16,
    group="attraction",
    view=[2, -4, 8, 19.3, 58, 38],
    detail=60,
    replace=[[[-18.4, -9.8], [-9.6, -9.8], [-9.6, -20], [8.8, -20], [8.8, -6.8], [22.3, -6.8],
              [22.3, 9.5], [18.4, 9.5], [18.4, 10.8], [-18.4, 10.8]]],
    lot=dict(ground=[[-19, -10.9], [-11.8, -10.9], [-11.8, -21.2], [9.4, -21.2], [9.4, -7.4],
                     [22.6, -7.4], [22.6, 9.8], [19.6, 9.8], [19.6, 14.6], [11.4, 14.6],
                     [11.4, 11.6], [-19, 11.6]], surface="plaza"),
)

BRICK = brick("75503f")
RED = brick("a05a42")
BUFF = brick("8b745c")
STONE = ashlar("ddd3bd")
WORN = ashlar("c3b9a4")
TILE = shingle("a05c47")
LEAD = metal("777f83")
SLATE = shingle("5f676b")
COPPER = standing_seam("7fa893")
OAK = metal("33322f")
GILT = brass("dfb04a")
PANE = glass("3d4a52")
LAMP = warm("4d5250")

WEST, EAST = -14.7, 17.9
SOUTH, NORTH = -6.6, 7.6
MID = .5
EAVE, RIDGE = 10.2, 18.3
BAYS = [-11.6 + 4.4 * i for i in range(7)]
PIERS = [-5, -.6, 3.8, 8.2]


def block(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def battlements(m, w, z, n, tint, h=.75, a=0, b=None):
    """Alternating stone-capped merlons, the same count at both levels."""
    b = w.length if b is None else b
    pitch = (b - a) / (n - .45)
    for i in range(n):
        s = a + pitch * (i + .275)
        w.box(s, z, pitch * .55, .36, h, tint, -.2, top=STONE)
        if m.detail:
            w.box(s, z + h, pitch * .55 + .12, .48, .1, STONE, -.2)


def quoins(m, w, z, top, ends=(0, 1)):
    for end in ends:
        def put(width, at, h):
            w.panel(width / 2 if end == 0 else w.length - width / 2, at, width, h, STONE, .035)
        if not m.detail:
            put(.45, z, top - z)
            continue
        i = 0
        while z + (i + 1) * .5 <= top:
            put(.36 if i % 2 else .68, z + i * .5, .5)
            i += 1


def casement(m, w, s, z, width, h, lights, transoms=1, lit=False, out=.04):
    """Stone-framed mullioned window with pointed heads in the close view."""
    w.panel(s, z - .18, width + .4, h + .36, STONE, out)
    w.panel(s, z, width, h, LAMP if lit else PANE, out + .05)
    for i in range(1, transoms + 1):
        if m.detail or i == 1:
            w.panel(s, z + h * i / (transoms + 1) - .05, width, .1, STONE, out + .09)
    for i in range(1, lights):
        if m.detail or i == lights // 2:
            w.panel(s - width / 2 + width * i / lights, z, .1, h, STONE, out + .09)
    if m.detail:
        step = width / lights
        for i in range(lights):
            a = s - width / 2 + step * i
            for c, d in ((a, a + step * .5), (a + step, a + step * .5)):
                p = [w.pt(c, z + h - .34, out + .09), w.pt(d, z + h, out + .09), w.pt(c, z + h, out + .09)]
                m.tri(*(p if c < d else [p[0], p[2], p[1]]), STONE)
        w.box(s, z - .3, width + .55, .3, .13, STONE)


def arched(m, w, s, z, width, h, lights, tint, transom=True):
    n = 10 if m.detail else 6
    w.arch(s, z - .16, width + .44, h + .38, STONE, .04, n)
    w.arch(s, z, width, h, tint, .09, n)
    if transom:
        w.panel(s, z + h * .42, width, .1, STONE, .13)
    for i in range(1, lights):
        d = -width / 2 + width * i / lights
        top = h - width / 2 + (width * width / 4 - d * d) ** .5
        if m.detail or i == lights // 2:
            w.panel(s + d, z, .1, top - .02, STONE, .13)


def buttress(m, w, s, width, top, depth=1.25, toothed=True):
    """Three weathered stages with brick panels set between the stone quoins."""
    k = top / 9.8
    d = depth
    line = [(d, 0), (d, 3.7*k), (d*.72, 4.4*k), (d*.72, 6.7*k), (d*.45, 7.4*k), (d*.45, 9.2*k), (0, top)]
    for (a, z0), (b, z1) in zip(line, line[1:]):
        slope = a != b
        m.quad(w.pt(s-width/2, z0, a), w.pt(s+width/2, z0, a), w.pt(s+width/2, z1, b), w.pt(s-width/2, z1, b),
               WORN if slope else STONE)
        m.quad(w.pt(s+width/2, z0, a), w.pt(s+width/2, z0, 0), w.pt(s+width/2, z1, 0), w.pt(s+width/2, z1, b), STONE)
        m.quad(w.pt(s-width/2, z0, 0), w.pt(s-width/2, z0, a), w.pt(s-width/2, z1, b), w.pt(s-width/2, z1, 0), STONE)
        if m.detail and toothed and not slope:
            n = max(1, round((z1-z0)/.95))
            for i in range(n):
                w.panel(s, z0+(i+.25)*(z1-z0)/n, width*.55, .48, BRICK, a+.03)


def pinnacle(m, x, y, z, base, top, width):
    """A square stone shaft tapering to a small finial."""
    a = 0
    m.box(x, y, z, width, width, base - z, STONE, bottom=False)
    if m.detail:
        m.box(x, y, base, width * 1.18, width * 1.18, .16, WORN, bottom=False)
    m.prism(rectangle(x, y, width * .84, width * .84, a), base + (.16 if m.detail else 0), top - .35, STONE,
            roof=rectangle(x, y, width * .24, width * .24, a))
    m.box(x, y, top - .35, width * .42, width * .42, .35, WORN)


def gable(m, x, side, tint, z=0):
    """End wall rising above the roof, with a stone coping."""
    base, peak = EAVE + .55, RIDGE + .6
    inner = x - side * .55
    out = [(x, SOUTH, z), (x, NORTH, z), (x, NORTH, base), (x, MID, peak), (x, SOUTH, base)]
    for i, j in ((1, 2), (2, 3), (3, 4)):
        p = [out[0], out[i], out[j]]
        m.tri(*(p if side > 0 else p[::-1]), tint)
    back = [(inner, SOUTH, base), (inner, NORTH, base), (inner, MID, peak)]
    m.tri(*(back[::-1] if side > 0 else back), tint)
    lo, hi = min(x, inner), max(x, inner)
    for a, za, b, zb in ((SOUTH, base, MID, peak), (MID, peak, NORTH, base)):
        m.quad((lo, a, za), (hi, a, za), (hi, b, zb), (lo, b, zb), STONE)
        m.beam((x, a, za), (x, b, zb), .16, STONE, 4)


def hall(m):
    n, s = m.wall((EAST, NORTH), (WEST, NORTH)), m.wall((WEST, SOUTH), (EAST, SOUTH))
    top = 10.65
    for w in (n, s):
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, top), w.pt(0, top), BRICK)
        m.quad(w.pt(w.length, 0+9.9, -.4), w.pt(0, 9.9, -.4), w.pt(0, top, -.4), w.pt(w.length, top, -.4), BRICK)
        m.quad(w.pt(0, top), w.pt(w.length, top), w.pt(w.length, top, -.4), w.pt(0, top, -.4), STONE)
        w.panel(w.length/2, 9.72, w.length, .2, STONE, .06)
    battlements(m, n, top, 14, BRICK, a=5.7, b=27.1)
    battlements(m, s, top, 15, BRICK, a=5.7, b=32)
    for i in range(1, 6):
        for w, at, lit in ((n, EAST - BAYS[i], i in (2, 5)), (s, BAYS[i] - WEST, i in (1, 4))):
            casement(m, w, at, 4.7 if w is n else 6.95, 2.65, 4.5 if w is n else 2.25, 4, 1, lit)
        # Paired basement lights towards Fountain Court.
        casement(m, n, EAST - BAYS[i], .55, 1.7, .75, 2, 0)
    for x in PIERS:
        buttress(m, n, EAST - x, .85, 9.6)
        s.box(x - WEST, 6.4, .8, .7, 3.1, STONE)
    # Tiled roof in two unbroken slopes behind the parapets.
    a, b = WEST + .5, EAST - .5
    m.quad((a, SOUTH + .4, EAVE), (b, SOUTH + .4, EAVE), (b, MID, RIDGE), (a, MID, RIDGE), TILE)
    m.quad((b, NORTH - .4, EAVE), (a, NORTH - .4, EAVE), (a, MID, RIDGE), (b, MID, RIDGE), TILE)
    m.beam((a, MID, RIDGE), (b, MID, RIDGE), .13, shingle("b26c54"), 4)
    west(m)
    east(m)


def west(m):
    gable(m, WEST, -1, BRICK)
    w = m.wall((WEST, NORTH), (WEST, SOUTH))
    c = NORTH - MID
    w.box(c, 9.35, w.length + .1, .3, 1.45, STONE)
    arched(m, w, c, 10.35, 3.3, 3.5, 6, LAMP)
    # Foliated roundel, drawn as a plain eight-lobed frame.
    k = 16 if m.detail else 8
    for r, tint, out in ((.92, STONE, .05), (.55, WORN, .09)):
        for i in range(k):
            m.tri(w.pt(c, 15.6, out), w.pt(c+r*cos(tau*i/k), 15.6+r*sin(tau*i/k), out),
                  w.pt(c+r*cos(tau*(i+1)/k), 15.6+r*sin(tau*(i+1)/k), out), tint)
    for d, high, peak in ((-6.55, 10.9, 16.3), (-2.35, 13.4, 19.4), (2.35, 13.4, 19.4), (6.55, 10.9, 16.3)):
        buttress(m, w, c + d, .95, 10.2, 1.9)
        x, y = w.xy(c + d, .4)
        pinnacle(m, x, y, 9.0, high, peak, .92)


def east(m):
    gable(m, EAST, 1, RED)
    w = m.wall((EAST, SOUTH), (EAST, NORTH))
    c = MID - SOUTH
    arched(m, w, c, 8.3, 3.4, 4.0, 6, LAMP)
    w.panel(c, 14.0, 2.4, .5, STONE, .05)      # restored panel, left blank
    w.panel(c, 14.5, 1.0, .8, STONE, .05)


def oriel(m, y0, y1, north):
    """The two tall square bays at the high table end."""
    ring = block(-14.45, y0, -9.25, y1)
    m.prism(ring, 0, 11.0, BRICK, cap=LEAD)
    for i, w in enumerate(m.walls(ring)):
        if i == (0 if north else 2):
            continue
        front = i == (2 if north else 0)
        quoins(m, w, .4, 10.4)
        w.box(w.length/2, 10.42, w.length + .16, .22, .18, STONE)
        battlements(m, w, 11.0, 4 if front else 3, BRICK, .8)
        w.panel(w.length/2, 0, w.length, .55, STONE, .05)
        if front:
            casement(m, w, w.length/2, 4.2, 3.4, 5.6, 5, 3, True)
        elif i == 1:
            casement(m, w, w.length/2, 5.6, 1.1, 4.0, 2, 3)
    if not north:
        w = m.walls(ring)[0]
        casement(m, w, w.length/2, .75, 2.4, 1.7, 3, 0)


def lantern(m):
    x, y = -4.2, MID
    m.prism(rectangle(x, y, 3.7, 3.7), 16.3, 17.7, COPPER, roof=rectangle(x, y, 3.0, 3.0))
    low = rectangle(x, y, 2.9, 2.9)
    m.prism(low, 17.7, 20.1, OAK)
    for i, w in enumerate(m.walls(low)):
        for s in (.78, 2.12):
            w.arch(s, 18.35, .85, 1.45, LAMP if i % 2 else PANE, .05, 6 if m.detail else 3)
    m.box(x, y, 20.1, 3.45, 3.45, .22, COPPER)
    m.prism(rectangle(x, y, 3.3, 3.3), 20.32, 20.75, COPPER, roof=rectangle(x, y, 2.4, 2.4))
    drum = circle(x, y, 1.16, 8, pi/8)
    m.prism(drum, 20.7, 23.2, OAK)
    for i, w in enumerate(m.walls(drum)):
        w.arch(w.length/2, 21.05, .5, 1.75, LAMP if i % 3 == 0 else PANE, .04, 6 if m.detail else 3)
    m.prism(circle(x, y, 1.32, 8, pi/8), 23.05, 23.3, OAK, bottom=True)
    for px, py in circle(x, y, 1.26, 8, pi/8):
        m.column(px, py, 23.3, .1, .8, GILT, 5 if m.detail else 3, .03)
        if m.detail:
            m.beam((px, py, 20.7), (px, py, 23.1), .1, OAK, 5)
    m.dome(x, y, 23.3, 1.02, 1.05, COPPER, 16 if m.detail else 8, 5 if m.detail else 3)
    m.beam((x, y, 24.3), (x, y, 26.0), .05, GILT, 5 if m.detail else 3)
    m.box(x + .1, y, 25.35, 1.0, .06, .13, GILT)
    m.box(x + .4, y, 25.48, .4, .06, .3, GILT)


def tower(m):
    x0, y0, x1, y1 = 12.6, 5.0, 18.4, 10.6
    ring = block(x0, y0, x1, y1)
    m.prism(ring, 0, 15.6, RED, cap=LEAD)
    walls = m.walls(ring)
    for i, w in enumerate(walls):
        c = w.length / 2
        for z in (5.55, 9.35, 13.2, 15.45):
            w.box(c, z, w.length + .1, .28, .2, WORN)
        battlements(m, w, 15.6, 4, RED, .95, .5, 5.1 if i % 2 else 5.3)
        if i == 2:
            continue
        s = 3.9 if i == 1 else 1.7 if i == 3 else c
        casement(m, w, s, 10.6 if i != 0 else 13.9, 1.1, 1.7 if i else 1.1, 2, 0)
    w = walls[2]
    c = w.length / 2
    m.box(15.5, y1 - .1, 0, 5.9, .5, 1.5, STONE)
    n = 10 if m.detail else 6
    # Depressed arch reads as nested stone orders.
    w.arch(c, .7, 3.15, 4.45, STONE, .2, n)
    w.arch(c, .7, 2.55, 4.0, WORN, .25, n)
    w.arch(c, .7, 2.15, 3.7, "2b2927", .3, n)
    if m.detail:
        for i in range(7):
            w.panel(c - .9 + .3 * i, .75, .05, 2.7, GILT if i == 3 else OAK, .34)
        for z in (1.9, 3.1):
            w.panel(c, z, 2.1, .06, OAK, .35)
    casement(m, w, c, 6.45, 1.55, 2.35, 2, 1, True)
    # Square clock: gilt border, marks and hands, no numerals.
    w.panel(c, 10.45, 2.05, 2.05, GILT, .06)
    w.panel(c, 10.57, 1.81, 1.81, "20262b", .1)
    def dial(a, r, out=.13):
        return w.pt(c + r * sin(a), 11.475 + r * cos(a), out)
    for i in range(12 if m.detail else 0):
        m.beam(dial(tau*i/12, .62), dial(tau*i/12, .8), .035, GILT, 4)
    for a, r in ((tau*10.15/12, .42), (tau*9/60, .68)):
        m.beam(dial(a, -.1, .16), dial(a, r, .16), .05, GILT, 4 if m.detail else 3)
    for x in (x0 + .25, x1 - .25):
        for y, z in ((y1 - .2, 0), (y0 + .25, 9.8)):
            m.column(x, y, z, .74, 17.2 - z, RED, 8, phase=pi/8, cap=False)
            m.column(x, y, 17.2, .88, .2, WORN, 8, phase=pi/8)
            m.column(x, y, 17.4, .72, .85, WORN, 8, .14, phase=pi/8)
            m.column(x, y, 18.25, .16, .55, WORN, 5)
            for k in (5.5, 9.3, 13.15, 15.4) if z == 0 else (13.15, 15.4):
                if m.detail or k == 9.3:
                    m.column(x, y, k, .84, .25, WORN, 8, phase=pi/8)
        m.column(x, y1 - .2, 0, .98, 1.7, STONE, 8, phase=pi/8)
    m.beam((15.5, 7.8, 15.6), (15.5, 7.8, 22.0), .06, "e7e5de", 5 if m.detail else 3)
    for i in range(4):
        m.column(15.5, y1, 0, 3.55 - .42 * i, .17 * (i + 1), WORN, 24 if m.detail else 10)
    for x in (12.1, 18.55) if m.detail else ():
        m.box(x, y1 + .35, 3.2, .3, .3, .65, warm("f0d49a"))
    m.light(15.5, y1 + 1, 3.6, 5.5, "ffc987")


def south_range(m):
    """Two-storey range over the garden: four bays with pinnacled buttresses."""
    x0, x1, y = -9.2, 8.4, -19.4
    ring = block(x0, y, x1, SOUTH)
    m.prism(ring, 0, 7.0, BUFF, cap=LEAD)
    roof = block(x0 + .7, y + .7, x1 - .7, SOUTH - .7)
    m.sides(roof, 6.95, [(-5.2, -13.0), (4.4, -13.0), (4.4, -12.8), (-5.2, -12.8)], 8.5, SLATE)
    m.cap([(-5.2, -13.0), (4.4, -13.0), (4.4, -12.8), (-5.2, -12.8)], 8.5, SLATE)
    f, e, _, w = m.walls(ring)
    for face, count in ((f, 13), (e, 9), (w, 9)):
        battlements(m, face, 7.0, count, BUFF, .65)
        face.box(face.length/2, 6.55, face.length + .1, .24, .18, STONE)
        face.box(face.length/2, 3.25, face.length + .1, .22, .16, STONE)
        face.panel(face.length/2, 0, face.length, .5, STONE, .04)
    for i in range(4):
        s = 2.2 + 4.4 * i
        casement(m, f, s, .75, 2.05, 2.1, 3, 0, i == 2)
        casement(m, f, s, 3.85, 2.15, 2.35, 3, 1, i in (0, 1))
    for i in range(5):
        s = .42 + (f.length - .84) * i / 4
        buttress(m, f, s, .78, 7.0, .85)
        x, yy = f.xy(s, .1)
        pinnacle(m, x, yy, 6.6, 8.0, 9.7, .66)
    for i in range(2):
        casement(m, e, 3.4 + 5.6 * i, 3.85, 1.7, 2.3, 2, 1, i == 1)
    # Canted stone oriel towards the lawn.
    c = -16.2
    a = [(x0, c + 1.6), (x0 - .95, c + .8), (x0 - .95, c - .8), (x0, c - 1.6)]
    m.prism(a, 3.1, 7.4, STONE, cap=LEAD)
    m.prism([(x0, c + .3), (x0 - .1, c + .2), (x0 - .1, c - .2), (x0, c - .3)], 1.9, 3.1, WORN, cap=False, roof=a)
    for i, p in enumerate(m.walls(a)[:3]):
        casement(m, p, p.length/2, 3.95, p.length - .45, 2.3, 2, 1, i == 1, .02)
    casement(m, w, 3.6, 3.85, 1.5, 2.3, 2, 1)
    casement(m, w, w.length - 3.2, .75, 1.6, 2.0, 2, 0)


def lane_range(m):
    """Plain two-storey rooms between the east gable and the lane."""
    back, front = block(EAST, -6.4, 22.2, 4.6), block(18.3, 4.6, 21.8, 9.4)
    for ring, h in ((back, 7.2), (front, 5.5)):
        m.prism(ring, 0, h, BUFF, cap=LEAD)
        for i, w in enumerate(m.walls(ring)):
            if i == 3:
                continue
            w.box(w.length/2, h - .3, w.length + .14, .34, .42, WORN)
            w.box(w.length/2, 3.15, w.length + .08, .22, .16, STONE)
            if i:
                quoins(m, w, .3, h - .4)
    w = m.walls(back)[1]
    for i in range(4):
        s = 1.6 + 2.6 * i
        casement(m, w, s, .9, 1.2, 1.9, 2, 1, i == 2)
        casement(m, w, s, 4.0, 1.4, 1.6, 3, 0, i == 0)
    f = m.walls(front)
    casement(m, f[2], 1.75, 1.2, 1.1, .95, 2, 0)
    f[2].panel(1.75, 2.45, 1.6, .85, STONE, .05)
    casement(m, f[1], 2.4, .9, 1.3, 1.95, 2, 1, True)


def build(m):
    hall(m)
    oriel(m, NORTH - .1, 10.2, True)
    oriel(m, -9.5, SOUTH + .1, False)
    lantern(m)
    tower(m)
    south_range(m)
    lane_range(m)
