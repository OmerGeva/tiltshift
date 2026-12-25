"""Bay Adelaide Centre West, 333 Bay Street, Toronto.

Local axes follow the street grid. South is Adelaide Street, west is Bay.
"""
from zlib import crc32

from art import (ashlar, brick, clear_glass, glass, metal, pavers, rectangle,
                 warm, washed)

PLACE = dict(
    name="Bay Adelaide Centre West", at=[-79.3804798, 43.6503170], angle=16.85,
    group="building", view=[0, 0, 92, 17.05, 62, 122], detail=60,
    replace=[[(-26.6, 3.8), (-24.5, 3.8), (-24.5, -23.1), (-20, -23.1), (-20, -26.55),
              (20, -26.55), (20, -23.1), (24.5, -23.1), (24.5, 23.1), (20, 23.1),
              (20, 26.55), (-1.6, 26.55), (-1.6, 27), (-26.6, 27)]],
    lot=dict(ground=[-27.8, -27.6, 25.6, 28.2], surface="plaza"),
)

# Municipal plan dimensions. TOP is the surveyed height, other levels are estimates.
X, Y, NX, NY = 24.5, 26.55, 20.0, 23.1
SOFFIT, DECK, TOP, FLOORS = 10.8, 209.3, 214.5, 50
STOREY = (DECK-SOFFIT)/FLOORS
WALL_TOP = 46.4

PANE, SPANDREL, NOTCH = glass("8caabd"), glass("b4c8d3"), glass("5b7b8e")
FIN, LINE = metal("c3cfd6"), metal("dce3e6")
STEEL, DARK = metal("8d8a84"), metal("4a5057")
ROOF, PLANT = "e6e8e6", "d3d6d5"
STONE, STONE_EDGE = ashlar("d9ccb2"), ashlar("e6dcc6")
BUFF, SASH = brick("dccba8"), glass("3a4852")

PLAN = [(-NX, -Y), (NX, -Y), (NX, -NY), (X, -NY), (X, NY), (NX, NY),
        (NX, Y), (-NX, Y), (-NX, NY), (-X, NY), (-X, -NY), (-NX, -NY)]
BROAD = (0, 3, 6, 9)


def occupied(face, floor, bay):
    """Small clusters of rooms, the same at both scales."""
    room = crc32(f"{face}/{floor}/{bay}".encode()) % 100
    suite = crc32(f"{face}/{floor}/{bay//4}/suite".encode()) % 100
    return room < 6 or (suite < 13 and room < 70)


def shaft(m):
    m.prism(PLAN, SOFFIT, DECK, PANE, ROOF, bottom=False)
    m.cap(PLAN[::-1], SOFFIT, metal("a7a49c"))
    for i, face in enumerate(m.walls(PLAN)):
        s, w = face.length/2, face.length
        broad = i in BROAD
        if not broad:
            face.panel(s, SOFFIT, w, DECK-SOFFIT, NOTCH, .03)
        for f in range(FLOORS):
            z = SOFFIT+f*STOREY
            if m.detail and broad:
                face.panel(s, z+STOREY-.95, w, .95, SPANDREL, .07)
            if broad or m.detail:
                face.panel(s, z, w, .3 if broad else .22, LINE, .19)
        if not broad:
            continue
        bays = int(w/2/1.5)
        for k in range(-bays, bays+1):
            # Heavy joints line up with the 9 m column grid below.
            grid = k % 6 == (0 if i in (0, 6) else 3)
            if m.detail or grid:
                face.panel(s+k*1.5, SOFFIT, .24 if grid else .11,
                           TOP-SOFFIT, FIN, .33 if grid else .26)
        rooms = bays//2
        for f in range(1, FLOORS):
            for b in range(-rooms, rooms):
                if occupied(i, f, b+rooms):
                    face.panel(s+(b+.5)*3, SOFFIT+f*STOREY+.42, 2.72,
                               STOREY-1.5, warm("89a2b0"), .13)


def crown(m):
    """Four freestanding glass sails with open corners above the roof."""
    walls = m.walls(PLAN)
    for i in BROAD:
        face = walls[i]
        s = face.length/2
        face.box(s, DECK, face.length, .3, TOP-DECK, PANE, -.15, LINE)
        face.panel(s, DECK, face.length, .3, LINE, .19)
        face.panel(s, TOP-.28, face.length, .28, LINE, .4)
        if m.detail:
            n = round(face.length/3)
            for k in range(n+1):
                t = .3+k*(face.length-.6)/n
                m.beam(face.pt(t, TOP-.5, -.35), face.pt(t, DECK, -2.1), .1, FIN, 4)
            for z in (DECK+1.7, DECK+3.4):
                face.panel(s, z, face.length, .1, FIN, .18)
    for i, face in enumerate(walls):
        if i not in BROAD:
            face.box(face.length/2, DECK, face.length, .3, .75, NOTCH, -.15, LINE)


def track(a, b, c):
    return [(-a+c, -b), (a-c, -b), (a, -b+c), (a, b-c),
            (a-c, b), (-a+c, b), (-a, b-c), (-a, -b+c)]


def roof(m):
    m.box(0, 0, DECK, 19.55, 17.5, 4.25, PLANT, top="f0f1ef", bottom=False)
    # Low louvred plant north and south of the machine room.
    for y in (-10.7, 10.5):
        m.box(0, y, DECK, 19.0, 3.0, 2.1, "b6bcbd", top="8b9294", bottom=False)
        if m.detail:
            for k in range(-4, 5):
                m.box(k*2.1, y, DECK+2.1, .22, 3.0, .28, FIN, bottom=False)
    for x, y in ((-14.2, 13), (14.2, 11), (14.2, -11), (-14.2, -12.5)):
        m.box(x, y, DECK, 3.4, 3.4, .8, PLANT, top=DARK, bottom=False)
    outer, inner = track(20.9, 22.7, 5), track(18.9, 20.7, 4.2)
    for ring in (outer, inner):
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.wall(a, b).box(m.wall(a, b).length/2, DECK, m.wall(a, b).length,
                             .28, .45, STEEL)
    if m.detail:
        for a, b, c, d in zip(outer, outer[1:]+outer[:1], inner, inner[1:]+inner[:1]):
            n = max(2, round(m.wall(a, b).length/3))
            for k in range(n):
                t = k/n
                m.beam((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, DECK+.3),
                       (c[0]+(d[0]-c[0])*t, c[1]+(d[1]-c[1])*t, DECK+.3), .12, STEEL, 4)
    # Parked facade-cleaning cradles.
    for x, y, u in ((-9.5, 21.7, 6), (-9, -21.7, 6)):
        m.box(x, y, DECK+.45, 2.6, 1.7, 1.8, FIN, bottom=False)
        m.beam((x, y, DECK+2.1), (x+u, y*.96, DECK+3.7), .22, FIN, 5)


def lobby(m):
    m.cap(rectangle(-1.1, .3, 52.6, 55), .06, pavers("b9b7b0"))
    # Pale stone core seen through a continuous storey-high glass wall.
    m.box(1.5, 0, .06, 30, 31, SOFFIT-.06, washed("e0c998"), top=False, bottom=False)
    m.cap([(-18.7, -23.5), (18.7, -23.5), (18.7, -21.8), (21.4, -21.8), (21.4, 21.8),
           (18.7, 21.8), (18.7, 23.4), (-21.3, 23.4), (-21.4, -21.8), (-18.7, -21.8)],
          .12, washed("cdb58c"))
    glassline = [(-18.7, -23.5), (18.7, -23.5), (18.7, -21.8), (21.4, -21.8),
                 (21.4, 21.8), (18.7, 21.8), (18.7, 23.5), (-1.6, 23.5)]
    west = [(-21.4, 3.8), (-21.4, -21.8), (-18.7, -21.8), (-18.7, -23.5)]
    for path in (glassline, west):
        for a, b in zip(path, path[1:]):
            face = m.wall(a, b)
            s, w = face.length/2, face.length
            face.panel(s, .06, w, SOFFIT-.06, clear_glass("b5ccd0"), 0)
            # The real lobby has a glowing ceiling cove around its edge.
            face.panel(s, SOFFIT-1.05, w, .6, warm("e6bf72"), -.4)
            if m.detail:
                n = max(1, round(w/2.25))
                for k in range(n+1):
                    face.panel(k*w/n, .06, .07, SOFFIT-.06, FIN, .04)
                for z in (3.4, 6.9):
                    face.panel(s, z, w, .07, FIN, .05)
    if m.detail:
        for x, y in ((-20.25, -17.8), (-15, -22.3), (20.25, -17.8), (20.25, 17.8)):
            m.column(x, y, .06, 1.23, 2.75, glass("9db4ba"), 16, cap=DARK)
            m.column(x, y, 2.81, 1.29, .35, STEEL, 16)
        for y in (-10.4, 0, 10.4):
            m.wall((16.5, -15), (16.5, 15)).panel(15+y, .1, 3.0, 5.2, "6b3f2a", .06)
        for y in (-10.4, -2):
            m.wall((-13.5, 15), (-13.5, -15)).panel(15-y, .1, 3.0, 5.2, "6b3f2a", .06)

    posts = ([(x, -25.75) for x in (-9, 0, 9)] + [(x, 25.75) for x in (0, 9)] +
             [(-23.65, y) for y in (-13.5, -4.5)] +
             [(23.65, y) for y in (-13.5, -4.5, 4.5, 13.5)])
    for x, y in posts:
        m.column(x, y, .06, .59, SOFFIT-.06, STEEL, 14 if m.detail else 8, cap=False)
    for x, y in ((-19.2, -22.7), (19.2, -22.7), (19.2, 22.7)):
        m.box(x, y, .06, 1.05, 1.9, SOFFIT-.06, STEEL, top=False, bottom=False)
    for x, y in ((-10, -24.6), (10, -24.6), (22.6, -9), (22.6, 9), (-22.6, -9), (8, 24.6)):
        m.light(x, y, 3.2, 13, "ffcf8c")


def heritage(m):
    """Rebuilt National Building street walls: five bays on each street."""
    low = [(-26.6, 3.8), (-21.4, 3.8), (-21.4, 23.5), (-1.6, 23.5), (-1.6, 27), (-26.6, 27)]
    high = [(-26.6, 3.8), (-24.4, 3.8), (-24.4, 23), (-19.9, 23),
            (-19.9, 26.45), (-1.6, 26.45), (-1.6, 27), (-26.6, 27)]
    m.prism(low, 0, SOFFIT, STONE, cap=False)
    m.prism(high, SOFFIT, 13.7, STONE, cap=False)
    m.prism(high, 13.7, WALL_TOP, BUFF, "b9b4a8")
    west = m.wall((-26.6, 27), (-26.6, 3.8))
    north = m.wall((-1.6, 27), (-26.6, 27))
    for j, (face, first) in enumerate(((west, 2.9), (north, 3.8))):
        s, w = face.length/2, face.length
        # String courses over floors one, three and eleven, then the roof cornice.
        for z, h, out in ((0, .55, .16), (5.35, .5, .3), (13.35, .75, .5),
                          (41.55, .4, .3), (45.35, 1.05, .62)):
            face.box(s, z, w+out, out, h, STONE_EDGE, out/2)
        for b in range(5):
            u = first+b*4.35
            face.panel(u, .6, 3.2, 4.1, warm("454b49") if (b+j) % 3 == 0 else SASH, .05)
            face.arch(u, 6.45, 2.6, 6.35, SASH, .05, 10 if m.detail else 4)
            if m.detail:
                face.box(u, 4.75, 3.5, .22, .3, STONE_EDGE, .11)
                face.panel(u, 9.1, 2.6, .85, DARK, .09)
                for t in (-.62, .62):
                    face.panel(u+t, 6.45, .1, 5.55, DARK, .11)
                face.box(u, 6.1, 3.0, .28, .3, STONE_EDGE, .14)
                for t in (-1.5, 1.5):
                    face.panel(u+t, 6.45, .28, 5.05, STONE_EDGE, .06)
            for f in range(9):
                z = 14.1+f*3.46+.75
                for t, side in ((-.93, 0), (.93, 1)):
                    on = (j*7+b*5+f*11+side*3+b*f) % 17 < 2
                    if m.detail or on:
                        face.panel(u+t, z, 1.35, 2.15, warm("454d4e") if on else SASH, .08)
                    if m.detail:
                        face.panel(u+t, z-.17, 1.5, .17, STONE_EDGE, .1)
                        face.panel(u+t, z+1.1, 1.35, .08, DARK, .12)
                if not m.detail:
                    face.panel(u, z, 3.21, 2.15, glass("5e625e"), .05)
        m.light(*face.xy(s, 1.4), 15, 12, "ffd59a")


def build(m):
    lobby(m)
    shaft(m)
    crown(m)
    roof(m)
    heritage(m)
