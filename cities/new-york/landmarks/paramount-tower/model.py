"""Paramount Tower, folded rose-brick wings above a limestone porte cochere."""
from math import cos, sin, pi
from art import (ashlar, brick, glass, leaf, metal, pavers, spray, warm,
                 water, window, edges)

PLACE = dict(name="Paramount Tower", at=[-73.97475561, 40.74795964],
             angle=-28.935, group="tower", detail=105,
             view=[14, 8, 80, 17.6, 55, -38], anchor=[12, 1, 170],
             replace=[[0, 0, 5, 5]],
             clear=[[18.5, 28.9, 23, 10.6], [34.5, 29.5, 8.5, 9.5]])

# Surveyed terrace outline, counterclockwise from the west re-entrant corner.
SOUTH = [(.9,-9.6), (.9,-12.3), (1.5,-12.9), (1.5,-15.8), (2.5,-16.7),
         (7.9,-16.7), (8.7,-15.6), (8.7,-14.7), (11.2,-14.7), (11.9,-14),
         (12.5,-14), (13.1,-14.7), (15.5,-14.7), (15.5,-15.6), (16.4,-16.4),
         (21.9,-16.4), (22.5,-15.5), (22.5,-12.6), (23.2,-12), (23.3,-9.3),
         (24.7,-9.3), (25.7,-8.1)]
WEST = [(7.8,4.2), (-.8,4.2), (-1.9,3.5), (-1.9,.6), (-1.1,-.2),
        (-1.1,-5.3), (-2.1,-6), (-2.1,-8.9), (-1.1,-9.6)]
# The long flanks and street front carry angled bays placed by eye.
NORTH = [(25.7,-5), (26.4,-4.2), (26.4,-.8), (25.7,0), (25.7,4.5), (29.5,4.5),
         (29.5,9.8), (30.2,10.7), (30.2,14.7), (29.5,15.6), (29.5,20.6),
         (30.2,21.5), (30.2,25.1), (29.5,26), (29.5,29.4), (28,31),
         (22.3,31), (21.5,30.2), (21,30.2), (20.2,31), (16.8,31),
         (16,30.2), (15.5,30.2), (14.7,31), (9.2,31), (8,29.9),
         (8,25.6), (7.3,24.7), (7.3,20.9), (8,20), (8,14.6),
         (7.3,13.7), (7.3,9.9), (8,9)]
RING = SOUTH + NORTH + WEST

SOUTH_ROOF = [(3.2,-13.2), (4.6,-14.2), (7,-14.2), (8.1,-12.7), (15.9,-12.7),
              (17.1,-14), (19.4,-14), (20.6,-12.9), (20.6,-8.1), (21.9,-7),
              (22,-5.4), (21.3,-4.2), (19.5,-3.5), (19.5,-4.5), (18.3,-5.2),
              (16.3,-5.2), (15.9,-4.5), (15.1,-4.6), (15.2,-5.3), (9.6,-5.3),
              (9,-4.7), (8.4,-4.5), (7.9,-5.3), (5.5,-5.3), (4.8,-4.1),
              (2.8,-4.1), (2,-5.1), (2,-7.1), (3.2,-8)]
NORTH_ROOF = [(13.3,26.5), (12.1,25.2), (12.1,14.8), (25.4,14.8),
              (25.4,19.4), (26.2,19.4), (26.2,25.2), (24.8,26.5)]
CROWN = [(4.8,-4.3), (5.5,-5.3), (7.9,-5.3), (8.4,-4.5), (9,-4.7), (9.6,-5.3),
         (15.2,-5.3), (15.1,-4.6), (15.9,-4.5), (16.3,-5.2), (18.3,-5.2),
         (19.5,-4.5), (19.5,-1.9), (18.9,-1.2), (19.5,-.3), (19.6,2),
         (18.9,2.75), (19.5,3.5), (19.6,6.1), (18.7,6.8), (16.4,6.9),
         (15.9,6.1), (15.4,6.2), (14.6,6.8), (12.7,6.8), (11.8,6.1),
         (10.7,6.8), (8.5,6.8), (7.8,6.2), (7.8,3.9), (5.8,4), (4.7,3.1),
         (4.7,.7), (5.5,.2), (5.5,-1.5), (4.8,-2.1)]
WELLS = [[(9.4,-1.9), (9.5,3.4), (8,3.4), (6.2,1.3), (6.2,-2), (7.5,-3.3),
          (8.3,-3.3)],
         [(10.2,-1.9), (11.4,-3.1), (16.6,-3.1), (18.3,-1.4), (18.3,4.5),
          (16.9,5.4), (10.3,5.5)]]

ROSE = brick("dcb9ab")
STONE = ashlar("f1e8d8")
COPING = metal("e3d8c6")
GRANITE = ashlar("8d8580")
GRAVEL = "8f8984"
PAVING = pavers("d9cfbd")
SLATE = metal("857e79")
FRAME = metal("4c4644")
JOINT = "b5a894"
DARK = glass("707d86")
GOLD = metal("b8924f")
BASE, TERRACE = 10.2, 157.7


def bays(ring):
    """Window centres and widths. Short square returns stay solid brick."""
    for i, (a, b) in enumerate(edges(ring)):
        dx, dy = abs(b[0]-a[0]), abs(b[1]-a[1])
        length = (dx*dx+dy*dy)**.5
        angled = min(dx, dy) > .3
        if angled:
            if length > .85:
                yield i, [length/2], length-.12, False
        elif length > 4.8 and dx < .3:
            # Plain brick flank, one narrow window per floor.
            yield i, [length/2], 1.25, False
        elif length > 1.9:
            n = max(1, round(length/3.6))
            step = length/n
            yield i, [step*(j+.5) for j in range(n)], min(step-.55, 3), True


def apartments(m, ring, base, floors, salt=0):
    walls = m.walls(ring)
    for i, places, width, wide in bays(ring):
        w = walls[i]
        for j, s in enumerate(places):
            if not m.detail and floors > 1:
                w.panel(s, base+.7, width, 3*floors-1.15, glass("9c9393"), .035)
            for floor in range(floors):
                z = base+.7+3*floor
                seed = (i*131+j*47+floor*73+floor*floor*11+floor*i*5+salt) % 103
                occupied = seed < 17
                pane = (warm("8f7f74") if seed < 9 else window("7c868c")) if occupied else DARK
                if m.detail or occupied or floors == 1:
                    w.panel(s, z, width, 1.85, pane, .1)
                if m.detail and wide:
                    w.panel(s, z, .11, 1.85, FRAME, .13)
                    w.panel(s, z-.5, width*.42, .34, metal("7a645d"), .06)


def podium(m):
    west = [(-37.8,-8.3), (-15.8,-8.3), (-15.8,-16.5), (1.5,-16.3), (1.5,-12.9),
            (.9,-9.6), (-2.1,-8.9), (-1.9,4.2), (-37.8,4.2)]
    low = [(-33.5,-23.2), (-9.8,-23.2), (-9.8,-16.5), (-15.8,-16.5),
           (-15.8,-8.3), (-33.5,-8.3)]
    apron = [(-4,-18), (25.7,-18.6), (25.7,-8.1), (22.5,-9.3), (22.5,-15.5),
             (21.9,-16.4), (16.4,-16.4), (15.5,-14.7), (8.7,-14.7), (7.9,-16.7),
             (2.5,-16.7), (1.5,-16.3), (-4,-16.1)]
    for ring, h, top in [(west,10.7,GRAVEL), (low,5.8,PAVING), (apron,6.2,PAVING)]:
        m.prism(ring, -1, h-.35, STONE, False)
        m.prism(ring, h-.35, h, COPING, top)
    for a, b, h in [((-33.5,-23.2),(-9.8,-23.2),5.8), ((-9.8,-23.2),(-9.8,-16.6),5.8),
                    ((-33.5,-8.3),(-33.5,-23.2),5.8), ((-37.8,4.2),(-37.8,-8.3),10.7),
                    ((-4,-18),(25.7,-18.6),6.2), ((25.7,-18.6),(25.7,-8.1),6.2)]:
        w = m.wall(a, b)
        n = round(w.length/4)
        w.row(n, .9, 3.4, w.length/n-1.3, DARK, 0, .09)
        if h > 7:
            w.row(n, 6, 3, w.length/n-1.3, DARK, 0, .09)
        if m.detail:
            w.panel(w.length/2, 0, w.length, .55, GRANITE, .06)
    # Skylights over the amenity floor and a plant enclosure by the street.
    for x in (-28, -22, -16):
        m.box(x, -1.8, 10.7, 3.5, 3.5, .65, COPING, top=glass("a9b9bf"), bottom=False)
    m.box(-34.8, -.5, 10.7, 3.6, 6, 1.8, SLATE, bottom=False)


def porch(m):
    # Lobby walls stand back beneath the deep, overhanging stone band.
    m.prism([(8.6,4), (28.9,4), (28.9,23.6), (8.6,23.6)], -1, 6.6, STONE, False)
    band = [(7.1,4.3), (30.4,4.3), (30.4,29.8), (28.4,31.8), (8.8,31.8), (7.1,30.1)]
    m.prism(band, 6.6, 7.2, COPING, False, bottom=True)
    inner = [(7.25,4.45), (30.25,4.45), (30.25,29.75), (28.35,31.65),
             (8.85,31.65), (7.25,30.05)]
    m.prism(inner, 7.2, 9.7, "f1e8d8", False)
    m.cap(band, 7.2, COPING)
    m.prism(band, 9.7, BASE, COPING, bottom=True)
    if m.detail:
        for z in (7.8, 8.4, 9):
            for w in m.walls(inner)[1:]:
                w.panel(w.length/2, z, w.length, .09, JOINT, .03)
    for x, y in [(9.3,30.3), (15.4,30.3), (21.7,30.3), (28,30.3),
                 (9.3,25), (28,25)]:
        m.box(x, y, -1, 1.55, 1.55, 7.6, STONE, top=False, bottom=False)
        m.box(x, y, -1, 1.75, 1.75, 2, GRANITE)
        if m.detail:
            m.box(x, y, 5.9, 1.85, 1.85, .7, COPING, top=False)
    w = m.wall((28.9,23.6), (8.6,23.6))
    w.arch(10.15, .1, 4.6, 5.7, COPING, .05, 12)
    w.arch(10.15, .1, 4, 5.3, warm("b08d57"), .1, 12)
    for s in (3, 6.2, 14.1, 17.3):
        w.panel(s, .9, 2.1, 4.1, warm("8d7a60") if s in (6.2, 14.1) else DARK, .08)
    if m.detail:
        for s in (8.9, 10.15, 11.4):
            w.box(s, .1, .12, .1, 4.4, GOLD, .15)
        w.box(10.15, 3, 4, .12, .22, GOLD, .16)
        for s in (3, 6.2, 14.1, 17.3):
            w.panel(s, .9, .09, 4.1, GOLD, .12)
            w.panel(s, 3.5, 2.1, .09, GOLD, .12)
    # Garden side and west side windows of the lobby floor.
    for a, b in [((28.9,5), (28.9,22.6)), ((8.6,22.6), (8.6,5))]:
        m.wall(a, b).row(4, 1.2, 3.6, 2.7, DARK, 0, .08)
    for x in (12.4, 24.8):
        m.light(x, 27, 4.8, 6, "ffca89")


def garden(m):
    """Small street garden, kept inside the 39th Street building line."""
    with m.drape():
        arc = [(30.6+7.6*sin(pi*i/16), 34-9.2*cos(pi*i/16)) for i in range(9)]
        m.cap([(8.6,24), (28.9,24), *arc, (30.6,31.9), (8.6,31.9)], .06, pavers("a9a49d"))
        m.box(18.5, 32.55, 0, 18.5, 1.3, .42, GRANITE, top=water("4f8f86"), bottom=False)
        m.box(18.5, 33.55, 0, 20, .55, .7, leaf("6d9a4f"), bottom=False)
        for a, b in zip(arc, arc[1:]):
            m.wall(a, b).box(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/2, 0, 2, .45, 1.25, STONE)
        if m.detail:
            for x in (12, 16.3, 20.7, 25):
                m.column(x, 32.55, .42, .2, .8, spray("e6f4f1"), 6, .05)
            for x in (8.6, 15.2, 21.8, 28.4):
                m.box(x, 34.05, 0, .75, .75, 1.75, STONE, top=COPING, bottom=False)
            for x in (11.9, 18.5, 25.1):
                for z in (.45, 1.4):
                    m.box(x, 34.05, z, 5.85, .07, .08, FRAME)
                for j in range(9):
                    m.box(x-2.6+j*.65, 34.05, .3, .05, .05, 1.3, FRAME, top=False, bottom=False)
    for x in (11.6, 25.4):
        m.tree(x, 33.5, 0, 4.8)


def roof(m):
    for ring, top, salt in [(SOUTH_ROOF, 161.7, 31), (NORTH_ROOF, 161.8, 67)]:
        m.prism(ring, TERRACE, top-.4, ROSE, False)
        m.prism(ring, top-.4, top, COPING, GRAVEL)
        apartments(m, ring, TERRACE+.2, 1, salt)
    m.sides(CROWN, TERRACE, CROWN, 169.4, ROSE)
    m.sides(CROWN, 169.4, CROWN, 169.9, COPING)
    m.cap(CROWN, 169.9, metal("aa9c90"), WELLS)
    for well in WELLS:
        back = well[::-1]
        m.sides(back, 164.5, back, 169.9, ROSE)
        m.cap(well, 164.5, SLATE)
    # Silver conical tank cover sits inside the larger open well.
    m.column(13.2, .1, 164.5, 2.45, 4, metal("b7bbbd"), 16, cap=False)
    m.column(13.2, .1, 168.5, 2.65, 1.3, metal("d5dadc"), 16, 0, False)
    m.box(16.8, 2.6, 164.5, 1.7, 2, 2.4, SLATE, bottom=False)
    for x, y, z, w, d, h in [(8.4,-9.6,161.7,1.6,1.5,1.1), (12.6,-9.6,161.7,1.6,1.5,1.1),
                             (18.7,-8.8,161.7,1.1,1.1,.6), (18.6,20.4,161.8,1.7,1.5,1.2),
                             (22.6,20.2,161.8,1.5,2,1.2)]:
        m.box(x, y, z, w, d, h, SLATE, top=metal("b9b3ac"), bottom=False)
    m.column(18, 23.6, 161.8, .7, .7, SLATE, 10)
    if m.detail:
        for a, b in edges(RING):
            m.beam((*a, 158.65), (*b, 158.65), .07, FRAME, 3)
            m.beam((*a, 157.7), (*a, 158.65), .05, FRAME, 3)
        for x, y in [(23.7,9), (27.8,18), (27.8,24), (24,29), (12,29),
                     (9.8,23), (.2,1.6), (23.6,-6)]:
            m.box(x, y, TERRACE, 1.3, .8, .55, COPING, bottom=False)
            m.ellipsoid(x, y, TERRACE+.95, .7, .5, .65, leaf("6f9a52"), 6, 3)


def build(m):
    podium(m)
    porch(m)
    garden(m)
    foot = SOUTH + [(25.7,4.5)] + WEST
    m.prism(foot, -1, BASE, STONE, False)
    m.prism(RING, BASE, 157.1, ROSE, False)
    apartments(m, RING, BASE, 49)
    m.prism(RING, 157.1, TERRACE, COPING, PAVING)
    roof(m)
