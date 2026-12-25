"""Society Hill Towers, north tower, 200 Locust Street, Philadelphia.

Local +X is the long east face, -Y the short south face on the entry court.
Heights are above the terrace. Levels marked "survey" come from USGS lidar.
"""
from zlib import crc32

from art import circle, glass, metal, pavers, rectangle, warm

PLACE = dict(
    name="Society Hill Towers North",
    at=[-75.14464071, 39.94584398],
    angle=-9.5,
    group="building",
    view=[0, 0, 46, 18.2, 62, -38],
    replace=[[-11.95, -17.35, 11.95, 17.35]],
    lot=dict(ground=[-14.2, -19.6, 14.2, 19.6], surface="plaza"),
)

CONCRETE = "dfd1b2"
LEDGE = "e8dcc2"
SHADE = "beb29a"
GLASS = glass("2f3a47")
SASH = metal("4b4d4f")
BLIND = "d3d9da"
DRAPE = "a69f93"
ROOM = warm("8f8069")
ROOF = "b8b1a2"
STEEL = metal("a9acab")
DARK = metal("3e4347")

HX, HY = 11.9, 17.3          # outer walls, survey
NOTCH = .5                   # stepped corners
GX, GY = 10.95, 16.35        # window plane, about .95 m behind the frame
BAY = 1.83                   # 12 by 18 bays, checked against column returns
SILL, STOREY = 7.41, 2.672   # first sill and pitch, survey
FLOORS = 30
SOFFIT = 5.1
HEAD, BAND = 87.8, 88.4      # top window head, underside of the parapet band
DECK, PARAPET = 89.2, 90.5   # survey
HOUSE = 94.35                # penthouse roof, survey


def notched(x, y, n):
    return [(-x+n, -y), (x-n, -y), (x-n, -y+n), (x, -y+n),
            (x, y-n), (x-n, y-n), (x-n, y), (-x+n, y),
            (-x+n, y-n), (-x, y-n), (-x, -y+n), (-x+n, -y+n)]


OUTER = notched(HX, HY, NOTCH)
CORNER = [(HX, GY-.09), (HX, HY-NOTCH), (HX-NOTCH, HY-NOTCH), (HX-NOTCH, HY),
          (GX-.18, HY), (GX-.18, GY-.09)]


def faces(m):
    """South, east, north and west window planes with their bay counts."""
    for side, wall in enumerate(m.walls(rectangle(0, 0, 2*GX, 2*GY))):
        yield side, wall, 18 if side % 2 else 12


def apron(wall, a, b, z, top, out, tint, under=True, back=0):
    """Front, top and underside of a horizontal concrete member."""
    q = wall.model.quad
    q(wall.pt(a, z, out), wall.pt(b, z, out), wall.pt(b, top, out), wall.pt(a, top, out), tint)
    q(wall.pt(a, top, out), wall.pt(b, top, out), wall.pt(b, top, back), wall.pt(a, top, back), tint)
    if under:
        q(wall.pt(a, z, back), wall.pt(b, z, back), wall.pt(b, z, out), wall.pt(a, z, out), tint)


def rib(wall, s, z, top, half, out, tint):
    q = wall.model.quad
    q(wall.pt(s-half, z, out), wall.pt(s+half, z, out), wall.pt(s+half, top, out), wall.pt(s-half, top, out), tint)
    q(wall.pt(s-half, z), wall.pt(s-half, z, out), wall.pt(s-half, top, out), wall.pt(s-half, top), tint)
    q(wall.pt(s+half, z, out), wall.pt(s+half, z), wall.pt(s+half, top), wall.pt(s+half, top, out), tint)


def homes(side, floor, bays):
    """Split one floor into rooms of two or three bays, each with its own
    curtains and occupancy. The same rooms are used at both detail levels."""
    at = 0
    while at < bays:
        seed = crc32(f"{side}/{floor}/{at}/north".encode())
        n = min(2+(seed >> 5) % 2, bays-at)
        yield at, n, (seed >> 9) % 100, (seed >> 17) % 100
        at += n


def grid(m):
    for side, wall, bays in faces(m):
        mid = wall.length/2
        first = mid-bays*BAY/2
        a, b = first-.03, first+bays*BAY+.03
        for i in range(1, bays):
            rib(wall, first+i*BAY, SILL, BAND, .21, .95, CONCRETE)
        for floor in range(FLOORS):
            z = SILL+floor*STOREY
            top = HEAD if floor == FLOORS-1 else z+STOREY-.5
            if floor:
                apron(wall, a, b, z-.5, z, .8, CONCRETE, under=m.detail)
                if m.detail:
                    apron(wall, a, b, z-.17, z+.02, .88, LEDGE, back=.8)
            if m.detail:
                wall.panel(mid, z+.44, b-a, .07, SASH, .09)
            for at, n, light, blind in homes(side, floor, bays):
                s, width = first+(at+n/2)*BAY, n*BAY-.3
                if light < 21:
                    # One or two lit bays, leaving the rest of the room dark.
                    k = 1 if light < 9 else min(2, n)
                    wall.panel(first+(at+k/2)*BAY, z+.06, k*BAY-.3, top-z-.1, ROOM, .05)
                elif blind < 46:
                    drop = (top-z)*(.96 if blind < 14 else .8 if blind < 34 else .45)
                    wall.panel(s, top-drop, width, drop, DRAPE if blind % 5 == 0 else BLIND, .05)
        apron(wall, a, b, HEAD, BAND, .72, LEDGE)


def colonnade(m):
    # A column under every second rib, flush with the frame above.
    for side, wall, bays in faces(m):
        first = wall.length/2-bays*BAY/2
        for i in range(2, bays, 2):
            wall.box(first+i*BAY, 0, .68, 1.25, SOFFIT, CONCRETE, .325, False)
    # Set-back lobby. Its plan and finishes are estimated from photographs.
    m.box(0, 0, 0, 14.6, 25.6, SOFFIT, SHADE, top=False, bottom=False)
    for side, wall in enumerate(m.walls(rectangle(0, 0, 14.6, 25.6))):
        c = wall.length/2
        if side in (0, 3):
            wall.panel(c, .15, 7.2, 3.9, GLASS, .05)
            for k in (-1, 1):
                wall.panel(c+k*1.2, .22, 1.9, 3.5, ROOM, .1)
            wall.box(c, 4.05, 7.6, .5, .25, SASH, .25)
            if m.detail:
                for k in range(-3, 4):
                    wall.box(c+k*1.2, .15, .09, .1, 3.9, SASH, .14)
        if m.detail:
            n = int(wall.length/.92)
            for i in range(1, n):
                s = wall.length*i/n
                if side in (1, 2) or abs(s-c) > 3.9:
                    wall.box(s, 0, .16, .12, SOFFIT, CONCRETE, .06, False)
        m.light(*wall.xy(c, 1.9), SOFFIT-.5, 6, "ffd09a")
    x, y = HX-.55, HY-.05
    m.quad((-x, y, SOFFIT), (x, y, SOFFIT), (x, -y, SOFFIT), (-x, -y, SOFFIT), LEDGE)


def shell(m):
    m.sides(rectangle(0, 0, 2*GX, 2*GY), SILL, rectangle(0, 0, 2*GX, 2*GY), BAND, GLASS)
    m.prism(OUTER, SOFFIT, SILL, CONCRETE)
    for sx in (-1, 1):
        for sy in (-1, 1):
            ring = [(sx*x, sy*y) for x, y in CORNER]
            if sx*sy < 0:
                ring.reverse()
            m.prism(ring, 0, SOFFIT, CONCRETE, cap=False)
            m.prism(ring, SILL, BAND, CONCRETE, cap=False)
    # The parapet has a thin reveal below it and a real thickness on top.
    inner = notched(HX-.5, HY-.5, NOTCH)
    m.prism(OUTER, BAND, PARAPET, CONCRETE, cap=False)
    m.cap(OUTER, PARAPET, LEDGE, [inner])
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, SHADE)
    m.cap(inner, DECK, ROOF)
    if m.detail:
        for a, b in zip(OUTER, OUTER[1:]+OUTER[:1]):
            w = m.wall(a, b)
            w.panel(w.length/2, BAND+.02, w.length, .09, SHADE, .03)


def roof(m):
    # The penthouse runs south of an open cooling well with two wing walls.
    m.box(0, -1.88, DECK, 12, 18.95, HOUSE-DECK, CONCRETE, top=ROOF, bottom=False)
    for x in (-5.8, 5.8):
        m.box(x, 9.5, DECK, .4, 3.8, HOUSE-DECK, CONCRETE, top=LEDGE, bottom=False)
    m.box(-5.8, -1.88, HOUSE, .4, 18.95, .12, LEDGE, bottom=False)
    # Louvre on the east side
    m.box(6.03, -9.7, 92.4, .08, 2.8, 1.1, DARK)
    # Two-cell cooling tower, with fan rings and lifting frames beyond it
    m.box(1.2, 10.1, DECK+1.3, 7.6, 3.3, 3.25, STEEL)
    for x in (-2.2, 4.6):
        m.box(x, 10.1, DECK, .22, 2.8, 1.3, DARK, top=False, bottom=False)
    for x in (-.65, 3.05):
        m.column(x, 10.1, 93.75, 1.42, .4, STEEL, 16, cap=DARK)
        if m.detail:
            for a in (.4, .4+1.5708):
                m.box(x, 10.1, 94.15, 2.6, .22, .05, STEEL, a, bottom=False)
    for x in (-1.6, 2):
        for dx in (-.85, .85):
            m.box(x+dx, 12.2, DECK, .14, .14, 6.55, STEEL, bottom=False)
        m.box(x, 12.2, 95.6, 1.84, .14, .15, STEEL)
        if m.detail:
            m.box(x, 12.2, 93.6, 1.84, .1, .1, STEEL)
    # Roof hatches and flues
    m.box(-.65, 6.6, HOUSE, 1.8, 1.3, .8, SHADE, bottom=False)
    m.box(-.4, -5.4, HOUSE, 1.5, .9, .8, SHADE, bottom=False)
    if m.detail:
        for x, y in ((-3, 3.2), (-2.6, .2), (1.9, 3), (2, .7), (-3.4, -5.6), (3, -3.6)):
            m.column(x, y, HOUSE, .13, .65, DARK, 6)
    mast(m)


def mast(m):
    """Lattice antenna mast on the penthouse's east wall. Top from survey."""
    x, y, top = 6.55, -7, 97.85
    legs = circle(x, y, .3, 3)
    for px, py in legs:
        m.beam((px, py, 91.2), (px, py, top-.35), .055, STEEL, 4)
    m.box(x, y, top-.35, .16, .16, .35, STEEL)
    for z, d in ((91.4, .6), (92.8, .6)):
        m.box(x, y, z, d, .7, .75, DARK)
    for z in (95.1, 96.7):
        for i, (px, py) in enumerate(circle(x, y, .62, 3, .5)):
            m.box(px, py, z, .16, .26, .85, STEEL)
    if m.detail:
        n = 8
        for i in range(n):
            z = 91.3+i*.76
            for j in range(3):
                a, b = legs[j], legs[(j+1) % 3]
                m.wire((*a, z), (*b, z+.76), .022, STEEL)


def build(m):
    # Brick terrace around the columns, with a pale edge
    m.box(0, 0, .01, 27.6, 38.4, .06, LEDGE, bottom=False)
    m.box(0, 0, .02, 27.1, 37.9, .09, pavers("9b7a69"), bottom=False)
    shell(m)
    colonnade(m)
    grid(m)
    roof(m)
