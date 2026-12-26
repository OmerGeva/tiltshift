"""Swedish First Hill, East Tower, 747 Broadway, Seattle. Broadway is on the negative Y side."""
from math import asin, cos, hypot, sin

from art import glass, leaf, metal, warm

# Axis of symmetry of the bowed front runs west to east, so local -Y faces Broadway.
PLACE = dict(
    name="Swedish First Hill East Tower",
    at=[-122.32153351, 47.60877966],
    angle=90,
    view=[0, -4, 25, 17.75, 60, -62],
    detail=60,
    replace=[],
    lot=dict(ground=[], surface="plaza"),
)

# Heights above the entrance drive, from lidar medians.
PODIUM, SOFFIT, ROOF, RIM = 10.7, 15.6, 53.25, 55.6
LINK, MAST = 50.25, 66.1
R, CY = 81.3, 65.22          # bowed front
PR, PY = 100.0, -119.3       # podium front, curved the other way
SLOT = 1.6                   # half width of the glazed cleft
BAY = 4.05

STONE = "e3dccd"
PALE = "ebe5d8"
JOINT = "c5beb0"
SHADE = "aaa69d"
ROOFING = "77736d"
FRAME = metal("59666a")
PANE = glass("34565e")
TEAL = glass("3f7d85")
DARK = glass("26363b")
LOUVRE = metal("8d8d89")
CANOPY = "7f9d93"
ROSE = "c39c90"
STEEL = metal("d8dbda")


def arc(s, r=R):
    """Point on the front at a distance s along the curve from its middle."""
    return r*sin(s/R), CY-r*cos(s/R)


def podium_arc(x):
    return x, PY+(PR**2-x*x)**.5


END = R*asin(36.5/R)
STOPS = [SLOT]+[2.25+BAY*i for i in range(9)]+[END]
EAST = [arc(s) for s in STOPS]
WEST = [(-x, y) for x, y in EAST[::-1]]
# Stepped fins behind each tip, then the long rear stem.
NORTH_FIN = [(33.75, -7.2), (31.9, -2.5), (28.4, -2.1), (26.25, 1.75), (21.25, 0)]
STEM = [(-.25, 36.5), (-18.5, 26), (-12.25, 16)]
SOUTH_FIN = [(-21, 0), (-26.25, 1.75), (-28.4, -2.1), (-31.9, -2.5), (-33.75, -7.2)]
REAR = NORTH_FIN+STEM+SOUTH_FIN
NOTCH = [(-SLOT, arc(SLOT)[1]+2.4), (SLOT, arc(SLOT)[1]+2.4)]
TOWER = WEST+NOTCH+EAST+REAR
LINKED = [(-3, 34.92), (-10, 46.6), (-15.9, 42.7), (-14.6, 38), (-17.2, 35.6), (-15.9, 32), (-18, 26.3)]
FRONT = [podium_arc(x) for x in (-43, -36, -30, -24, -18, -12, -6, 0, 6, 12, 18, 24, 30, 36, 40)]
BASE = FRONT+[(40, -2.5), (26.25, 1.75), (21.25, 0)]+STEM+[(-21, 0), (-42.5, -8), (-51.3, -15.4)]
PLACE["replace"] = [BASE, LINKED]
# A narrow strip of paving around the walls. The canopies overhang the public pickup drive.
PLACE["lot"]["ground"] = [
    (-43.2, -29.8), (-35.8, -26.6), (-29.8, -24.5), (-23.9, -22.8), (-17.9, -21.5), (-11.9, -20.6),
    (-6.0, -20.1), (0.0, -19.9), (6.0, -20.1), (11.9, -20.6), (17.9, -21.5), (23.9, -22.8),
    (29.8, -24.5), (35.8, -26.6), (40.6, -28.5), (40.6, -2.1), (26.2, 2.4), (21.5, 0.7),
    (-0.0, 37.3), (-2.8, 35.7), (-9.8, 47.4), (-16.6, 43.0), (-15.3, 38.2), (-17.9, 35.8),
    (-16.5, 32.0), (-18.5, 26.7), (-19.3, 26.2), (-18.9, 25.5), (-19.1, 25.0), (-18.7, 25.2),
    (-12.9, 16.0), (-21.4, 0.5), (-42.8, -7.5), (-52.1, -15.3),
]

FLOORS = [17.55+3.68*i for i in range(7)]


def occupied(floor, bay, side=0):
    return (floor*7+bay*5+side*11+floor*bay*3) % 17 < 4


def window(m, face, s, z, w, h, on, tint=PANE):
    face.panel(s, z, w, h, warm("6d7f80") if on else tint, .06)
    if m.detail:
        face.panel(s, z+h*.68, w, .09, FRAME, .1)
        face.panel(s+w*.12, z, .08, h*.68, FRAME, .1)
        face.panel(s, z-.17, w+.25, .17, SHADE, .1)


def front(m):
    """Seven patient floors below two louvred plant floors and a tall blank crown."""
    for side in (-1, 1):
        line = WEST if side < 0 else EAST
        for i in range(8):
            j = 1+i if side > 0 else 8-i
            face = m.wall(line[j], line[j+1])
            mid = face.length/2
            for f, z in enumerate(FLOORS):
                window(m, face, mid, z, 1.75, 1.95, occupied(f, i, side+1))
            for z in (43.35, 47.15):
                # Two bays share one louvre bank.
                shift = .3 if i % 2 == 0 else -.3
                shift *= side
                face.panel(mid+shift, z, BAY-.6, 1.85, LOUVRE, .06)
                if m.detail:
                    for k in (.45, .92, 1.39):
                        face.panel(mid+shift, z+k, BAY-.6, .08, "6d6e6c", .1)
        if m.detail:
            for a, b in zip(line, line[1:]):
                face = m.wall(a, b)
                for z in [16.9+3.68*i for i in range(10)]:
                    face.panel(face.length/2, z, face.length, .07, JOINT, .03)


def cleft(m):
    y = NOTCH[0][1]
    face = m.wall((-SLOT, y), (SLOT, y))
    face.panel(SLOT, SOFFIT, 3.2, 27.2, TEAL, .05)
    face.panel(SLOT, 42.8, 3.2, ROOF-42.8, LOUVRE, .05)
    for f in (1, 4, 5):
        face.panel(SLOT, FLOORS[f], 2.8, 1.5, warm("6d8f92"), .1)
    if m.detail:
        for f in range(8):
            face.panel(SLOT, 16.7+3.68*f, 3.2, .3, FRAME, .14)
    # Side fins, the ball and its needle stand in the open top of the cleft.
    for x in (-SLOT-.25, SLOT+.25):
        m.box(x, -13.55, ROOF, .5, 4.7, RIM-ROOF, PALE)
    m.beam((0, -15.7, 46.5), (0, -15.7, MAST), .2, STEEL, 6 if m.detail else 4, .13)
    m.ellipsoid(0, -15.7, 52.9, .62, .62, .5, FRAME, 8 if m.detail else 5, 4 if m.detail else 3)


def crown(m):
    """Curved parapet, returned at the tips. Everything else has a low rim."""
    for line in (WEST, EAST):
        inner = [(x*(R-.55)/R, CY+(y-CY)*(R-.55)/R) for x, y in line]
        m.prism(line+inner[::-1], ROOF, RIM, STONE, PALE)
    for x in (-33.6, 33.6):
        m.box(x, -7.05, ROOF, 5, .5, RIM-ROOF, STONE, 0, PALE)
    if m.detail:
        for a, b in zip(REAR, REAR[1:]):
            face = m.wall(a, b)
            face.box(face.length/2, ROOF, face.length, .35, .5, PALE, -.18)


def colonnade(m):
    """The bowed wall floats one floor above the podium on rose columns."""
    back = [arc(s, R-5) for s in (-28.2, -14, 0, 14, 28.2)]
    left, right = arc(-28.7), arc(28.7)
    core = [WEST[0], left]+back+[right, EAST[-1]]+REAR
    m.prism(core, PODIUM, SOFFIT, STONE, False)
    outer = [left]+[arc(s) for s in (-20, 0, 20)]+[right]
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(back, back[1:])):
        z = SOFFIT-.02
        m.quad((*a, z), (*c, z), (*d, z), (*b, z), SHADE)
    for i, (a, b) in enumerate(zip(back, back[1:])):
        face = m.wall(a, b)
        face.panel(face.length/2, PODIUM+.35, face.length-1.2, 3.9, DARK, .06)
        for k in range(4):
            s = face.length*(k+.5)/4
            if (i*3+k) % 5 == 1:
                face.panel(s, PODIUM+.5, 1.9, 2.6, warm("8d8674"), .1)
            if m.detail:
                face.panel(s+1.7, PODIUM+.35, .16, 3.9, FRAME, .12)
    for x in (2.7, 10.5, 18.4, 26.0):
        for u in (-x, x):
            p = arc(R*asin(u/R), R-.8)
            m.column(*p, PODIUM, .5, SOFFIT-PODIUM, ROSE, 10 if m.detail else 5, cap=False)


def stem(m):
    """Rear wings. The upper walls clear the neighbouring roofs at about 17 metres."""
    north = m.wall(NORTH_FIN[-1], STEM[0])
    length = north.length
    # A teal stair strip divides two groups of patient rooms.
    north.panel(15.2, 18.2, 6.4, 24, TEAL, .05)
    north.panel(13.5, 43.1, 21, 7.6, "b3b1aa", .05)
    for f, z in enumerate(FLOORS):
        if m.detail:
            north.panel(15.2, z-.75, 6.4, .3, FRAME, .1)
        for i, s in enumerate((3, 6.2, 9.4, 21, 24.2)):
            window(m, north, s, z, 1.6, 1.8, occupied(f, i, 3))
    south = m.wall(STEM[-1], SOUTH_FIN[0])
    south.panel(south.length/2, 18.2, 6.4, 24, TEAL, .05)
    for f, z in enumerate(FLOORS):
        if m.detail:
            south.panel(south.length/2, z-.75, 6.4, .3, FRAME, .1)
        for i, s in enumerate((2.5, 15.6)):
            window(m, south, s, z, 1.6, 1.8, occupied(f, i, 5))
    if m.detail:
        for face in (north, south, m.wall(STEM[0], STEM[1]), m.wall(STEM[1], STEM[2])):
            for z in [16.9+3.68*i for i in range(10)]:
                face.panel(face.length/2, z, face.length, .07, JOINT, .025)
    m.prism(LINKED, 0, LINK, STONE, ROOFING)
    face = m.wall(LINKED[0], LINKED[1])
    for f, z in enumerate(FLOORS):
        for i, s in enumerate((3.4, 9.6)):
            window(m, face, s, z, 3.8, 1.8, occupied(f, i, 7))


def rooftop(m):
    # Seven fan bays sit in a long trough by the north edge.
    a, b = (19.2, .4), (4.4, 25.5)
    d = hypot(b[0]-a[0], b[1]-a[1])
    ux, uy = (b[0]-a[0])/d, (b[1]-a[1])/d
    turn = asin(uy)
    turn = 3.14159265-turn
    cx, cy = (a[0]+b[0])/2-2.2*uy, (a[1]+b[1])/2+2.2*ux
    m.box(cx, cy, ROOF, d, 3.6, .22, "a9a49b", turn, bottom=False)
    for i in range(7):
        t = (i-3)*d/7
        m.box(cx+ux*t, cy+uy*t, ROOF+.22, 3.1, 2.6, .12, metal("454746"), turn, bottom=False)
    # Low housings near the west end, with estimated plan sizes.
    for x, y, w, dd, h in ((-6.2, 24.6, 2.6, 2, 1.5), (-8.6, 18.4, 2, 2.6, 1.3)):
        m.box(x, y, ROOF, w, dd, h, "b4b3ad", .52, bottom=False)
    if m.detail:
        for x, y in ((12, -6), (-11, -4), (3, 6), (-3, 14), (20, -9), (6, 21)):
            m.column(x, y, ROOF, .22, .8, STEEL, 6)


def podium(m):
    m.prism(BASE, 0, PODIUM, STONE, "8b867e")
    edge = FRONT
    if m.detail:
        for a, b in zip(edge, edge[1:]):
            face = m.wall(a, b)
            face.box(face.length/2, PODIUM, face.length, .4, .45, PALE, -.2)
            face.panel(face.length/2, 6.95, face.length, .08, JOINT, .03)
    # Two glazed storeys. Bays line up on both sides of the entrance.
    for side in (-1, 1):
        for i in range(5):
            x0, x1 = 3.4+7.0*i, 9.4+7.0*i
            p, q = podium_arc(side*x0), podium_arc(side*x1)
            face = m.wall(p, q) if side > 0 else m.wall(q, p)
            mid = face.length/2
            face.panel(mid, 5.0, 5.8, 1.75, PANE, .14)
            face.panel(mid, .15, 5.8, 3.95, DARK, .14)
            if i in (0, 2) or (i == 3 and side > 0):
                face.panel(mid+side*1.2, .3, 2.2, 3, warm("a7977a"), .2)
            for k, s in enumerate((mid-1.55, mid+1.55)):
                window(m, face, s, 7.75, 1.6, 1.75, occupied(i, k, side+5))
            if m.detail:
                for s in (-1.45, 0, 1.45):
                    face.panel(mid+s, .15, .1, 3.95, FRAME, .22)
                    face.panel(mid+s, 5.0, .1, 1.75, FRAME, .18)
                face.panel(mid, 5.85, 5.8, .08, FRAME, .19)
            if i < 3:
                canopy(m, face, mid)
        for i in range(6):
            x, y = podium_arc(side*(2.9+7.0*i))
            m.column(x, y-.62, 0, .48, 4.3, ROSE, 10 if m.detail else 5, cap=False)
    # Main doors and an unlettered round panel above them.
    door = m.wall(podium_arc(-2.3), podium_arc(2.3))
    mid = door.length/2
    door.panel(mid, .1, 4.3, 4.6, DARK, .16)
    door.panel(mid, .15, 2.6, 2.7, warm("c5ac83"), .22)
    m.quad(door.pt(mid-1.6, 6.6, .18), door.pt(mid+1.6, 6.6, .18),
           door.pt(mid+1.6, PODIUM, .18), door.pt(mid-1.6, PODIUM, .18), metal("9da3a2"))
    n = 20 if m.detail else 8
    disc = [door.pt(mid+1.15*cos(6.28318531*i/n), 8.7+1.15*sin(6.28318531*i/n), .3) for i in range(n)]
    for i in range(1, n-1):
        m.tri(disc[0], disc[i], disc[i+1], PALE)
    # The entrance canopy is a shallow glazed half oval.
    y = podium_arc(0)[1]
    oval = [(-4.7*cos(3.14159265*i/8), y-.25-5.5*sin(3.14159265*i/8)) for i in range(9)]
    m.prism(oval, 5.22, 5.42, FRAME, CANOPY, bottom=True)
    m.light(0, y-3, 4.2, 8, "ffd6a0")
    for x in (-17, 17):
        m.light(x, podium_arc(x)[1]-2.5, 3.4, 6.5, "ffd6a0")
    # Planted round terrace at the south end.
    m.column(-37.5, -13.5, PODIUM, 4.3, 1.1, PALE, 16 if m.detail else 8, cap=leaf("66794f"))
    if m.detail:
        for x, y2, r in ((-39.5, -14.5, 1.2), (-37, -12, 1.4), (-35.6, -15, 1.1), (-38.6, -11.4, 1)):
            m.ellipsoid(x, y2, PODIUM+1.5, r, r, .9, leaf("5b7149"), 7, 4)


def canopy(m, face, mid):
    """Sloping green glass above the pickup drive."""
    a, b, c, d = (face.pt(mid-3.1, 4.75, .2), face.pt(mid-3.1, 4.1, 5.0),
                  face.pt(mid+3.1, 4.1, 5.0), face.pt(mid+3.1, 4.75, .2))
    tint = CANOPY
    m.quad(a, b, c, d, tint)
    low = [(x, y, z-.12) for x, y, z in (a, d, c, b)]
    m.quad(*low, FRAME)
    if m.detail:
        m.beam(b, c, .12, STEEL, 4)
        for t in (-3.1, -1.55, 0, 1.55, 3.1):
            m.beam(face.pt(mid+t, 4.8, .2), face.pt(mid+t, 4.15, 5.0), .07, STEEL, 4)


def build(m):
    podium(m)
    colonnade(m)
    m.prism(TOWER, SOFFIT, ROOF, STONE, ROOFING)
    front(m)
    cleft(m)
    crown(m)
    stem(m)
    rooftop(m)
