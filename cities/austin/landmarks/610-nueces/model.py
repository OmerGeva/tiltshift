"""610 to 616 Nueces Street · Austin, Texas. Three attached premises at West Seventh."""
from math import cos, pi, sin
from art import brick, glass, masonry, metal, pavers, rectangle, standing_seam, warm, window

PLACE = {'name': '610–616 Nueces Street',
 'at': [-97.7484461, 30.2703715],
 'angle': -17.1,
 'group': 'building',
 'view': [1, -1, 3.5, 19.45, 56, -52],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [-1, -8, 12.5]}

BASE = -2.2


def pitched(m, x0, x1, y0, y1, za, zb, thick, top, under):
    """Slab between two level eaves. The first height belongs to y0."""
    a, b, c, d = (x0, y0, za), (x1, y0, za), (x1, y1, zb), (x0, y1, zb)
    low = [(x, y, z-thick) for x, y, z in (a, b, c, d)]
    m.quad(a, b, c, d, top)
    m.quad(*low[::-1], under)
    up = [a, b, c, d]
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], up[j], up[i], under)


def vault(m, y0, y1, skin, lining, rim):
    """Corrugated barrel canopy, open at both ends."""
    n = 12
    def arc(r, h):
        return [(8.95+r*cos(pi*i/n), 5.9+h*sin(pi*i/n)) for i in range(n+1)]
    outer, inner = arc(3.52, 3.4), arc(3.39, 3.27)
    for i in range(n):
        (x, z), (u, w) = outer[i:i+2]
        (a, c), (b, d) = inner[i:i+2]
        m.quad((x, y0, z), (x, y1, z), (u, y1, w), (u, y0, w), skin)
        m.quad((b, y0, d), (b, y1, d), (a, y1, c), (a, y0, c), lining)
        m.quad((a, y0, c), (x, y0, z), (u, y0, w), (b, y0, d), rim)
        m.quad((x, y1, z), (a, y1, c), (b, y1, d), (u, y1, w), rim)
        if m.detail:
            for k in range(1, 9):
                y = y0+(y1-y0)*k/9
                m.quad((x, y-.05, z+.05), (x, y+.05, z+.05), (u, y+.05, w+.05), (u, y-.05, w+.05), rim)


def bar(m):
    """610: block ground floor, open upper deck and a single-pitch roof."""
    block, timber = masonry("8d8b84"), "765039"
    steel, roof = metal("3b3d3e"), standing_seam("b7bbbc")
    dark, amber = glass("30383b"), warm("c98a4a")
    m.prism(rectangle(-4.4, -9.85, 19, 15.9), BASE, 4.2, block, cap="8b7056")
    # The enclosed upper core lies along the restaurant wall.
    m.box(-4.4, -2.75, 4.2, 19, 2.1, 3.15, timber, top=False, bottom=False)
    m.box(-4.4, -2.75, 7.35, 19.3, 2.5, .2, metal("9da2a3"))
    m.box(-13.78, -10.8, 4.2, .24, 14, 4.1, timber, bottom=False)
    pitched(m, -14.1, 5.4, -18.55, -3.95, 10.84, 8.4, .24, roof, "8d6845")
    # Portal posts and rafters stay visible from the street at either scale.
    for x in (-13.3, -8.9, -4.4, .1, 4.8):
        for y in (-17.45, -12.4, -5.2):
            top = 8.4+(-3.95-y)*.1671-.24
            if m.detail or y == -17.45 or x == 4.8:
                m.box(x, y, 4.2, .2, .2, top-4.2, steel, top=False, bottom=False)
    if m.detail:
        for i in range(12):
            x = -13.4+i*1.65
            pitched(m, x-.07, x+.07, -18.35, -4.05, 10.56, 8.17, .2, timber, timber)
        for i in range(1, 11):
            y = -18.4+i*1.46
            z = 8.4+(-3.95-y)*.1671
            m.quad((-14, y-.03, z+.045), (5.3, y-.03, z+.045), (5.3, y+.03, z+.035), (-14, y+.03, z+.035), metal("a5aaab"))
    south, east = m.wall((-13.9, -17.8), (5.1, -17.8)), m.wall((5.1, -17.8), (5.1, -3.8))
    for w in (south, east):
        w.box(w.length/2, 3.95, w.length+.1, .22, .35, steel, .09)
        w.box(w.length/2, 5.25, w.length, .1, .09, steel, -.05)
        w.box(w.length/2, 4.42, w.length, .06, .7, metal("65696a"), -.05)
        if m.detail:
            for i in range(round(w.length/1.5)+1):
                w.box(min(w.length, i*1.5), 4.2, .07, .09, 1.1, steel, -.05)
    # Door surround on the forecourt, with a few irregular openings on the alley.
    east.box(6.2, BASE, 3.6, .36, 5.3, brick("a5673d"), .18)
    east.panel(6.2, -.5, 2.25, 2.7, amber, .39)
    for s in (2.5, 9.9):
        east.panel(s, .25, 1.75, 1.8, dark, .06)
    for i, s in enumerate((2.1, 5.3, 8.6, 13.3, 16.5)):
        south.panel(s, .75, 1.55, 1.35, amber if i == 3 else dark, .06)
        if m.detail:
            south.panel(s, .62, 1.78, .13, "b4aea0", .09)
    if m.detail:
        for s in (5.05, 6.2, 7.35):
            east.panel(s, -.5, .1, 2.7, steel, .43)
        m.box(-9, -5, 4.2, 6.8, .8, 1.08, "8f6841", top="b99160")
        for x in (-11, -6.5, -2, 2.4):
            for y in (-15, -10.8):
                m.box(x, y, 4.93, 1.4, .8, .09, "a87c4d")
                m.box(x, y, 4.2, .13, .13, .73, steel, bottom=False)
    for x in (-10.6, -4.2, 2.2):
        for y in (-15.2, -9):
            m.light(x, y, 6.15, 2.05, "ffb365", True)


def forecourt(m):
    """Stone garden wall, plain steel gateway and an open stair to the deck."""
    stone, steel = "ad9270", metal("4b3b32")
    m.box(8.75, -13.35, BASE, 7.2, 8.7, BASE*-1-.5, "9d9589", top=pavers("b1a797"), bottom=False)
    for y, d in ((-16, 2.7), (-10.35, 2.5)):
        m.box(12.05, y, BASE, .55, d, 2.65, stone, top="c4ad8b", bottom=False)
        m.box(11.35, y, -.5, .8, d-.2, .5, "6f6e4c", bottom=False)
    for y in (-14.55, -11.7):
        m.box(11.9, y, -.5, .24, .24, 3.7, steel, bottom=False)
    pts = [(-14.85+3.45*i/6, 2.95+.75*sin(pi*i/6)) for i in range(7)]
    for (a, z), (b, w) in zip(pts, pts[1:]):
        for x, s in ((12.03, 1), (11.77, -1)):
            face = [(x, a, z), (x, b, w), (x, b, w+.6), (x, a, z+.6)]
            m.quad(*face[::s], metal("a14d32"))
        m.quad((11.77, a, z+.6), (12.03, a, z+.6), (12.03, b, w+.6), (11.77, b, w+.6), steel)
        m.quad((11.77, b, w), (12.03, b, w), (12.03, a, z), (11.77, a, z), steel)
    n = 14 if m.detail else 5
    for i in range(n):
        z = -.5+4.7*(i+1)/n
        m.box(10.9-3.6*(i+.5)/n, -17.1, z-.18, 3.6/n+.05, 1.15, .18, steel)
    m.box(6.2, -17.1, 4.02, 2.2, 1.3, .18, steel)
    for y in (-17.72, -16.48):
        m.beam((10.9, y, .6), (7.3, y, 5.25), .045, steel, 4)
        m.beam((7.3, y, 5.25), (5.15, y, 5.25), .045, steel, 4)
    m.box(7.2, -17.55, -.5, .15, .15, 4.6, steel, bottom=False)
    m.light(9, -13, 2.8, 5.2, "ffad61", True)


def shop(m):
    """612: narrow lean-to shop against the taller bar."""
    side = "b8aa94"
    x0, x1, y0, y1 = 5.12, 12.55, -8.9, 1.7
    a, b = 4.12, 3.12
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    tops = [a, b, b, a]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], BASE), (*ring[j], BASE), (*ring[j], tops[j]), (*ring[i], tops[i]), side)
    m.quad(*[(*p, z) for p, z in zip(ring, tops)], standing_seam("a9adad"))
    front = m.wall((x1, y0), (x1, y1))
    front.box(front.length/2, 2.65, front.length+.1, .9, .16, metal("6d706b"), .45)
    for i in range(5):
        s = 1.15+i*2.08
        door = i == 2
        front.panel(s, -.35 if door else .3, 1.6, 2.7 if door else 2.05,
                    window("a98153") if i == 3 else glass("394a4b"), .06)
        if m.detail:
            front.panel(s, 1.85, 1.6, .08, "d6cbb5", .09)
            front.box(s+1.04, -.4, .16, .16, 3, "8c7356", .06)
    if m.detail:
        m.box(9, -5.3, 3.6, 1.15, 1, .85, metal("a0a5a4"), bottom=False)
        m.column(7.2, -.8, 3.7, .16, .95, metal("b8bbb9"), 8)


def ranch(m):
    """616: pale stucco restaurant with a tall corrugated patio vault."""
    cream, green = "ddd3b9", "4d7758"
    steel, rust = metal("555b5b"), metal("7f5038")
    body = [(-5.55, -1.7), (5.1, -1.7), (5.1, 18.35), (-5.55, 18.35)]
    m.prism(body, BASE, 5.2, cream, cap="b9b6ab")
    south, east, north, west = m.walls(body)
    for w in (east, north, west):
        w.box(w.length/2, 5.2, w.length, .26, .35, cream, -.13)
    m.box(-6.25, 14.5, BASE, 1.45, 4.3, 3.75-BASE, "c2b69e", bottom=False)
    m.box(-1.45, 9.4, 5.2, .75, 7.2, .6, metal("a7abaa"), bottom=False)
    m.box(2, 1.2, 5.2, 1.7, 1.5, .5, metal("989e9d"), bottom=False)
    if m.detail:
        for x, y in ((-3.6, 4), (2.6, 14.8)):
            m.column(x, y, 5.2, .2, .55, metal("b9bdbc"), 8)
    vault(m, 3.05, 14.35, standing_seam("bcc3c5"), "d8d3c3", metal("909899"))
    # Raised patio, slender supports and the green service bar behind.
    m.box(8.95, 9.3, BASE, 7.45, 12.9, 1-BASE, "97907f", top=pavers("a69c91"), bottom=False)
    for y in (3.4, 7, 10.6, 14):
        for x in (5.62, 12.28):
            m.box(x, y, 1, .15, .15, 4.95, steel, top=False, bottom=False)
    m.beam((12.3, 3.05, 5.9), (12.3, 14.35, 5.9), .1, steel, 4)
    m.beam((5.6, 3.05, 5.9), (5.6, 14.35, 5.9), .1, steel, 4)
    east.box(10.3, 3.65, 7.4, .85, .2, green, .42)
    east.panel(10.3, 2, 5.2, 1.6, warm("bd8848"), .07)
    east.box(10.3, 1, 5.8, .5, 1, green, .25)
    for s in (5.65, 14.6):
        east.panel(s, 1.03, 1.15, 2.35, glass("38484a"), .07)
    north.box(north.length/2, 3.75, 9.4, .9, .18, green, .45)
    for i in range(4):
        north.panel(1.5+i*2.55, 1.65, 1.65, 1.95,
                    window("ba8851") if i == 1 else glass("3b4d4c"), .07)
        if m.detail:
            north.panel(1.5+i*2.55, 1.5, 1.95, .14, green, .1)
    # Low planter edge beside both sidewalks.
    m.box(12.42, 9.3, BASE, .35, 12.9, 1.85-BASE, rust, bottom=False)
    m.box(9.7, 17.05, BASE, 5.75, 2.5, 1.95-BASE, rust, top="8f9875", bottom=False)
    if m.detail:
        for i in range(6):
            x, y = 7.5+i*.9, 16.6+(i*7) % 4*.3
            for k in range(6):
                t = pi*k/3+i
                m.beam((x, y, 1.95), (x+.42*cos(t), y+.42*sin(t), 2.55+(k % 2)*.2), .055, "71846a", 3, .01)
        for x in (7.4, 10.4):
            for y in (5.1, 8.5, 12):
                m.box(x, y, 1.7, 1.1, 1.1, .08, "9b7650")
                m.box(x, y, 1, .12, .12, .7, steel, bottom=False)
    for y in (5.3, 8.7, 12.1):
        m.light(8.95, y, 5.3, 2.9, "ffc37d", True)


def build(m):
    bar(m)
    forecourt(m)
    shop(m)
    ranch(m)
