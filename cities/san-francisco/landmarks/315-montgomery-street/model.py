"""315 Montgomery Street, the 1921 Commercial Union Assurance Building.

Local metres. +X runs along Pine Street towards Montgomery, +Y along
Montgomery towards California. Zero is 7.9 m NAVD88. See source.json.
"""
from math import cos, pi, sin
from zlib import crc32
from art import Wall, ashlar, brick, clay, glass, leaf, metal, window

W, E, S, N = -23.9, 19.35, -20.0, 18.7
# The light court opens west, towards 555 California Street.
RING = [(W, S), (E, S), (E, N), (W, N), (W, 5.0), (-17.9, 5.0), (-17.9, 5.6), (.5, 5.6),
        (.5, -7.0), (-17.4, -7.0), (-17.4, -4.7), (W, -4.7)]
STREET = [(W, -4.7), (W, S), (E, S), (E, N), (W, N), (W, 5.0)]

PLACE = dict(name="315 Montgomery Street", at=[-122.4029593, 37.7921363], angle=8.98,
             group="building", order=95, detail=54, view=[0, 0, 48, 18.35, 57, -50],
             # Masks test the footprint centroid, which falls inside the light
             # court. The filled outline covers it and no neighbor.
             replace=[[(-24.17, -19.81), (19.89, -19.81), (19.86, 19.91), (-23.27, 19.91)]])

PODIUM, SHAFT, DECK, CORNICE = 15.8, 56.6, 67.3, 68.3
FLOORS = 11
RISE = (SHAFT - PODIUM - .5) / FLOORS

GRANITE = ashlar("d3cdc0")
TRIM = "ddd6c6"
CREAM = "e6dfcd"
BRICK = brick("b29b82")
DARK = glass("38424a")
ROOM = window("4b5054")
BRONZE = metal("3a3634")


def occupied(*key, share=17):
    return crc32(repr(key).encode()) % 100 < share


def pane(*key, share=17):
    return ROOM if occupied(*key, share=share) else DARK


def offset(path, d):
    """Push the open street path outward, with square corners."""
    x0, x1 = W - d, E + d
    return [(x0 if x == W else x1, y if y in (-4.7, 5.0) else (S - d if y == S else N + d))
            for x, y in path]


def band(m, z, top, out, tint, back=-.02, part=None):
    """One moulding around the four public faces, closed at the court.

    A part is a pair of matching outer and inner paths for a broken course.
    """
    a, b = part or (offset(STREET, out), offset(STREET, back))
    for i in range(len(a) - 1):
        p, q, r, s = a[i], a[i+1], b[i+1], b[i]
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)
        m.quad((*p, top), (*q, top), (*r, top), (*s, top), tint)
        m.quad((*s, z), (*r, z), (*q, z), (*p, z), tint)
        if back < -.1:
            m.quad((*r, z), (*s, z), (*s, top), (*r, top), tint)
    for i, flip in ((0, True), (-1, False)):
        f = [(*a[i], z), (*b[i], z), (*b[i], top), (*a[i], top)]
        m.quad(*(f[::-1] if flip else f), tint)


def sill(wall, s, z, w, tint, out=.16):
    wall.panel(s, z - .2, w, .2, tint, out)
    wall.model.quad(wall.pt(s-w/2, z, out), wall.pt(s+w/2, z, out),
                    wall.pt(s+w/2, z, 0), wall.pt(s-w/2, z, 0), tint)


def shaft(m, face, wall, bays):
    """Paired sash windows, eleven floors, one shared sill to each pair."""
    pitch = (wall.length - 1.6) / bays
    for b in range(bays):
        s = .8 + pitch * (b + .5)
        for f in range(FLOORS):
            z = PODIUM + 1.35 + f * RISE
            for k in (-1, 1):
                wall.panel(s + k*.88, z, 1.12, 2.05, pane(face, f, b, k), .05)
                if m.detail:
                    wall.panel(s + k*.88, z + 1.0, 1.12, .09, BRONZE, .09)
            if m.detail:
                sill(wall, s, z, 3.1, TRIM)


def arcade(m, face, wall, bays):
    """The tall round-headed storey under the cornice."""
    pitch = (wall.length - 1.6) / bays
    n = 10 if m.detail else 6
    for b in range(bays):
        s = .8 + pitch * (b + .5)
        wall.arch(s, SHAFT + .75, 2.75, 7.35, DARK, .1, n)
        for k in (-1, 1):
            if occupied(face, "arch", b, k, share=22):
                wall.panel(s + k*.62, SHAFT + .95, 1.08, 2.5, ROOM, .13)
            if occupied(face, "arch top", b, k, share=18):
                wall.panel(s + k*.62, SHAFT + 4.35, 1.08, 2.05, ROOM, .13)
        if m.detail:
            wall.panel(s, SHAFT + 3.6, 2.6, .62, BRONZE, .15)
            wall.panel(s, SHAFT + .75, .13, 7.2, BRONZE, .17)
            # Raised archivolt around the opening.
            z = SHAFT + .75 + 7.35 - 1.375
            pts = [(cos(pi*i/n), sin(pi*i/n)) for i in range(n+1)]
            for (a, h), (c, k) in zip(pts, pts[1:]):
                m.quad(wall.pt(s+1.375*a, z+1.375*h, .22), wall.pt(s+1.72*a, z+1.72*h, .22),
                       wall.pt(s+1.72*c, z+1.72*k, .22), wall.pt(s+1.375*c, z+1.375*k, .22), "f0e9d8")
    if m.detail:
        for b in range(bays + 1):
            s = .8 + pitch * b
            if 0 < b < bays:
                wall.box(s, SHAFT + .7, .62, .22, 5.95, "efe8d7", .11)
                wall.box(s, SHAFT + 6.45, .86, .3, .32, "f0e9d8", .15)
                # Plain roundels stand in for the ornamental medallions.
                mid = wall.pt(s, SHAFT + 8.35, .09)
                rim = [wall.pt(s+.46*cos(pi*i/4), SHAFT+8.35+.46*sin(pi*i/4), .09) for i in range(8)]
                for i in range(8):
                    m.tri(mid, rim[i], rim[(i+1) % 8], "c9bfa9")


def grade(face, s, length):
    """Sidewalk height. Pine Street climbs away from Montgomery."""
    return -.7 if face == "east" else 2.6 - 3.2 * s / length


def storefronts(m, face, wall, bays, only=None):
    pitch = (wall.length - 1.9) / bays
    for b in range(bays):
        if only and b not in only:
            continue
        s = .95 + pitch * (b + .5)
        z = grade(face, s, wall.length) + .55
        wall.panel(s, z, 2.55, 9.75 - z, DARK, .04)
        # Two sheets above the bronze spandrel, one shop window below.
        for k in (-1, 1):
            if occupied(face, "second", b, k, share=38):
                wall.panel(s + k*.62, 7.25, 1.1, 2.3, ROOM, .08)
        if occupied(face, "shop", b, share=60):
            wall.panel(s, z + .35, 2.25, min(2.6, 4.7 - z), ROOM, .08)
        wall.panel(s, 5.35, 2.55, 1.65, BRONZE, .12)
        wall.panel(s, 11.85, 1.95, 2.6, pane(face, "third", b, share=30), .05)
        if m.detail:
            wall.panel(s, z, .11, 9.7 - z, BRONZE, .14)
            wall.panel(s, 11.85, .1, 2.6, BRONZE, .09)
            wall.panel(s, 13.75, 1.95, .1, BRONZE, .09)
            sill(wall, s, 11.85, 2.2, TRIM)
    if m.detail:
        for b in range(bays + 1):
            if only and 3 < b < 6:
                continue
            s = .95 + pitch * b
            z = grade(face, s, wall.length)
            wall.box(s, z - .4, 1.15, .3, 10.3 - z, GRANITE, .15)
            wall.box(s, 9.9, 1.35, .42, .42, TRIM, .21)
            wall.box(s, 11.85, .95, .1, 2.6, "c5bdac", .05)


def rear(m, face, wall, bays):
    """Quiet lower windows on the two plaza sides, clear of the paving."""
    pitch = (wall.length - 1.6) / bays
    for b in range(bays):
        s = .8 + pitch * (b + .5)
        wall.panel(s, 11.85, 1.95, 2.6, pane(face, "third", b, share=25), .05)
        if face == "north":
            wall.panel(s, 5.6, 1.95, 3.4, pane(face, "second", b, share=30), .05)
        if m.detail:
            sill(wall, s, 11.85, 2.2, TRIM)
            wall.panel(s, 11.85, .1, 2.6, BRONZE, .09)


def portal(m, wall):
    """A real opening in the Montgomery front, with a deep coffered barrel vault."""
    r, mid, spring, base, deep = 3.15, wall.length / 2, 9.75, -5, -4.2
    n = 14 if m.detail else 8
    arc = [(mid - r*cos(pi*i/n), spring + r*sin(pi*i/n)) for i in range(n+1)]
    L = wall.length

    def face(s0, z0, s1, z1):
        m.quad(wall.pt(s0, z0), wall.pt(s1, z0), wall.pt(s1, z1), wall.pt(s0, z1), GRANITE)
    face(0, base, mid - r, PODIUM)
    face(mid + r, base, L, PODIUM)
    vault = "d9c7a4"
    for (a, z), (c, k) in zip(arc, arc[1:]):
        m.quad(wall.pt(a, z), wall.pt(c, k), wall.pt(c, PODIUM), wall.pt(a, PODIUM), GRANITE)
        m.quad(wall.pt(a, z, deep), wall.pt(c, k, deep), wall.pt(c, k), wall.pt(a, z), vault)
        m.tri(wall.pt(mid, spring, deep), wall.pt(c, k, deep), wall.pt(a, z, deep), "cbb892")
    m.quad(wall.pt(mid-r, base, deep), wall.pt(mid-r, spring, deep),
           wall.pt(mid-r, spring), wall.pt(mid-r, base), GRANITE)
    m.quad(wall.pt(mid+r, base), wall.pt(mid+r, spring),
           wall.pt(mid+r, spring, deep), wall.pt(mid+r, base, deep), GRANITE)
    m.quad(wall.pt(mid-r, base, deep), wall.pt(mid+r, base, deep),
           wall.pt(mid+r, spring, deep), wall.pt(mid-r, spring, deep), GRANITE)
    m.quad(wall.pt(mid-r, -.5), wall.pt(mid+r, -.5), wall.pt(mid+r, -.5, deep),
           wall.pt(mid-r, -.5, deep), "b9b3a8")
    # Glazed entrance at the back of the porch.
    wall.panel(mid, -.45, 3.5, 7.6, DARK, deep + .06)
    for k in (-1, 1):
        wall.panel(mid + k*.82, 2.7, 1.45, 1.7, ROOM, deep + .1)
        wall.panel(mid + k*.82, -.4, 1.45, 2.4, ROOM, deep + .1)
    m.light(*wall.pt(mid, 7.5, -1.6), 9, "ffc98c")
    if m.detail:
        for z in (2.2, 4.6):
            wall.panel(mid, z, 3.5, .4, BRONZE, deep + .13)
        R = r + .62
        rim = [(mid - R*cos(pi*i/n), spring + R*sin(pi*i/n)) for i in range(n+1)]
        for i in range(n):
            (a, z), (c, k), (e, g), (f, h) = arc[i], arc[i+1], rim[i+1], rim[i]
            m.quad(wall.pt(a, z, .2), wall.pt(c, k, .2), wall.pt(e, g, .2), wall.pt(f, h, .2), TRIM)
            m.quad(wall.pt(f, h, .2), wall.pt(e, g, .2), wall.pt(e, g), wall.pt(f, h), TRIM)
            if i % 2:
                # Alternate vault ribs read as coffers from the street.
                m.quad(wall.pt(a, z-.04, deep+.4), wall.pt(c, k-.04, deep+.4),
                       wall.pt(c, k-.04, -.5), wall.pt(a, z-.04, -.5), "b49b72")
        wall.box(mid, spring + r - .15, .75, .55, 1.4, TRIM, .27)
        for k in (-1, 1):
            wall.box(mid + k*(r + .55), -1.5, 1.0, .3, 11.7, GRANITE, .15)
            wall.box(mid + k*(r + .55), 9.9, 1.2, .42, .42, TRIM, .21)
            wall.arch(mid + k*(r + 2.0), 2.1, 1.05, 3.4, "a9a295", .05, 8)


def court(m):
    """Plain brick walls around the west-facing light well."""
    m.cap([(W, -4.7), (-17.4, -4.7), (-17.4, -7), (.5, -7), (.5, 5.6), (-17.9, 5.6),
           (-17.9, 5), (W, 5)], PODIUM + .1, "8e8a83")
    for name, a, b, bays in (("court n", (-17.9, 5.6), (.5, 5.6), 5), ("court e", (.5, 5.6), (.5, -7), 3),
                             ("court s", (.5, -7), (-17.4, -7), 5)):
        wall = Wall(m, a, b)
        for f in range(FLOORS + 2):
            for i in range(bays):
                on = occupied(name, f, i, share=13)
                if on or m.detail:
                    wall.panel(wall.length*(i+.5)/bays, PODIUM + 1.35 + f*RISE, 1.3, 2.05,
                               ROOM if on else DARK, .05)


def roof(m):
    m.cap(RING, DECK, "aaa398")
    grey = brick("a2937f")
    # The set-back penthouse forms two bars either side of the court.
    for y, d, top, name in ((-10.95, 6.1, 70.7, "south"), (9.45, 7.7, 71.3, "north")):
        m.box(-.5, y, DECK, 35, d, top - DECK, grey, top="c2bbad", bottom=False)
        if not m.detail:
            continue
        for a, b, bays in (((-18, y-d/2), (17, y-d/2), 12), ((17, y+d/2), (-18, y+d/2), 12)):
            # Only the terrace side has a row of windows.
            if (name == "south") != (a[0] < 0):
                continue
            wall = Wall(m, a, b)
            wall.row(bays, DECK + .75, 1.95, 1.25,
                     lambda i, name=name: pane("penthouse", name, i, share=20), .5, .05)
        for a, b in (((17, y-d/2), (17, y+d/2)), ((-18, y+d/2), (-18, y-d/2))):
            Wall(m, a, b).row(2, DECK + .75, 1.95, 1.25, DARK, .5, .05)
    if m.detail:
        for x in (-14, -10.2, -6.4, -2.6):
            m.box(x, -16.7, DECK, 2.7, 1.0, .5, "5b5148", bottom=False)
            m.box(x, -16.7, DECK + .5, 2.4, .8, .55, leaf("66804f"), bottom=False)
        for x, y, w, d, h in ((-12, -10.8, 3.2, 2.1, 1.0), (-4.5, -11.1, 2.2, 1.8, .8), (-9, 9.4, 3.0, 2.2, .7)):
            m.box(x, y, 70.7 if y < 0 else 71.3, w, d, h, metal("a9aca9"), bottom=False)
        m.beam((E - .5, S + .5, DECK), (E - .5, S + .5, 76.5), .07, metal("d9d9d4"))


def chamfer(cx, cy, r, c):
    return [(cx-r+c, cy-r), (cx+r-c, cy-r), (cx+r, cy-r+c), (cx+r, cy+r-c),
            (cx+r-c, cy+r), (cx-r+c, cy+r), (cx-r, cy+r-c), (cx-r, cy-r+c)]


def belvedere(m):
    """Square attic, arcaded lantern, tiled hip and small copper cupola."""
    x, y = 9.85, -1.0
    m.box(x, y, DECK, 14.7, 14.4, 74.4 - DECK, CREAM, top="b9b1a2", bottom=False)
    for px, py, w, d in ((x, y-7.05, 14.9, .5), (x, y+7.05, 14.9, .5),
                         (x-7.2, y, .5, 13.6), (x+7.2, y, .5, 13.6)):
        m.box(px, py, 74.2, w, d, 1.1, CREAM)
    for name, a, b in (("e", (x+7.35, y-7.2), (x+7.35, y+7.2)), ("w", (x-7.35, y+7.2), (x-7.35, y-7.2))):
        wall = Wall(m, a, b)
        for i in range(5):
            wall.panel(14.4*(i+.5)/5, 71.55, 1.2, 1.7, pane("attic", name, i, share=20), .05)
    body = chamfer(x, y, 4.95, 1.25)
    m.sides(body, 74.4, body, 84.05, CREAM)
    for i, wall in enumerate(m.walls(body)):
        if i % 2:
            wall.arch(wall.length/2, 78.2, .75, 2.1, DARK, .05, 6)
            continue
        for k in (-1, 0, 1):
            wall.arch(wall.length/2 + k*2.2, 76.1, 1.75, 5.7, DARK, .05, 8 if m.detail else 5)
        if m.detail:
            wall.panel(wall.length/2, 75.75, 7.2, .3, TRIM, .14)
            for k in (-1.5, -.5, .5, 1.5):
                m.column(*wall.xy(wall.length/2 + k*2.2, .1), 76.05, .2, 4.4, "f0e9d8", 6, cap=False)
                wall.box(wall.length/2 + k*2.2, 80.4, .55, .3, .4, "f0e9d8", .15)
            wall.box(wall.length/2, 83.2, wall.length + .2, .3, .3, TRIM, .15)
    eave = chamfer(x, y, 5.7, 1.35)
    m.prism(eave, 84.05, 84.5, TRIM, cap=False, bottom=True)
    top = chamfer(x, y, 1.3, .38)
    m.prism(eave, 84.5, 87.9, clay("b66f4c"), cap="a99c87", roof=top)
    copper = metal("7f9d90")
    m.column(x, y, 87.9, .95, 3.6, CREAM, 8, phase=pi/8, cap=False)
    m.column(x, y, 91.5, 1.15, .3, copper, 8, phase=pi/8)
    m.column(x, y, 91.8, 1.0, 1.65, copper, 8, upper=0, phase=pi/8)
    if m.detail:
        for i in range(8):
            a = pi*i/4
            px, py = x + .89*cos(a), y + .89*sin(a)
            m.box(px, py, 88.6, .06, .38, 2.2, DARK, a, bottom=False)


def build(m):
    # Outer masonry, with the Montgomery podium left to the portal.
    p = offset(STREET, .15)
    for a, b in zip(p, p[1:]):
        if a[0] < E or b[0] < E:
            m.quad((*a, -5), (*b, -5), (*b, PODIUM), (*a, PODIUM), GRANITE)
    m.sides(RING, PODIUM, RING, SHAFT, BRICK)
    # Cream terra cotta on the public faces, plain brick around the court.
    for i, (a, b) in enumerate(zip(RING, RING[1:] + RING[:1])):
        tint = BRICK if 4 <= i <= 10 else CREAM
        m.quad((*a, SHAFT), (*b, SHAFT), (*b, DECK), (*a, DECK), tint)
    # Return walls where the court meets the plaza.
    m.quad((W, 5, -5), (-17.9, 5, -5), (-17.9, 5, PODIUM), (W, 5, PODIUM), GRANITE)
    m.quad((-17.4, -4.7, -5), (W, -4.7, -5), (W, -4.7, PODIUM), (-17.4, -4.7, PODIUM), GRANITE)
    m.quad((W, 5, -5), (W, -4.7, -5), (W, -4.7, PODIUM+.1), (W, 5, PODIUM+.1), GRANITE)

    faces = (("south", (W, S), (E, S), 10), ("east", (E, S), (E, N), 9),
             ("north", (E, N), (W, N), 10), ("west s", (W, -4.7), (W, S), 3),
             ("west n", (W, N), (W, 5.0), 3))
    for name, a, b, bays in faces:
        wall = Wall(m, a, b)
        shaft(m, name, wall, bays)
        arcade(m, name, wall, bays)
    south, east = Wall(m, p[1], p[2]), Wall(m, p[2], p[3])
    storefronts(m, "south", south, 10)
    storefronts(m, "east", east, 9, (0, 1, 2, 6, 7, 8))
    portal(m, east)
    rear(m, "north", Wall(m, p[3], p[4]), 10)
    rear(m, "west s", Wall(m, p[0], p[1]), 3)
    rear(m, "west n", Wall(m, p[4], p[5]), 3)

    band(m, PODIUM - .75, PODIUM - .1, .55, TRIM)
    band(m, PODIUM - .1, PODIUM + .35, .95, TRIM)
    band(m, SHAFT - .1, SHAFT + .4, .32, TRIM)
    band(m, 66.6, CORNICE, .6, CREAM, back=-.55)
    if m.detail:
        # The belt course stops either side of the Montgomery arch.
        a, b = offset(STREET, .48), offset(STREET, -.02)
        lo, hi = -.65 - 3.8, -.65 + 3.8
        band(m, 10.35, 10.95, 0, TRIM, part=(a[:3] + [(a[2][0], lo)], b[:3] + [(b[2][0], lo)]))
        band(m, 10.35, 10.95, 0, TRIM, part=([(a[2][0], hi)] + a[3:], [(b[2][0], hi)] + b[3:]))
        band(m, SHAFT - RISE - .05, SHAFT - RISE + .2, .2, TRIM)
        band(m, 65.95, 66.6, .3, "cfc5b0")
        # Small upright antefixes along the cornice.
        q = offset(STREET, .45)
        for a, b in zip(q, q[1:]):
            wall = Wall(m, a, b)
            n = round(wall.length / 1.45)
            for i in range(n):
                s = wall.length * (i + .5) / n
                l, r, t = wall.pt(s-.3, CORNICE), wall.pt(s+.3, CORNICE), wall.pt(s, CORNICE+.6)
                k = wall.pt(s, CORNICE, -.3)
                m.tri(l, r, t, CREAM)
                m.tri(r, k, t, CREAM)
                m.tri(k, l, t, CREAM)
    court(m)
    roof(m)
    belvedere(m)
