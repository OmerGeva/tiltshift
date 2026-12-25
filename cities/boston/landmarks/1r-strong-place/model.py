"""1R Strong Place, a three-story brick house in the yard behind No. 1.
Walls follow the city footprint. The roof follows 2021 laser returns, well
below the flat block in the older survey. Local axes follow the north front.
"""
from math import cos, sin, tau
from art import ashlar, brick, edges, glass, leaf, metal, warm, window

PLACE = dict(name="1R Strong Place", group="building", order=60,
             at=[-71.0684724, 42.3607639], angle=2.6,
             view=[.4, .4, 3.9, 21.15, 29, -153], anchor=[.6, 0, 9.4],
             replace=[[0, 0, 5.4, 6.2]], detail=118, frame=360)

RING = [(-2.42, -3.31), (3.39, -3.31), (3.39, 3.83), (-2.74, 3.82)]
NORTH, SOUTH = 7.62, 8.08   # Roof membrane above the survey ground level.
SILL = .22                  # Courtyard grade beside the doors.
BRICK = brick("b37d6b")
SOLDIER = "9d6250"
STONE = ashlar("b9a894")
BLACK = "26282b"
PANEL = "34363a"
PANE = glass("3b4650")
ROOM = window("4b4a45")
MEMBRANE = "b9b6ae"
COPING = metal("5d5e5c")
IVY = (leaf("5e8443"), leaf("719a4c"), leaf("4f773d"))


def roof(y):
    return SOUTH+(NORTH-SOUTH)*(y+3.31)/7.14


def sashes(w, s, z, width, h, lights=1, occupied=None, cols=3):
    """Black timber sash, singly or as a mullioned pair, flush in the brick."""
    m = w.model
    w.panel(s, z, width, h, BLACK, .04)
    bay = width/lights
    for i in range(lights):
        a = s-width/2+(i+.5)*bay
        clear = bay-.15
        w.panel(a, z+.08, clear, h-.16, ROOM if occupied == i else PANE, .062)
        if m.detail:
            w.panel(a, z+h/2-.035, clear, .07, BLACK, .084)
            for j in range(1, cols):
                w.panel(a-clear/2+clear*j/cols, z+.08, .03, h-.16, BLACK, .079)
            for t in (.27, .74):
                w.panel(a, z+h*t-.015, clear, .03, BLACK, .079)
    if m.detail:
        w.box(s, z-.11, width+.18, .17, .11, STONE, .05)
        w.panel(s, z+h, width+.2, .22, SOLDIER, .025)


def entrance(w):
    """Six-panel door between narrow sidelights at the east end."""
    s, z = 1.03, SILL
    w.panel(s, z, 1.62, 2.24, BLACK, .045)
    for d in (-.62, .62):
        w.panel(s+d, z+.86, .22, 1.13, PANE, .07)
    if not w.model.detail:
        return
    w.box(s, z+2.24, 1.78, .16, .12, BLACK, .06)
    w.box(s, z-.12, 1.72, .5, .13, STONE, .22)
    w.panel(s, z+.03, .87, 2.08, PANEL, .066)
    for d in (-.2, .2):
        for y, h in ((.18, .56), (.89, .62), (1.65, .33)):
            w.panel(s+d, z+y, .28, h, BLACK, .083)
        w.panel(s+d*3.1, z+.12, .22, .6, PANEL, .066)
    w.box(s+.35, z+1.0, .05, .08, .07, metal("c9a45e"), .1)
    w.box(s+.2, z+2.56, .15, .17, .25, warm("e8b465"), .09)
    w.model.light(*w.xy(s+.2, .45), z+2.6, 3.2, "ffb765")


def garden_door(w):
    s, z = 5.36, SILL
    w.panel(s, z, .98, 2.12, BLACK, .045)
    w.panel(s, z+.98, .68, .94, PANE, .067)
    if w.model.detail:
        for d in (-.18, .18):
            w.panel(s+d, z+.17, .28, .65, PANEL, .067)
        w.box(s, z-.12, 1.06, .42, .13, STONE, .19)


def ivy(w):
    # Flat, irregular sprays between the openings, clear of the glass.
    for i, (s, z, r) in enumerate([
            (.32, 3.1, .29), (.72, 3.28, .34), (1.21, 3.18, .28), (1.66, 3.04, .23),
            (2.06, 2.86, .25), (2.61, 2.88, .29), (3.17, 2.92, .27), (3.71, 2.9, .3),
            (4.23, 2.97, .27), (4.79, 2.86, .28), (5.33, 2.85, .24), (5.86, 3.02, .28),
            (5.95, 3.61, .26), (5.71, 4.15, .28), (5.98, 4.7, .24), (5.89, 1.94, .17),
            (.27, 3.65, .24), (.44, 4.15, .21), (4.54, 1.62, .17), (4.62, 2.3, .22)]):
        n = 6
        rim = [w.pt(s+r*(1.18 if (i+j) % 2 else .78)*cos(tau*j/n+i),
                    z+r*(.85 if j % 2 else .58)*sin(tau*j/n+i), .055) for j in range(n)]
        for a, b in edges(rim):
            w.model.tri(w.pt(s, z, .17), a, b, IVY[i % 3])


def front(w):
    entrance(w)
    garden_door(w)
    sashes(w, 3.18, SILL+.68, 1.92, 1.32, 2, occupied=1)
    sashes(w, 3.18, 3.42, 1.92, 1.42, 2)
    sashes(w, 3.18, 5.67, 1.92, 1.22, 2, occupied=0)
    if w.model.detail:
        w.box(3.18, SILL-.2, 2.35, .62, .44, brick("9a6652"), .34, top="59713f")
        w.model.beam(w.pt(6.03, .1, .07), w.pt(6.03, NORTH-.1, .07), .045, BLACK, 5)
        ivy(w)


def build(m):
    # Sloped roof plane, below a thin edge that conceals the membrane.
    for a, b in edges(RING):
        za, zb = roof(a[1])+.16, roof(b[1])+.16
        m.quad((*a, -1.25), (*b, -1.25), (*b, zb), (*a, za), BRICK)
    m.quad(*[(x, y, roof(y)) for x, y in RING], MEMBRANE)
    inner = [(-2.2, -3.09), (3.17, -3.09), (3.17, 3.61), (-2.51, 3.6)]
    for (a, b), (c, d) in zip(edges(RING), edges(inner)):
        top = [(*p, roof(p[1])+.16) for p in (a, b, d, c)]
        m.quad(*top, COPING)
        m.quad((*d, roof(d[1])), (*c, roof(c[1])), top[3], top[2], COPING)

    south, east, north, west = m.walls(RING)
    front(north)
    # Side and rear openings are restrained estimates, not a photo survey.
    sashes(east, 4.98, 3.46, .82, 1.32)
    sashes(east, 4.98, 5.77, .82, 1.16, occupied=0)
    sashes(east, 2.02, 5.77, .82, 1.16)
    sashes(south, 4.25, 1.98, 1.24, .58, cols=4)
    sashes(south, 4.25, 3.72, .86, 1.3, occupied=0)
    sashes(south, 4.25, 6.08, .86, 1.2)

    # Raised box and party-wall chimney from laser returns.
    m.box(-1.66, -2.42, 7.9, 1.42, 1.12, .52, metal("c9c8c1"), bottom=False)
    m.box(-2.12, 2.05, 7.6, .56, 1.5, 1.88, BRICK, bottom=False)
    m.box(-2.12, 2.05, 9.48, .68, 1.62, .11, STONE)
    # Dark hatch noted in the overhead photos, placed by eye.
    m.box(2.22, .62, roof(.62)-.03, 1.02, 1.02, .2, COPING, top=glass("3e4b50"), bottom=False)
    if m.detail:
        for y in (1.55, 2.5):
            m.column(-2.12, y, 9.59, .13, .61, "a9674e", 8, .11)
        m.column(-.42, -2.35, roof(-2.35), .1, .5, metal("b8bab6"), 7)
        m.column(1.4, -1.35, roof(-1.35), .07, .37, metal("b8bab6"), 6)
