"""75 Mount Vernon Street, a bow-fronted brick row house on Beacon Hill.

The local frame follows the party walls. +X runs along the row toward No. 73,
-Y faces the raised garden and Mount Vernon Street. Z is above local terrain.
"""
from math import asin, sin, cos, hypot
from art import (ashlar, brick, clay, edges, glass, metal, pavers, shingle, standing_seam,
                 warm, window)
from details import sash, shrub

PLACE = dict(
    name="75 Mount Vernon Street", group="building", order=66,
    at=[-71.0669572, 42.35844926], angle=10.05,
    view=[0, -4, 10, 20.05, 50, -24], detail=58,
    replace=[[2.04, 13.13, 2.4, 2.4]],
    buildingCut=[[0, 0, 8.34, 13.74], [-1.22, -7.5, 4.86, 1.28]],
)

RED = brick("9b5847")
REAR = brick("935747")
BROWN = ashlar("8d6a59")
GRANITE = ashlar("77787a")
IRON = metal("24292b")
SASH = "25292b"
COPPER = standing_seam("8ea297")
PATINA = metal("82988d")
SLATE = shingle("4e545b")
DECK = pavers("a9694f")
DARK = glass("39444c")
WARM = (warm("6f5b43"), window("66584a"))

W = 4.14               # half the measured width between the party walls
FRONT, REAR_Y = -6.84, 6.83
KNEE, RIDGE = -4.58, .14
EAVE, LEDGE, CORNICE, KNEE_Z, RIDGE_Z = 18.44, 18.80, 19.09, 20.39, 22.85
FOOT = -2.6
WINGROOF = 6.46

# Survey bow: a 4.75 m chord with a 1 m rise. Wide facets carry flat sashes.
RADIUS, BOW, BASE = 3.32, -1.22, -5.52
HALF = asin(2.375/RADIUS)
ANGLES = [-HALF, -.57, -.375, -.18, 0, .18, .375, .57, HALF]
ARC = [(BOW+RADIUS*sin(a), BASE-RADIUS*cos(a)) for a in ANGLES]
FACE = [(-W, FRONT)] + ARC + [(W, FRONT)]

# Sill, height of each storey, from the parlour floor up.
STOREYS = [(2.15, 3.05), (6.65, 3.45), (11.45, 2.75), (15.25, 2.3)]
LIT = {("front", 0, 1), ("front", 1, 0), ("front", 2, 2), ("front", 3, 1),
       ("rear", 1, 2), ("rear", 2, 0), ("rear", 3, 1), ("dorm", 0, 2), ("wing", 0, 1)}


def pane(where, floor, bay):
    return WARM[(floor+bay) % 2] if (where, floor, bay) in LIT else DARK


def offset(path, d):
    """Mitred parallel to the open front line. Its two ends stay on the party walls."""
    out = []
    for i, (x, y) in enumerate(path):
        if i in (0, len(path)-1):
            out.append((x, y-d))
            continue
        n = []
        for a, b in (path[i-1:i+1], path[i:i+2]):
            q = hypot(b[0]-a[0], b[1]-a[1])
            n.append(((b[1]-a[1])/q, (a[0]-b[0])/q))
        k = d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((x+k*(n[0][0]+n[1][0]), y+k*(n[0][1]+n[1][1])))
    return out


def band(m, z, top, out, inner, paint):
    """A moulding which follows the bow without overlapping at the facets."""
    a, b = offset(FACE, out), offset(FACE, inner)
    m.prism(a+b[::-1], z, top, paint, bottom=out > .08)


def opening(m, wall, s, z, w, h, fill):
    sash(wall, s, z, w, h, fill, SASH, arched=False)
    if m.detail:
        wall.box(s, z+h+.04, w+.46, .16, .27, BROWN, .03)
        wall.box(s, z-.2, w+.34, .22, .15, BROWN, .04)


def main_block(m):
    ring = FACE + [(W, REAR_Y), (-W, REAR_Y)]
    front = FACE + [(W, KNEE), (-W, KNEE)]
    m.prism(ring, FOOT, EAVE, RED, cap=False)
    m.prism(front, EAVE, LEDGE, RED, cap=DECK)
    # One polygon on each party side closes the gable above the eaves.
    for x in (-W, W):
        pts = [(x, KNEE, EAVE), (x, REAR_Y, EAVE), (x, RIDGE, RIDGE_Z), (x, KNEE, KNEE_Z)]
        m.quad(*(pts if x > 0 else pts[::-1]), REAR)
    m.quad((-W, KNEE, LEDGE), (W, KNEE, LEDGE), (W, KNEE, KNEE_Z), (-W, KNEE, KNEE_Z), COPPER)
    m.quad((-W, KNEE, KNEE_Z), (W, KNEE, KNEE_Z), (W, RIDGE, RIDGE_Z), (-W, RIDGE, RIDGE_Z), COPPER)
    m.quad((W, REAR_Y+.16, EAVE-.1), (-W, REAR_Y+.16, EAVE-.1),
           (-W, RIDGE, RIDGE_Z), (W, RIDGE, RIDGE_Z), SLATE)
    band(m, FOOT, 1.45, .07, -.1, GRANITE)
    band(m, 18.42, 18.76, .13, -.1, BROWN)
    band(m, 18.76, CORNICE, .3, -.16, metal("4c4a47"))
    if m.detail:
        band(m, 1.45, 1.62, .11, -.1, BROWN)
        for x in (-W+.09, W-.09):
            m.beam((x, KNEE, KNEE_Z+.07), (x, RIDGE, RIDGE_Z+.05), .075, PATINA, 4)
            m.beam((x, RIDGE, RIDGE_Z+.07), (x, REAR_Y, EAVE+.05), .075, PATINA, 4)
        m.beam((-3.98, FRONT-.1, .3), (-3.98, FRONT-.1, 18.4), .065, PATINA, 5)


def street_front(m):
    walls = m.walls(FACE)[:-1]
    left, right, flat = walls[3], walls[6], walls[-1]
    for k, (z, h) in enumerate(STOREYS):
        opening(m, left, left.length/2, z, 1.06, h, pane("front", k, 0))
        opening(m, right, right.length/2, z, 1.06, h, pane("front", k, 1))
        if k:
            opening(m, flat, 1.62, z, 1.12, h, pane("front", k, 2))
    if m.detail:
        for w in (left, right):
            w.panel(w.length/2, .3, .95, .8, "33383b", .12)
    # Recessed door, brownstone surround and granite steps in the east bay.
    s = 1.62
    for side in (-1, 1):
        flat.box(s+side*1.05, .1, .36, .34, 4.45, BROWN, .13)
    flat.box(s, 4.55, 2.62, .5, .42, BROWN, .2)
    flat.panel(s, 1.5, 1.74, 3.05, "d9d2c2", .07)
    flat.panel(s, 1.5, 1.02, 2.42, "2b3834", .1)
    flat.panel(s, 4.03, 1.5, .4, WARM[0], .1)
    n = 6 if m.detail else 3
    for i in range(n):
        flat.box(s, .12, 2.36, 1.98/n, .08+1.3*(n-i)/n, GRANITE, .32+1.98*(i+.5)/n)
    if m.detail:
        for side in (-1, 1):
            flat.panel(s+side*.69, 1.72, .2, 2.1, DARK, .1)
            m.beam(flat.pt(s+side*1.12, 2.45, .4), flat.pt(s+side*1.12, .95, 2.3), .035, IRON, 4)
            m.beam(flat.pt(s+side*1.12, .2, 2.3), flat.pt(s+side*1.12, .95, 2.3), .035, IRON, 4)
        m.light(*flat.xy(s, .9), 4.2, 3.6, "ffc67e")
    # Shallow iron balcony at the parlour windows, following the bow.
    path = offset(FACE, .5)[1:-1]
    for z in (1.86, 2.8):
        m.rail([(*p, z) for p in path], .04 if m.detail else .05, IRON, 4)
    if m.detail:
        for (a, b), w in zip(zip(path, path[1:]), walls[1:]):
            for j in range(4):
                x, y = a[0]+(b[0]-a[0])*j/4, a[1]+(b[1]-a[1])*j/4
                m.beam((x, y, 1.86), (x, y, 2.8), .018, IRON, 3)
            m.beam((*a, 1.86), (*w.xy(0), 1.62), .035, IRON, 4)


def dormers(m):
    slope = (RIDGE_Z-KNEE_Z)/(RIDGE-KNEE)
    back = lambda z: KNEE+(z-KNEE_Z)/slope
    eave, top, y = 21.1, 21.82, KNEE-.05
    for i, x in enumerate((-2.77, -.15, 2.19)):
        l, r = x-.64, x+.64
        m.quad((l, y, LEDGE), (r, y, LEDGE), (r, y, eave), (l, y, eave), COPPER)
        m.tri((l, y, eave), (r, y, eave), (x, y, top), COPPER)
        m.tri((r, y, KNEE_Z), (r, back(eave), eave), (r, y, eave), COPPER)
        m.tri((l, y, KNEE_Z), (l, y, eave), (l, back(eave), eave), COPPER)
        f = y-.14
        m.quad((r+.1, f, eave-.05), (r+.1, back(eave), eave), (x, back(top), top+.05), (x, f, top+.05), PATINA)
        m.quad((l-.1, back(eave), eave), (l-.1, f, eave-.05), (x, f, top+.05), (x, back(top), top+.05), PATINA)
        sash(m.wall((l, y), (r, y)), .64, 19.3, .86, 1.66, pane("dorm", 0, i), SASH, arched=False)


def rooftop(m):
    # Party-wall chimneys. Lidar fixes their positions and relative heights.
    for x, y, w, d, top in ((-3.68, -2.85, .82, 1.5, 23.9), (-3.62, .12, .74, 1.05, 23.8),
                            (-3.68, 3.4, .82, 1.1, 23.9)):
        m.box(x, y, 18.6, w, d, top-18.6, REAR, bottom=False)
        if m.detail:
            m.box(x, y, top-.28, w+.16, d+.16, .16, BROWN)
            for j in (-1, 1):
                m.column(x, y+j*d*.24, top, .15, .42, clay("a8654c"), 8, .12)
    # Shed-roofed rear dormer with slate cheeks.
    l, r, y, top = -1.89, -.54, 4.5, 21.8
    fall = (RIDGE_Z-EAVE)/(REAR_Y-RIDGE)
    low, meet = RIDGE_Z-(y-RIDGE)*fall, RIDGE+(RIDGE_Z-top)/fall
    m.quad((r, y, low), (l, y, low), (l, y, top), (r, y, top), SLATE)
    m.tri((r, y, low), (r, y, top), (r, meet, top), SLATE)
    m.tri((l, y, low), (l, meet, top), (l, y, top), SLATE)
    m.quad((l-.08, meet, top+.03), (r+.08, meet, top+.03), (r+.08, y+.12, top+.03), (l-.08, y+.12, top+.03), metal("747c7e"))
    m.wall((r, y), (l, y)).panel(.675, 20.35, .85, 1.12, pane("dorm", 1, 0), .04)
    # Guard rail behind the front cornice, around the roof terrace.
    path = offset(FACE, -.32)
    path = [(-W+.2, KNEE-.2)] + [(-W+.2, path[0][1])] + path[1:-1] + [(W-.2, path[-1][1]), (W-.2, KNEE-.2)]
    for z in ((19.45, 19.9) if m.detail else (19.9,)):
        m.rail([(*p, z) for p in path], .03, IRON, 4)
    if m.detail:
        for p in path:
            m.beam((*p, LEDGE), (*p, 19.9), .03, IRON, 4)


def rear(m):
    wall = m.wall((W, REAR_Y), (-W, REAR_Y))
    for k, (z, h) in enumerate(STOREYS):
        for i, s in enumerate((1.25, 5.16, 7.2)):
            if k == 0 and i < 1:
                continue        # the rear wing covers this bay
            opening(m, wall, s, z+.3, 1.0, min(h, 2.45)-.3, pane("rear", k, i))
    # Tall flue breast against the rear wall, up to the eaves.
    m.box(.5, 7.17, WINGROOF, 1.5, .68, 19.2-WINGROOF, REAR, bottom=False)
    if m.detail:
        m.box(.5, 7.17, 19.08, 1.64, .8, .14, BROWN)

    # Long two-storey wing with its low end across the back of the lot.
    wing = [(.5, REAR_Y), (4.13, REAR_Y), (4.2, 17.27), (1.31, 17.27), (1.31, 13.39), (.5, 13.39)]
    end = [(-1.47, 17.27), (4.2, 17.27), (4.2, 19.36), (-1.45, 19.36)]
    m.prism(wing, FOOT, WINGROOF, REAR, cap=SLATE)
    m.prism(end, FOOT, 5.5, REAR, cap=SLATE)
    court = m.wall((.5, 13.39), (.5, REAR_Y))
    for k, z in enumerate((.95, 3.85)):
        for i in range(2):
            court_s = 1.6+i*3.1
            opening(m, court, court_s, z, .95, 1.75, pane("wing", k, i))
    back = m.wall((4.2, 19.36), (-1.45, 19.36))
    for s in (1.45, 4.2):
        opening(m, back, s, 3.05, .95, 1.6, DARK)
    if m.detail:
        for ring, z in ((wing, WINGROOF), (end, 5.5)):
            for a, b in list(edges(ring))[1:]:
                w = m.wall(a, b)
                w.box(w.length/2, z-.06, w.length, .22, .2, PATINA, -.09)


def garden(m):
    """The retained forecourt sits above the falling sidewalk."""
    line = offset(FACE, .02)
    path = 2.0
    lawn = [(-W, -16.7), (path, -16.7), (path, FRONT-.02)] + line[-2:0:-1] + [(-W, FRONT-.02)]
    m.prism(lawn, FOOT, .16, GRANITE, cap="5f7549")
    m.prism([(path, -14.6), (W, -14.6), (W, FRONT-.02), (path, FRONT-.02)], FOOT, .2,
            GRANITE, cap=pavers("8a8b89"))
    n = 8 if m.detail else 4
    for i in range(n):
        d = 2.25/n
        m.box((path+W)/2+.1, -14.6-d*(i+.5), FOOT, W-path-.2, d, .2-1.75*(i+1)/n-FOOT, GRANITE)
    m.box(-4.0, -11.9, FOOT, .28, 9.8, .36-FOOT, GRANITE)
    m.box(-1.0, -16.72, FOOT, 6.28, .36, .36-FOOT, GRANITE)
    fence = [(-3.98, -7.4), (-3.98, -16.72), (path, -16.72), (path, -9.3)]
    for z in ((.5, 1.12) if m.detail else (1.12,)):
        m.rail([(*p, z) for p in fence], .032, IRON, 4)
    if m.detail:
        for a, b in zip(fence, fence[1:]):
            n = round(hypot(b[0]-a[0], b[1]-a[1])/.42)
            for j in range(n+1):
                x, y = a[0]+(b[0]-a[0])*j/n, a[1]+(b[1]-a[1])*j/n
                m.beam((x, y, .3), (x, y, 1.24), .02, IRON, 3)
    for x, y, r in ((-2.9, -9.2, .55), (.2, -9.1, .5), (1.2, -8.6, .45), (-3.1, -15.4, .6), (.9, -15.6, .55)):
        shrub(m, x, y, .15, r, "4f7048", 7 if m.detail else 5)


def build(m):
    main_block(m)
    street_front(m)
    dormers(m)
    rooftop(m)
    rear(m)
    garden(m)
