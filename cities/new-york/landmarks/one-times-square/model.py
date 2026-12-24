"""Dark glass prow, stacked north sign, open-centred roof deck and the ball mast."""
from math import cos, pi, sin, tau
from art import (along, clear_glass, curtain, display, edges, glass, lit, metal,
                 scale, warm, washed)
from architecture import facade

# Local -Y faces 42nd Street, +Y the plaza, -X Seventh Avenue and +X Broadway.
PLACE = dict(name="One Times Square", at=[-73.98649629, 40.75622258], angle=-29.542,
             group="landmark", order=87, detail=52, view=[-1, -2, 78, 17.75, 61.0, 198],
             anchor=[-1, -12.6, 147], replace=[[-2.23, -3.54, 9, 9]])

SITE = [(-2.0, 21.3), (-8.7, 21.3), (-9.5, -21.3), (9.5, -21.3)]
TOWER = [(-9.2, -21), (9.2, -21), (4.9, -4.5), (-8.9, -4.5)]
MAST = (-1, -12.6)
SHOP, ROOF, SOFFIT, DECK, TOP = 9.4, 63.2, 66.9, 68, 102.7

INK = metal("20262e")
FRAME = metal("3a434d")
STEEL = metal("8495a3")
NAVY, BLUE, TEAL = display("18306e"), display("2f6fc4"), display("37a9b4")
PLUM, ROSE, GOLD = display("5b3a9c"), display("cf4f78"), display("eda64c")


def sign(w, s, z, width, h, colors, *, depth=.7, out=0, rows=1):
    """A slim cabinet with broad fields of colour. No type or marks."""
    w.box(s, z, width, depth, h, INK, out+depth/2)
    face = out+depth+.05
    n = len(colors)//rows
    u, v = (width-.4)/n, (h-.4)/rows
    for k, paint in enumerate(colors):
        w.panel(s-width/2+.2+(k % n+.5)*u, z+.2+(k//n)*v, u, v, paint, face)


def disc(w, s, z, r, paint, out):
    ring = [w.pt(s+r*cos(tau*k/18), z+r*sin(tau*k/18), out) for k in range(18)]
    for a, b in edges(ring):
        w.model.tri(w.pt(s, z, out), a, b, paint)


def ribbon(w, a, b, z, h, colors, out):
    """An LED ticker. Unequal runs of colour keep it from reading as a lamp."""
    w.box((a+b)/2, z, b-a, out, h, INK, out/2)
    n = max(1, round((b-a)/4.2))
    for k in range(n):
        w.panel(a+(b-a)*(k+.5)/n, z+.12, (b-a)/n, h-.24, colors[k % len(colors)], out+.04)


def shopfront(m):
    m.prism(SITE, -3.4, SHOP, INK, cap=False)
    for i, w in enumerate(m.walls(SITE)):
        n = max(2, round(w.length/4.4))
        step = w.length/n
        for j in range(n):
            for k, (z, h) in enumerate(((.4, 3.9), (5.2, 3.3))):
                on = (3*j+5*k+2*i) % 7 in (0, 3)
                w.panel(step*(j+.5), z, step*.78, h, warm("8d765c") if on else glass("405660"), .06)
                if m.detail:
                    w.panel(step*(j+.5), z, .12, h, FRAME, .12)


def signs(m):
    north, west, south, east = m.walls(SITE)
    # Stacked north displays run past both corners of the narrow wall.
    c = north.length/2
    sign(north, c, 4.5, 10.5, 41.6, [NAVY, BLUE, TEAL, NAVY], rows=4, depth=.85)
    sign(north, c, 46.5, 10.5, 16.8, [PLUM, ROSE], rows=2, depth=.85)
    disc(north, c, 27.4, 3.7, GOLD, .97)
    disc(north, c, 55, 2.7, GOLD, .97)
    # Broadway spectacular, 45.4 by 13.3 m, and the smaller display above the ticker.
    s = east.length-6.95
    sign(east, s, 11.2, 13.3, 45.4, [NAVY, PLUM, ROSE, GOLD], rows=4)
    disc(east, s, 33.9, 4.6, TEAL, .82)
    sign(east, 6.3, 12, 8.3, 6.5, [TEAL, BLUE])
    # One screen wraps Seventh Avenue and 42nd Street.
    sign(west, west.length-6.65, 11.6, 13.3, 30.7, [NAVY, BLUE, PLUM], rows=3)
    sign(south, 6.65, 11.6, 13.3, 30.7, [NAVY, BLUE, PLUM], rows=3)
    tones = [PLUM, BLUE, PLUM, ROSE, NAVY]
    ribbon(west, 0, west.length, SHOP, 1.22, tones, .45)
    ribbon(south, 0, south.length, SHOP, 1.22, tones, .45)
    ribbon(east, 0, 37, SHOP, 1.22, tones, .45)
    # Three-sided entrance marquee over the Broadway sidewalk.
    a, b, reach = 1.4, 29.3, 4.2
    east.box((a+b)/2, 4.6, b-a, reach, .97, INK, reach/2)
    n = 7
    for k in range(n):
        east.panel(a+(b-a)*(k+.5)/n, 4.7, (b-a)/n, .77, tones[(k+2) % 5], reach+.04)
    for u, v in ((east.xy(a-.04, 0), east.xy(a-.04, reach)), (east.xy(b+.04, reach), east.xy(b+.04, 0))):
        w = m.wall(u, v)
        w.panel(w.length/2, 4.7, w.length, .77, BLUE, 0)
    if m.detail:
        south.box(south.length-1.2, 6.6, .35, 1.27, 2.4, INK, 1.1)


def lift(m):
    """The outside elevators serve the deck from Broadway."""
    w = m.walls(SITE)[3]
    s, width, out, top = 20, 5, 2.5, 72
    w.box(s, 0, width, out, top, glass("50636d"), out/2, top="59636b")
    for e in (-width/2, 0, width/2):
        w.box(s+e, 0, .34, .3, top, STEEL, out+.1)
    if m.detail:
        for k in range(1, 18):
            w.panel(s, 4*k, width, .22, STEEL, out+.08)


def well(y0, y1, inset):
    """A trapezoid parallel to the deck edges, listed counterclockwise."""
    def west(y): return -9.1+.0188*y+inset
    def east(y): return 3.75-.27*y-inset
    return [(west(y0), y0), (east(y0), y0), (east(y1), y1), (west(y1), y1)]


def deck(m):
    stone, amber = "d9d2c4", washed("d8b98a")
    outer = well(-4.4, 22.5, -1.15)
    inner = well(4.6, 18.8, 2.15)
    m.cap(SITE, ROOF, amber)
    m.sides(outer, SOFFIT, outer, DECK, INK)
    m.cap(outer, DECK, stone, [inner[::-1]])
    # The underside and the well both stay visible from the street.
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*b, SOFFIT), (*a, SOFFIT), (*c, SOFFIT), (*d, SOFFIT), INK)
        m.quad((*d, SOFFIT), (*c, SOFFIT), (*c, DECK), (*d, DECK), INK)
    # Truss between the old roof and the cantilevered walkway.
    base = well(-4, 20.8, .4)
    for i, (a, b) in enumerate(edges(base)):
        if i == 0:
            continue
        n = 2 if i == 2 else 5
        for k in range(n):
            p, q, r = along(a, b, k/n), along(a, b, (k+.5)/n), along(a, b, (k+1)/n)
            m.beam((*p, ROOF), (*p, SOFFIT), .2, INK, 4)
            if m.detail:
                m.beam((*p, ROOF), (*q, SOFFIT), .14, INK, 4)
                m.beam((*q, SOFFIT), (*r, ROOF), .14, INK, 4)
    # Full-height glass outside, waist-high glass around the well.
    pane, edge = clear_glass("9ccbd3"), metal("4f9fae")
    for i, w in enumerate(m.walls(outer)):
        if i == 0:
            continue
        w.panel(w.length/2, DECK, w.length, 3, pane, -.12)
        w.box(w.length/2, DECK+3, w.length, .1, .1, edge, -.12)
        if m.detail:
            n = max(2, round(w.length/2.3))
            for k in range(n+1):
                w.box(.06+(w.length-.12)*k/n, DECK, .09, .16, 3, edge, -.16)
    if m.detail:
        for w in m.walls(inner):
            w.panel(w.length/2, DECK, w.length, 1.1, pane, .1)
        m.edge(inner, DECK+1.13, .06, INK, 4)
    front = m.walls(outer)[2]
    front.panel(front.length/2, SOFFIT+.06, front.length-.1, .98, PLUM, .06)
    for x, y in ((-6.5, 1), (0, 1), (-7.5, 13), (-.8, 12)):
        m.light(x, y, DECK+.5, 3.2, "a8621f")


def ball(m, x, y, z, r):
    """Faceted sphere in three pale tints."""
    paints = [lit("d7f6ff"), lit("8fd0f2"), lit("f3d9f4")]
    n, rows = (14, 8) if m.detail else (8, 5)
    def at(i, j):
        t, a = pi*(j/rows-.5), tau*(i+.5*j)/n
        return (x+r*cos(a)*cos(t), y+r*sin(a)*cos(t), z+r*sin(t))
    for j in range(rows):
        for i in range(n):
            if j:
                m.tri(at(i, j), at(i+1, j), at(i, j+1), paints[(i+j) % 3])
            if j < rows-1:
                m.tri(at(i, j+1), at(i+1, j), at(i+1, j+1), paints[(i+2*j+1) % 3])


def crown(m):
    x, y = MAST
    # Recessed roof behind a parapet, ball platform and plant around it.
    rim = scale(TOWER, .955, *MAST)
    m.sides(TOWER, TOP, TOWER, TOP+1.2, INK)
    m.cap(TOWER, TOP+1.2, FRAME, [rim[::-1]])
    for a, b in edges(rim):
        m.quad((*b, TOP), (*a, TOP), (*a, TOP+1.2), (*b, TOP+1.2), FRAME)
    m.cap(rim, TOP, "535b63")
    m.column(x, y, TOP, 2.9, .5, STEEL, 20 if m.detail else 10)
    m.box(4.4, -17.6, TOP, 4.6, 3.6, 2.3, "737e87", top="929ca3")
    m.box(-6.2, -8, TOP, 3, 3.6, 1.7, "687580", top="8b969d")
    if m.detail:
        m.column(x, y, TOP+.5, 2.2, .12, washed("e7d6b5"), 20)
        for k in range(3):
            m.box(2.8+1.6*k, -17.6, TOP+2.3, 1.1, 2.6, .25, FRAME)
        for j in range(3):
            m.box(1.8, -8.2+1.1*j, TOP, 2.8, .7, .9, STEEL)
        for k in range(3):
            a = tau*k/3+.5
            m.beam((x+2.6*cos(a), y+2.6*sin(a), TOP+.4), (x, y, TOP+8), .09, STEEL, 4)
    m.column(x, y, TOP+.4, .34, 42, STEEL, 10 if m.detail else 6, .2)
    ball(m, x, y, 141.3, 1.91)
    m.light(x, y, 141.3, 8, "8bd5ff")
    # The crown display is wider than the tower behind it.
    w = m.walls(TOWER)[2]
    sign(w, w.length/2, TOP-16.4, w.length+3, 17, [NAVY, PLUM, ROSE, GOLD], depth=.9)


def build(m):
    shopfront(m)
    facade(m, SITE, SHOP, ROOF, curtain("33454f"), FRAME, bay=3.3, pier=.34,
           floors=14, belt=.62, rail=INK)
    facade(m, TOWER, ROOF, TOP, curtain("384c57"), FRAME, bay=3.1, pier=.32,
           floors=10, belt=.58, rail=INK)
    signs(m)
    lift(m)
    deck(m)
    crown(m)
