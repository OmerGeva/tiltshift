"""A dark bronze slab with paired windows, facing the United Nations grounds."""
from zlib import crc32

from art import glass, metal, rectangle, warm, window

PLACE = dict(name="Trump World Tower", at=[-73.96770099, 40.75253011], angle=-28.987,
             group="tower", order=154, detail=84, view=[0, 0, 141.4, 16.71, 54.0, 91],
             anchor=[0, 0, 261.8], replace=[[-0.0, 0.0, 9, 9]])

SITE = [(11.6, 21.9), (-11.6, 21.9), (-11.6, -21.9), (11.6, -21.9)]
FOOT, SHAFT, TOP = 8.3, 255, 261.3
FLOORS = 71
AVENUE = 3                      # index of the First Avenue wall

SMOKE = glass("2b2a2b")
SPANDREL = glass("675d4f")
PANE = glass("525e69")
BLEND = glass("58585c")          # panes and spandrels averaged for the overview
MULLION = metal("2a2726")
LOUVER = metal("191817")
GILT = metal("a88d60")
STONE = "77736c"
RIM = "c3c6c5"


def occupied(floor, room):
    """The same homes stay lit in both meshes."""
    return crc32(f"{floor}/{room}".encode()) % 100 < 17


def shaft(m):
    m.sides(SITE, FOOT, SITE, TOP, SMOKE)
    h = (SHAFT-FOOT)/FLOORS
    room = 0
    for i, w in enumerate(m.walls(SITE)):
        n = 10 if i % 2 else 5
        step = w.length/n
        width = step*.62
        for j in range(n):
            s = step*(j+.5)
            w.panel(s, FOOT, width, SHAFT-FOOT, SPANDREL if m.detail else BLEND, .05)
            w.panel(s, SHAFT+1.6, width, 3.5, LOUVER, .05)
            for f in range(FLOORS):
                z = FOOT+f*h+.95
                on = occupied(f, room)
                if m.detail:
                    w.panel(s, z, width, 1.95, PANE, .1)
                if on:
                    # One or both halves of the pair.
                    half = (f+room) % 3
                    size = width if half == 2 else width/2
                    at = s if half == 2 else s+(half-.5)*width/2
                    w.panel(at, z, size-.12, 1.95, window("68655c"), .15)
            if m.detail:
                w.panel(s, FOOT, .13, SHAFT-FOOT, MULLION, .2)
            room += 1
        w.panel(w.length/2, TOP-.5, w.length, .5, metal("5d564c"), .08)


def lobby(m):
    m.prism(SITE, -3.4, FOOT, glass("34302b"), cap=False)
    for i, w in enumerate(m.walls(SITE)):
        n = 10 if i % 2 else 5
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            entry = i == AVENUE and 2 <= j <= 7
            low = warm("6b5a43") if entry and j % 2 else glass("46525a")
            w.panel(s, 1.1, step-.5, 3.6, low, .06)
            w.panel(s, 5.7, step*.62, 2.0, glass("667078"), .06)
        if m.detail:
            for j in range(n+1):
                w.panel(min(max(j*step, .15), w.length-.15), 1.1, .3, 7.2, GILT, .12)
        w.panel(w.length/2, FOOT-.3, w.length, .3, GILT, .16)
        w.panel(w.length/2, -3.4, w.length, 4.5, STONE, .1)


def canopy(m):
    """Glazed bays in a gilt frame, over the steps from First Avenue."""
    x, wide, deep = 14.6, 25.2, 6
    m.box(x, 0, 4.75, deep, wide, .95, metal("b8a88a"), top="b3a78f")
    for j in range(6):
        y = (j-2.5)*4.1
        m.box(x+.1, y, 5.7, 4.5, 3.3, .1, glass("3d444a"), bottom=False)
        if m.detail:
            m.box(x+.1, y, 5.8, 4.5, .14, .07, "a89a80", bottom=False)
            m.box(x+.1, y, 5.8, .14, 3.3, .07, "a89a80", bottom=False)
    for k in range(3 if m.detail else 1):
        m.box(14.2+k*.45, 0, -3, 5.2+k*.9, wide, 4.0-k*.32, STONE, bottom=False)
    if m.detail:
        for y in (-10.2, -6.1, -2, 2, 6.1, 10.2):
            m.beam((16.2, y, 1.9), (18.2, y, 1.1), .06, GILT, 4)
            for px, pz in ((16.3, .9), (18.1, .1)):
                m.box(px, y, pz, .08, .08, .97, GILT)
    m.light(15, 0, 4.4, 9, "ffc27c")


def roof(m):
    """A broad pale rim around the plant well, open to the sky."""
    inner = rectangle(0, 0, 17.6, 38)
    m.cap(SITE, TOP, RIM, [inner])
    m.sides(inner[::-1], SHAFT, inner[::-1], TOP, "85827c")
    m.cap(inner, SHAFT, "837568")
    # Plant room, narrower beyond its stepped west side.
    plan = [(-5.6, -12.2), (5.3, -12.2), (5.3, 11.4), (-1.6, 11.4),
            (-1.6, 1.8), (-5.6, .4)]
    m.prism(plan, SHAFT, 261.75, "8f7a6d", "a88c7e")
    # Three cooling fans across the south end.
    m.box(0, -16, SHAFT, 16.4, 5, 4.9, "a9adad", top="d0d3d2")
    n = 16 if m.detail else 8
    for x in (-5.2, 0, 5.2):
        m.column(x, -16, 259.9, 2.05, .75, "c9cdcc", n, cap="3c4246")
        if m.detail:
            for a in range(3):
                m.box(x, -16, 260.67, 3.7, .34, .07, "c2c7c7", a*1.0472, bottom=False)
            m.column(x, -16, 260.75, .42, .1, "dfe2e1", 8)
    # Paired round water tanks at the north end.
    for x, y in ((-4.4, 15.4), (.3, 14.8)):
        m.column(x, y, SHAFT, 2.05, 5, "7d6c5c", n, cap=False)
        m.column(x, y, 260, 2.2, 1.2, "a89480", n, upper=.15)
    # Low antennas on the edge of the plant room.
    for x, y in ((-5.2, -11.8), (4.9, -11.8), (4.9, -1), (4.9, 10.8), (-1.2, 10.8)):
        m.column(x, y, 261.75, .11, 1.15, "8d9294", 3)
    if m.detail:
        for x, y in ((-5.3, -8), (-5.3, -4), (5, -7), (5, 5)):
            m.box(x, y, 261.75, .25, .5, .8, "d5d8d7", bottom=False)
        m.column(-3.6, -.6, 261.75, .75, .65, "e0e2e0", 10, .5)
        for x, y in ((6.9, 4), (6.9, 9), (-4.6, 7.4)):
            m.box(x, y, SHAFT, 2.2, 3, 2.8, "a3a6a4", bottom=False)
    for x in (-10, 10):
        m.light(x, 18, 261.6, 4, "ee926d", True)


def build(m):
    lobby(m)
    shaft(m)
    canopy(m)
    roof(m)
