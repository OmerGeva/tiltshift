"""Solomon R. Guggenheim Museum. Local +X runs east toward Madison, +Y uptown.

Plan and roof levels follow the NYC footprint and 3-D building model. Rotunda
tier profile, windows, annex grid and entrance are our own estimates.
"""
from math import cos, sin, pi, radians, tau
from art import ashlar, circle, glass, lit, metal, warm, washed, window

PLACE = dict(name="Solomon R. Guggenheim Museum", at=[-73.95897, 40.78297],
             angle=-29, group="museum", view=[1, 4, 12, 18.15, 55, 76],
             anchor=[4, -5, 35], detail=100,
             replace=[[4, 6, 8, 8]], clear=[[4, 7.3, 37.6, 59.6]])

CREAM = washed("ece4d0")
WALL = "e4dbc6"
SHADE = "b9ae97"
RIM = "f7f1df"
ROOF = "bdb5a2"
LIME = ashlar("d9d0bd")
JOINT = "aea48e"
FRAME = metal("e8e6dc")
GLASS = glass("5c7f89")
SLOT = glass("435d68")
PANE = window("56727c")
LOBBY = warm("66706c")

# Rotunda centre, from the survey roof outline.
CX, CY = 3.9, -4.9

# Ground outline of the first-floor slab, simplified from the footprint.
SLAB = [(-11.3, 21), (-11.3, 8.1), (-13.2, 5.3), (-14.6, 2.1), (-15.4, -1.2),
        (-15.6, -5.8), (-15, -9.2), (-14.3, -11.4), (-15.2, -13.6), (-14.2, -16.6),
        (-12.4, -18.8), (-9.9, -20.4), (-5.4, -20.8), (-1.4, -22.5), (4, -23.2),
        (19.4, -23.2), (19.9, -22.4), (19.9, -11.8), (23.4, -11.8), (23.4, 7.4),
        (15, 8), (8.2, 21)]
# The recessed ground storey sits well inside the slab.
BASE = [(-8.6, 20), (-8.6, 6), (-11.8, 0), (-12.2, -8), (-9.5, -15), (-3, -19),
        (5, -20.5), (17.5, -20.5), (17.5, -10), (21, -10), (21, 7), (7, 20)]


def build(m):
    n = 48 if m.detail else 24

    def ring(x, y, r):
        return circle(x, y, r, n)

    def band(x, y, z0, z1, r0, r1, deck=True):
        """A flaring concrete parapet with a pale coping."""
        m.column(x, y, z0, r0, z1-z0-.32, CREAM, n, r1, cap=False)
        m.column(x, y, z1-.32, r1+.12, .32, RIM, n, cap=RIM if deck else False)
        m.cap(ring(x, y, r0)[::-1], z0, SHADE)

    def slot(x, y, z0, z1, r, glow=()):
        """Recessed skylight between two bands, lit in a few short runs."""
        outer = ring(x, y, r)
        for i, (a, b) in enumerate(zip(outer, outer[1:]+outer[:1])):
            k = i*24//n
            paint = PANE if k in glow else SLOT
            m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), paint)
        if m.detail:
            for i in range(0, n, 2):
                x1, y1 = outer[i]
                u, v = x+(x1-x)*1.012, y+(y1-y)*1.012
                m.beam((u, v, z0), (u, v, z1), .07, FRAME, 3)

    # Ground storey and the long cantilevered first-floor band.
    m.prism(BASE, -3, 4.5, WALL, cap=False)
    m.prism(SLAB, 4.5, 8.0, CREAM, cap=ROOF, bottom=True)
    m.prism(SLAB, 8.0, 8.6, RIM, cap=False)

    # Entrance glazing on the Fifth Avenue side.
    west = m.wall((-8.6, 20), (-8.6, 6))
    for i in range(5):
        west.panel(1.5+i*2.75, .2, 2.4, 3.7, LOBBY if i in (1, 3) else GLASS, .08)
    curve = m.wall((-8.6, 6), (-11.8, 0))
    curve.panel(curve.length/2, .2, curve.length-.8, 3.7, LOBBY, .08)
    south = m.wall((-11.8, 0), (-12.2, -8))
    south.panel(south.length/2, .2, south.length-1, 3.7, GLASS, .08)
    for x, y in ((-10.2, 11), (-10.6, 17), (-12.8, -4)):
        m.light(x, y, 3.6, 4.5, "ffd39a")

    # Four widening bands of the main rotunda, separated by skylight slots.
    slot(CX, CY, 8.0, 10.0, 13.6, (13, 14))
    band(CX, CY, 9.6, 12.9, 14.5, 15.5)
    slot(CX, CY, 12.9, 13.9, 14.4, (17,))
    band(CX, CY, 13.7, 16.5, 15.7, 16.7)
    slot(CX, CY, 16.5, 17.5, 15.6, (11, 20))
    band(CX, CY, 17.3, 20.0, 16.9, 17.8)
    slot(CX, CY, 20.0, 21.0, 16.7, (15,))
    band(CX, CY, 20.8, 23.9, 18.1, 19.0, deck=False)
    # Roof inside the parapet.
    m.cap(circle(CX, CY, 18.7, n), 23.35, ROOF)
    m.sides(circle(CX, CY, 18.7, n), 23.35, circle(CX, CY, 18.7, n), 23.9, SHADE)

    # Twelve-sided stepped glass dome.
    def twelve(r):
        return circle(CX, CY, r, 12, radians(16))

    tiers = ((14.1, 11.0, 23.35, 25.6), (11.0, 4.4, 26.6, 29.8), (4.4, .8, 30.3, 31.6))
    for level, (r0, r1, z0, z1) in enumerate(tiers):
        a, b = twelve(r0), twelve(r1)
        if level:
            below = tiers[level-1][3]
            m.sides(a, below, a, z0, FRAME)
        for i in range(12):
            j = (i+1) % 12
            paint = PANE if (level == 1 and i % 3 == 0) or level == 2 and i % 2 else GLASS
            m.quad((*a[i], z0), (*a[j], z0), (*b[j], z1), (*b[i], z1), paint)
            m.beam((*a[i], z0+.08), (*b[i], z1+.08), .17 if m.detail else .24, FRAME, 3)
            if m.detail:
                mid0 = tuple((p+q)/2 for p, q in zip(a[i], a[j]))
                mid1 = tuple((p+q)/2 for p, q in zip(b[i], b[j]))
                m.beam((*mid0, z0+.06), (*mid1, z1+.06), .07, FRAME, 3)
                m.beam((*a[i], z0+.1), (*a[j], z0+.1), .12, FRAME, 3)
        if m.detail:
            m.edge(b, z1+.05, .14, FRAME, 3)
    m.column(CX, CY, 31.6, .9, .35, FRAME, 12, phase=radians(16))

    # Stair and lift cores behind the rotunda.
    m.box(1.55, 9.6, 8.0, 5.4, 5.6, 21.3, WALL, bottom=False)
    m.box(19.6, 3.8, 8.0, 8.6, 6.0, 21.3, LIME, bottom=False)
    m.box(1.55, 9.6, 29.3, 5.9, 6.1, .35, RIM)
    m.box(19.6, 3.8, 29.3, 9.0, 6.4, .35, RIM)
    # Low eastern and southern terraces seen on the survey.
    m.box(22.0, -5.8, 8.0, 2.8, 12.8, 11.1, WALL, bottom=False)
    m.prism([(9, -22.8), (19.8, -22.8), (19.8, -15), (15, -18.5)], 8.0, 12.2,
            WALL, cap=ROOF)

    annex(m)
    monitor(m)


def annex(m):
    """The limestone tower of 1992, mostly blank behind the rotunda."""
    x0, x1, y0, y1, top = 8.15, 19.15, 6.95, 37.05, 41.2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -3, top, LIME, cap=ROOF)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, top, wall.length+.3, .5, .55, RIM)
    m.box(13.6, 27, top, 6.4, 11, 2.2, "b4ad9c", bottom=False)
    m.box(13.6, 12.5, top, 4.6, 5, 1.3, "a9a293", bottom=False)

    south, east, north, west = (m.wall(a, b) for a, b in zip(ring, ring[1:]+ring[:1]))
    if m.detail:
        for wall in (south, east, north, west):
            cols = max(2, round(wall.length/2.75))
            for i in range(1, cols):
                wall.panel(wall.length*i/cols, 0, .08, top, JOINT, .03)
            for k in range(1, 15):
                wall.panel(wall.length/2, k*2.75, wall.length, .08, JOINT, .045)
    # Office windows: east towards Madison and the north end. Few are lit.
    for wall, bays, seed in ((east, 9, 0), (north, 3, 2)):
        for floor in range(9):
            for i in range(bays):
                z = 5.5+floor*3.85
                s = wall.length*(i+.5)/bays
                on = (floor*5+i*3+seed) % 11 in (0, 4)
                if on:
                    wall.panel(s, z, 1.75, 1.55, PANE, .09)
                elif m.detail:
                    wall.panel(s, z, 1.75, 1.55, SLOT, .09)
        if not m.detail:
            for i in range(bays):
                wall.panel(wall.length*(i+.5)/bays, 5.5, 1.75, 32.35, SLOT, .06)
    # One narrow strip of glazing on the park-facing side, above the dome.
    for floor in range(4):
        west.panel(3.2, 27+floor*3.3, 1.2, 2.2, PANE if floor == 2 else SLOT, .09)


def monitor(m):
    """The small round north wing, with its hexagonal roof and stair shaft."""
    n = 40 if m.detail else 20
    x, y = -3.0, 28.6
    m.column(x, y, -3, 6.5, 7.5, WALL, n, cap=False)
    m.column(x, y, 4.5, 7.3, 3.5, CREAM, n, 7.7, cap=False)
    m.column(x, y, 8.0, 7.85, .6, RIM, n, cap=ROOF)
    # Third storey with round-headed windows, then the square terrace slab.
    m.column(x, y, 8.6, 7.0, 2.7, WALL, n, cap=False)
    for i in range(16):
        a = tau*(i+.5)/16
        u, v = cos(a), sin(a)
        wall = m.wall((x+7.05*u+v*.6, y+7.05*v-u*.6), (x+7.05*u-v*.6, y+7.05*v+u*.6))
        paint = PANE if i in (6, 8, 13) else SLOT
        if m.detail:
            wall.arch(.6, 8.75, .95, 2.15, paint, .09, 6)
        else:
            wall.panel(.6, 8.75, .95, 2.0, paint, .09)
    m.column(x, y, 11.3, 7.9, .6, RIM, n, cap=ROOF)

    hexagon = circle(x, y, 4.3, 6, radians(30))
    m.prism(hexagon, 11.9, 14.3, WALL, cap=False)
    for a, b in zip(hexagon, hexagon[1:]+hexagon[:1]):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 12.3, wall.length-.7, 1.35, GLASS, .06)
        m.tri((*a, 14.3), (*b, 14.3), (x, y, 15.4), metal("9fa9a4"))
        m.beam((*a, 14.35), (x, y, 15.45), .12, FRAME, 3)
        if m.detail:
            for k in range(4):
                s = wall.length*(k+.5)/4
                p, q = wall.pt(s-.42, 13.98, .07), wall.pt(s+.42, 13.98, .07)
                m.tri(p, q, wall.pt(s, 14.27, .07), SHADE)
                m.tri(q, p, wall.pt(s, 13.68, .07), SHADE)

    # Almond-shaped stair shaft breaking through the roof.
    almond = [(-3.6, 19.6), (-2, 21.7), (-1.4, 24.6), (-1.9, 27.3), (-3.6, 29.6),
              (-5.3, 27), (-5.85, 24.6), (-5, 21.2)]
    m.prism(almond, 8.0, 16.1, WALL, cap=ROOF)
    m.edge(almond, 16.1, .18, RIM, 3)

    # Flat-roofed galleries joining the monitor to the tower.
    m.box(3.35, 21.6, 8.0, 9.5, 14.8, 7.3, WALL, bottom=False)
    m.box(3.35, 21.6, 15.3, 9.9, 15.2, .35, RIM)
    m.box(6.4, 33, -3, 3.6, 7.8, 9.0, WALL, top=RIM)
    m.box(-8.4, 14, 8.0, 4.8, 13.6, 1.5, WALL, top=ROOF, bottom=False)
    gallery = m.wall((-1.4, 29), (-1.4, 14.2))
    for i in range(4):
        if i == 2 or m.detail:
            gallery.panel(3+i*2.8, 11.2, 1.6, 2.2, PANE if i == 2 else SLOT, .09)
