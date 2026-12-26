"""Miller Theater, Philadelphia. Office block, auditorium and stage house.

The origin is at the middle of the Broad Street wall, with the street on the
negative Y side and Bach Place on the negative X side. Extents and roof levels
follow the 2015 federal lidar. The front follows its appearance in 2025, after
the arched pediment gave way to a straight parapet. Signs stay blank.
"""
from math import sqrt

from art import (ashlar, brass, brick, glass, lit, metal,
                 warm)

PLACE = dict(
    name="Miller Theater",
    at=[-75.16485085, 39.94759426],
    angle=81.1,
    group="attraction",
    view=[0, 19, 12, 19.15, 58, 243],
    detail=60,
    replace=[[[-12.2, 0], [12.2, 0], [12.2, 21], [15.3, 21], [15.3, 61.2],
              [11.4, 61.2], [11.4, 66.1], [-12.2, 66.1]]],
    lot=dict(ground=[[-13.2, -1.1], [13.2, -1.1], [13.2, 20], [15.9, 20], [15.9, 61.8],
                     [12.2, 61.8], [12.2, 66.5], [-13.2, 66.5]], surface="plaza"),
)

STONE = ashlar("e5dfcd")
CREAM = "e6e0cf"
PALE = "d2cbb9"
GRAY = "8d8983"
BASE = "77726c"
SIDE = brick("c9b39d")
WALL = brick("a88670")
RED = brick("96594a")
COPING = "c9c5bb"
ROOF = "a9acad"
DARK_ROOF = "65686a"
WHITE = "dedfdb"
STEEL = metal("83888a")
IRON = metal("43474a")
FRAME = "33363a"
PANE = glass("4d5d69")
ROOM = warm("4d5d69")
BLACK = metal("2b2a2d")
GOLD = brass("cfa24c")
WOOD = "6b4027"
GLOW = lit("ffcf83")

FRONT, NOTCH = 0, .35             # wing and center wall planes
DEPTH = 19.0                      # back of the office block
DECK, PARAPET = 26.75, 27.8
CORNICE = 28.15
STAGE0, STAGE1 = 46.3, 61.2
FLOORS = [7.35, 10.55, 13.75, 16.95, 20.15, 23.5]
WING = 8.7                        # center of each wing
BAYS = [-4.05, 0, 4.05]

# Occupied rooms, by floor and bay. Most of the block is dark at night.
FRONT_LIT = {(0, 1), (0, 3), (1, 0), (2, 4), (3, 1), (3, 2), (5, 3)}
SIDE_LIT = {(0, 2), (2, 1), (4, 0)}


def pane(m, w, s, z, width, h, parts, on, out=.06):
    w.panel(s, z, width, h, FRAME, out)
    w.panel(s, z+.1, width-.2, h-.2, ROOM if on else PANE, out+.05)
    if m.detail:
        for i in range(1, parts):
            w.panel(s-width/2+width*i/parts, z+.1, .08, h-.2, FRAME, out+.1)


def tray(m, ring, inner, z, deck, top, wall, roof, cap=COPING):
    """Walls that rise above a flat roof, with a coping."""
    if isinstance(wall, list):
        for (a, b), tint in zip(zip(ring, ring[1:]+ring[:1]), wall):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    else:
        m.prism(ring, z, top, wall, cap=False)
    m.cap(ring, top, cap, holes=[inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, cap)
    m.cap(inner, deck, roof)


def block(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def solid(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def wing(m, w, side):
    c = 12+side*WING
    # Dark plinth with a rounded top course. The office door cuts the north one.
    for s, width in ([(c, 6.6)] if side < 0 else [(c-2.2, 2.2), (c+2.2, 2.2)]):
        w.box(s, 0, width, .4, 2.35, BASE)
        w.box(s, 2.35, width+.08, .62, .3, GRAY)
    # Slender recessed-looking strips and the tall window bay.
    for d in (-2.2, 2.2):
        w.panel(c+d, 3.5, .46, 18.3, GRAY, .06)
        w.box(c+d, 3.05, .6, .5, .5, GRAY)
        if m.detail:
            w.panel(c+d, 2.72, .34, .3, GLOW, .33)
    w.panel(c, 6.9, 2.75, 15.05, GRAY, .06)
    column = 0 if side < 0 else 4
    for i, z in enumerate(FLOORS):
        pane(m, w, c, z, 2.1, 1.9, 2, (i, column) in FRONT_LIT, .12)
        if m.detail and 0 < i < 5:
            w.box(c, z-.13, 2.4, .3, .12, PALE, .1)
    if side > 0:
        w.panel(c, .05, 2.2, 2.85, FRAME, .06)
        for d in (-.48, .48):
            w.panel(c+d, .2, .84, 2.5, ROOM, .12)
        w.arch(c, 3.0, 2.3, 1.25, GRAY, .06, 10 if m.detail else 5)
    # Lower entablature, attic panels and the bracketed main cornice.
    w.box(c, 22.1, 6.7, .3, .5, CREAM)
    w.box(c, 22.6, 6.95, .7, .3, PALE)
    w.box(c, 22.9, 7.2, 1.0, .35, CREAM)
    for d in (-2.15, 2.15):
        w.panel(c+d, 23.6, 1.35, 2.3, GRAY, .06)
        w.panel(c+d, 23.8, .85, 1.9, CREAM, .11)
        if m.detail:
            w.panel(c+d, 24.0, .5, 1.5, PALE, .16)
    outer = side*12
    inner = side*5.4
    for grow, front, z0, z1, tint in ((.12, .15, 26.25, 26.6, CREAM), (.38, .72, 26.95, 27.4, PALE),
                                      (.7, 1.15, 27.4, CORNICE, CREAM)):
        a, b = sorted((outer+side*grow, inner-side*grow*.6))
        solid(m, a, b, -front, 1.3, z0, z1, tint, top=COPING, bottom=True)
    solid(m, *sorted((outer, inner)), 0, 1.3, 26.6, 26.95, CREAM, top=False)
    if m.detail:
        for i in range(8):
            w.box(c-3.05+i*6.1/7, 26.52, .24, 1.0, .43, PALE)
        for i in range(3):
            w.panel(c-1.9+1.9*i, 22.2, .3, .3, GRAY, .2)


def center(m, w):
    """Three wide bays between the wings. s runs across 10.8 m."""
    mid = 5.4
    for b, x in enumerate(BAYS):
        s = mid+x
        w.panel(s, 21.95, 3.0, 3.9, GRAY, .05)
        w.panel(s, 22.35, 2.5, .8, CREAM, .1)
        for i in range(1, 6):
            pane(m, w, s, FLOORS[i], 2.55, 1.9, 3, (i, b+1) in FRONT_LIT, .1)
        for i in range(1, 4):
            w.panel(s, FLOORS[i]+2.2, 2.2, .72, PALE, .05)
            if m.detail:
                w.panel(s, FLOORS[i]+2.3, 1.9, .52, GRAY, .09)
                w.panel(s, FLOORS[i]+2.36, 1.72, .4, CREAM, .13)
        pane(m, w, s, FLOORS[0], 2.95, 1.9, 3, (0, b+1) in FRONT_LIT, .1)
    for x in (-2.03, 2.03):
        s = mid+x
        w.box(s, 21.5, 1.02, .2, 4.4, CREAM)
        w.panel(s, 21.8, .5, 1.2, GRAY, .15)
        w.panel(s, 24.0, .45, 1.5, PALE, .15)
        if m.detail:
            # A chain of brick diamonds runs down each pier.
            for i in range(12):
                z = 11.2+i*.84
                w.model.quad(w.pt(s, z, .05), w.pt(s+.3, z+.4, .05),
                             w.pt(s, z+.8, .05), w.pt(s-.3, z+.4, .05), PALE)
    if m.detail:
        for i in range(13):
            s = .6+i*.8
            w.model.quad(w.pt(s, 9.45, .05), w.pt(s+.36, 9.9, .05),
                         w.pt(s, 10.35, .05), w.pt(s-.36, 9.9, .05), PALE)
    w.panel(mid, 5.95, 10.6, 1.05, GRAY, .05)
    for i in range(5):
        w.panel(1.15+i*2.125, 6.1, 1.7, .75, CREAM, .1)
    w.box(mid, 26.2, 10.8, .25, .16, PALE)
    # Straight parapet between the cornices, with its pale metal cap.
    solid(m, -5.1, 5.1, NOTCH-.05, 1.5, 26.75, 28.0, CREAM, top=WHITE)


def entrance(m, w):
    mid = 5.4
    w.panel(mid, 0, 10.8, 3.3, "a08a80", .05)
    w.panel(mid, 0, 7.1, 3.05, WOOD, .1)
    for i in range(10):
        w.panel(mid-3.15+.7*i, .55, .46, 1.75, ROOM if i % 3 else PANE, .15)
        if m.detail:
            w.panel(mid-3.15+.7*i, 2.5, .56, .38, ROOM, .15)
    for x in (-4.5, 4.5):
        w.panel(mid+x, .4, 1.5, 2.55, GOLD, .1)
        w.panel(mid+x, .54, 1.2, 2.27, BLACK, .15)


def marquee(m):
    front, half, arch = -3.18, 5.5, 3.48
    solid(m, -half, half, front+.15, .3, 3.3, 3.75, BLACK, top=DARK_ROOF)
    # Glowing fringe below the blank fascia.
    solid(m, -half+.05, half-.05, front+.05, .2, 3.06, 3.3, GLOW, top=False, bottom=True)
    m.quad((-half+.35, .1, 3.03), (half-.35, .1, 3.03),
           (half-.35, front+.35, 3.03), (-half+.35, front+.35, 3.03), "8d7b68")
    for x in (-half, half):
        solid(m, x-.1, x+.1, front, .25, 3.3, 4.18, BLACK)
    for x in (-1, 1):
        a, b = sorted((x*arch, x*half))
        solid(m, a, b, front, front+.2, 3.3, 4.18, BLACK)
    n = 14 if m.detail else 8

    def upper(x):
        r = (arch**2+1.13**2)/(2*1.13)
        return 5.38-r+sqrt(r*r-x*x)

    def lower(x):
        return 3.3+max(0, .5*(1-(x/1.85)**2))

    xs = [-arch+2*arch*i/n for i in range(n+1)]
    y0, y1 = front-.12, front+.2
    for a, b in zip(xs, xs[1:]):
        m.quad((a, y0, lower(a)), (b, y0, lower(b)), (b, y0, upper(b)), (a, y0, upper(a)), BLACK)
        m.quad((b, y1, lower(b)), (a, y1, lower(a)), (a, y1, upper(a)), (b, y1, upper(b)), BLACK)
        m.quad((a, y0, upper(a)), (b, y0, upper(b)), (b, y1, upper(b)), (a, y1, upper(a)), BLACK)
    for x in (-arch, arch):
        solid(m, x-.06, x+.06, y0, y1, 3.3, 4.27, BLACK)
    m.box(0, front, 5.36, 1.5, .24, .26, GOLD)
    if m.detail:
        m.box(0, front, 5.62, .7, .2, .16, GOLD)
        # Thin edges frame each blank panel.
        w = m.wall((-half, front), (half, front))
        for s in (1.01, 9.99):
            for z in (3.38, 4.06):
                w.panel(s, z, 1.8, .05, GOLD, .04)
        for i in range(23):
            m.box(-5.28+.48*i, front-.02, 2.98, .1, .1, .1, GOLD)
        for x in (-5.0, -2.6, 2.6, 5.0):
            m.wire((x, front+.4, 3.8), (x, NOTCH, 6.0), .025, IRON)
    m.light(-3.4, -2.2, 2.9, 5.5, "ffc27a")
    m.light(3.4, -2.2, 2.9, 5.5, "ffc27a")


def poles(m):
    """Three slanted poles with plain furled flags."""
    for x in BAYS:
        a, b = (x, NOTCH, 9.5), (x, -2.1, 10.5)
        m.beam(a, b, .06, IRON, 4)
        m.beam((x, -.6, 9.8), (x, -2.0, 10.36), .17, "2d3a55", 5 if m.detail else 4, .1)


def office_sides(m):
    north = m.wall((12, 0), (12, DEPTH))
    south = m.wall((-12, DEPTH), (-12, 0))
    for w, flip in ((north, False), (south, True)):
        w.panel(DEPTH/2, 26.0, DEPTH, .2, PALE, .05)
        # Stone quoins turn the corner from the front.
        w.panel(DEPTH-.45 if flip else .45, 2.6, .9, 19.5, STONE, .05)
        w.panel(DEPTH/2, 6.55, DEPTH, .16, PALE, .055)
        for i, z in enumerate(FLOORS):
            for j, at in enumerate((3.2, 9.5, 15.6)):
                s = DEPTH-at if flip else at
                if i == 0 and j == 1:
                    w.panel(s, z, 1.8, 1.9, IRON, .06)
                    continue
                pane(m, w, s, z-.15*j, 1.8, 1.9, 2, (i, j+flip) in SIDE_LIT)


def office_roof(m):
    # Main penthouse, the higher north room and the elevator bulkhead.
    solid(m, -5.3, 3.5, 6.9, 14.2, DECK, 29.6, ROOF, top=WHITE)
    solid(m, 3.5, 9.3, 6.8, 11.2, DECK, 31.2, ROOF, top=WHITE)
    solid(m, 3.5, 9.3, 11.2, 13.9, DECK, 29.9, ROOF, top=WHITE)
    solid(m, 9.3, 10.6, 7.8, 9.6, DECK, 28.6, STEEL)
    solid(m, -2.9, 2.4, 14.7, 18.4, DECK, 32.6, RED, top=ROOF)
    solid(m, -5.6, -2.9, 14.9, 16.4, 31.75, 31.95, STEEL)
    for y in (15.0, 16.3):
        m.beam((-5.5, y, DECK), (-5.5, y, 31.8), .07, STEEL, 4)
    # Cooling unit on a steel frame at the south end.
    solid(m, -11.3, -7.4, 8.4, 12.2, 28.0, 29.55, STEEL, top=IRON, bottom=True)
    for x in (-11.1, -7.6):
        for y in (8.6, 12.0):
            m.beam((x, y, DECK), (x, y, 28.0), .09, STEEL, 4)
    if m.detail:
        for i in range(2):
            for j in range(3):
                m.column(-10.5+1.1*j+.1, 9.4+1.8*i, 29.55, .44, .12, STEEL, 10, cap=IRON)
        for x, y in ((-10.6, 2.7), (-7.6, 2.7), (8.0, 2.7), (10.4, 2.7), (6, 17)):
            m.box(x, y, DECK, .5, .5, .5, STEEL)


def auditorium(m):
    north = (12.2, DEPTH), (12.2, STAGE0)
    # Walls carry one parapet. The roof steps down toward the stage.
    for (a, b) in (north, ((-12.2, STAGE0), (-12.2, DEPTH))):
        w = m.wall(a, b)
        top = 21.95
        for y0, y1, z in ((DEPTH, 30.2, top), (30.2, 36, 21.0), (36, 41, 20.3), (41, STAGE0, 19.8)):
            solid(m, *sorted((a[0], a[0]-.5 if a[0] > 0 else a[0]+.5)), y0, y1, 0, z, WALL, top=COPING)
        if m.detail:
            for i in range(6):
                w.box(2.3+i*4.5, .0, .8, .3, 17.5, WALL)
    solid(m, -11.7, 11.7, DEPTH, 30.2, 19.5, 21.05, DARK_ROOF)
    solid(m, -11.7, 11.7, 30.2, 36, 19, 19.95, DARK_ROOF)
    solid(m, -11.7, 11.7, 36, 41, 18.5, 19.3, DARK_ROOF)
    m.quad((-11.7, 41, 19.1), (11.7, 41, 19.1), (11.7, STAGE0, 17.7), (-11.7, STAGE0, 17.7), DARK_ROOF)
    # Long air handler crossing the roof from the Bach Place side.
    solid(m, -11.6, 1.6, 25.2, 29.8, 21.05, 23.1, IRON)
    solid(m, -11.6, 1.2, 26.1, 28.9, 23.1, 25.5, STEEL)
    if m.detail:
        for i in range(8):
            m.box(-10.8+1.6*i, 27.5, 25.5, .9, 2.0, .12, "9c7f6d" if i % 3 == 1 else IRON)
    for x, y, z in ((8.3, 24, 21.05), (5.0, 28, 21.05), (4.0, 38.5, 19.3), (-4.3, 38.6, 19.3), (-6.4, 20.8, 21.05)):
        m.box(x, y, z, 1.0, 1.0, .75, RED)
    solid(m, 6.4, 8.6, 19.2, 21.2, 21.05, 22.1, STEEL)


def galleries(m):
    """Roofed exit balconies that overhang both sides. Tops are measured."""
    for side, steps in ((-1, ((21, 24.2, 11.9), (24.2, 26.7, 12.8), (26.7, 45, 15.15), (45, 49.5, 12.6))),
                        (1, ((21, 25, 12.9), (25, 28.5, 15.45), (28.5, 36.6, 12.85)))):
        a, b = sorted((side*12.2, side*13.55))
        for y0, y1, z in steps:
            solid(m, a, b, y0, y1, z-.18, z, STEEL, bottom=True)
            solid(m, a, b, y0, y1, z-2.85, z-2.7, IRON, bottom=True)
            for y in (y0+.1, y1-.1):
                m.beam((side*13.45, y, z-2.8), (side*13.45, y, z-.1), .05, IRON, 4)
            m.beam((side*13.45, y0, z-1.75), (side*13.45, y1, z-1.75), .035, IRON, 4)
            if m.detail:
                m.beam((side*13.45, y0, z-2.2), (side*13.45, y1, z-2.2), .025, IRON, 4)
                w = m.wall((12.2, y0), (12.2, y1)) if side > 0 else m.wall((-12.2, y1), (-12.2, y0))
                w.panel(w.length/2, z-2.7, 1.5, 2.2, BASE, .06)


def stage(m):
    ring = block(-12.1, 11.3, STAGE0, STAGE1)
    tray(m, ring, block(-11.7, 10.8, STAGE0+.5, STAGE1-.4), 0, 23.7, 25.2, WALL, ROOF)
    # Fly loft vent with a shallow ridge.
    x0, x1, y0, y1, ym = -5, 4.9, 50.3, 56.9, 53.7
    solid(m, x0, x1, y0, y1, 23.7, 25.75, RED, top=False)
    m.quad((x0, y0, 25.75), (x1, y0, 25.75), (x1, ym, 26.9), (x0, ym, 26.9), WHITE)
    m.quad((x0, ym, 26.9), (x1, ym, 26.9), (x1, y1, 25.75), (x0, y1, 25.75), WHITE)
    m.tri((x1, y0, 25.75), (x1, y1, 25.75), (x1, ym, 26.9), RED)
    m.tri((x0, y1, 25.75), (x0, y0, 25.75), (x0, ym, 26.9), RED)
    solid(m, 10.0, 11.8, 43.6, 46.3, 17, 27.0, RED)
    solid(m, 9.85, 11.95, 43.45, 46.4, 27.0, 27.2, COPING, bottom=True)
    # Dressing rooms and stair on the north side.
    tray(m, block(12.2, 15.3, 36.7, 42.9), block(12.5, 15.0, 37.0, 42.6), 0, 18.6, 19.5, WALL, WHITE)
    tray(m, block(11.3, 15.3, 42.9, 54.7), block(11.6, 15.0, 43.2, 54.4), 0, 18.1, 19.5, WALL, DARK_ROOF)
    tray(m, block(11.3, 15.3, 54.7, STAGE1), block(11.6, 14.9, 55.0, STAGE1-.4), 0, 22.8, 25.35, WALL, WHITE)
    solid(m, 12.2, 15.2, 21, 33.5, 0, 4.1, WALL, top=DARK_ROOF)
    solid(m, 12.2, 15.2, 33.5, 36.7, 0, 7.1, WALL, top=DARK_ROOF)
    w = m.wall((15.3, 36.7), (15.3, STAGE1))
    for i in range(4):
        for j in range(5):
            pane(m, w, 2.6+j*4.7, 4+i*3.6, 1.1, 1.7, 1, (i, j) in {(0, 1), (2, 3), (3, 0)})
    w = m.wall((-12.1, STAGE1), (-12.1, STAGE0))
    w.panel(4.2, 0, 3.0, 4.2, BASE, .06)
    # Low gabled building behind the stage.
    e0, r, e1, x0, x1 = 8.2, 13.1, 8.9, -12.1, 8.4
    ring = [(x0, 0), (11.3, 0), (11.3, 8.9), (x1, e1), (-1.8, r), (x0, e0)]
    for y, order in ((66.1, 1), (STAGE1+.02, 0)):
        for i in range(1, len(ring)-1):
            t = [(p[0], y, p[1]) for p in (ring[0], ring[i], ring[i+1])]
            if order:
                m.tri(t[0], t[2], t[1], WALL)
    for i in range(1, 6):
        a, b = ring[i], ring[(i+1) % 6]
        m.quad((a[0], STAGE1, a[1]), (a[0], 66.1, a[1]), (b[0], 66.1, b[1]), (b[0], STAGE1, b[1]),
               WALL if a[0] == b[0] else DARK_ROOF)


def build(m):
    m.cap([(-13, -1), (13, -1), (13, 0), (-13, 0)], .03, "c8c2b6")
    ring = [(-12, 0), (-5.4, 0), (-5.4, NOTCH), (5.4, NOTCH), (5.4, 0), (12, 0), (12, DEPTH), (-12, DEPTH)]
    walls = [STONE, STONE, CREAM, STONE, STONE, SIDE, SIDE, SIDE]
    tray(m, ring, block(-11.5, 11.5, 1.3, DEPTH-.4), 0, DECK, PARAPET, walls, ROOF)
    front = m.wall((-12, 0), (12, 0))
    wing(m, front, -1)
    wing(m, front, 1)
    middle = m.wall((-5.4, NOTCH), (5.4, NOTCH))
    center(m, middle)
    entrance(m, middle)
    marquee(m)
    poles(m)
    office_sides(m)
    office_roof(m)
    auditorium(m)
    galleries(m)
    stage(m)
