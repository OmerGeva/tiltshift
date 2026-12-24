"""The Palladium, 1325 18th Street NW, and the attached rowhouse at 1331.

The District surveys both under one roof outline, so one model replaces them.
X is east, Y is north. The street front faces west.
"""
from math import pi
from art import (brick, glass, warm, lit, metal, water, shingle, circle)
from details import hip, shrub, cafe

PLACE = dict(
    name='The Palladium',
    at=[-77.0413553, 38.908066],
    angle=0,
    group='landmark',
    detail=60,
    replace=[[0, 0, 5, 5]],
    view=[-3, 2, 13, 19.05, 54, 112],
)

BUFF = brick("e3cba6")
SHADE = brick("d3ba94")       # wall set back behind the balconies
SLAB = "dccfb5"
CONCRETE = "cfcabe"
ROOF = "96938b"
DARK = glass("46545b")
FRAME = "3a3835"
BLIND = "a5aaa5"
ROOM = [warm("6f6a5b"), warm("77705c"), warm("666a66")]
CREAM = brick("e6cf97")
RED = brick("93503c")
SLATE = shingle("5b635c")
COPPER = metal("78a892")

BASE = 3.9                    # underside of the first balcony tier
TOP = 26.97                   # surveyed median roof
FLOORS = 9                    # residential tiers above the street floor
RISE = (TOP-BASE)/FLOORS


def room(face, bay, floor):
    """The same rooms are occupied at both scales. About one in six."""
    n = (face*37+bay*53+floor*29+bay*floor*17+face*floor*7) % 47
    if n < 8:
        return ROOM[n % 3]
    if n < 18:
        return BLIND
    return DARK


def ribbon(w, face, s, width, z, h, floor, panes, out=.05):
    """One dark opening, with only lit or shaded panes laid over it."""
    m = w.model
    w.panel(s, z, width, h, DARK, out)
    step = width/panes
    for i in range(panes):
        paint = room(face, i, floor)
        x = s-width/2+step*(i+.5)
        if paint is not DARK:
            w.panel(x, z+.08, step-.16, h-.16, paint, out+.035)
        if m.detail and i:
            w.panel(x-step/2, z, .09, h, FRAME, out+.07)
    if m.detail:
        w.panel(s, z-.12, width+.12, .12, SLAB, out+.03)


def balcony(w, s, width, depth, z):
    """A brick parapet on a pale projecting slab."""
    w.box(s, z-.22, width, depth, .24, SLAB, depth/2)
    if w.model.detail:
        w.box(s, z+.02, width, .16, 1.0, BUFF, depth-.08, top=SLAB)
        for x in (s-width/2+.08, s+width/2-.08):
            w.box(x, z+.02, .16, depth-.16, 1.0, BUFF, (depth-.16)/2, top=SLAB)
    else:
        w.box(s, z+.02, width, depth, 1.0, BUFF, depth/2, top="b8a68a")


def stack(w, face, s, width, depth, panes=3, split=0):
    """A vertical run of balconies under a roof slab."""
    for j in range(FLOORS):
        z = BASE+j*RISE
        for k, x in enumerate((s-split, s+split) if split else (s,)):
            ribbon(w, face+k, x, min(2.55, width/(2 if split else 1)-.65),
                   z+.12, 2.1, j, panes)
        balcony(w, s, width, depth, z)
    w.box(s, TOP-.34, width, depth, .34, SLAB, depth/2, top=ROOF)


def street_front(m):
    w = m.wall((-14.2, 22.2), (-14.2, -22.15))
    at = lambda y: 22.2-y
    stack(w, 1, at(18.6), 6.9, 1.42, 3, 1.72)
    stack(w, 3, at(1.305), 4.49, 1.36, 2, 1.14)
    stack(w, 5, at(-18.55), 7.15, 1.46, 3, 1.78)
    if m.detail:              # brown divider between the paired balconies
        for j in range(FLOORS):
            w.box(at(1.35), BASE+j*RISE+.02, .12, 1.1, RISE-.26, "70503e", .55)

    # Two projecting brick bays with unbroken strips of glass.
    for face, low, high, panes in ((7, -13.25, -.94, 7), (8, 3.95, 13.36, 6)):
        ring = [(-15.5, low), (-14.2, low), (-14.2, high), (-15.5, high)]
        m.prism(ring, BASE, TOP, BUFF, ROOF, bottom=True)
        f = m.wall((-15.5, high), (-15.5, low))
        for j in range(FLOORS):
            z = BASE+j*RISE
            ribbon(f, face, f.length/2, f.length-.5, z+1.02, 1.36, j, panes)
            if m.detail:
                f.panel(f.length/2, z, f.length, .1, SLAB, .04)
                for x in (.29, .72):
                    f.panel(f.length*x, z+.38, .95, .36, "645c4e", .05)

    # Glass shops, lobby and the open garage bay under the first tier.
    for y, width, lamps in ((18.6, 6.1, (1,)), (8.7, 8.4, (0, 2)),
                            (1.35, 3.6, ()), (-6.2, 9.5, (1, 2))):
        w.panel(at(y), .35, width, 2.95, DARK, .05)
        n = round(width/2.1)
        for i in range(n):
            x = at(y)-width/2+width*(i+.5)/n
            if i in lamps:
                w.panel(x, .5, width/n-.25, 2.5, warm("9a8762"), .09)
            if m.detail:
                w.panel(x-width/n/2, .35, .1, 2.95, FRAME, .13)
    w.panel(at(-18.5), -.2, 6.3, 3.5, "35332f", .05)
    for y in (22.0, 14.2, 3.65, -1.0, -14.1, -21.95):
        w.box(at(y), -1.5, .5 if y > 21 or y < -21 else .9, 1.25, BASE+1.28,
              BUFF, .62, top=False)

    # Entrance canopy. Its lettering is left out.
    m.box(-17.72, -5.88, 3.12, 4.3, 7.1, .8, CONCRETE, top="aaa79e")
    for y in (-8.75, -3.0):
        m.column(-19.15, y, -1, .43, 4.12, "8f9496", 12 if m.detail else 6, cap=False)
    m.light(-17.6, -5.9, .6, 2.5, "ffd39a")
    if m.detail:
        for i in range(3):
            m.box(-15.1-.36*i, -5.9, -.3, .4, 4.2, .62-.17*i, CONCRETE)
        for y in (-10.6, -1.0, 5.3, 8.4, 11.5):
            m.column(-17.1, y, -.5, .56, 1.15, "b9ae9c", 9, .68)
            shrub(m, -17.1, y, .6, .66)


def rear_wing(m):
    # The wing reaches the same roof and carries the pool terrace.
    ring = [(4.8, -15.55), (28.95, -15.62), (29, -3.15), (15.72, -3.2),
            (15.78, 3.3), (4.8, 3.35)]
    m.prism(ring, -1.5, TOP, BUFF, "d3c1a2")
    walls = m.walls(ring)
    for k, count in ((0, 7), (1, 3)):
        w = walls[k]
        for j in range(FLOORS):
            for i in range(count):
                ribbon(w, 11+k*3+i, w.length*(i+.5)/count, 1.95,
                       BASE+j*RISE+.78, 1.5, j, 2)
    stack(walls[2], 21, 9.95, 5.25, 1.27, 3)
    stack(walls[4], 23, 2.85, 5.05, 1.24, 3)
    for j in range(FLOORS):
        z = BASE+j*RISE+.78
        for i, x in enumerate((2.2, 5.2)):
            ribbon(walls[2], 25+i, x, 1.8, z, 1.5, j, 2)
        ribbon(walls[3], 27, 3.2, 2.1, z, 1.5, j, 2)
        ribbon(walls[4], 28, 8.2, 1.8, z, 1.5, j, 2)

    # Low terrace parapet and rail.
    for i in range(5):
        w = walls[i]
        w.box(w.length/2, TOP, w.length, .22, .5, SLAB, -.13)
        if m.detail:
            m.rail([w.pt(0, TOP+1.02, -.13), w.pt(w.length, TOP+1.02, -.13)],
                   .035, "777a78", 4)
            for k in range(round(w.length/2.4)):
                m.beam(w.pt(1.2+2.4*k, TOP+.5, -.13), w.pt(1.2+2.4*k, TOP+1.02, -.13),
                       .03, "777a78", 4)
    # Pool, pale coping and terrace furniture.
    m.box(24.7, -9.15, TOP, 4.7, 8.7, .14, "eeece2", bottom=False)
    m.quad((22.8, -13.05, TOP+.19), (26.6, -13.05, TOP+.19),
           (26.6, -5.25, TOP+.19), (22.8, -5.25, TOP+.19), water("3f8f9a"))
    m.box(25.5, -4.1, TOP, 1.9, 1.2, .55, "d8d8d2")
    if m.detail:
        for x, y in ((16.3, -8.4), (20, -8.4), (16.3, -11.8), (20, -11.8)):
            cafe(m, x, y, TOP+.02, "e9e6da")
        for x in (13.2, 15, 16.8, 18.6):
            m.box(x, -14.5, TOP+.02, .65, 1.6, .32, "6c6a63")


def rooftop(m):
    # A thin roof edge follows the flush faces and stays below the terrace wall.
    for a, b in (((-15.5, -21.97), (4.8, -21.97)), ((4.8, 21.97), (-15.5, 21.97)),
                 ((4.72, -22.1), (4.72, -15.6)), ((4.72, 3.4), (4.72, 22.1))):
        w = m.wall(a, b)
        w.box(w.length/2, TOP, w.length, .2, .28, SLAB)

    # Stepped lift and plant rooms, with a lower room beside the terrace.
    m.box(-.25, 3.6, TOP, 9.2, 11.6, 5.3, SHADE, top="85837d")
    m.box(-.25, -9.05, TOP, 9.2, 13.7, 7.35, SHADE, top="8f8d87")
    m.box(7.6, -5.2, TOP, 6.0, 12.2, 3.0, SHADE, top="a3a098")
    # Screened plant yard on the north end of the plant room.
    for x, y, a, b in ((-4.75, 11.1, .2, 3.4), (4.25, 11.1, .2, 3.4), (-.25, 12.9, 9.2, .2)):
        m.box(x, y, TOP, a, b, 2.5, "d9d6cc")
    m.box(-.6, 11.2, TOP, 2.5, 2.1, 1.65, metal("a4a9a8"))
    if m.detail:
        for x in (-1.2, 0):
            for y in (10.7, 11.7):
                m.column(x, y, TOP+1.65, .38, .1, "4b5051", 9)
    # Long exposed air ducts are a main feature from above.
    duct = metal("d3d5d1")
    for y, length in ((10.2, 15.6), (-9.8, 21.4)):
        m.box(-6.05, y, TOP+.35, .72, length, .72, duct)
    for y in (17.7, -20.2):
        m.box(-4.7, y, TOP+.35, 2.0, .65, .72, duct)
    m.box(-4.4, -17.6, TOP+.35, 2.6, .6, .72, duct)
    if m.detail:
        for y in (16, 12, 8, 4, -1, -5, -9, -13, -17):
            m.box(-6.05, y, TOP, .5, .18, .35, "77786f")
            m.box(-6.05, y+1.2, TOP+.33, .79, .09, .76, metal("b1b5b1"))
    m.box(-14.2, 17.4, TOP, 1.7, 2.7, .2, "66645f")
    m.box(1.4, 15.7, TOP, 6.0, 2.0, .3, "c3c1b9", top="aaa89f")
    m.box(.2, -19.1, TOP, 4.6, 5.2, .45, "76736d", top="5e5c58")
    # Mushroom exhausts and the capped flue set the surveyed maximum.
    for x, y, z in ((-2.4, 7.4, TOP+5.3), (-2.4, 1.0, TOP+5.3), (-2.4, -12.1, TOP+7.35)):
        m.column(x, y, z, .38, .4, "c9cbc7", 10 if m.detail else 6)
        m.column(x, y, z+.4, .66, .36, metal("e2e4df"), 10 if m.detail else 6, .25)
    m.box(2.6, -8.6, TOP+7.35, 1.3, 1.3, .79, "7f7c75")
    m.box(7.7, -5.2, TOP+3.0, .55, .55, .7, "d8dad5")
    if m.detail:              # small television aerials, kept under the maximum
        for x, y in ((-2.6, 2.9), (2.2, 2.9)):
            z = TOP+5.3
            m.beam((x, y, z), (x, y, z+2.0), .045, "777b7b", 4)
            m.beam((x-1, y, z+1.75), (x+1, y, z+1.75), .035, "777b7b", 4)
            for k in range(5):
                m.beam((x-.8+.4*k, y-.55, z+1.75), (x-.8+.4*k, y+.55, z+1.75),
                       .025, "777b7b", 4)


def sash(w, s, z, width, h, face, floor):
    w.panel(s, z, width+.26, h+.24, "eee9d9", .04)
    paint = room(face, 0, floor)
    w.panel(s, z+.12, width, h, paint, .08)
    if w.model.detail:
        w.panel(s, z+.12+h*.5, width, .08, "eee9d9", .12)
        w.box(s, z-.14, width+.4, .16, .15, "8e4838", .08)


def rowhouse(m):
    """1331: a painted front, corner turret and slate mansard."""
    eave, ridge = 11.8, 15.4
    low = [(-14.2, 22.2), (1.65, 22.2), (1.65, 25.65), (-8.9, 31), (-8.9, 30.25), (-14.2, 30.3)]
    high = [(-11.7, 22.2)]+low[1:5]+[(-11.7, 30.28)]
    m.prism(low, -1.5, eave, RED, cap=False)
    m.prism(high, eave, ridge, RED, "e3e1d9")
    m.quad((-14.35, 30.3, eave), (-14.35, 22.2, eave), (-11.7, 22.2, ridge),
           (-11.7, 30.3, ridge), SLATE)
    m.tri((-11.7, 30.3, eave), (-14.35, 30.3, eave), (-11.7, 30.3, ridge), RED)
    w = m.wall((-14.2, 30.3), (-14.2, 22.2))
    w.panel(w.length/2, -1.5, w.length, eave+1.5, CREAM, .03)
    w.box(6.05, eave-.32, 4.1, .4, .36, COPPER, .2)
    w.box(w.length-.12, eave, .24, .3, .5, COPPER, .1)
    m.beam((-14.3, 22.35, eave+.1), (-11.7, 22.35, ridge+.12), .14, COPPER, 4)
    m.box(-11.65, 26.2, ridge-.05, .3, 8, .25, "dddcd4")

    # Round-headed entrance and the two upper windows on the plain bay.
    m_door = 6.35
    w.arch(m_door, .1, 2.5, 3.3, "cdb583", .06, 10 if m.detail else 5)
    w.arch(m_door, .1, 1.95, 3.0, "37302a", .1, 10 if m.detail else 5)
    m.light(*w.xy(m_door, .7), 3.5, 2.2, "ffc983", m.detail)
    sash(w, 6.35, 5.3, 1.3, 2.35, 31, 1)
    sash(w, 6.35, 8.75, .85, 1.75, 32, 2)
    # Dormer.
    m.box(-13.05, 24.15, eave+.45, 1.9, 1.5, 1.75, "6a7068", top=False)
    d = m.wall((-14.0, 24.9), (-14.0, 23.4))
    sash(d, .75, eave+.55, .82, 1.25, 33, 3)
    hip(m, -13.05, 24.15, eave+2.2, 2.3, 1.95, .75, SLATE)

    # Octagonal corner turret under a pointed slate roof.
    x, y, r = -13.6, 28.1, 2.28
    ring = circle(x, y, r, 8, pi/8)
    m.prism(ring, -1.5, 14.1, CREAM, cap=False)
    m.column(x, y, 14.0, r+.24, .36, COPPER, 8, phase=pi/8)
    m.column(x, y, 14.36, r+.18, 1.75, SLATE, 8, .22, cap=False, phase=pi/8)
    m.column(x, y, 16.05, .3, .95, COPPER, 8, .03)
    for k, face in enumerate(m.walls(ring)):
        if k not in (2, 3, 4):      # northwest, west and southwest sides
            continue
        c = face.length/2
        for j, (z, h) in enumerate(((5.1, 2.4), (8.5, 2.0), (12.0, 1.4))):
            sash(face, c, z, .98 if k == 3 else .8, h, 40+k, j)
    for z in (4.45, 11.2):
        m.column(x, y, z, r+.07, .2, "8e4838", 8, phase=pi/8)
        w.panel(6.2, z, 3.75, .2, "8e4838", .08)
    # Tall brick chimney behind the turret.
    m.box(-10.9, 30.35, -1.5, 1.25, .95, 19.3, RED, top="4e4039")
    m.box(-10.9, 30.35, 17.8, 1.4, 1.1, .22, RED, top="4e4039")
    # Other walls are plain, with a few estimated sashes.
    back = m.wall((1.65, 25.65), (-8.9, 31))
    for j, z in enumerate((1.6, 5.2, 8.7, 12.2)):
        for i, s in enumerate((2.6, 5.9, 9.2)):
            sash(back, s, z, .9, 1.6, 51+i, j)


def build(m):
    # Blank brick party walls carry the main slab up to the surveyed roof.
    slab = [(-14.2, -22.15), (4.8, -22.15), (4.8, 22.2), (-14.2, 22.2)]
    m.prism(slab, -1.5, TOP, BUFF, ROOF)
    street_front(m)
    east = m.wall((4.8, -22.15), (4.8, 22.2))
    stack(east, 61, 2.75, 4.9, 1.14, 3)
    stack(east, 63, 29.75, 4.0, 1.24, 3)
    stack(east, 65, 37.9, 5.3, 1.24, 3)
    for j in range(FLOORS):
        for i, s in enumerate((26.6, 33.4, 42.4)):
            ribbon(east, 67+i, s, 1.7, BASE+j*RISE+.78, 1.5, j, 2)
    rear_wing(m)
    rooftop(m)
    rowhouse(m)
