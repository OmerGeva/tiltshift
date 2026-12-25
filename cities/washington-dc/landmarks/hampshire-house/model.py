"""Hampshire House, a seven-storey buff brick apartment house of about 1918.

Local -Y faces New Hampshire Avenue. The plan is a front wing, a wider cross
wing and a rear wing, joined by necks that leave small light courts.
"""
from zlib import crc32

from art import brick, glass, warm, metal
from details import shrub

PLACE = dict(
    name="Hampshire House",
    at=[-77.0456919, 38.9078284],
    angle=53.67,
    group="building",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[0, -4, 11, 18.95, 56, -36],
)

# Brick faces. The survey line is the roof edge, so the walls below the
# projecting street cornices sit behind it.
WALLS = [(-8.48, -19.15), (8.61, -19.15), (8.61, -7.03), (6.99, -7.03),
         (6.99, -4.1), (11.62, -4.1), (11.62, 5.05), (6.57, 5.05),
         (6.57, 8.54), (8.56, 8.54), (8.56, 21.58), (4.01, 21.58),
         (4.01, 19.97), (-3.96, 19.97), (-3.96, 21.46), (-8.43, 21.46),
         (-8.43, 8.57), (-7.4, 8.57), (-7.4, 4.7), (-11.42, 4.7),
         (-11.42, -4.38), (-7.85, -4.38), (-7.85, -7.06), (-8.48, -7.06)]
ROOF = 23.92        # surveyed median
PARAPET = 24.38
CREST = 24.88       # street parapet above the cornice
FIRST = 4.2         # top of the taller ground floor
STOREY = (ROOF-FIRST)/6

buff = brick("c9b28c")
band = brick("a68d69")
stone = "cdc3ae"
sill = "c2b8a3"
cornice = "a39885"
coping = metal("8d857b")
frame = "594b40"
white = "e4e1d8"
dark = [glass("5d6d76"), glass("74838a"), glass("4d5b64"), glass("87918f")]
room = warm("8d8674")


def inset(ring, d):
    """Offset a counterclockwise right-angled plan inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (u, v) = ring[i-1], ring[(i+1) % len(ring)]
        for p, q in ((x-a, y-b), (u-x, v-y)):
            if abs(p) > abs(q):
                y += d if p > 0 else -d
            else:
                x -= d if q > 0 else -d
        out.append((x, y))
    return out


def pane(face, floor, bay):
    """The same scattered rooms are occupied at both levels of detail."""
    n = crc32(f"{face}/{floor}/{bay}".encode()) >> 8
    return room if n % 9 < 2 else dark[n // 9 % 4]


def opening(m, w, s, z, width, height, paint):
    w.panel(s, z-.06, width+.18, height+.14, frame, .045)
    w.panel(s, z, width, height, paint, .085)
    if m.detail:
        w.panel(s, z+height*.49, width, .08, frame, .125)
        w.box(s, z-.2, width+.34, .17, .15, sill, .085)


def crown(m, rings):
    """Join successive open cornice paths and close both ends."""
    for (low, z), (high, top) in zip(rings, rings[1:]):
        for a, b, c, d in zip(low, low[1:], high[1:], high):
            m.quad((*a, z), (*b, z), (*c, top), (*d, top), cornice)
    first = [(*path[0], z) for path, z in rings]
    last = [(*path[-1], z) for path, z in rings]
    for i in range(1, len(rings)-1):
        m.tri(first[0], first[i+1], first[i], cornice)
        m.tri(last[0], last[i], last[i+1], cornice)


def facade(m):
    for i, w in enumerate(m.walls(WALLS)):
        if w.length < 2.8:
            continue
        front = i == 0
        n = 8 if front else max(1, round(w.length/2.75))
        for k in range(n):
            s = w.length*(k+.5)/n if not front else .98+(w.length-1.96)*k/7
            for j in range(7):
                if front and not j:
                    continue
                z = 1.35 if not j else FIRST+STOREY*(j-1)+.76
                opening(m, w, s, z, 1.08, 1.68, pane(i, j, k))
                if m.detail and front:
                    if j == 6:
                        w.panel(s, z+1.76, .2, .3, sill, .1)
                    # Through-wall air conditioners share two bays.
                    if k in (2, 5):
                        w.box(s, z-.68, .66, .2, .42, "77736b", .1)
        # Stone lines follow the avenue front and returns.
        if i in (0, 1, 4, 20, 23):
            w.box(w.length/2, FIRST-.12, w.length+.1, .22, .25, stone, .07)
            w.box(w.length/2, FIRST+STOREY*5+.55, w.length+.1, .22, .17, stone, .07)
            if m.detail:
                w.box(w.length/2, FIRST+.54, w.length+.1, .2, .16, stone, .06)


def entrance(m):
    w = m.wall(WALLS[0], WALLS[1])
    c = w.length/2
    if m.detail:
        for j in range(8):
            w.panel(c, .42+j*.45, w.length, .08, band, .022)
    # Two broad, white-framed parlour windows with transoms.
    for face, s in ((0, 3.75), (1, w.length-3.75)):
        w.panel(s, .55, 3.24, 3.2, white, .05)
        for k in (-1, 0, 1):
            width = 1.4 if not k else .68
            x = s+k*1.14
            paint = room if not face and not k else dark[2]
            w.panel(x, .67, width, 2.05, paint, .09)
            w.panel(x, 2.88, width, .75, paint, .09)
            if m.detail:
                w.panel(x, 1.65, width, .07, white, .13)
                w.panel(x, .67, .06, 2.05, white, .135)
                w.panel(x, 2.88, .06, .75, white, .135)
    # Projecting limestone doorway with two round columns.
    w.box(c, -1.5, 6, 1.35, 1.62, stone, .675)
    w.box(c, 3.33, 6, 1.35, .62, stone, .675)
    w.box(c, 3.95, 6.3, 1.65, .18, sill, .79)
    w.box(c, 4.13, 5.4, .5, .62, stone, .25)
    for sign in (-1, 1):
        w.box(c+sign*2.68, .12, .64, 1.35, 3.21, stone, .675)
        w.panel(c+sign*1.83, .12, .96, 3.21, stone, .05)
        w.panel(c+sign*1.83, .75, .52, 2.3, dark[0], .09)
        x, y = w.xy(c+sign*1.34, 1.02)
        m.column(x, y, .12, .23, 3.21, stone, 12 if m.detail else 6, .2, cap=False)
        if m.detail:
            m.box(x, y, .12, .58, .58, .16, sill)
            m.box(x, y, 3.17, .56, .56, .16, sill)
    w.panel(c, .12, 2.6, 3.21, "4b2f27", .05)
    for sign in (-1, 1):
        w.panel(c+sign*.55, .5, .8, 1.85, room, .09)
    w.panel(c, 2.55, 2.0, .5, room, .09)
    for j in range(2):
        w.box(c, -1.5, 3.2, .36, 1.5-.06-.14*j, stone, 1.53+.36*j)
    m.light(*w.xy(c, 1.7), 2.9, 4.6, "ffc27a")


def roof(m):
    inner, field = inset(WALLS, .3), inset(WALLS, 1.15)
    m.prism(WALLS, -2, PARAPET, buff, cap=False)
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, band)
    m.cap(WALLS, PARAPET, coping, [inner])
    m.cap(inner, ROOF, "c9c4b9", [field])
    m.cap(field, ROOF, "bdb29d")
    # The main cornice returns along both sides of the front wing.
    def around(o):
        return [(-8.48-o, -7.06), (-8.48-o, -19.15-o), (8.61+o, -19.15-o), (8.61+o, -7.03)]
    profile = [(0, 23.17), (.24, 23.3), (.3, 23.52), (.68, 23.72), (.75, 23.98), (0, 24.14)]
    crown(m, [(around(o), z) for o, z in profile])
    for a, b, y in ((-11.42, -7.85, -4.38), (6.99, 11.62, -4.1)):
        crown(m, [([(a, y-o*.8), (b, y-o*.8)], z) for o, z in profile])
        m.box((a+b)/2, y+.17, PARAPET, b-a, .34, CREST-PARAPET, buff, top=coping, bottom=False)
    m.box(.065, -18.97, PARAPET, 16.7, .36, CREST-PARAPET, buff, top=coping, bottom=False)
    # Low firewall between the cross wing and rear wing.
    path = [(6.27, 5.9), (2.4, 6.3), (-.9, 7.9)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length, .26, .5, "b9aa90", top="ddd7ca")
    # Lift housing, skylight and stair head on the central spine.
    m.box(-2.1, 4.4, ROOF, 2.2, 2.9, 3.29, "b9b3a5", top="c9cdcd")
    m.box(-2.1, .5, ROOF, 1.9, 4.9, 1.05, "a9aaa5", top="bfc5c6")
    m.box(-2.1, -6.9, ROOF, 2.2, 2.1, 2.3, "b9b3a5", top="c9cdcd")
    if m.detail:
        m.box(-2.1, .7, ROOF+1.05, 1.3, 1.8, .12, "87918f", top=glass("596a72"))
        w = m.wall((-3.2, -7.95), (-1, -7.95))
        w.panel(1.1, ROOF+.12, .9, 1.9, "6d706c", .04)
    for x, y in ((4.5, 12), (-4.2, 12), (5.8, -12), (-4.5, -12.4)):
        if m.detail:
            m.box(x, y, ROOF, 2.6, 1.5, .14, "ddd8cb")
        for k in (-.65, .65):
            m.box(x+k, y, ROOF+.14, .85, .85, .85, "7d8586", top="9ea5a4")
            if m.detail:
                m.column(x+k, y, ROOF+.99, .31, .07, "4c5558", 8)
    if m.detail:
        for x, y in ((8.9, 2.1), (4.6, -.6), (8, -2.6), (1.9, -6.4), (.9, -13.2), (-8.7, 1.9), (-6.2, -2)):
            m.column(x, y, ROOF, .17, .6, metal("a2a7a5"), 7)
            m.column(x, y, ROOF+.6, .29, .18, metal("b9bebc"), 7, .1)


def garden(m):
    """Two planted beds beside the front walk. Species and sizes are estimated."""
    for x in (-5.8, 5.95):
        m.box(x, -21.7, -.6, 4.9, 2.4, .78, "6d7a4a", bottom=False)
        if m.detail:
            for k in range(5):
                shrub(m, x-1.9+k*.95, -21.3-.35*(k % 2), .15, .48, "5b8350" if k % 3 else "769052", 7)


def build(m):
    roof(m)
    facade(m)
    entrance(m)
    garden(m)
