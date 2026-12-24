"""Four-floor office house between two towers, with a stepped glass rear."""
from math import cos, pi
from art import ashlar, brick, glass, metal, rectangle, window

PLACE = dict(name="219 East 46th Street", at=[-73.97150545, 40.75308195],
             angle=-29.01, group="tower", detail=60,
             view=[0, -5, 7, 19.7, 50, 26], anchor=[0, -3, 18],
             replace=[[0, 0, 7, 9]])

W, FRONT, REAR = 6.24, -9.55, 5.6     # half width, street wall, upper rear wall
ROOF, TERRACE = 13.45, 4.3
FLOORS = [4.3, 7.35, 10.4]            # sills are set from these slabs
STONE = ashlar("d3c8b4")
TRIM = "e3dacb"
BASE = "8f8880"
BUFF = brick("b9aa97")
PAVING = "c6b8a2"
DARK = metal("424a50")
STEEL = metal("b4bbbd")
PANES = [glass(c) for c in ("4d6570", "465d69", "557079")]
ROOM = window("8f7a5c")
# (facade, floor, bay) kept identical at both levels of detail.
LIT = {("s", 0, 3), ("s", 1, 0), ("s", 2, 2), ("n", 0, 1), ("n", 2, 4)}


def pane(side, floor, bay):
    return ROOM if (side, floor, bay) in LIT else PANES[(floor*2+bay) % 3]


def opening(m, w, s, z, width, height, paint, mullions=1, out=.04):
    w.panel(s, z, width, height, paint, out)
    if not m.detail:
        return
    w.box(s, z-.14, width+.3, .24, .14, TRIM, out+.08)
    w.box(s, z+height, width+.2, .16, .16, TRIM, out+.05)
    for k in range(mullions):
        w.panel(s+width*((k+1)/(mullions+1)-.5), z, .07, height, DARK, out+.035)
    w.panel(s, z+height*.68, width, .06, DARK, out+.04)


def street(m):
    w = m.wall((-W, FRONT), (W, FRONT))
    c = w.length/2
    # Raised front parapet and the shallow central bay.
    m.box(0, FRONT+.4, ROOF, 2*W, .8, 1.9, STONE, top=TRIM, bottom=False)
    m.box(0, FRONT-.2, 3.85, 5, .4, 9.95, STONE, top=TRIM, bottom=False)
    bay = m.wall((-2.5, FRONT-.4), (2.5, FRONT-.4))
    for j, z in enumerate(FLOORS):
        for k, s in enumerate((1.9, w.length-1.9)):
            opening(m, w, s, z+.75, 2.1, 1.75, pane("s", j, k*4))
        for k in range(3):
            bay.panel(.93+1.57*k, z+.45, 1.45, 2.2, pane("s", j, k+1), .04)
        if m.detail:
            bay.box(2.5, z+.28, 4.75, .16, .16, TRIM, .08)
            bay.box(2.5, z+2.66, 4.75, .12, .12, TRIM, .06)
            for k in range(4):
                bay.panel(.145+1.57*k, z+.45, .1, 2.2, DARK, .075)
            for s in (1.75, w.length-1.75):
                w.panel(s, z-.12, 3.3, .13, TRIM, .05)
    # Ground floor. The entrance is centred beneath the measured canopy.
    for s in (1.85, w.length-1.85):
        w.panel(s, -.6, 3.69, 1.25, BASE, .06)
        opening(m, w, s, .95, 2.5, 2.1, PANES[0], 2)
    w.panel(c, 0, 4.6, 3.35, glass("394b54"), .05)
    m.box(.3, -10.75, 3.45, 4.4, 2.4, .4, STEEL, top="a9aead")
    if m.detail:
        for s in (-2.25, -.85, .85, 2.25):
            w.panel(c+s, 0, .1, 3.35, STEEL, .09)
        w.panel(c, 2.45, 4.6, .1, STEEL, .1)
        w.panel(c, 0, .05, 2.45, STEEL, .1)
        w.box(c, 15.2, 2*W, .2, .17, TRIM, .1)
        for x in (-1.1, 1.7):
            m.box(x, -10.9, 3.4, .28, .28, .05, window("ffdca8"), top=False)
    m.light(.3, -10.9, 3.2, 3.2, "ffc98a")


def rear(m):
    # Second-floor terrace over the low rear range, with a glazed panel.
    m.box(0, 6.75, -1, 2*W, 2.3, 1+TERRACE, BUFF, top=PAVING, bottom=False)
    low = m.wall((W, 7.9), (-W, 7.9))
    low.box(W, TERRACE, 2*W, .22, .85, BUFF, -.11, TRIM)
    for k in range(3):
        low.panel(2.2+4.04*k, .7, 2.5, 2.4, PANES[k], .04)
    m.box(.3, 7.2, TERRACE, 4.2, .8, .35, DARK, top=glass("5c8a8c"), bottom=False)
    # The projecting glazed bay rises to a sloping top below the roof.
    a, b = (-2.35, 2.65), (REAR, 6.55)
    ring = [(a[0], b[0]), (a[1], b[0]), (a[1], b[1]), (a[0], b[1])]
    m.sides(ring, TERRACE, ring, 10, glass("506d75"))
    m.quad((a[0], b[1], 10), (a[0], b[0], 10.7), (a[1], b[0], 10.7), (a[1], b[1], 10),
           glass("66898e"))
    for x, flip in ((a[0], 1), (a[1], 0)):
        tri = [(x, b[0], 10), (x, b[0], 10.7), (x, b[1], 10)]
        m.tri(*(tri[::-1] if flip else tri), DARK)
    wall = m.wall((W, REAR), (-W, REAR))
    glazed = m.wall((a[1], b[1]), (a[0], b[1]))
    for j, z in enumerate(FLOORS):
        for k, s in enumerate((1.85, 10.55)):
            opening(m, wall, s, z+.75, 1.8, 1.7, pane("n", j, k*4))
        if j < 2 and (("n", j, 1) in LIT):
            glazed.panel(1.0, z+.3, 1.5, 2.4, ROOM, .04)
        if m.detail and j < 2:
            glazed.panel(2.5, z+2.85, 5, .16, STEEL, .06)
            for k in range(4):
                glazed.panel(.06+4.88*k/3, z, .08, 2.85, STEEL, .07)


def arc(x, reach):
    """Plan of the bowed glazing, deepest at its centre."""
    return 2.35+reach*cos(pi*(x-.35)/5.3)


def roof(m):
    # Stepped, bowed glazing between the plant and the east wall.
    n = 8 if m.detail else 4
    xs = [-1.95+4.6*i/n for i in range(n+1)]
    steps = [(2.45, ROOF, 13.95), (1.95, 13.95, 14.4), (1.4, 14.4, 14.85)]
    for r, (reach, z, top) in enumerate(steps):
        edge = [(x, arc(x, reach)) for x in xs]
        ring = [(xs[0], 1.65), (xs[-1], 1.65)] + edge[::-1]
        tint = glass(("6d8b90", "7b989b", "88a3a5")[r])
        m.prism(ring, z, top, tint, tint)
        if m.detail:
            m.rail([(x, y, top+.02) for x, y in edge], .045, STEEL, 4)
    m.box(4.45, 2.75, ROOF, 3.5, 2.2, 1.35, BUFF, top="969590", bottom=False)
    # Stair and lift block, then the louvred plant unit with two fans.
    m.box(3.6, -1.95, ROOF, 5.2, 7.1, 3.4, BUFF, top="b3a694", bottom=False)
    m.box(-3.95, 1.75, ROOF, 3.6, 4.5, 3.01, "a9adae", top="bcc0c0", bottom=False)
    m.box(-3.75, -5.5, ROOF, 4.4, .85, .5, DARK, top="d9ddd9", bottom=False)
    for x, y, s in ((-4.6, -2.5, 1.1), (-2.9, -2.9, .7), (-1.2, -1.6, .6)):
        m.box(x, y, ROOF, s, s, .65, "d2d5d2", bottom=False)
    # Low side and rear copings close the roof edge against the neighbours.
    for x in (-W+.12, W-.12):
        m.box(x, -1.75, ROOF, .24, 14, .5, BUFF, top=TRIM, bottom=False)
    for x in (-4.3, 4.45):
        m.box(x, REAR-.12, ROOF, 3.5, .24, .5, BUFF, top=TRIM, bottom=False)
    if not m.detail:
        return
    for x in (-4.8, -3.1):
        m.column(x, 3.1, ROOF+3.01, .62, .2, DARK, 12)
        m.column(x, 3.1, ROOF+3.21, .2, .06, STEEL, 8)
    for w in m.walls(rectangle(-3.95, 1.75, 3.6, 4.5)):
        for j in range(5):
            w.panel(w.length/2, ROOF+.6+.45*j, w.length-.4, .16, "7c8386", .04)
    door = m.wall((1, 1.6), (1, -5.5))
    door.panel(4.9, ROOF+.05, .95, 2.1, DARK, .04)
    for y in (-3.2, -1.7, -.2):
        m.box(.55, y, ROOF, .6, 1, .9, "c8cbc9", bottom=False)


def build(m):
    # One surface per wall. Stone faces the street, plain masonry the rest.
    plan = rectangle(0, (FRONT+REAR)/2, 2*W, REAR-FRONT)
    for i, w in enumerate(m.walls(plan)):
        w.panel(w.length/2, -1, w.length, 1+ROOF, BUFF if i else STONE, 0)
    m.cap(plan, ROOF, PAVING)
    street(m)
    rear(m)
    roof(m)
