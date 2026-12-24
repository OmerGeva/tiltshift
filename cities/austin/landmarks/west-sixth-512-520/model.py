"""Austin Wine Merchant and Little Woodrow's · 512-520 West Sixth Street, Austin."""
from math import cos, pi, sin
from art import brick, glass, metal, rectangle, standing_seam, window

PLACE = {'name': "Austin Wine Merchant & Little Woodrow's",
 'at': [-97.7479863, 30.2697473],
 'angle': -17.8,
 'group': 'building',
 'view': [-2, -4, 1.5, 20.1, 58, 4],
 'detail': 67,
 'anchor': [2, -6, 6.2],
 'replace': [[0, 0, 4, 4]]}

BASE = -1.3                       # below the lowest grade, at the rear lot
TAN = brick("c9a27c")
COPING = "e9e3d6"
MEMBRANE = "dcdad3"
BURGUNDY = "9c3a3f"
YELLOW = "e3bd59"
TIMBER = "70452f"
PLANK = "8c6446"
SLATE = standing_seam("8b959b")
CORRUGATED = standing_seam("a19e95")
SAIL = "2f7163"
DARK = metal("3b3835")
PANE = glass("3d4a50")


def slope(m, x0, x1, y0, y1, z0, z1, thick, top, edge):
    """Thin roof sheet running from height z0 at y0 to z1 at y1."""
    a, b, c, d = (x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)
    low = [(x, y, z-thick) for x, y, z in (a, b, c, d)]
    m.quad(a, b, c, d, top)
    m.quad(*low[::-1], edge)
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
        up = (a, b, c, d)
        m.quad(low[i], low[j], up[j], up[i], edge)


def unit(m, x, y, z, w, d, h):
    """Rooftop air handler. The box survives at both scales."""
    m.box(x, y, z, w, d, h, "b9bcb8", top="cfd0cb", bottom=False)
    if m.detail:
        m.column(x-w*.2, y, z+h, min(w, d)*.27, .1, DARK, 10)
        m.box(x, y-d/2-.02, z+.22, w*.72, .06, h*.5, "7f8583")


def barrel(m, wall, s, z, width, rise, depth, tint):
    """Half-round fabric canopy over the side door."""
    n = 10 if m.detail else 6
    p = [(s+width/2*cos(pi*i/n), z+rise*sin(pi*i/n)) for i in range(n+1)]
    for (a, h), (b, k) in zip(p, p[1:]):
        m.quad(wall.pt(a, h), wall.pt(a, h, depth), wall.pt(b, k, depth), wall.pt(b, k), tint)
        m.tri(wall.pt(s, z, depth), wall.pt(b, k, depth), wall.pt(a, h, depth), tint)


def gooseneck(m, wall, s, z):
    a, b, c = wall.pt(s, z), wall.pt(s, z+.35, .4), wall.pt(s, z+.08, .78)
    m.beam(a, b, .03, DARK, 4)
    m.beam(b, c, .03, DARK, 4)
    m.column(c[0], c[1], c[2]-.2, .19, .2, metal("48645e"), 8, upper=.06)


def shop(m):
    """Low tan-brick shop, white roof behind a slim coping."""
    x0, x1, y0, y1, roof, top = .75, 16.4, -10.9, 10.15, 4.15, 4.5
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, BASE, top, TAN, cap=False)
    t = .3
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.cap(inner, roof, MEMBRANE)
    m.cap(ring, top, COPING, holes=[inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, COPING)

    front, side, rear = m.wall(*ring[:2]), m.wall(*ring[1:3]), m.wall(*ring[2:4])
    L = front.length
    if m.detail:
        for w in (front, side, rear):
            w.box(w.length/2, top-.17, w.length+.06, .08, .13, COPING, .03)

    # Two dark glazed groups between brick piers. Few panes are occupied.
    for g, centre in enumerate((L*.265, L*.735)):
        width = L*.40
        front.panel(centre, .12, width, 2.78, DARK, .04)
        n = 5
        for i in range(n):
            s = centre+width*((i+.5)/n-.5)
            occupied = (g, i) in ((0, 1), (0, 3), (1, 2))
            front.panel(s, .22, width/n-.13, 2.05, window("6a5636") if occupied else PANE, .08)
            if m.detail:
                front.panel(s, 2.36, width/n-.13, .46, PANE, .08)
    # The long sloped awning, dropped valance and closed ends.
    a, b, z, drop, out = .15, L-.1, 3.62, .82, 1.45
    m.quad(front.pt(a, z-drop, out), front.pt(b, z-drop, out), front.pt(b, z, .05), front.pt(a, z, .05), BURGUNDY)
    m.quad(front.pt(a, z-drop-.24, out), front.pt(b, z-drop-.24, out), front.pt(b, z-drop, out), front.pt(a, z-drop, out), "87323a")
    m.quad(front.pt(b, z-drop, out), front.pt(a, z-drop, out), front.pt(a, z-drop, .05), front.pt(b, z-drop, .05), "6f2b32")
    m.tri(front.pt(a, z-drop, .05), front.pt(a, z-drop, out), front.pt(a, z, .05), BURGUNDY)
    m.tri(front.pt(b, z-drop, out), front.pt(b, z-drop, .05), front.pt(b, z, .05), BURGUNDY)

    # Unlettered boards, side entry and its rounded canopy.
    front.box(L*.55, 3.76, 4.6, .1, .46, "7a4143", .07)
    side.box(3.6, 3.0, 4.6, .1, .75, "7a4143", .07)
    door = 5.9
    side.panel(door, .5, 1.25, 2.15, DARK, .05)
    side.panel(door, .62, .95, 1.9, PANE, .09)
    barrel(m, side, door, 2.72, 2.1, .85, 1.7, BURGUNDY)
    for e in (-.98, .98):
        x, y = side.xy(door+e, 1.62)
        m.column(x, y, .3, .05, 2.42, BURGUNDY, 6)
    rear.panel(5.2, -.55, 1.2, 2.2, DARK, .05)
    if m.detail:
        for j in range(3):
            gooseneck(m, front, L*.55+(j-1)*1.5, 4.22)
            gooseneck(m, side, 3.6+(j-1)*1.5, 3.98)
        # Raised bed along the parking lot.
        m.box(17.05, -8.3, .1, 1.1, 4.4, .62, "bcb19f", top="6d5c45", bottom=False)
        for j in range(5):
            m.ellipsoid(17.05, -9.95+j*.83, 1.0, .5, .52, .48, "6f8f53" if j % 2 else "839d62", 7, 4)
    m.light(*front.pt(L*.5, 1.7, 1.3), 2.8, "ffc583", False)
    m.light(*side.pt(door, 1.7, .9), 1.7, "ffc583", False)

    # Three units and their duct runs, set in from every edge.
    for x, y, w, d, h in ((7.8, 4.25, 1.9, 1.6, 1.25), (6.6, -1.3, 2.5, 2.0, 1.45), (8.1, -4.6, 2.1, 1.9, 1.25)):
        unit(m, x, y, roof, w, d, h)
    m.box(10.7, 3.5, roof, 3.6, .8, .95, "c8c9c4", bottom=False)
    m.box(11.2, -4.6, roof, 4.0, .85, .95, "c8c9c4", bottom=False)
    if m.detail:
        m.box(5.2, -3.7, roof, 1.3, 3.0, .55, "aeb1ad", bottom=False)
        for x, y in ((3.3, 7.4), (13.7, 7.8), (13.9, .6), (3.2, -8.2)):
            m.column(x, y, roof, .11, .5, "a5a7a2", 7)


def bar(m):
    """Yellow stucco bar with two roof levels, behind the street patio."""
    high = [(-15.0, -1.75), (-1.4, -1.75), (-1.4, 4.55), (-15.5, 4.55)]
    m.prism(high, BASE, 4.1, YELLOW, cap=False)
    slope(m, -15.6, -1.2, -2.15, 4.6, 4.25, 4.35, .15, CORRUGATED, "625b52")
    m.prism([(-15.5, 4.55), (-1.4, 4.55), (-1.4, 10.05), (-15.5, 10.05)], BASE, 3.35, YELLOW, cap=False)
    slope(m, -15.6, -1.3, 4.6, 10.2, 3.6, 3.35, .15, CORRUGATED, "625b52")
    # Western annex and the narrow rear passage beside the brick wall.
    m.box(-18.2, 1.7, BASE, 5.3, 3.8, 5.15, YELLOW, top="aeb3b3", bottom=False)
    m.box(-18.2, 1.7, 3.85, 5.5, 4.0, .16, "8e9494")
    m.box(-.35, 2.8, BASE, 2.1, 9.1, 4.65, "c5b28e", bottom=False)
    # Covered service deck behind the annex.
    m.box(-16.8, 7.4, 2.45, 2.5, 5.0, .14, standing_seam("8ea0ab"))
    for y in (5.2, 9.7):
        m.box(-17.9, y, BASE, .13, .13, 3.75, TIMBER, bottom=False)

    face = m.wall(high[0], high[1])
    for i, s in enumerate((1.7, 4.0, 6.3, 8.6, 11.0)):
        face.panel(s, .46, 1.5, 2.3, TIMBER, .04)
        face.panel(s, .56, 1.22, 2.05, window("75522e") if i in (0, 3) else PANE, .08)
    back = m.wall((-1.4, 10.05), (-15.5, 10.05))
    back.panel(3.3, -.5, 1.05, 2.1, DARK, .05)
    back.panel(9.7, -.5, 1.05, 2.1, DARK, .05)
    if m.detail:
        for s in (5.9, 7.3, 12):
            back.panel(s, 1.2, .8, .7, PANE, .05)
    # Exhaust plant on the higher roof.
    unit(m, -12.1, 3.35, 4.3, 2.5, 1.3, 1.15)
    m.column(-9.1, 2.4, 4.3, .42, .7, "a8aaa5", 9)
    if m.detail:
        m.column(-6.0, 1.2, 4.3, .16, .55, "a8aaa5", 7)


def patio(m):
    """Open timber pavilions, low plank fence and tensioned shade cloth."""
    # The western pavilion rises toward the street. Its neighbour is flat.
    slope(m, -11.0, -5.5, -10.9, -2.15, 5.8, 5.35, .22, SLATE, PLANK)
    slope(m, -5.4, .7, -10.9, -1.85, 3.82, 3.72, .2, SLATE, PLANK)
    # Weathered plank fascias carry the pavilion's height at the street.
    m.box(-8.25, -10.78, 4.72, 5.5, .12, .88, PLANK)
    for x in (-10.94, -5.56):
        m.box(x, -6.5, 4.5, .12, 8.5, .72, PLANK)
    for x, h in ((-10.8, 5.6), (-8.2, 4.75), (-5.6, 5.6), (-2.5, 3.62), (.45, 3.62)):
        m.box(x, -10.72, BASE, .24, .24, h-BASE, TIMBER, top=False, bottom=False)
    for x in (-10.8, -5.6):
        for y in (-7.7, -4.7):
            m.box(x, y, BASE, .22, .22, 5.35-BASE, TIMBER, top=False, bottom=False)
    for x in (-4.2, -1.3):
        m.box(x, -2.6, BASE, .5, .5, 3.52-BASE, YELLOW, top=False, bottom=False)
    # Artificial grass and the continuous street fence.
    m.box(-10.2, -6.35, BASE, 21.6, 9.0, .46-BASE, "79705f", top="67894f", bottom=False)
    m.box(-10.3, -10.82, BASE, 21.4, .1, 1.35-BASE, PLANK, bottom=False)
    m.box(-10.3, -10.82, 1.35, 21.4, .24, .09, TIMBER)
    for x in (-20.9, -17.6, -14.3):
        m.box(x, -10.82, BASE, .18, .18, 3.0-BASE, TIMBER, bottom=False)
    m.box(-16.0, -10.82, 2.86, 10.0, .16, .18, TIMBER)
    # Four-cornered sails, slightly dished, joined to the annex eave.
    for (x0, x1, y0, y1, z), cloth in (((-20.8, -16.2, -10.5, -5.0, 3.2), SAIL),
                                      ((-15.4, -11.4, -10.2, -3.2, 3.3), SAIL),
                                      ((-20.7, -15.6, -4.7, -.5, 4.0), "ddd8c9")):
        p = [(x0, y0, z), (x1, y0, z+.35), (x1, y1, z+.75), (x0, y1, z+.45)]
        c = ((x0+x1)/2, (y0+y1)/2, z+.05)
        for a, b in zip(p, p[1:]+p[:1]):
            m.tri(c, a, b, cloth)
            m.tri((c[0], c[1], c[2]-.04), (*b[:2], b[2]-.04), (*a[:2], a[2]-.04), cloth)
    if m.detail:
        # Bar stools and tables in the open bays, then strings of bulbs.
        for x, y, hue in ((-18.8, -8.6, "c8403b"), (-14.0, -8.4, "7aa83f"), (-16.8, -5.6, "e1a83c"),
                          (-8.4, -8.8, TIMBER), (-8.4, -5.5, TIMBER), (-2.4, -8.4, TIMBER), (-2.4, -5.3, TIMBER)):
            m.column(x, y, .46, .05, .85, DARK, 5)
            m.box(x, y, 1.31, 1.15, .8, .06, "8a8781")
            for dx, dy in ((-.95, 0), (.95, 0)):
                m.box(x+dx, y+dy, .46, .4, .4, .5, hue)
        for y, z in ((-9.6, 2.95), (-6.8, 3.0)):
            for a, b in ((-20.6, -16), (-16, -11.2)):
                m.wire((a, y, z), ((a+b)/2, y, z-.22), .02, DARK)
                m.wire(((a+b)/2, y, z-.22), (b, y, z), .02, DARK)
    # Pools stay below the roofs. Small separate bulbs hang under each cover.
    for x, y, z in ((-18.3, -8.2, 2.75), (-13.2, -7.2, 2.85), (-8.2, -8.6, 3.9),
                    (-8.2, -4.8, 3.9), (-3.8, -7.6, 3.1), (-1.0, -7.6, 3.1)):
        m.light(x, y, 1.25, 2.3, "ffad61", False)
        m.light(x, y, z, .45, "ffc27c", True)


def build(m):
    shop(m)
    bar(m)
    patio(m)
