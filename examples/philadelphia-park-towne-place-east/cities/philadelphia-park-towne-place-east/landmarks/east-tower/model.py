"""The East Tower of Park Towne Place, Philadelphia.

Local +X runs along the slab toward North 22nd Street. Local -Y is the drive
side. Zero is the grade at the west entrance and along the north lawn.
"""
from art import (ashlar, brick, clear_glass, glass, metal, pavers, rectangle,
                 warm)


PLACE = dict(name="Park Towne Place East", at=[-75.17614131, 39.96032108],
             group="attraction", angle=-36.6, view=[0, 0, 26, 18.6, 58, 10],
             detail=54, replace=[[-30.75, -10.35, 30.75, 10.35]],
             lot=dict(ground=[-40.5, -10.36, 34.5, 17.5], surface="lawn"))

HALF, DEEP = 30.75, 10.35
ROOF = 49.1
FLOORS, RISE, BASE = 18, 2.675, .35
STACKS = ((-22.45, 6.2), (19.9, 6.25))      # centre and width, both long sides
BALCONIES = (4, 5, 8, 9, 12, 13, 16, 17)    # storeys above the first, from zero
REACH = 1.6

TAN = brick("d9c9ab")
TRIM = metal("d9dedd")
SILL = metal("aab3b4")
PANE = glass("4d6a6c")
PALE = glass("7d9797")
DEEPER = glass("2f444d")
CONCRETE = ashlar("b9b7ae")
SLAB = ashlar("9b9a94")
MEMBRANE = ashlar("cbcdc8")
MARBLE = ashlar("ece9e1")
DARK = metal("4a4f50")
LAMPS = (warm("e8bd83"), warm("d6a974"), warm("cfc3a4"))


def level(k):
    return BASE+k*RISE


def ribbons(m, wall, side):
    """One continuous window band per storey, divided by bright mullions."""
    n = 52
    margin = .45
    pitch = (wall.length-2*margin)/n
    mid = wall.length/2
    for k in range(FLOORS):
        z = level(k)+.98
        wall.panel(mid, z, wall.length-2*margin, 1.44, PANE, .05)
        wall.panel(mid, z+1.44, wall.length-2*margin, .15, TRIM, .11)
        if m.detail:
            wall.panel(mid, z-.1, wall.length-2*margin, .1, SILL, .1)
            for i in range(n+1):
                wide = i % 4 == 0
                wall.panel(margin+i*pitch, z, .17 if wide else .08, 1.44,
                           TRIM if wide else SILL, .12)
        for room in range(n//4):
            code = (room*29+k*17+side*11+room*k*7) % 41
            start = room*4
            if code < 5:
                # Between one and three lites of an occupied room.
                count = 1+code % 3
                s = margin+(start+(code % 2)+count/2)*pitch
                wall.panel(s, z+.06, count*pitch-.2, 1.32, LAMPS[code % 3], .085)
            elif m.detail and code % 3 == 0:
                # Drawn blinds, dark at night.
                s = margin+(start+1+code % 3)*pitch
                wall.panel(s, z+.06, 2*pitch-.16, 1.32, PALE, .085)


def balconies(m, wall, side):
    for x, width in STACKS:
        s = HALF+x if side == 0 else HALF-x
        for k in BALCONIES:
            z = level(k)
            # Full-height glazing, lit behind only a few of the terraces.
            lit = (k*5+side*3+(x > 0)*7) % 9 == 0
            wall.panel(s, z+.05, width-.5, 2.48, DEEPER, .15)
            if lit:
                wall.panel(s-width*.2, z+.1, 1.75, 2.2, LAMPS[k % 3], .19)
            if m.detail:
                for t in (-.5, -.25, 0, .25, .5):
                    wall.panel(s+t*(width-.6), z+.05, .09, 2.48, TRIM, .23)
            slabs = (k, k+1) if k % 2 else (k,)
            for j in slabs:
                wall.box(s, level(j)-.2, width, REACH, .2, SLAB, REACH/2)
            for t in (-1, 1):
                wall.box(s+t*(width/2-.07), z, .14, REACH-.02, 1.02, CONCRETE, REACH/2)
            if m.detail:
                wall.panel(s, z+.14, width-.32, .78, clear_glass("9dbdc0"), REACH-.06)
                wall.box(s, z+.95, width-.28, .07, .07, TRIM, REACH-.06)
                for t in (-.25, 0, .25):
                    wall.box(s+t*width, z, .05, .05, .95, TRIM, REACH-.1)
            else:
                wall.panel(s, z+.1, width-.28, .85, glass("78969b"), REACH-.06)


def punched(m, wall, places, first, side):
    """Small paired sashes in the blank brick ends."""
    for k in range(first, FLOORS):
        z = level(k)+1.0
        for i, s in enumerate(places):
            on = (k*13+i*19+side*7+k*i*5) % 23 < 3
            if m.detail:
                wall.panel(s, z-.09, 2.3, 1.53, TRIM, .05)
            wall.panel(s, z, 2.12, 1.35, LAMPS[(k+i) % 3] if on else PANE, .1)
            if m.detail:
                wall.panel(s, z, .09, 1.35, TRIM, .15)


def tower(m):
    body = rectangle(0, 0, 2*HALF, 2*DEEP)
    m.prism(body, 0, ROOF, TAN, cap=MEMBRANE)
    south, east, north, west = m.walls(body)
    for side, wall in ((0, south), (1, north)):
        ribbons(m, wall, side)
        balconies(m, wall, side)
    punched(m, east, (DEEP-3.0, DEEP+.4, DEEP+3.8), 0, 0)
    punched(m, west, (DEEP-1.65, DEEP+1.97), 1, 1)
    # Bright metal coping. It stands just clear of the brick.
    for wall in (south, east, north, west):
        wall.panel(wall.length/2, ROOF-.24, wall.length+.12, .24, TRIM, .06)
    return west


def entrance(m, west):
    """The glazed west lobby and its flat canopy, both on the lawn level."""
    s = DEEP+.95
    west.panel(s, 0, 8.4, 3.0, MARBLE, .06)
    west.panel(s, .1, 6.6, 2.75, DEEPER, .12)
    west.panel(s-1.1, .15, 1.5, 2.5, LAMPS[0], .17)
    if m.detail:
        for t in (-3.3, -1.9, -.3, .3, 1.9, 3.3):
            west.panel(s+t, .1, .1, 2.75, TRIM, .22)
        west.panel(s, 2.3, 6.6, .09, TRIM, .22)
    m.box(-34.4, -.95, 2.97, 7.25, 5.3, .35, CONCRETE, top=MEMBRANE)
    for y in (-3.2, 1.3):
        for x in (-37.6, -34.2):
            m.box(x, y, .06, .22, .22, 2.91, TRIM, top=False, bottom=False)
    m.light(-34.4, -.95, 2.5, 7, "ffd49a")


def penthouse(m):
    """Machine rooms at both ends, with an open cooling well between them."""
    z, h = ROOF, 5.8
    yc, d = -.2, 7.0
    m.box(-10.45, yc, z, 14.9, d, h, TAN, top=MEMBRANE, bottom=False)
    m.box(11.25, yc, z, 5.7, d, h, TAN, top=MEMBRANE, bottom=False)
    m.box(2.7, yc, z, 11.4, d-.6, 1.05, DARK, bottom=False)
    # Screen walls leave two tall slots in view from the drive.
    for y in (yc-d/2+.13, yc+d/2-.13):
        m.box(2.45, y, z, 8.3, .26, h, TAN, bottom=False)
    m.box(1.45, -.5, z+1.05, 4.9, 4.6, 4.35, metal("9aa3a3"), top=DARK, bottom=False)
    m.column(1.45, -.5, z+5.4, 1.55, .32, metal("c3cac9"), 16 if m.detail else 8, cap=DARK)
    # The flue at the west end is the highest measured point.
    m.box(-17.3, .4, z, 3.1, .85, 7.7, CONCRETE, top=DARK, bottom=False)
    m.box(-15.0, 2.95, z+h, .7, .7, 1.2, metal("a9b0af"), bottom=False)
    m.box(9.9, -2.35, z+h, 2.0, 1.1, 1.0, metal("8c9393"), bottom=False)
    m.box(-9.2, -1.3, z+h, 1.3, 1.1, 1.0, metal("a9b0af"), bottom=False)
    m.box(-5.5, 1.2, z+h, 1.5, 1.2, 1.0, metal("a9b0af"), bottom=False)
    # A small dish on its mast beside the east machine room.
    m.box(13.6, -1.0, z+h, .14, .14, .95, DARK, bottom=False)
    m.column(13.6, -1.0, z+h+.75, .2, .32, metal("e0e3e1"), 10 if m.detail else 6, upper=.62)
    if m.detail:
        front = yc-d/2-.03
        for x in (-15.4, -12.4, -9.4, -6.4, 9.9, 12.0):
            m.box(x, front, z+.1, .07, .05, h-.2, SILL, bottom=False)
        ring = rectangle(-10.45, yc, 14.9, d)
        for wall in m.walls(ring)+m.walls(rectangle(11.25, yc, 5.7, d)):
            wall.panel(wall.length/2, z+h-.16, wall.length, .16, TRIM, .05)
        m.box(-17.94, -1.9, z, .1, 1.05, 2.15, DARK, bottom=False)
        for x, y in ((-26, 4), (-26, -5), (-21, 6.5), (20, 5), (22, -4), (26, 1)):
            m.box(x, y, z, .7, .7, .55, metal("a4abaa"), bottom=False)


def grounds(m):
    # Only the lot's own entrance paving. The public walks stay on the live map.
    m.box(-35.6, -.95, .01, 9.7, 6.4, .05, pavers("c8b79f"), bottom=False)
    for i, (x, h) in enumerate(((-24, 10), (-12.5, 12.5), (2, 11.5), (13, 13), (27, 10.5))):
        m.tree(x, 14.4+(i % 2)*.7, 0, h, "platanus")
    if m.detail:
        for x in (-9, -4.5, 0, 4.5, 9):
            m.box(x, 11.5, 0, 3.9, 1.0, .8, "61784f", bottom=False)


def build(m):
    west = tower(m)
    entrance(m, west)
    penthouse(m)
    grounds(m)
