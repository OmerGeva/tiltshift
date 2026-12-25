"""The former Elks Lodge No. 99 and Park Plaza Hotel, now The MacArthur.

Park View Street and the park are on the negative Y side, West 6th Street on
the positive X side. Extents, setbacks and heights follow the 2023 federal
lidar. Zero is the sidewalk at the front door.
"""
from math import cos, pi, sin

from art import brass, curtain, glass, leaf, metal, rectangle, warm

PLACE = dict(
    name="The MacArthur (Park Plaza Hotel)",
    at=[-118.27910522, 34.06095857],
    angle=61.55,
    group="attraction",
    view=[0, -2, 22, 18.6, 60, 326],
    detail=80,
    replace=[[[-33.5, -21.4], [-13, -21.4], [-13, -22.6], [13, -22.6], [13, -21.4], [33.4, -21.4],
              [33.4, 20.4], [-33.5, 20.4]]],
    lot=dict(ground=[[-34.4, -23.6], [34.3, -23.6], [34.3, 21.6], [-34.4, 21.6]], surface="plaza"),
)

WALL = "e5dac3"                   # smooth cast concrete, scored in broad courses
SMOOTH = WALL
PALE = "eee6d5"
SHADE = "c8bca6"
CAST = "a89786"              # the brown-grey cast stone of the figures
CAST_DARK = "8e7d6d"
NICHE = "6c6057"
ROOF = "c9bca6"
ROOF_LIGHT = "dedad0"
FRAME = "cfc8ba"
PANE = glass("46545f")
LAMP = warm("56616a")              # an occupied room: the same glass by day
DARK = "35302d"
BRONZE = brass("6f5038")
UNIT = metal("a9adab")
IRON = metal("b9b2a4")

PARAPET, FIELD = 22.35, 21.65      # low wings
SHOULDER = 26.9
LEDGE = 39.4                       # where the tower steps in under its figures
TOWER, TOWER_ROOF = 47.5, 45.8
FRONT = -20.3                      # skin of the two street wings


def block(m, x0, x1, y0, y1, z0, z1, tint=WALL, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=bottom)


def courses(m, w, z0, z1, step, a=0, b=None):
    """Scored joints. Close views only."""
    b = w.length if b is None else b
    for i in range(int((z1 - z0) / step) + 1 if m.detail else 0):
        w.panel((a + b) / 2, z0 + i * step, b - a, .055, SHADE, .015)


def occupied(side, floor, bay):
    n = (side * 73 + floor * 179 + bay * 283) * 2654435761 & 0xffffffff
    return (n ^ n >> 15) % 100 < 17


def sash(m, w, s, z, width, h, lit):
    """A steel window set back in the plain wall."""
    if m.detail:
        w.panel(s, z - .06, width + .16, h + .16, SHADE, .03)
    w.panel(s, z, width, h, LAMP if lit else PANE, .06)
    if m.detail:
        w.panel(s, z, .08, h * .74, FRAME, .085)
        w.panel(s, z + h * .74, width, .08, FRAME, .085)
        w.panel(s, z + h - .2, width, .2, DARK, .09)


def figure(m, x, y, z, h, facing, urn=False):
    """A hooded angel resting on a sword, reduced to a few planes."""
    c, s = cos(facing), sin(facing)

    def at(t, out):
        return x - t * s + out * c, y + t * c + out * s

    body = h * (.80 if urn else .87)
    k = body / 4
    ring = [at(t * k, o * k) for t, o in ((-.5, -.55), (-.42, .22), (0, .42), (.42, .22), (.5, -.55))]
    mid = [(x + (a - x) * 1.12, y + (b - y) * 1.12) for a, b in ring]
    foot = [(x + (a - x) * .8, y + (b - y) * .8) for a, b in ring]
    hx, hy = at(0, .12 * k)
    if not m.detail:
        # The same outline and height in three solids.
        m.prism(foot, z, z + body, CAST, roof=ring)
        m.box(*at(0, -.3 * k), z + body * .2, .3 * k, 1.8 * k, body * .75, CAST_DARK, facing, bottom=False)
        if urn:
            m.box(hx, hy, z + body, .45 * k, .45 * k, h - body, CAST, facing, bottom=False)
        else:
            m.box(hx, hy, z + body, .42 * k, .42 * k, .56 * k, CAST, facing, bottom=False)
        return
    m.prism(foot, z, z + body * .78, CAST, cap=False, roof=mid)
    m.prism(mid, z + body * .78, z + body, CAST, roof=foot)
    for side in (-1, 1):
        wing = [at(side * .45 * k, .05 * k), at(side * .9 * k, -.22 * k), at(side * .84 * k, -.58 * k), at(side * .45 * k, -.5 * k)]
        if side < 0:
            wing = wing[::-1]
        tip = [(a + (x - a) * .42, b + (y - b) * .42) for a, b in wing]
        m.prism(tip, z + body * .13, z + body * .62, CAST_DARK, cap=False, roof=wing)
        m.prism(wing, z + body * .62, z + body * .96, CAST_DARK, roof=tip)
    m.ellipsoid(hx, hy, z + body * 1.06, .3 * k, .28 * k, .38 * k, CAST, 7, 4)
    bx, by = at(0, .5 * k)
    m.box(bx, by, z + body * .02, .1 * k, .13 * k, body * .62, CAST_DARK, facing)
    m.box(bx, by, z + body * .62, .16 * k, .52 * k, body * .07, CAST, facing)
    if urn:
        m.column(x, y, z + body * 1.12, .22 * k, h - body * 1.12, CAST, 8, .32 * k)


def buttress(m, x, y, facing, width, depth, z, top):
    """A stepped pier with the sloping shoulders that carry a figure."""
    c, s = cos(facing), sin(facing)
    cx, cy = x + c * depth / 2, y + s * depth / 2
    lower = rectangle(cx, cy, depth, width, facing)
    upper = rectangle(x + c * depth * .3, y + s * depth * .3, depth * .6, width * .62, facing)
    m.prism(lower, z, top - .75, WALL, cap=False)
    m.prism(lower, top - .75, top, PALE, roof=upper)


def arcade(m, w, centres, half, sill, spring, top, z1, depth, glazed, side):
    """A skin of wall in front of a deeper plane, cut by round arches."""
    n = 10 if m.detail else 3
    cuts = [0] + [e for s in centres for e in (s - half, s + half)] + [w.length]

    def face(a, b, z, h, out=0):
        m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, h, out), w.pt(a, h, out), WALL)
    if sill:
        face(0, w.length, 0, sill)
    for a, b in zip(cuts[::2], cuts[1::2]):
        face(a, b, sill, top)
    face(0, w.length, top, z1)
    m.quad(w.pt(0, z1), w.pt(w.length, z1), w.pt(w.length, z1, -depth), w.pt(0, z1, -depth), PALE)
    for s in centres:
        arc = [(s + half * cos(pi * i / n), spring + (top - spring - .02) * sin(pi * i / n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, top), w.pt(b, top), WALL)
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, -depth), w.pt(a, za, -depth), SHADE)
        for d in (-1, 1):
            p = [w.pt(s + d * half, sill), w.pt(s + d * half, sill, -depth),
                 w.pt(s + d * half, spring, -depth), w.pt(s + d * half, spring)]
            m.quad(*(p if d < 0 else p[::-1]), SHADE)
        if sill:
            m.quad(w.pt(s - half, sill), w.pt(s + half, sill), w.pt(s + half, sill, -depth), w.pt(s - half, sill, -depth), PALE)


def frieze(m, w, a, b, n):
    """Small niches, each with a plain bust. The portraits are not copied."""
    pitch = (b - a) / n
    if not m.detail:
        for i in range(n):
            w.panel(a + pitch * (i + .5), 17.55, pitch * .56, 1.4, NICHE, .04)
        return
    for i in range(n):
        s = a + pitch * (i + .5)
        w.panel(s, 17.55, pitch * .56, 1.4, NICHE, .04)
        w.panel(s, 17.6, pitch * .42, .62, CAST, .10)
        w.panel(s, 18.17, pitch * .22, .44, CAST, .12)


def wings(m):
    """The low block: plain walls, deep arcades and a band of niches."""
    notch = [(-29.2, -20), (29.2, -20), (29.2, -17.4), (32.3, -17.4), (32.3, 20.4), (-32.3, 20.4), (-32.3, -17.4), (-29.2, -17.4)]
    block(m, -31.9, 32.3, -19.4, 20.4, -.6, 20.6, WALL, PALE)
    m.prism(notch, 20.6, FIELD, SMOOTH, ROOF)
    # Raised rims of the roof.
    block(m, -29.2, -13, -20, -18.1, FIELD, PARAPET, SMOOTH, PALE)
    block(m, 13, 29.2, -20, -18.1, FIELD, PARAPET, SMOOTH, PALE)
    block(m, -32.3, -29.2, -17.4, 20.4, FIELD, PARAPET, SMOOTH, PALE)
    block(m, 31, 32.3, -17.4, 20.4, FIELD, 22.1, SMOOTH, PALE)

    # Street wings either side of the entrance tower.
    for side in (-1, 1):
        x0, x1 = (13, 32.7) if side > 0 else (-32.7, -13)
        w = m.wall((x0, FRONT), (x1, FRONT))
        mid = side * 22.35 - x0
        bays = [mid - 3.05, mid, mid + 3.05]
        arcade(m, w, bays, 1.2, .9, 10.7, 11.9, 20.6, .9, side < 0, side)
        courses(m, w, 12.6, 17, 1.4, 0, w.length)
        frieze(m, w, side * 22.35 - x0 - 5.1, side * 22.35 - x0 + 5.1, 11)
        for i, s in enumerate(bays):
            w.panel(s, .95, 1.7, 3.75, LAMP if (i + side) % 3 == 1 else PANE, -.84)
            w.panel(s, 4.95, 2.36, 1.75, CAST, -.82)
            if side < 0:
                w.arch(s, 7.1, 2.0, 4.4, FRAME, -.85, 10 if m.detail else 4)
                w.arch(s, 7.2, 1.76, 4.15, LAMP if i == 1 else PANE, -.80, 10 if m.detail else 4)
            if m.detail:
                for t in (-.75, -.25, .25, .75):
                    w.panel(s + t, 5.35, .27, 1.05, NICHE, -.78)
                for z in (2.2, 3.45):
                    w.panel(s, z, 1.7, .08, FRAME, -.80)
                w.panel(s, .95, .08, 3.75, FRAME, -.79)
                if side < 0:
                    for t in (-.32, .32):
                        w.panel(s + t, 7.2, .06, 3.4, FRAME, -.76)
                    for z in (8.4, 9.6):
                        w.panel(s, z, 1.76, .06, FRAME, -.77)
        for s in (mid - 1.525, mid + 1.525):
            x, y = w.xy(s, -.1)
            m.column(x, y, .9, .4, 8.7, PALE, 10 if m.detail else 6, cap=False)
            w.box(s, 9.55, 1.0, .95, 1.12, CAST, -.1)
        if m.detail:
            for s in (mid - 4.55, mid + 4.55):
                w.box(s, 9.55, .62, .22, 1.12, CAST, .02)
            w.box(mid, .55, 9.0, .9, .22, "71905a", 1.0)

        # The south wall has tall arches, the 6th Street wall is plain above its shops.
        if side < 0:
            w = m.wall((-32.7, 20.4), (-32.7, FRONT))
            bays = [6.95 + 3.22 * i for i in range(9)]
            arcade(m, w, bays, 1.12, 4.7, 8.6, 9.72, 20.6, .8, True, side)
            for i, s in enumerate(bays):
                w.arch(s, 4.8, 2.05, 4.8, FRAME, -.76, 8 if m.detail else 4)
                w.arch(s, 4.95, 1.75, 4.5, LAMP if i in (2, 6, 7) else PANE, -.71, 8 if m.detail else 4)
                if m.detail:
                    for z in (6.1, 7.3, 8.45):
                        w.panel(s, z, 1.75, .07, FRAME, -.67)
                    w.panel(s, 4.95, .07, 4.3, FRAME, -.66)
                w.box(s + 1.61, 7.75, .98, .12, .82, CAST, .03)
            frieze(m, w, 5.6, 35.2, 26)
            courses(m, w, 10.4, 17, 1.6)
        else:
            block(m, 32.3, 32.7, FRONT, 20.4, -.6, 20.6, WALL, PALE)
            w = m.wall((32.7, FRONT), (32.7, 20.4))
            frieze(m, w, 6.6, 35.4, 26)
            courses(m, w, 8.8, 17, 1.6)
            shops(m)
            w.box(w.length / 2, 7.2, w.length - 4, .24, .3, PALE, .06)
    corners(m)


def shops(m):
    brown = metal("4e3b31")
    block(m, 32.7, 33.2, -15.8, 14.8, -.6, 5.1, brown)
    w = m.wall((33.2, -15.8), (33.2, 14.8))
    for i in range(6):
        s = 2.55 + 5.1 * i
        w.panel(s, .25, 4.5, 2.75, LAMP if i in (1, 4) else PANE, .04)
        w.panel(s, 3.35, 4.5, 1.15, PANE, .04)
        if m.detail:
            for t in (-.75, .75):
                w.panel(s + t, .25, .09, 2.75, brown, .07)
            w.box(s - 2.55, -.4, .34, .22, 5.75, brown, .05)
    if m.detail:
        w.box(30.6, -.4, .34, .22, 5.75, brown, .05)


def corners(m):
    """Clustered piers and hooded figures at the four corners."""
    up, right = -pi / 2, 0
    top = 15.3
    for side in (-1, 1):
        facing = right if side > 0 else pi
        wall = side * 32.7
        # Stepped corner mass, then one pier for each figure.
        block(m, *sorted((side * 27.6, side * 33.75)), -21.45, -14.9, -.6, 7.3, WALL, PALE)
        block(m, *sorted((side * 30.6, side * 33.25)), -20.95, -18.1, 7.3, 14.7, WALL, PALE)
        for x in (31.75, 28.7, 16.4, 13.95):
            buttress(m, side * x, FRONT, up, 1.75, 1.0, 7.3 if x > 28 else -.6, top)
            figure(m, side * x, FRONT - .42, top - .35, 4.75, up)
        for y in (-19.25, -16.2, 15.9, 18.9):
            buttress(m, wall, y, facing, 1.75, .85, 7.3 if y < 0 else 5.1 if side > 0 else -.6, top)
            figure(m, wall + side * .36, y, top - .35, 4.75, facing)
        # The octagonal basin over each front corner.
        m.column(side * 31, -18.8, 20.6, .95, .45, PALE, 8, 1.42, cap=False, phase=pi / 8)
        m.column(side * 31, -18.8, 21.05, 1.42, 1.3, PALE, 8, cap="554f49", phase=pi / 8)
        if m.detail:
            for i in range(8):
                a = pi * i / 4
                m.box(side * 31 + 1.34 * cos(a), -18.8 + 1.34 * sin(a), 21.45, .12, .42, .42, CAST, a)


def entrance(m):
    """Slab under the tower, its two front piers and the great arch."""
    n = 16 if m.detail else 8
    block(m, -12.5, 12.45, -19.7, 20.7, -.6, SHOULDER, WALL, ROOF_LIGHT)
    for side in (-1, 1):
        a, b = 5.5, 12.55
        for x0, x1, y, z0, z1, tint in (
                (a, 13.05, -22.65, -.6, 6.9, WALL), (a, 12.75, -22.2, 6.9, 18.1, WALL),
                (a - .05, 12.85, -22.34, 18.1, 19.9, CAST), (a, b, -21.8, 19.9, SHOULDER, WALL)):
            block(m, *sorted((side * x0, side * x1)), y, -19.6, z0, z1, tint, PALE)
        s0, s1 = sorted((side * a, side * 12.75))
        w = m.wall((s0, -22.2), (s1, -22.2))
        s = w.length / 2
        courses(m, w, 8.4, 17.6, 1.5)
        for z, h in ((7.5, 4.3), (13.0, 4.2)):
            w.panel(s, z, 1.25, h, SHADE, .03)
            w.panel(s, z + .35, .85, 1.7, DARK, .06)
            if m.detail:
                for t in (-.2, .2):
                    w.panel(s + t, z + .35, .12, 1.7, PALE, .09)
                w.panel(s, z + 1.1, .85, .12, PALE, .09)
        w = m.wall((s0, -21.8), (s1, -21.8))
        w.panel(s, 20.6, .95, 1.6, DARK, .04)
        sash(m, w, s, 23.7, 1.05, 1.75, side > 0)
        w = m.wall((s0, -22.65), (s1, -22.65))
        w.panel(s, .9, 1.0, 1.7, PANE, .04)
        if m.detail:
            # Plain relief blocks in the band. The winged artwork is not copied.
            w = m.wall((s0, -22.34), (s1, -22.34))
            w.box(s, 18.35, 1.7, .16, 1.3, CAST_DARK)
            for t in (-2.25, 2.25):
                w.box(s + t, 18.45, 1.9, .14, 1.1, CAST_DARK)
        # Side windows on the shoulders.
        x = side * 12.48
        w = m.wall((x, -19.6 if side > 0 else 20.5), (x, 20.5 if side > 0 else -19.6))
        for i, y in enumerate((-16.8, -10.6, 9.5)):
            sash(m, w, y + 19.6 if side > 0 else 20.5 - y, 23.9, 1.1, 1.7, i == 1 and side < 0)

    # Arch wall, open below its springing to the paired columns.
    y, back, half, spring, crown = -21.9, -19.75, 3.35, 11.4, 14.75
    m.quad((-5.5, y, crown), (5.5, y, crown), (5.5, y, 19.9), (-5.5, y, 19.9), WALL)
    for side in (-1, 1):
        x0, x1 = sorted((side * half, side * 5.5))
        m.quad((x0, y, spring), (x1, y, spring), (x1, y, crown), (x0, y, crown), WALL)
        m.quad((x0, back, spring), (x1, back, spring), (x1, y, spring), (x0, y, spring), SHADE)
        block(m, *sorted((side * 3.45, side * 5.5)), -20.6, back, -.6, spring, SHADE)
        block(m, *sorted((side * 3.4, side * 5.5)), y - .1, -20.4, -.6, 1.7, PALE)
        block(m, *sorted((side * 4.95, side * 5.5)), y + .15, -20.4, 1.7, 9.8, SMOOTH)
        block(m, *sorted((side * 4.85, side * 5.5)), y, -20.4, 9.8, spring, CAST)
        m.column(side * 4.12, y + .72, 1.7, .66, 8.1, PALE, 14 if m.detail else 7, .58, cap=False)
        if m.detail:
            m.column(side * 4.12, y + .72, 1.7, .8, .4, CAST, 14, .7, cap=False)
        m.column(side * 4.12, y + .72, 9.8, .58, 1.3, CAST, 12 if m.detail else 6, .88, cap=False)
        m.box(side * 4.12, y + .72, 11.1, 1.6, 1.44, .3, CAST)
    arc = [(half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((b, y, zb), (a, y, za), (a, y, crown), (b, y, crown), WALL)
        m.quad((a, y, za), (b, y, zb), (b, back, zb), (a, back, za), SHADE)
    portal(m, back - .02, half, spring)

    w = m.wall((-5.5, y), (5.5, y))
    w.box(5.5, 15.95, 11, .5, .42, PALE, .2)
    if m.detail:
        for i in range(11):
            if i != 5:
                w.box(.5 + i, 15.4, .5, .46, .55, SMOOTH, .2)
        for s in (.62, 10.38):
            w.panel(s, 16.9, .8, 1.7, CAST, .04)
        # Blank tablet: the carved verse is left out.
        w.panel(5.5, 16.8, 8.3, 1.9, SHADE, .03)
        w.panel(5.5, 16.88, 8.14, 1.74, PALE, .05)
    w.box(5.5, 14.55, .95, .6, 1.4, CAST, .2)
    m.quad((5.5, y, 19.9), (-5.5, y, 19.9), (-5.5, y + .35, 19.9), (5.5, y + .35, 19.9), PALE)
    m.quad((-5.5, y + .35, 19.9), (5.5, y + .35, 19.9), (5.5, y + .35, 18.5), (-5.5, y + .35, 18.5), SHADE)
    m.quad((-5.5, y + .35, 18.5), (5.5, y + .35, 18.5), (5.5, -19.7, 18.5), (-5.5, -19.7, 18.5), SHADE)
    # Small colonnade, then the row of seven windows above it.
    block(m, -5.5, 5.5, -20.9, -19.7, 22, SHOULDER, WALL, PALE, bottom=True)
    for side in (-1, 1):
        block(m, *sorted((side * 4.35, side * 5.5)), -20.9, -19.7, 18.5, 22, WALL)
    m.quad((-4.35, -19.74, 18.5), (4.35, -19.74, 18.5), (4.35, -19.74, 22), (-4.35, -19.74, 22), DARK)
    for i in range(6):
        x = -3.1 + 1.24 * i
        m.column(x, -20.5, 18.5, .24, 2.8, PALE, 8 if m.detail else 5, cap=False)
        m.box(x, -20.5, 21.3, .62, .62, .7, CAST)
    w = m.wall((-5.5, -20.9), (5.5, -20.9))
    for i in range(7):
        sash(m, w, 5.5 + (i - 3) * 1.24, 23.6, .74, 1.75, i in (1, 5))


def portal(m, y, half, spring):
    """Bronze screen, with a blank roundel in place of the lodge emblem."""
    w = m.wall((-half, y), (half, y))
    n = 16 if m.detail else 8
    tint = curtain("5d6b78")
    w.panel(half, 0, 2 * half, spring, BRONZE, .01)
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        m.tri(w.pt(half, spring, .01), w.pt(half + half * cos(a), spring + half * sin(a), .01),
              w.pt(half + half * cos(b), spring + half * sin(b), .01), glass("384654"))
    for i in range(8):
        s = half + (i - 3.5) * .8
        w.arch(s, 3.7, .64, 5.7, LAMP if i in (1, 2, 4, 6) else tint, .05, 6 if m.detail else 3)
        w.panel(s, .15, .66, 2.3, PANE if i in (0, 7) else LAMP if i in (3, 4) else glass("54645f"), .05)
        if m.detail:
            for k in range(5):
                w.panel(s, 4.55 + k * .92, .64, .05, BRONZE, .08)
            w.panel(s, 10.0, .3, .3, CAST_DARK, .05)
            if 0 < i < 7:
                w.panel(s - .3, .15, .08, 2.3, brass("c19a4e"), .08)
    for i in range(16 if m.detail else 8):
        k = 16 if m.detail else 8
        a, b = 2 * pi * i / k, 2 * pi * (i + 1) / k
        c = (half, 12.0, .1)
        m.tri(w.pt(*c), w.pt(half + 1.45 * cos(a), 12 + 1.45 * sin(a), .1), w.pt(half + 1.45 * cos(b), 12 + 1.45 * sin(b), .1), BRONZE)
        if m.detail:
            m.beam(w.pt(half + 1.05 * cos(a), 12 + 1.05 * sin(a), .14), w.pt(half + 1.05 * cos(b), 12 + 1.05 * sin(b), .14), .05, brass("a07a4a"), 4)
    if m.detail:
        for i in range(1, 6):
            a = pi * i / 6
            m.beam(w.pt(half + 1.4 * cos(a), 12 + 1.4 * sin(a), .06), w.pt(half + 3.2 * cos(a), spring + 3.2 * sin(a), .06), .05, BRONZE, 4)
        for x in (-3.1, 3.1):
            m.prism(rectangle(x, y - 3.05, .9, .9), 0, .8, PALE, leaf("55743f"), rectangle(x, y - 3.05, 1.05, 1.05))
            m.dome(x, y - 3.05, .75, .42, .8, leaf("55743f"), 7, 3)
    m.light(0, y - 1.6, 5, 7, "ffc98a")


def tower(m):
    low, high, front, rear = 8.95, 8.0, -20.0, 20.5
    y_shaft = (-4.85, 5.15)
    m.prism(rectangle(0, (front + rear) / 2, 2 * low, rear - front), SHOULDER, LEDGE - .4, WALL, cap=False)
    m.prism(rectangle(0, (front + rear) / 2, 2 * low, rear - front), LEDGE - .4, LEDGE + .3, PALE, cap=False,
            roof=rectangle(0, (front + rear) / 2, 2 * high, rear - front))
    outer = rectangle(0, (front + rear) / 2, 2 * high, rear - front)
    inner = rectangle(0, (front + rear) / 2, 2 * high - 1.7, rear - front - 1.7)
    m.prism(outer, LEDGE + .3, TOWER, WALL, cap=False)
    m.cap(outer, TOWER, PALE, [inner[::-1]])
    m.sides(inner[::-1], TOWER_ROOF, inner[::-1], TOWER, SHADE)
    m.cap(inner, TOWER_ROOF, ROOF)

    # Guest floors. Occupied rooms are the same in both versions.
    north = [-17.0, -14.6, -12.2, -9.9, -5.0, -2.2, .6, 3.4, 5.9, 10.3, 13.0, 15.7]
    south = [-17.0, -14.2, -11.4, -8.6, 7.3, 9.7, 12.1, 14.5, 16.8]
    for f in range(6):
        z = 28.1 + 3.02 * f + (.2 if f > 3 else 0)
        x = low if f < 4 else high
        w = m.wall((x, front), (x, rear))
        for i, y in enumerate(north):
            sash(m, w, y - front, z, 1.15, 1.6, occupied(1, f, i))
        w = m.wall((-x, rear), (-x, front))
        for i, y in enumerate(south):
            sash(m, w, rear - y, z, 1.15, 1.6, occupied(2, f, i))
        w = m.wall((-x, front), (x, front))
        for i, s in enumerate((-3.4, 0, 3.4)):
            sash(m, w, x + s, z, 1.3, 1.6, occupied(6, f, i))
        w = m.wall((x, rear), (-x, rear))
        for i, s in enumerate((-4.6, -2.6, 2.6, 4.6)):
            sash(m, w, x + s, z, 1.1, 1.6, occupied(4, f, i))

    for x, z0, z1 in ((low, 27.6, 38.5), (high, 40.0, 47)):
        for a, b in (((x, front), (x, rear)), ((-x, rear), (-x, y_shaft[1])), ((-x, y_shaft[0]), (-x, front)),
                     ((-x, front), (x, front)), ((x, rear), (-x, rear))):
            courses(m, m.wall(a, b), z0, z1, 1.51)

    # Tall figures at the corners and along the 6th Street side.
    for x, y, a in ((-9.0, -19.3, -pi * .75), (9.0, -19.3, -pi * .25), (-9.0, 18.7, pi * .75),
                    (8.95, -7.4, 0), (8.95, 8.1, 0), (8.95, 17.9, 0)):
        block(m, *((x - 1, x + .85) if x < 0 else (x - .85, x + 1)), y - 1, y + 1, SHOULDER, LEDGE - 1.1, WALL)
        base = rectangle(x + (.08 if x > 0 else -.08), y, 1.85, 2)
        m.prism(base, LEDGE - 1.1, LEDGE + .2, PALE, roof=rectangle(x, y, 1.1, 1.1))
        figure(m, x, y, LEDGE - .1, 8.4, a, True)
    # Chimney at the rear corner, and the service riser behind.
    block(m, 8.8, 10.6, 19.4, 21.35, -.6, 51.45, WALL, "8f8678")
    block(m, -6.35, -5.35, 21.9, 23.3, 0, 52.4, metal("aba79d"), "6d6a65")
    for z in (12, 24, 36, 46.6):
        block(m, -6.1, -5.6, 20.4, 21.9, z, z + .2, UNIT, bottom=True)
    escape(m, rear)


def escape(m, rear):
    """Open steel fire escape in the middle of the alley side."""
    floors = [10, 13, 16, 19, 22, 25] + [28 + 3.05 * i for i in range(6)]
    for i, z in enumerate(floors):
        block(m, -1.6, 1.6, 20.7, 22.1, z, z + .1, IRON, bottom=m.detail)
        if m.detail:
            for h in (.5, 1.0):
                m.rail([(-1.6, 20.7, z + h), (-1.6, 22.1, z + h), (1.6, 22.1, z + h), (1.6, 20.7, z + h)], .035, IRON, 3)
            if i + 1 < len(floors):
                a, b = (-1.2, 1.2) if i % 2 else (1.2, -1.2)
                for y in (21.3, 21.9):
                    m.beam((a, y, z + .1), (b, y, floors[i + 1]), .06, IRON, 3)


def penthouse(m):
    """The elevator tower that breaks the south side of the slab."""
    x0, x1, y0, y1 = -11.7, -3.85, -4.85, 5.15
    mid = (y0 + y1) / 2
    for a, b in ((y0, -1.15), (1.45, y1)):
        block(m, -12.6, x0 + .1, a, b, FIELD, 30.4, WALL, PALE)
        block(m, -12.25, x0 + .1, a, b, 30.4, 37.6, WALL)
        ring = [(-12.25, a), (x0 + .1, a), (x0 + .1, b), (-12.25, b)]
        m.prism(ring, 37.6, 38.5, PALE, roof=[(x0, a), (x0 + .1, a), (x0 + .1, b), (x0, b)])
    block(m, x0, x1, y0, y1, SHOULDER - .1, 45.6, WALL, PALE)
    block(m, x0 + .15, x1 - .05, y0 + .1, y1 - .1, 45.6, 52.3, WALL, ROOF)
    rim = [(x0 + .15, y0 + .1), (x1 - .05, y0 + .1), (x1 - .05, y1 - .1), (x0 + .15, y1 - .1)]
    top = [(x0 + .45, y0 + .4), (x1 - .35, y0 + .4), (x1 - .35, y1 - .4), (x0 + .45, y1 - .4)]
    hole = [(x0 + .85, y0 + .8), (x1 - .75, y0 + .8), (x1 - .75, y1 - .8), (x0 + .85, y1 - .8)]
    m.prism(rim, 52.3, 53.7, WALL, cap=False)
    m.prism(rim, 53.7, 54.1, PALE, cap=False, roof=top)
    m.cap(top, 54.1, PALE, [hole[::-1]])
    m.sides(hole[::-1], 52.3, hole[::-1], 54.1, SHADE)
    block(m, x0 + .85, x1 - .75, -.25, .15, 52.3, 52.7, SHADE)

    w = m.wall((x0, y1), (x0, y0))
    w.panel(w.length / 2, 27.6, .9, 10, DARK, .03)
    for j, w in enumerate(m.walls(rim)):
        c = w.length / 2
        for s in (-1.35, 0, 1.35) if j in (1, 3) else (0,):
            w.panel(c + s, 47.9, .72, 3.6, DARK, .04)
            if m.detail:
                w.panel(c + s, 47.9, .1, 3.6, SHADE, .07)
        k = 9 if j in (1, 3) else 7
        for i in range(k if m.detail else 0):
            w.panel(w.length * (i + .5) / k, 52.55, .62, .72, CAST, .04)
        if not m.detail:
            w.panel(c, 52.6, w.length * .92, .6, "bcae9c", .04)
        m.light(*w.xy(c, 1.1), 49.5, 5, "ffd9a3")
    m.beam((-7.8, 1.6, 52.3), (-7.8, 1.6, 61.3), .11, metal("8b8c8a"), 6 if m.detail else 3, .05)


def rooftops(m):
    # Tower roof: rear upper deck, then measured plant along the middle.
    block(m, -5.2, 5, 13.5, 18.5, TOWER_ROOF, 48.45, SMOOTH, ROOF_LIGHT)
    for x0, x1, y0, y1, z in ((-4, 4, 8, 9.9, 47.85), (-1, 3, 11, 12.8, 47.85), (-4, -2.2, 10.8, 12.4, 47.9),
                              (-3, 3.4, -.9, .9, 47.85), (-3, 2, -3, -1.6, 47.6), (-4, 2, -16, -13.4, 48.1)):
        block(m, x0, x1, y0, y1, TOWER_ROOF, z, UNIT, "8d908e")
        if m.detail:
            n = max(1, round((x1 - x0) / 2))
            for i in range(n):
                m.column(x0 + (i + .5) * (x1 - x0) / n, (y0 + y1) / 2, z, .48, .08, "5a5d5d", 10)
    # South wing: three long skylights, a plant screen and the stair room.
    for y0, y1 in ((-2, 2), (-8.9, -5.1), (-15.9, -12)):
        block(m, -28, -18, y0, y1, FIELD, 22.75, SMOOTH, "55585a")
        if m.detail:
            for i in range(1, 6):
                m.box(-28 + 10 * i / 6, (y0 + y1) / 2, 22.75, .12, y1 - y0, .08, "8a8b88")
    block(m, -28.9, -14.8, 5.2, 9, FIELD, 25.5, metal("c2c6c4"), "d5d6d1")
    block(m, -32.2, -29.3, 4, 9.6, PARAPET, 23.5, SMOOTH, PALE)
    block(m, -29, -18.5, 4.05, 5.2, FIELD, 23.8, UNIT)
    block(m, -27.3, -13.8, 11.7, 20.35, FIELD, 25.9, WALL, ROOF)
    for x0, x1, y0, y1 in ((-27.3, -26.7, 11.7, 20.35), (-14.4, -13.8, 11.7, 20.35),
                           (-26.7, -14.4, 11.7, 12.3), (-26.7, -14.4, 19.75, 20.35)):
        block(m, x0, x1, y0, y1, 25.9, 26.35, SMOOTH, PALE)
    if m.detail:
        m.beam((-23, 17.9, 26.4), (-15.2, 15.2, 26.4), .42, metal("b7bab6"), 6)
        m.beam((-23, 17.9, 26.4), (-20, 19.3, 26.4), .42, metal("b7bab6"), 6)
    # North wing: raised rear hall with a taller plant room, and a curb by the tower.
    block(m, 16.2, 29.4, 14, 20.45, FIELD, 24.85, WALL, "e5e3dc")
    block(m, 12.9, 30, 20.4, 21.6, 12.5, 25.45, WALL, PALE)
    block(m, 21, 25, 15.7, 20.4, 24.85, 27.2, SMOOTH, "e5e3dc")
    block(m, 16.4, 27.6, 11, 14, FIELD, 23.1, SMOOTH, ROOF_LIGHT)
    block(m, 12.4, 14.2, -17.8, 13, FIELD, 22.85, SMOOTH, ROOF_LIGHT)
    block(m, -14, -12.4, 2, 5.5, FIELD, 23.2, SMOOTH, ROOF_LIGHT)
    block(m, 18, 23, 7.8, 9.9, FIELD, 21.95, UNIT)
    # Rear walls to the alley.
    for side in (-1, 1):
        a, b = (-31, -14) if side < 0 else (14, 31)
        y = 20.4
        w = m.wall((b, y), (a, y))
        for f, z in enumerate((3.2, 7.4) if side > 0 else (3.2, 7.4, 13.6, 18.2)):
            for i in range(5):
                sash(m, w, 2 + 3.25 * i, z, 1.1, 1.7, occupied(5 + side, f, i))
    if m.detail:
        block(m, -25.5, -12.6, 20.4, 21.4, 13.1, 13.35, IRON, bottom=True)


def build(m):
    wings(m)
    entrance(m)
    tower(m)
    penthouse(m)
    rooftops(m)
    for x, h in ((-15.2, 7.2), (-26.4, 6.0), (15.2, 7.0), (26.4, 5.8)):
        m.tree(x, -22.4, 0, h, "palm")
    for x in (-23, 23):
        m.light(x, -22.3, 9, 8, "ffd7a0")
    for x in (-9, 9):
        m.light(x, -23.2, 12, 9, "ffd7a0")
