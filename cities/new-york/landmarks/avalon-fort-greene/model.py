"""Two-tone brick piers rising through glass to a blue crown on Gold Street."""
from art import ashlar, glass, metal, rectangle, warm, window
from lofts import tank

PLACE = dict(name="Avalon Fort Greene", at=[-73.98279839, 40.69409374], angle=-2.388,
             group="tower", order=184, detail=84, view=[0, -4, 66, 17.55, 52.0, 62],
             anchor=[0, -4, 135], replace=[[0.1, -1.05, 9, 9]])

BASE, FLOOR = 6.0, 2.825
WING, TERRACE, ROOF = 49.4, 96.4, 120.7
CROWN = 123.1

TAN, RED = ashlar("d8a67c"), ashlar("bd7a5c")
PALE = "d8c3ad"
PANE, BLUE = glass("7d949d"), glass("7aa5b8")
GRAVEL = "b3a798"

# Bays read left to right from outside as (kind, width in metres). G is glass,
# T and R are solid tan and red piers, t and r are brick with one window per floor.
PIERS = [("G",3), ("T",1.6), ("G",2.2), ("T",1.5), ("G",2.9), ("T",1.5), ("G",2.9),
         ("T",1.5), ("G",1.9), ("T",1.5), ("G",2.1), ("T",1.6), ("G",2.8)]
SOUTH = [("G",9.6), ("t",3.2), ("t",3.2), ("G",2.1)]
NORTH = [("G",3), ("r",3), ("R",2), ("r",3), ("G",3)]

# Survey outline of the shaft, one bay list for each wall.
SHAFT = [((-8.9,-35.96), SOUTH),
         ((9.17,-35.5), [("G",9.7), ("r",2.4)]),
         ((9.17,-23.13), [("T",1)]),
         ((10.94,-23.13), PIERS),
         ((10.94,4.63), None),
         ((9.84,4.63), [("r",2.7), ("R",1.5), ("G",2.6), ("R",1.5), ("r",3.3)]),
         ((9.84,16.28), None),
         ((8.83,16.28), [("r",2.8), ("R",1.6), ("r",3), ("G",3.2)]),
         ((8.83,27.09), NORTH),
         ((-9.24,27.09), [("G",3.2), ("R",3.1), ("r",2.4), ("R",1.2), ("r",2.4)]),
         ((-9.24,14.78), None),
         ((-10.18,14.78), [("G",3), ("R",2.2), ("r",2.2), ("R",1.5), ("G",3.2)]),
         ((-10.18,2.6), None),
         ((-10.94,2.6), PIERS),
         ((-10.94,-23.72), [("R",1)]),
         ((-8.9,-23.72), [("r",3), ("R",3.7), ("G",5.5)])]

# Above the terraces both ends step in and the middle bays become plain glass.
UPPER = [((-8.9,-32.5), [("G",5), ("T",3), ("r",2.3)]),
         ((1.8,-32.5), None),
         ((1.8,-31.6), [("t",3), ("G",4.3)]),
         ((9.17,-31.6), [("G",6), ("r",2.4)]),
         *SHAFT[2:3], ((10.94,-23.13), [("C",1)]), *SHAFT[4:7],
         ((8.83,16.28), [("r",2.8), ("R",1.6), ("G",3.4)]),
         ((8.83,24.2), [("G",3), ("r",3), ("G",4.8)]),
         ((-2,24.2), None),
         ((-2,22.3), [("R",3), ("G",4.2)]),
         ((-9.24,22.3), [("G",2.4), ("R",1.6), ("r",2.3), ("R",1.2)]),
         *SHAFT[10:13], ((-10.94,2.6), [("C",1)]), *SHAFT[14:15],
         ((-8.9,-23.72), [("r",3), ("R",1.6), ("G",4.2)])]

LOW = [((8.83,27.09), [("r",3), ("R",1.6), ("r",3), ("r",1.3)]),
       ((8.83,35.96), [("r",3), ("R",1.6), ("r",3), ("r",3), ("R",1.6), ("r",2.4)]),
       ((-5.74,35.96), [("r",2.8), ("R",1.4), ("r",2.5), ("G",2.2)]),
       ((-5.74,27.09), None)]


def room(w, s, z, width, height, seed, floor, bay, out):
    """Scattered occupied rooms, identical at both scales."""
    h = seed*73856093 ^ floor*19349663 ^ bay*83492791
    h = (h ^ h >> 13)*1274126177 & 0xffffffff
    h = (h ^ h >> 15) >> 4
    if h % 100 < 9:
        cool = h//100 % 4 == 0
        w.panel(s, z, width, height, window("a9bcc1") if cool else warm("b9b3a0"), out)


def dress(m, w, bays, z, floors, step, seed, rise, hidden=0):
    """Unbroken piers with aligned floor joints, windows and grilles."""
    scale = w.length/sum(width for _, width in bays)
    at = 0
    for i, (kind, width) in enumerate(bays):
        width *= scale
        s = at+width/2
        at += width
        first = hidden if i < len(bays)-1 else 0
        top = floors*step+rise
        if kind in "TR":
            brick = TAN if kind == "T" else RED
            if width < 1.9 and m.detail:
                w.box(s, z, width, .34, top, brick, .1)
            else:
                w.panel(s, z, width, top, brick, .27)
            continue
        if kind in "tr":
            brick = TAN if kind == "t" else RED
            pane = min(1.65, width*.6)
            side = (width-pane)/2
            for x in (s-(pane+side)/2, s+(pane+side)/2):
                w.panel(x, z, side, top, brick, .16)
            if rise:
                w.panel(s, z+floors*step, pane, rise, brick, .16)
            for j in range(first, floors):
                w.panel(s, z+j*step, pane, step*.36, brick, .16)
                room(w, s, z+j*step+step*.36, pane, step*.64, seed, j, i*20, .06)
            continue
        n = max(1, round(width/1.55))
        part = width/n
        for j in range(first, floors):
            for k in range(0, n, 2):
                room(w, at-width+part*(k+.5), z+j*step+.62, part, step-.62,
                     seed, j, i*20+k, .05)
        if m.detail:
            for k in range(n+1):
                w.panel(at-width+.06+(width-.12)*k/n, z, .11, top, PALE, .1)


def tier(m, sides, z, top, floors, pane, seed, rise=0):
    ring = [p for p, _ in sides]
    step = (top-z)/floors
    m.prism(ring, z, top, pane, GRAVEL)
    for i, (w, (_, bays)) in enumerate(zip(m.walls(ring), sides)):
        if bays is None:
            w.panel(w.length/2, z, w.length, top+rise-z, RED, .04)
            continue
        if bays[0][0] == "C":
            w.panel(w.length/2, z, w.length, CROWN-z, BLUE, .12)
            w = m.wall(w.xy(0, .12), w.xy(w.length, .12))
            bays = [("G", w.length)]
        dress(m, w, bays, z, floors, step, seed+i*43, rise,
              15 if sides is SHAFT and i == 8 else 0)
        if m.detail:
            for j in range(1, floors):
                w.panel(w.length/2, z+j*step-.07, w.length, .14, PALE, .29)


def parapet(m, path, z, height, tint):
    """Upstand along an open path, with an inner face and pale coping."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, height, tint, .03)
        if m.detail:
            m.quad(w.pt(w.length, z, -.2), w.pt(0, z, -.2),
                   w.pt(0, z+height, -.2), w.pt(w.length, z+height, -.2), PALE)
            m.quad(w.pt(0, z+height, .3), w.pt(w.length, z+height, .3),
                   w.pt(w.length, z+height, -.2), w.pt(0, z+height, -.2), PALE)


def street(m, sides):
    ring = [p for p, _ in sides]
    m.prism(ring, -3.4, BASE, TAN, GRAVEL)
    for i, w in enumerate(m.walls(ring)):
        if w.length < 4:
            continue
        n = round(w.length/4.2)
        for j in range(n):
            s = w.length*(j+.5)/n
            shop = i == 0 or (i+j) % 4 == 1
            w.panel(s, .5, w.length/n-1.2, 3.9, (warm if shop else glass)("6f8790"), .06)
            if m.detail:
                w.panel(s, .5, .12, 3.9, PALE, .1)
        w.panel(w.length/2, BASE-.45, w.length, .45, PALE, .3)


def rooftop(m):
    """Bulkheads and tank at their lidar positions and heights."""
    cream, dark = "cfc4b4", "8d8a85"
    m.box(0, -2.4, ROOF, 7, 10.4, 3.3, metal("a9a6a0"), top=GRAVEL)
    m.box(1.7, 7.2, ROOF, 5, 8.4, 10.4, cream, top="bdb5a8")
    m.box(1, -16.2, ROOF, 5.2, 9.3, 6.6, RED, top="bdb5a8")
    if m.detail:
        tank(m, 0, -8.7, ROOF+3.3, 2.1, "b79a72", 4.7)
        for x, y, w, d, h in ((-5.5,18.6,3.4,4.4,2.6), (-5.4,-26,3.6,2.6,2.4), (5.6,-26,2.8,4.2,3.2)):
            m.box(x, y, ROOF, w, d, h, metal("b9bdbc"), top=dark)
            for k in (-.25, .25):
                m.column(x, y+k*d, ROOF+h, .28*min(w, d), .2, "59646b", 10)
        for y in (-18, -13, -8, -3, 2):
            for x in (-6.6, 6.8):
                m.box(x, y, ROOF, 2.5, .8, 1.1, metal("b4b7b5"))
    else:
        # Keep the tank cap at the same elevation as the cedar tank.
        m.column(0, -8.7, ROOF+3.3, 2.1, 7.13, "b79a72", 8)
        m.column(0, -8.7, ROOF+3.3+7.13, 2.27, 2.1*.53, metal("777778"), 8, .05)


def build(m):
    street(m, SHAFT)
    street(m, LOW)
    tier(m, LOW, BASE, WING-1, 15, PANE, 5, .9)
    parapet(m, [p for p, _ in LOW], WING-1, .9, PANE)
    tier(m, SHAFT, BASE, TERRACE, 32, PANE, 11)
    # Only the two exposed terraces have an upstand at this level.
    parapet(m, [(-8.9,-32.5), (-8.9,-35.96), (9.17,-35.5), (9.17,-31.6)], TERRACE, .9, PANE)
    parapet(m, [(8.83,24.2), (8.83,27.09), (-9.24,27.09), (-9.24,22.3)], TERRACE, .9, PANE)
    tier(m, UPPER, TERRACE, ROOF, 9, BLUE, 23, .8)
    ring = [p for p, _ in UPPER]
    parapet(m, ring+ring[:1], ROOF, .8, BLUE)
    # Taller glass screens finish the two projecting middle blocks.
    for w in m.walls(ring):
        if w.length > 25:
            w.box(w.length/2, ROOF, w.length, .3, CROWN-ROOF, BLUE, .3)
    rooftop(m)
    # Residents' entrance on the plaza, beside the solid red pier.
    m.box(-13.4, -19, 3.5, 5, 9.5, .45, metal("3f6286"))
    for y in (-23, -15):
        m.column(-15.5, y, -.4, .13, 3.95, metal("9aa3a6"), 6)
