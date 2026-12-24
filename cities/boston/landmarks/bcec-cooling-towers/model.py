"""Twin cooling towers beside the convention center, off the South Boston haul road.

X runs northeast along the pair, Y northwest toward the rail spur. Tower
squares come from Boston's 3D survey; deck, stack, walkway, stair and pipe
heights from 2021 USGS lidar. Casing joints, louvers, legs and bracing are
drawn estimates.
"""
from math import cos, sin, tau
from art import circle, rectangle

SIZE = 7.3
TOWERS = ((-9.5, -.16), (9.5, .16))
DECK = 7.72   # fan deck
RIM = 9.58    # top of the fan stack
GRATE = 7.68  # walkway between the decks
PAD = .38

PLACE = dict(name="Convention Center Cooling Towers", at=[-71.0467129, 42.3472493],
             angle=48.3, group="building", view=[0, 0, 3.6, 20.0, 52, 74],
             anchor=[0, 0, 10.4], detail=70,
             replace=[[x, y, 6, 6] for x, y in TOWERS])

# Unlit paint, a little deeper than the real cream because custom models are
# shaded lighter than their neighbors at night.
CREAM = "c2bdae"
TOP = "cfcabc"
JOINT = "aea99b"
STEEL = "929a9a"
GRATING = "a1a6a5"
PIPE = "d6d9d5"
CONCRETE = "a39c8d"
SHADE = "38423d"


def fan(m, x, y):
    n = 32 if m.detail else 16
    outer, inner = circle(x, y, 2.62, n), circle(x, y, 2.4, n)
    lip = circle(x, y, 2.54, n)
    m.sides(outer, DECK, lip, RIM, CREAM)
    m.cap(lip, RIM, "dedacd", holes=[inner[::-1]])
    m.sides(inner[::-1], 8.35, inner[::-1], RIM, "777b6b")
    m.cap(inner, 8.35, "3e4530")
    # Six pale blades with a small pitch around a broad hub.
    for i in range(6):
        a = tau*(i+.25)/6
        c, s = cos(a), sin(a)
        def at(r, w, z):
            return x+r*c-w*s, y+r*s+w*c, z
        m.quad(at(.5, -.24, 8.88), at(2.27, -.34, 8.92),
               at(2.27, .34, 9.07), at(.5, .24, 9.08), "d3d8d2")
    m.column(x, y, 8.35, .56, .77, "f0f1eb", 14 if m.detail else 8)


def railing(m, a, b, z, posts):
    """Two thin rails and their stanchions."""
    for h in (.55, 1.05):
        m.beam((*a, z+h), (*b, z+h), .028, STEEL, 3)
    for i in range(posts+1):
        t = i/posts
        x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
        m.beam((x, y, z), (x, y, z+1.05), .028, STEEL, 3)


def tower(m, x, y):
    ring = rectangle(x, y, SIZE, SIZE)
    core = rectangle(x, y, SIZE-.5, SIZE-.5)
    # Basin, recessed air inlets on four sides, then the panelled casing.
    m.prism(rectangle(x, y, SIZE+.16, SIZE+.16), 0, 1.12, CONCRETE)
    m.prism(core, 1.12, 3.3, SHADE, cap=False)
    crown = rectangle(x, y, SIZE-.36, SIZE-.36)
    m.sides(ring, 3.3, ring, DECK-.2, CREAM)
    m.cap(ring[::-1], 3.3, JOINT)
    m.sides(ring, DECK-.2, crown, DECK, TOP)
    m.cap(crown, DECK, TOP, holes=[circle(x, y, 2.6, 32 if m.detail else 16)])
    for px, py in ring:
        m.box(px+(.16 if px < x else -.16), py+(.16 if py < y else -.16),
              1.12, .32, .32, 2.18, CREAM, top=False, bottom=False)
    for w in m.walls(ring):
        # Inlet slats read as a few broad bands from afar.
        rows = 6 if m.detail else 3
        for i in range(rows):
            z = 1.28+i*2.02/rows
            w.box(SIZE/2, z, SIZE-.66, .09, .7/rows, "a9ada2", -.12)
        for i in range(1, 4):
            w.box(SIZE*i/4, 1.12, .17, .2, 2.18, CREAM, -.1)
        if m.detail:
            for i in range(1, 8):
                w.panel(SIZE*i/8, 3.36, .07, DECK-3.62, JOINT, .025)
            w.box(SIZE/2, 5.42, SIZE, .07, .11, JOINT, .035)
            w.box(SIZE/2, 3.3, SIZE, .09, .16, JOINT, .045)
    fan(m, x, y)
    if m.detail:
        q = SIZE/2-.26
        inside = 1 if x < 0 else -1
        far = x-inside*q
        near = x+inside*q
        railing(m, (far, y-q), (far, y+q), DECK, 6)
        railing(m, (far, y-q), (near, y-q), DECK, 6)
        railing(m, (far, y+q), (near, y+q), DECK, 6)
        railing(m, (near, y-1.2), (near, y+q), DECK, 5)
        # Service box on the southeast side of each stack, same way round.
        m.box(x+.2, y-3.02, DECK, .7, .6, 1.05, "a6aaa3")
        for side in (-1, 1):
            m.beam((far, y+side*3, DECK), (far, y+side*3, 10.35), .035, STEEL, 4)


def platform(m):
    """Raised pipe platform and the catwalk that joins the two fan decks."""
    west, east, south, north = -2.1, 2.3, -3.75, 3.85
    mid = (west+east)/2
    wings = ((-5.85, west), (east, 5.85))
    m.box(mid, .05, GRATE-.1, east-west, north-south, .1, GRATING)
    for a, b in wings:
        m.box((a+b)/2, -2.58, GRATE-.1, b-a, 2.34, .1, GRATING)
    # Frame stands just proud of the grating so its grid reads from above.
    for y in (south+.08, -1.3, 1.25, north-.08):
        m.box(mid, y, GRATE-.36, east-west+.06, .16, .4, STEEL)
    for x in (west+.08, mid, east-.08):
        m.box(x, .05, GRATE-.34, .15, north-south, .39, STEEL)
    for a, b in wings:
        for y in (south+.08, -1.48):
            m.box((a+b)/2, y, GRATE-.34, b-a, .13, .38, STEEL)
    for x in (west+.1, east-.1):
        for y in (south+.1, .05, north-.1):
            m.box(x, y, PAD, .2, .2, GRATE-PAD-.3, STEEL, top=False, bottom=False)
        if m.detail:
            for a in (south+.1, north-.1):
                m.beam((x, a, PAD+.2), (x, .05, GRATE-.5), .055, STEEL, 4)
    if m.detail:
        railing(m, (west, -1.4), (west, north), GRATE, 5)
        railing(m, (west, north), (east, north), GRATE, 4)
        # The east rail stops where the last stair flight arrives.
        railing(m, (east, -1.4), (east, 2.3), GRATE, 4)
        railing(m, (-5.85, south), (5.85, south), GRATE, 9)
        railing(m, (-5.85, -1.4), (west, -1.4), GRATE, 3)
        railing(m, (east, -1.4), (5.85, -1.4), GRATE, 3)


# Switchback stair levels and turns, all read from lidar.
INNER, OUTER = 2.85, 4.43
LOW, REST, HIGH = 1.72, 3.95, 6.27


def flight(m, y, x0, z0, x1, z1):
    for side in (-.5, .5):
        m.beam((x0, y+side, z0-.08), (x1, y+side, z1-.08), .1, STEEL, 4)
        if m.detail:
            m.beam((x0, y+side, z0+1), (x1, y+side, z1+1), .028, STEEL, 3)
            for i in range(4):
                x, z = x0+(x1-x0)*i/3, z0+(z1-z0)*i/3
                m.beam((x, y+side, z), (x, y+side, z+1), .025, STEEL, 3)
    steps = max(2, round((z1-z0)/(.2 if m.detail else .5)))
    going = abs(x1-x0)/steps
    for i in range(steps):
        t = (i+.5)/steps
        m.box(x0+(x1-x0)*t, y, z0+(z1-z0)*t-.05, going, .96, .05, GRATING)


def landing(m, x0, x1, y0, y1, z):
    m.box((x0+x1)/2, (y0+y1)/2, z-.12, x1-x0, y1-y0, .12, GRATING)


def stairs(m):
    """Up from the pad, along the rail side, then back onto the platform."""
    flight(m, INNER, -3, PAD, -4.5, LOW)
    landing(m, -5.8, -4.5, 2.35, 4.95, LOW)
    flight(m, OUTER, -4.5, LOW, -1.1, REST)
    landing(m, -1.1, .9, 3.93, 4.95, REST)
    flight(m, OUTER, .9, REST, 4.1, HIGH)
    landing(m, 4.1, 5.8, 2.35, 4.95, HIGH)
    flight(m, INNER, 4.1, HIGH, 2.3, GRATE)
    for x, y, z in ((-4.6, 4.87, LOW), (-5.7, 4.87, LOW), (-1, 4.87, REST),
                    (.8, 4.87, REST), (4.2, 4.87, HIGH), (5.7, 4.87, HIGH),
                    (4.2, 2.43, HIGH)):
        m.box(x, y, PAD, .13, .13, z-PAD-.12, STEEL, top=False, bottom=False)
    if m.detail:
        railing(m, (-5.8, 4.93), (-4.5, 4.93), LOW, 2)
        railing(m, (-5.8, 2.35), (-5.8, 4.93), LOW, 3)
        railing(m, (-1.1, 4.93), (.9, 4.93), REST, 2)
        railing(m, (4.1, 4.93), (5.8, 4.93), HIGH, 2)
        railing(m, (5.8, 2.35), (5.8, 4.93), HIGH, 3)
        railing(m, (4.1, 2.35), (5.8, 2.35), HIGH, 2)


def pipes(m):
    n = 12 if m.detail else 7
    # White mains leave the platform, turn down and enter the ground.
    for x, z in ((-1.35, 5.85), (1.5, 6.62)):
        m.beam((x, -1.4, z), (x, -5.5, z), .46, PIPE, n)
        m.beam((x, -5.5, z), (x, -5.86, z-.36), .46, PIPE, n)
        m.beam((x, -5.86, z-.36), (x, -5.86, .1), .46, PIPE, n)
        # Rounded joints close the elbow and the drop below the platform.
        for y, h in ((-5.5, z), (-5.86, z-.36), (-1.4, z)):
            m.ellipsoid(x, y, h, .47, .47, .47, PIPE, n, 6 if m.detail else 4)
        m.beam((x, -1.4, z), (x, -1.4, PAD), .46, PIPE, n)
        if m.detail:
            for y in (-2.6, -4.6):
                m.beam((x, y-.06, z), (x, y+.06, z), .56, "c8cecb", n)
            m.column(x, -5.86, 2.35, .56, .13, "c8cecb", n)
    # Basin connections meet low headers below the platform.
    for side in (-1, 1):
        m.beam((side*5.9, -.4, 2.0), (side*1.4, -.4, 2.0), .36, PIPE, n)
        if m.detail:
            m.beam((side*3.9, -.4, 2.0), (side*4.02, -.4, 2.0), .47, "71807e", n)
            m.box(side*3.4, -.4, PAD, .3, .5, 1.3, CONCRETE)
    m.box(0, .5, PAD, 2.8, 1.7, 1.75, "a7aea8")
    m.box(-2.5, -5.2, 0, 1.15, 2.7, 2.5, "d8d3c4")
    if m.detail:
        m.box(-3.75, -5.05, 0, 1.0, 1, 1.68, "c7bfad")
        m.box(4.05, -4.6, 0, 1.25, 1, 1.05, "a7aea8")
        m.box(-2.5, -6.56, .35, .8, .03, 1.8, "a9a596")


def yard(m):
    # Extend the slab slightly below grade to meet the uneven gravel yard.
    m.box(0, .15, -.35, 28.3, 9.6, .35+PAD, CONCRETE, bottom=False)
    m.box(-.2, -5.5, -.35, 28.7, 1.7, .5, "a39b89", bottom=False)
    def barrier(x, y, w, d, h):
        a, b = rectangle(x, y, w, d), rectangle(x, y, w-(.3 if w < d else 0), d-(.3 if d < w else 0))
        m.prism(a, 0, h, "bdb9ad", roof=b)
    # Blocks leave the pipe drops clear.
    for x in (-13.5, -10.6, -8, -5.1, 3.5, 5.9, 8.8, 11.9, 15):
        barrier(x, -6.1, 1.55, .5, .95)
    for i in range(5):
        barrier(-15.4, -5.1+i*2.2, .5, 1.75, .78)


def build(m):
    yard(m)
    for x, y in TOWERS:
        tower(m, x, y)
    platform(m)
    stairs(m)
    pipes(m)
