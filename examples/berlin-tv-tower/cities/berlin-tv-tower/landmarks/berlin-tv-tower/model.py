"""Berlin TV Tower (Fernsehturm). Concrete shaft, faceted steel sphere and striped mast.

Heights along the tower, the foot, shaft and sphere diameters and the beacon levels are
published. The pavilions, their folded roofs, the antenna cage and mast widths are rounded
estimates judged by eye. Metres, with the Neptune Fountain side on -Y.
"""
from math import cos, pi, radians, sin, tau
from art import circle, edges, glass, metal, standing_seam, washed, window

CENTRE, R = 213.78, 16           # sphere
TOP = 368

# Pavilions on the right-hand side, seen from the fountain. The left side mirrors them.
HALL = [(8.5, -51), (28, -63), (58, -47), (73, -37), (72, -19), (58, -10), (35, -24)]
ENTRY = [(3.2, 53.7), (3.2, 30), (23, 42)]
TERRACE = [(24.5, -20), (31, -20), (31, 43), (23, 42), (12, 34), (24.5, 26)]
LINK = [(-9, -50), (9, -50), (35, -24), (25.5, -16), (0, -32), (-25.5, -16), (-35, -24)]
# Folded roof corners: two eave points, then the tip and its height.
FOLDS = [((8.5, -51), (28, -63), (8.5, -74), .2),
         ((58, -47), (73, -37), (72.5, -55), 19),
         ((72, -19), (58, -10), (73, -2), 19),
         ((23, 42), (3.2, 53.7), (22.5, 65), .2)]


def flip(ring):
    return [(-x, y) for x, y in ring[::-1]]


# Outline of one side including its roof corners, to clear the map's own blocks.
SIDE = [(7.5, -50), (7.5, -76), (29, -65), (58, -49), (73, -57), (75, -37), (74, -19), (75, 0), (57, -8),
        (33, -24)]
CORE = [(-33, -26), (-10, -52), (10, -52), (33, -26), (33, 44), (25, 66), (-25, 66), (-33, 44)]
PLACE = dict(name="Berlin TV Tower", at=[13.409416, 52.520822], angle=-51,
             group="attraction", view=[0, 0, 165, 15.5, 62, 62], detail=70, anchor=[0, 0, 372],
             replace=[SIDE, flip(SIDE), CORE],
             lot=dict(ground=[(-80, -62), (-30, -82), (30, -82), (80, -62), (80, 6), (40, 34), (29, 68),
                              (-29, 68), (-40, 34), (-80, 6)], surface="plaza"))

CONCRETE = washed("d6cdb9")
RING = washed("ddd5c3")
STEEL = metal("98a1a8")
LIT_STEEL = washed("bcc3c8")     # lower sphere, floodlit from the platforms
SEAM = metal("8d959b")
BRONZE = window("6b4c37")
RED = washed("d8452f")
WHITE = washed("f1efe9")
SHELL = washed("eeece5")
CAGE = "b9b3a5"
CORE_DARK = "6f6d68"
PANES = glass("4d6b78")
ROOF = standing_seam("5d6769")
DECK = "cfcabd"


def shaft_radius(z):
    """16 m across at the top of the foot, 9 m at the head."""
    return 8-3.5*(z-20)/(CENTRE-20) if z < CENTRE else 4.5


def tower(m):
    n = 32 if m.detail else 12
    foot = [(8+8*(1-z/20)**2.2, z) for z in ((0, 3, 6, 10, 14, 20) if m.detail else (0, 7, 20))]
    m.lathe(0, 0, foot, CONCRETE, n)
    m.lathe(0, 0, [(shaft_radius(z), z) for z in (20, 65, 110, 155, 199)], CONCRETE, n)
    # Two open rescue platforms below the sphere.
    for z in (187.2, 190.4):
        m.lathe(0, 0, [(4.6, z-.7), (6.5, z), (6.5, z+2.1), (4.7, z+2.1)], RING, n)
    if m.detail:
        # Portholes mark the floors that divide the shaft.
        for z in (46, 91, 136, 181):
            r = shaft_radius(z)+.05
            for i in range(8):
                a = tau*i/8
                wall = m.wall((r*cos(a)+.5*sin(a), r*sin(a)-.5*cos(a)), (r*cos(a)-.5*sin(a), r*sin(a)+.5*cos(a)))
                wall.panel(wall.length/2, z-2, .75, .9, SEAM, .12)


def on_sphere(lat, k, n, out=0):
    a, r = tau*k/n, R+out
    return r*cos(lat)*cos(a), r*cos(lat)*sin(a), CENTRE+r*sin(lat)


def shell_row(m, low, high, n, tint):
    """A row of shallow steel pyramids. Far away each one becomes a flat plate."""
    for k in range(n):
        a, b = on_sphere(low, k, n), on_sphere(low, k+1, n)
        c, d = on_sphere(high, k+1, n), on_sphere(high, k, n)
        if m.detail:
            p = on_sphere((low+high)/2, k+.5, n, .3)
            for s, t in ((a, b), (b, c), (c, d), (d, a)):
                m.tri(s, t, p, tint)
        else:
            m.quad(a, b, c, d, tint)


def window_row(m, low, high, n):
    for k in range(n):
        a, b = on_sphere(low, k, n, -.1), on_sphere(low, k+1, n, -.1)
        c, d = on_sphere(high, k+1, n, -.1), on_sphere(high, k, n, -.1)
        m.quad(a, b, c, d, BRONZE)
        if m.detail:
            w = .13
            m.quad(on_sphere(low, k-w, n, .06), on_sphere(low, k+w, n, .06),
                   on_sphere(high, k+w, n, .06), on_sphere(high, k-w, n, .06), LIT_STEEL)


def sphere(m):
    n = 60 if m.detail else 20
    below, view, dining, above, top = map(radians, (-69.5, -38, -21.9, -13.7, 57))
    sill, gap = radians(-28.3), radians(-21.9)
    rows = 4 if m.detail else 2
    for i in range(rows):
        shell_row(m, below+(view-below)*i/rows, below+(view-below)*(i+1)/rows, n, LIT_STEEL)
    window_row(m, view, sill, n)
    shell_row(m, sill, gap, n, LIT_STEEL)
    window_row(m, dining, above, n)
    rows = 9 if m.detail else 5
    for i in range(rows):
        shell_row(m, above+(top-above)*i/rows, above+(top-above)*(i+1)/rows, n, STEEL)
    r, z = R*cos(below), CENTRE+R*sin(below)
    m.cap(circle(0, 0, r, n)[::-1], z, SEAM)
    r, z = R*cos(top), CENTRE+R*sin(top)
    m.cap(circle(0, 0, r, n), z, SEAM)
    if m.detail:
        # Rails around the window floors and the gutter at 220 m.
        for lat, out in ((view, .35), (above, .35), (radians(22.9), .3)):
            m.rail([on_sphere(lat, k, 30, out) for k in range(30)], .13, SEAM, 4, True)


def head(m):
    """Radio platforms in an open cage under the wide ice shield."""
    n = 28 if m.detail else 12
    m.column(0, 0, 226, 4.5, 21, CORE_DARK, n, cap=False)
    m.lathe(0, 0, [(8.7, 226.8), (8.2, 227.4), (8.2, 229.4), (4.5, 229.4)], RING, n)
    levels = 6 if m.detail else 3
    for i in range(levels):
        z = 231.6+i*15/levels
        m.lathe(0, 0, [(4.5, z), (7, z), (7, z+.55), (4.5, z+.55)], CAGE, n if m.detail else 8)
    posts = 12 if m.detail else 6
    for i in range(posts):
        a = tau*i/posts
        x, y = 7.25*cos(a), 7.25*sin(a)
        m.beam((x, y, 229), (x, y, 247), .13 if m.detail else .24, CAGE, 4)
        if m.detail and i % 2:
            m.box(x*1.09, y*1.09, 232+(i*5) % 11, .7, .5, 2.2, WHITE, a)
    m.lathe(0, 0, [(5, 245.6), (8.3, 247.2), (8.3, 249.7), (3.6, 250.1)], RING, n)


def mast(m):
    n = 14 if m.detail else 7
    m.column(0, 0, 250, 3.1, 3.8, WHITE, n, 2.2)
    stages = [(253.8, 267, 2.1, 2), (267, 303, 1.7, 6), (303, 329, 1.1, 4), (329, 366.6, .95, 8)]
    for low, high, r, bands in stages:
        for i in range(bands):
            z, h = low+(high-low)*i/bands, (high-low)/bands
            tint = WHITE if i % 2 != (low == 329) else RED
            m.column(0, 0, z, r, h, tint, n, r*(.86 if low == 329 and i == bands-1 else 1), cap=False)
    for z, r in ((253.6, 3.6), (267, 3.1), (303, 2.6), (329, 2.1)):
        m.lathe(0, 0, [(r-1.2, z-.8), (r, z), (r, z+1), (r-1, z+1)], WHITE, n)
    m.column(0, 0, 366.6, 1.25, TOP-366.6, RED, n)
    if m.detail:
        for low, high, r in ((269, 301, 1.7), (305, 325, 1.1)):
            for i in range(int((high-low)/4)+1):
                for a in (0, pi/2, pi, 3*pi/2):
                    x, y, z = cos(a), sin(a), low+4*i
                    m.beam((r*x, r*y, z), ((r+.7)*x, (r+.7)*y, z), .09, CORE_DARK, 3)


def fold(m, a, b, tip, height):
    """Pleated white roof corner, drawn on both faces."""
    n = 6 if m.detail else 2
    peak = (*tip, height)
    def at(i):
        t = i/n
        z = 11.5-(1.5 if i % 2 else 0)
        return a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z
    for i in range(n):
        p, q = at(i), at(i+1)
        m.tri(p, peak, q, SHELL)
        m.tri(q, peak, p, SHELL)


def hall(m, ring, x, y):
    """Two glazed floors with a white balcony between them and a deep white eave."""
    inner = [(x+(u-x)*.93, y+(v-y)*.93) for u, v in ring]
    m.sides(inner, 0, inner, 10, PANES)
    m.prism(ring, 4.8, 6.1, SHELL, cap=DECK, bottom=True)
    m.prism(ring, 9.8, 11.5, SHELL, cap=ROOF, bottom=True)
    if m.detail:
        for a, b in edges(inner):
            wall = m.wall(a, b)
            n = max(2, round(wall.length/3))
            for i in range(n+1):
                wall.panel(wall.length*i/n, 0, .28, 10, SHELL, .07)
            wall.panel(wall.length/2, 9, wall.length, .2, SHELL, .06)


def pavilions(m):
    for s in (-1, 1):
        side = (lambda r: r) if s > 0 else flip
        hall(m, side(HALL), s*47, -35)
        hall(m, side(ENTRY), s*9.8, 42)
        m.prism(side(TERRACE), 4.6, 5.6, SHELL, cap=DECK, bottom=True)
        for a, b, tip, height in FOLDS:
            fold(m, (s*a[0], a[1]), (s*b[0], b[1]), (s*tip[0], tip[1]), height)
        if m.detail:
            for y in range(-14, 26, 8):
                m.column(s*30, y, 0, .3, 4.6, SHELL, 6, cap=False)
    # Link behind the great stair, and the glazed bridge from the entrance to the shaft.
    m.prism(LINK, 0, 10.4, PANES, cap=False)
    m.prism(LINK, 10.4, 11.9, "4b5154", cap="8d9291")
    m.box(0, 33, 5.4, 6, 40, 4.6, PANES, top=ROOF)
    m.box(0, 54.5, 0, 6.4, 3, 11, PANES, top=SHELL)
    n = 11 if m.detail else 4
    for i in range(n):
        d = 17*(1-i/n)
        m.box(0, -50-d/2, 5.5*i/n, 17, d, 5.5/n, "d6d0c2", bottom=False)
    # Low technical ring around the foot.
    m.lathe(0, 0, [(21, 0), (21, 3.6), (14, 4.4)], metal("8b9294"), 28 if m.detail else 12)


def lights(m):
    # Red aviation beacons at their published levels.
    for z in (91, 136, 181):
        r = shaft_radius(z)+.4
        for i in range(4):
            a = tau*(i+.5)/4
            m.light(r*cos(a), r*sin(a), z, 2.2, "ff2f24", True)
    for z, r in ((267, 3.2), (303, 2.7), (329, 2.2)):
        for i in range(3):
            a = tau*i/3
            m.light(r*cos(a), r*sin(a), z+1.2, 2.4, "ff2f24", True)
    m.light(0, 0, TOP, 3, "ff2f24", True)
    for i in range(6):
        a = tau*i/6
        m.light(7.6*cos(a), 7.6*sin(a), 238.5, 2, "ff2f24", True)
        m.light(6*cos(a), 6*sin(a), 194, 7, "fff1d6")
    for s in (-1, 1):
        for x, y in ((18, -60), (43, -57), (66, -44), (74, -28), (14, 50)):
            m.light(s*x, y, 1, 9, "ffd9a0")
    m.light(0, -56, 1, 9, "ffd9a0")


def build(m):
    tower(m)
    sphere(m)
    head(m)
    mast(m)
    pavilions(m)
    lights(m)
