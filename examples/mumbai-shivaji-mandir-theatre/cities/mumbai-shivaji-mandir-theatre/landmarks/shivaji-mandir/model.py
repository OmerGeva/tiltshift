"""Shivaji Mandir theatre, N. C. Kelkar Road, Dadar West, Mumbai.

Local -Y faces the road, +X runs north along the frontage. The sign band
over the gate and the granite niche are blank on purpose.
"""
from math import hypot
from art import ashlar, ceramic, glass, metal, pavers, standing_seam, warm, window

# Approximate outline adapted from Open Buildings, 7JFJ2RCR+XWVR.
PLAN = [(-17.63, 7.16), (-14.67, 6.02), (-16.43, 1.45), (-7.28, -2.07),
        (-13.09, -17.17), (-7.75, -19.22), (14.2, -19.22), (15.74, -15.21),
        (12.55, -13.98), (15.75, -5.67), (10.28, -3.57), (11.15, -1.31),
        (14.06, -2.43), (9.75, 17.12), (-5.19, 22.87), (-8.57, 14.09),
        (-14.14, 16.23)]
# Paving stops at the building line on the road and lane sides.
LOT = [(-17.75, 7.1), (-16.55, 1.4), (-7.45, -2.1), (-13.2, -17.2), (-7.77, -19.3),
       (14.25, -19.3), (16.2, -15), (16.2, -5.4), (14.6, -2.6), (10.1, 17.4),
       (-5.25, 23), (-8.65, 14.25), (-14.2, 16.35)]

PLACE = dict(name="Shri Chhatrapati Shivaji Maharaj Natya Mandir",
             at=[72.84228305, 19.02249614], angle=95, group="attraction",
             view=[1, -4, 7, 19.95, 58, -72], detail=52, replace=[PLAN],
             lot=dict(ground=LOT, surface="plaza"))

FRONT, HALL, LOFT = 14.8, 17.6, 20.4
RENDER = "d2c8b5"
GREY = "aaa69c"
SIDE = "c5bba8"
TRIM = "e9e1cf"
ROOF = "9d9a92"
DARK = glass("34434c")
STEEL = metal("6d7274")
WHITE = ceramic("ece8dd")
OCHRE = ceramic("d2a04b")
SIGN = ceramic("cdb468")
GRANITE = ashlar("8f908c")
RED = ceramic("a9483a")

# Street bay, tall foyer block behind the gate, and the fan-shaped hall.
STREET = [(-13.09, -17.17), (-7.75, -19.22), (4.3, -19.22), (4.3, -12.9),
          (12.96, -12.9), (15.75, -5.67), (10.28, -3.57), (10.9, -1.9),
          (-7.28, -2.07)]
FAN = [(-17.63, 7.16), (-14.67, 6.02), (-16.43, 1.45), (-7.28, -2.07),
       (11.15, -1.31), (14.06, -2.43), (9.75, 17.12), (-5.19, 22.87),
       (-8.57, 14.09), (-14.14, 16.23)]
STAGE = [(-6.9, 17.4), (10.8, 10.65), (9.45, 16.85), (-5, 22.45)]


def inset(ring, d):
    """Parallel inner line of a simple counterclockwise ring."""
    out = []
    for a, b, c in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        u, v = hypot(b[0]-a[0], b[1]-a[1]), hypot(c[0]-b[0], c[1]-b[1])
        e, f = ((b[0]-a[0])/u, (b[1]-a[1])/u), ((c[0]-b[0])/v, (c[1]-b[1])/v)
        k = d/(1+e[0]*f[0]+e[1]*f[1])
        out.append((b[0]-k*(e[1]+f[1]), b[1]+k*(e[0]+f[0])))
    return out


def block(m, ring, z, top, tint):
    """Rendered walls, a pale coping and a roof sunk behind the parapet."""
    inner = inset(ring, .32)
    m.prism(ring, z, top, tint, cap=False)
    m.cap(ring, top, TRIM, holes=[inner[::-1]])
    m.sides(inner[::-1], top-.75, inner[::-1], top, TRIM)
    m.cap(inner, top-.75, ROOF)


def pointed(m, wall, s, z, w, tint, out):
    """Pointed fanlight, four straight sides are enough at this size."""
    p = [wall.pt(s+x*w, z+y*w, out) for x, y in
         ((-.5, 0), (.5, 0), (.36, .42), (0, .72), (-.36, .42))]
    for i in range(1, 4):
        m.tri(p[0], p[i], p[i+1], tint)


def hall_window(m, wall, s, z, w, on):
    """Tall casement with a pointed fanlight, as seen inside the upper hall."""
    tint = window("d9b57c") if on else DARK
    if m.detail:
        wall.panel(s, z-.12, w+.36, 2.42, TRIM, .04)
        pointed(m, wall, s, z+2.42, w+.36, TRIM, .04)
        wall.box(s, z-.26, w+.5, .3, .14, TRIM, .12)
    wall.panel(s, z, w, 2.1, tint, .09)
    pointed(m, wall, s, z+2.42, w, tint, .09)
    if m.detail:
        wall.panel(s, z, .07, 2.1, STEEL, .13)
        wall.panel(s, z+1.42, w, .07, STEEL, .13)


def band(wall, z, h, depth, tint):
    wall.box(wall.length/2, z, wall.length, depth, h, tint, depth/2)


def ac(m, wall, s, z):
    wall.box(s, z, .95, .42, .66, "d6d5cd", .23)
    wall.panel(s-.12, z+.1, .5, .46, STEEL, .46)


def gate(m):
    """Pale stone portal, ochre border, granite field and red pointed arch."""
    y = -19.22
    # Side walls and roof of the covered way to the foyer.
    m.box(9.2, -16.1, .05, 9.4, 6.1, .2, "71675c", bottom=False)
    m.box(9.2, -16.1, 5.35, 9.6, 6.1, .35, ROOF, bottom=False)
    m.quad((13.95, y, 0), (13.95, -12.9, 0), (13.95, -12.9, 5.35), (13.95, y, 5.35), SIDE)
    for x in (5.15, 13.25):
        m.box(x, y+.35, 0, 1.7, .9, 7, WHITE, bottom=False)
    m.box(9.2, y+.4, 4.2, 6.4, .5, 2.8, GRANITE, bottom=True)
    m.box(9.2, y+.25, 7, 10.1, 1.3, 1.45, SIGN)
    f = m.wall((4.3, y-.1), (14.1, y-.1))
    c = 4.9
    for s in (-3.05, 3.05):
        f.panel(c+s, 0, .42, 7, OCHRE, .04)
    # Red surround: jambs, shoulders and two sloping leaves.
    front, back = .06, -.32
    path = [(-2.62, 0), (-2.62, 5.25), (-2.2, 5.72), (0, 6.72),
            (2.2, 5.72), (2.62, 5.25), (2.62, 0)]
    inner = [(-2.12, 0), (-2.12, 5.05), (-1.9, 5.3), (0, 6.18),
             (1.9, 5.3), (2.12, 5.05), (2.12, 0)]
    for (a, b), (d, e) in zip(zip(path, path[1:]), zip(inner, inner[1:])):
        P = lambda q, out: f.pt(c+q[0], q[1], out)
        m.quad(P(d, front), P(e, front), P(b, front), P(a, front), RED)
        if m.detail:
            m.quad(P(e, front), P(d, front), P(d, back), P(e, back), RED)
    f.panel(c, 3.65, 4.24, .62, RED, .05)
    # Recessed foyer doors, softly lit from the covered way.
    foyer = m.wall((4.3, -13.05), (13.95, -13.05))
    foyer.panel(c, 0, 9.4, 5.3, ashlar("9a8a72"), 0)
    foyer.panel(c, .1, 3.9, 3.1, warm("d79a58"), .05)
    if m.detail:
        for s in (-1.95, -.65, .65, 1.95):
            foyer.panel(c+s, .1, .12, 3.1, STEEL, .09)
        # Blank stone boss where the real panel carries a figure.
        f.box(c, 4.72, .7, .16, .78, "6f6a62", -.2)
        for x in (-4.05, 4.05):
            for z in (1.4, 2.8, 4.2, 5.6):
                f.panel(c+x, z, 1.66, .035, "bdb8aa", .03)
        # Fine rim around the empty sign band.
        for z in (7.04, 8.32):
            m.box(9.2, y-.43, z, 10.1, .08, .09, OCHRE)
        # Poster frames beside the entrance, left blank.
        for x in (-4.05, 4.05):
            f.panel(c+x, .8, 1.15, 1.75, "6b4a42", .06)
            f.panel(c+x, .9, .97, 1.55, "d8cfb8", .09)
    for x in (-1.9, 1.9):
        m.light(9.2+x, y-1, 3.5, 5, "ffc37d")


def street_bay(m):
    """Shops and glazed offices along the southern part of the frontage."""
    f = m.wall((-7.75, -19.22), (4.3, -19.22))
    for i in range(3):
        s = 1.95+i*3.72
        f.panel(s, .15, 3.1, 2.75, window("d9a765") if i == 1 else metal("7b8485"), .05)
        if m.detail:
            f.box(s, 3.05, 3.4, .95, .16, ("7a4b40", "5d7270", "8b7a55")[i], .46)
            if i != 1:
                for k in range(5):
                    f.panel(s, .5+k*.5, 3.1, .05, "596163", .08)
    f.panel(5.6, 3.35, 10.8, .8, "c8c4b8", .08)
    # Alternating glass and louvre bands, with a rendered pier by the gate.
    for k, z in enumerate((4.65, 7.95, 11.25)):
        f.panel(5, z, 9.2, 1.75, DARK, .06)
        f.panel(5, z+1.75, 9.2, .95, metal("8a7f7a"), .06)
        for i in range(4):
            if (i*3+k*2) % 7 == 1:
                f.panel(1.55+i*2.3, z+.08, 2.05, 1.58, window("cba873"), .09)
        if m.detail:
            for i in range(5):
                f.panel(.4+i*2.3, z, .09, 2.7, STEEL, .12)
            for i in range(4):
                f.panel(5, z+1.88+i*.22, 9.2, .06, "5f5a58", .1)
    chamfer = m.wall((-13.09, -17.17), (-7.75, -19.22))
    for k, z in enumerate((4.65, 7.95, 11.25)):
        chamfer.panel(2.86, z, 3.6, 1.75, DARK, .06)
        if k == 1:
            chamfer.panel(1.98, z+.08, 1.7, 1.58, window("cba873"), .09)
    chamfer.panel(2.86, .15, 3.8, 2.75, metal("7b8485"), .05)


def upper_hall(m):
    """The pointed hall windows wrap the exposed upper storey."""
    south = m.wall((-7.28, -2.07), (-13.09, -17.17))
    over = m.wall((4.3, -12.9), (12.96, -12.9))
    north = m.wall((12.96, -12.9), (15.75, -5.67))
    for wall, n, lit in ((south, 5, (1, 2)), (over, 3, (2,)), (north, 3, (0,))):
        for i in range(n):
            s = wall.length*(i+.5)/n
            hall_window(m, wall, s, 9.75, 1.5, i in lit)
            wall.panel(s, 6.45, 1.35, 1.25, DARK, .05)
            if m.detail:
                wall.box(s, 7.78, 1.75, .55, .1, TRIM, .25)
                if i % 2:
                    ac(m, wall, s+1.18, 6.35)
        if m.detail:
            for z in (5.75, 9.1):
                band(wall, z, .2, .14, TRIM)
            for i in range(n+1):
                s = min(max(wall.length*i/n, .2), wall.length-.2)
                wall.box(s, 9.3, .34, .2, 4.35, RENDER, .09)
    for i in range(4):
        south.panel(2.2+i*3.9, .1, 2.3, 2.6, metal("757b7a"), .05)


def auditorium(m):
    """Mostly blank walls, piers, high vents and a low metal roof."""
    for (a, b), n in (((FAN[5], FAN[6]), 6), ((FAN[6], FAN[7]), 4),
                      ((FAN[7], FAN[8]), 3), ((FAN[9], FAN[0]), 3),
                      ((FAN[2], FAN[3]), 3)):
        wall = m.wall(a, b)
        for i in range(n):
            s = wall.length*(i+.5)/n
            wall.panel(s, 14.5, 1.5, .8, DARK, .05)
            if i % 2 == 0:
                wall.panel(s, 1.5, 1.3, 1.3, DARK, .05)
        if m.detail:
            for i in range(n+1):
                s = min(max(wall.length*i/n, .25), wall.length-.25)
                wall.box(s, 0, .45, .26, HALL-1.1, SIDE, .12)
            band(wall, HALL-1.1, .22, .3, TRIM)
            band(wall, 5.2, .16, .16, TRIM)
    # Roof corners in a frame parallel to the stage wall.
    def skew(points):
        return [(.934*u+.358*v, -.358*u+.934*v) for u, v in points]
    base = skew([(-11.4, -2.9), (-4.4, -2.9), (11.2, 4.1), (6.2, 13), (-11.4, 13)])
    ridge = skew([(-6, 4.6), (-4, 4.5), (3, 6.3), (2.7, 6.9), (-6, 5.2)])
    m.prism(base, HALL-.75, HALL+1.75, standing_seam("8c9797"), roof=ridge)
    # Stage loft with louvred openings above the hall roof.
    block(m, STAGE, HALL-.75, LOFT, GREY)
    if m.detail:
        w = m.wall(STAGE[0], STAGE[1])
        for i in range(4):
            w.panel(w.length*(i+.5)/4, HALL+.7, 2.1, 1.1, metal("6f706c"), .05)


def rooftop(m):
    n = 12 if m.detail else 7
    # Stair head and water tanks on the front block.
    m.box(.2, -6.2, FRONT-.75, 4.2, 3.4, 3.1, GREY, top=ROOF, bottom=False)
    for x, y in ((8.2, -8.4), (10.6, -8.1)):
        m.box(x, y, FRONT-.75, 1.7, 1.7, .5, "8b8780", bottom=False)
        m.column(x, y, FRONT-.25, .82, 1.45, "343a3c", n, .78)
    # Chillers serving the hall.
    for i in range(3):
        x = -8.4+i*2.5
        m.box(x, -13.6, FRONT-.5, 1.9, 1.35, 1.35, metal("bfc2bd"), bottom=m.detail)
        if m.detail:
            m.column(x, -13.6, FRONT+.85, .5, .1, "4a5051", 10)
    if m.detail:
        m.box(-5.9, -10.8, FRONT-.45, 6.4, .55, .45, metal("a5aaa7"))
        m.box(-.4, -7.93, FRONT-.7, 1, .08, 2.05, "5b5148")
        m.rail([(6.8, -10.6, FRONT-.6), (6.8, -5.6, FRONT-.6)], .08, "777a78", 4)


def build(m):
    m.cap(LOT, .05, pavers("a69f92"))
    block(m, STREET, 0, FRONT, RENDER)
    block(m, FAN, 0, HALL, SIDE)
    # Bare grey render directly behind the gate and on its flank.
    flank = m.wall((4.3, -19.22), (4.3, -12.9))
    flank.panel(flank.length/2, 5.7, flank.length, FRONT-5.75, GREY, .03)
    if m.detail:
        flank.panel(3.1, 9.2, .9, 1.5, DARK, .07)
    gate(m)
    street_bay(m)
    upper_hall(m)
    auditorium(m)
    rooftop(m)
