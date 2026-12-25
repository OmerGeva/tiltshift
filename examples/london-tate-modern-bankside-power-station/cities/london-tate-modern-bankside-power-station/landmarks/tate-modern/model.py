"""Tate Modern, the former Bankside Power Station, with its 2016 tower.

X runs along the river front and Y points to the Thames. The outline is
generalized mapping. Heights are published for the chimney and the tower.
"""
from math import hypot

from art import along, brick, curtain, edges, glass, metal, warm

# Generalized outline in local metres, counterclockwise.
OUTLINE = [(-84.2, 29.2), (-84.2, -27.4), (-76.9, -27.4), (-77.2, -33), (-84.2, -71.9), (-81, -73.2),
           (-47.6, -89.5), (-24, -44.7), (45.4, -44.7), (45.4, -63.1), (91.3, -63.1), (91.3, -30.8),
           (80.6, -30.8), (80.6, 29.2)]
STACK = (-1.8, 29.8)                    # chimney centre
CHIMNEY = [(-8.2, 23.4), (4.6, 23.4), (4.6, 36.2), (-8.2, 36.2)]

PLACE = dict(
    name="Tate Modern",
    at=[-0.09934, 51.50765815],
    angle=-4.5,
    group="attraction",
    view=[-8, -14, 26, 17.1, 60, 152],
    detail=110,
    replace=[OUTLINE, CHIMNEY],
    lot=dict(ground=[(-85.6, 30.6), (-85.6, -28.8), (-78.4, -28.8), (-78.7, -33.2), (-85.9, -72.8),
                     (-81.6, -74.6), (-47, -91.4), (-23.1, -46.1), (44.7, -46.1), (44.7, -63.8), (92.7, -63.8),
                     (92.7, -29.4), (82, -29.4), (82, 30.6), (6, 30.6), (6, 37.6), (-9.6, 37.6), (-9.6, 30.6)],
             surface="plaza"),
)

BRICK = brick("8d745f")
PALE = brick("9c826a")
SHADE = brick("6d594b")
WEAVE = brick("86705f")
COPING = "a89a8a"
STONE = "c9c2b6"
GRAVEL = "aa9d8a"
LEAD = "80868c"
DARK = glass("2c3338")
LAMP = warm("39424a")
BEAM = curtain("8fb3ae")
FROST = "9fb3b2"
MULLION = metal("66797a")
SOLAR = glass("2d3a55")
SKY = glass("6f8288")
FRAME = metal("d5dad9")
IRON = metal("3b3f42")

W, E, S, N = -84.2, 80.6, -27.4, 29.2
WALL = 28.0                             # brick parapet
ROOF = 27.2
BEAM_TOP = 36.6                         # two glazed storeys above it
CAP = 23.6                              # top of the projecting brick panels
RECESS = 24.0                           # wall behind the chimney
BAY0, BAY1 = -20.5, 16.9


def slots(m, w, s, z, h, seed, n=4, pitch=1.75):
    """A group of tall narrow windows between brick piers."""
    w.panel(s, z, n * pitch + .5, h, SHADE, .05)
    for i in range(n):
        x = s + (i - (n - 1) / 2) * pitch
        w.panel(x, z + .3, 1.02, h - .6, DARK, .11)
        # The same few lit panes appear at both levels of detail.
        for j in range(4):
            if (seed * 7 + i * 5 + j * 3) % 11 < 2:
                w.panel(x, z + .6 + j * (h - .9) / 4, .96, (h - .9) / 4 - .4, LAMP, .16)
        if m.detail:
            for j in range(1, 8):
                w.panel(x, z + .3 + (h - .6) * j / 8, 1.02, .12, IRON, .2)
    if m.detail:
        for i in range(n + 1):
            w.box(s + (i - n / 2) * pitch, z, .42, .6, h, BRICK)


def bay_wall(m, a, b, groups, seed, bottom=2.4):
    """Plain brick panels with corbelled heads between the window groups."""
    w = m.wall(a, b)
    at = 0
    half = 4.1
    for k, s in enumerate(groups):
        slots(m, w, s, bottom, CAP - bottom - .8, seed + k)
        panel(m, w, at, s - half)
        at = s + half
    panel(m, w, at, w.length)


def panel(m, w, a, b):
    if b - a < 2:
        return
    mid, width = (a + b) / 2, b - a - .5
    w.box(mid, 0, width, 1.3, CAP - .9, BRICK)
    w.box(mid, CAP - .9, width + .25, 1.75, .9, SHADE, top=COPING)
    if m.detail:
        n = round(width / 1.15)
        for i in range(n):
            w.box(a + .25 + (i + .5) * width / n, CAP - 1.75, .4, 1.62, .85, SHADE)


def parapet(m, ring, z, tint=COPING, every=1.4):
    """A thin coping over a dentilled brick band, which reads as a fine line."""
    for a, b in ring:
        w = m.wall(a, b)
        w.box(w.length / 2, z - .3, w.length + .3, .7, .3, tint)
        if m.detail:
            w.panel(w.length / 2, z - 1.75, w.length, 1.1, SHADE, .06)
            for i in range(round(w.length / every)):
                w.panel((i + .5) * w.length / round(w.length / every), z - 1.75, .5, 1.1, BRICK, .16)


def main_block(m):
    ring = [(W, S), (E, S), (E, N), (BAY1, N), (BAY1, RECESS), (BAY0, RECESS), (BAY0, N), (W, N)]
    m.prism(ring, 0, ROOF, BRICK, cap=GRAVEL)
    for a, b in edges(ring):            # inner face of the parapet
        w = m.wall(b, a)
        w.box(w.length / 2, ROOF, w.length, .5, WALL - ROOF, BRICK)
    parapet(m, list(edges(ring)), WALL)
    # River front: three window groups either side of the chimney.
    bay_wall(m, (E, N), (BAY1, N), [15.2, 32.4, 49.6], 1)
    bay_wall(m, (BAY0, N), (W, N), [14.1, 31.3, 48.5], 5)
    # Recess behind the chimney, with broad windows on two floors.
    w = m.wall((BAY1, RECESS), (BAY0, RECESS))
    for k, s in enumerate((5.6, w.length - 5.6)):
        for j, z in enumerate((11.5, 19.8)):
            w.panel(s, z, 9.6, 3.0, DARK, .08)
            w.panel(s + (2.4 if (j + k) % 2 else -2.4), z + .15, 2.2, 2.7, LAMP, .13)
            w.box(s, z - .35, 10.2, .6, .35, STONE)
            for i in range(5 if m.detail else 0):
                w.panel(s - 4.8 + 2.4 * i, z, .16, 3.0, IRON, .18)
    # North entrance and cafe glazing at the foot of the chimney.
    w.panel(5.6, .1, 9.6, 3.6, DARK, .1)
    w.panel(w.length - 5.6, .1, 9.6, 3.6, DARK, .1)
    w.panel(w.length - 7.8, .3, 2.6, 3.0, LAMP, .15)
    for x in (-13.4, 9.8):
        w.box(BAY1 - x, 3.9, 10.4, 2.6, .35, IRON, out=1.1)
    ends(m)


def ends(m):
    """West and east fronts: the gallery side, then the tall Turbine Hall."""
    for x, flip, seed in ((W, -1, 9), (E, 1, 14)):
        a, b = ((x, N), (x, S)) if flip < 0 else ((x, S), (x, N))
        w = m.wall(a, b)

        def at(y):
            return N - y if flip < 0 else y - S

        for k, y in enumerate((23.2, 14.6, 6.0)):
            slots(m, w, at(y), 5.2, CAP - 6, seed + k, 3, 1.5)
        for y in (27.6, 18.9, 10.3, 1.4):
            w.box(at(y), 0, 3.0, 1.1, CAP - .9, BRICK)
            w.box(at(y), CAP - .9, 3.3, 1.5, .9, SHADE, top=COPING)
        # The hall is lit by one very tall window above a low, wide door.
        y = -13.6
        w.panel(at(y), 8.2, 12.4, 16.4, SHADE, .05)
        for i in range(6):
            s = at(y) + (i - 2.5) * 1.95
            w.panel(s, 8.6, 1.3, 15.6, DARK, .1)
            if i in (1, 4):
                w.panel(s, 9 + i, 1.2, 4.2, LAMP, .15)
            for j in range(1, 8 if m.detail else 0):
                w.panel(s, 8.6 + 1.95 * j, 1.3, .12, IRON, .18)
        w.panel(at(y), .1, 17, 4.0, DARK, .1)
        w.panel(at(y) + 3, .2, 4.4, 3.2, LAMP, .15)
        w.box(at(y), 4.3, 18, 1.8, .4, IRON, out=.5)


def lightbeam(m):
    """The two-storey glass box laid along the old boiler house."""
    a, b, s, n, z = -78.6, 72.2, 6.0, 23.6, ROOF
    ring = [(a, s), (b, s), (b, n), (a, n)]
    m.sides(ring, z, ring, BEAM_TOP - .5, BEAM)
    m.prism([(a - .25, s - .25), (b + .25, s - .25), (b + .25, n + .25), (a - .25, n + .25)],
            BEAM_TOP - .5, BEAM_TOP, FRAME, cap=GRAVEL)
    mid = z + 4.3
    for w in m.walls(ring):
        w.panel(w.length / 2, mid, w.length, .22, MULLION, .07)
        w.panel(w.length / 2, z, w.length, .5, LEAD, .07)
        count = round(w.length / (2.5 if m.detail else 10))
        for i in range(count + 1):
            w.panel(i * w.length / count, z, .16 if m.detail else .24, BEAM_TOP - .5 - z, MULLION, .09)
    # Long clear openings: the members' room and restaurant.
    south, north = m.walls(ring)[0], m.walls(ring)[2]
    for w, c, width, low in ((south, 14, 14, mid + .3), (south, 58, 26, z + .7), (south, 143, 9, mid + .3),
                             (north, 100, 24, mid + .3), (north, 30, 16, z + .7)):
        w.panel(c, low, width, 2.7, DARK, .13)
        w.panel(c - width * .22, low + .2, width * .22, 2.3, LAMP, .18)
        for i in range(1, round(width / 2.5) if m.detail else 0):
            w.panel(c - width / 2 + i * width / round(width / 2.5), low, .1, 2.7, MULLION, .22)
    # Hatches and small plant on the gravel roof.
    for i in range(12):
        x = a + 8 + i * 12.3
        m.box(x, 11.5 + (i * 5 % 7) * 1.3, BEAM_TOP, 3.2, 1.9, .5 + .15 * (i % 3), LEAD, top="b6bcbd")
        if m.detail:
            m.box(x + 4.6, 9.5 + (i * 3 % 5) * 2.2, BEAM_TOP, 1.4, 1.4, .7, "c6c8c4")
    # Pale terrace with flush rooflights on the hall side.
    m.box((a + b) / 2, 2.7, ROOF, b - a, 6.2, .16, "c8bda8")
    for i in range(11):
        x = a + 7 + i * 13.7
        m.box(x, 3.6, ROOF + .16, 9.6, 3.2, .12, SOLAR if i % 4 == 1 else FROST)
        for j in range(1, 6 if m.detail else 0):
            m.box(x - 4.8 + 1.6 * j, 3.6, ROOF + .28, .1, 3.2, .05, FRAME)


def hall_roof(m):
    """Solar panels beside the long glazed ridge of the Turbine Hall."""
    a, b = -80.5, 77
    m.box((a + b) / 2, -13.7, ROOF, b - a, 25.4, .3, LEAD)
    z = ROOF + .3
    s, r, n = -18.2, -13.4, -9.2
    x0, x1, top = -76, 68, z + 2.9
    low = z + .7
    m.box((x0 + x1) / 2, (s + n) / 2, z, x1 - x0, n - s, .7, "9aa0a3", top=False)
    m.quad((x0, s, low), (x1, s, low), (x1, r, top), (x0, r, top), SKY)
    m.quad((x1, n, low), (x0, n, low), (x0, r, top), (x1, r, top), SKY)
    m.tri((x0, n, low), (x0, s, low), (x0, r, top), SKY)
    m.tri((x1, s, low), (x1, n, low), (x1, r, top), SKY)
    m.beam((x0, r, top), (x1, r, top), .16, FRAME, 4)
    bars = 60 if m.detail else 15
    for i in range(bars + 1):
        x = x0 + (x1 - x0) * i / bars
        m.beam((x, s, low + .04), (x, r, top + .04), .08 if m.detail else .14, FRAME, 3)
        if m.detail:
            m.beam((x, r, top + .04), (x, n, low + .04), .08, FRAME, 3)
    for i in range(24 if m.detail else 8):
        k = 24 if m.detail else 8
        width = 145 / k
        x = x0 + (i + .5) * width
        m.quad((x - width / 2 + .4, -8.2, z + .25), (x + width / 2 - .4, -8.2, z + .25),
               (x + width / 2 - .4, -2.6, z + .95), (x - width / 2 + .4, -2.6, z + .95), SOLAR)
    for i in range(12):
        m.box(-70 + i * 12.4, -22.6, z, 2.6, 2.9, .55, "c3c7c6")
    # Guard rail between the terrace and the hall roof.
    if m.detail:
        m.beam((a, -.7, ROOF + 1.3), (b, -.7, ROOF + 1.3), .05, IRON, 3)
        for i in range(53):
            m.beam((a + i * (b - a) / 52, -.7, ROOF), (a + i * (b - a) / 52, -.7, ROOF + 1.3), .04, IRON, 3)


def square(half):
    x, y = STACK
    return [(x - half, y - half), (x + half, y - half), (x + half, y + half), (x - half, y + half)]


def chimney(m):
    """A square brick shaft, 99 m high, with central ribs and a stepped head."""
    foot, neck, head = square(6.0), square(5.7), square(5.3)
    m.prism(foot, 0, 87.0, BRICK, cap=COPING, roof=neck)
    m.prism(head, 87.0, 97.9, PALE, cap=False)
    m.prism(square(5.45), 97.9, 98.4, COPING, bottom=True)
    m.prism(square(5.1), 98.4, 99.0, LEAD, roof=square(4.6))
    for (a, b), (c, d) in zip(edges(foot), edges(neck)):
        for t in (.40, .5, .60):
            p, q = along(a, b, t), along(c, d, t)
            m.beam((*p, 30), (*q, 87), .62, SHADE if t == .5 else BRICK, 4)
            m.beam((*q, 87), (*along(q, STACK, .05), 91.8), .55, PALE, 4)
        for t in (.045, .955) if m.detail else ():
            m.beam((*along(a, b, t), 0), (*along(c, d, t), 87), .34, PALE, 4)
        w = m.wall(c, d)
        for i in range(16 if m.detail else 0):
            if not 5 < i < 10:
                w.box((i + .5) * w.length / 16, 82.6, .32, .5, 4.3, PALE)
        if m.detail:
            w = m.wall(*[along(v, STACK, .072) for v in (c, d)])
            for i in range(14):
                w.box((i + .5) * w.length / 14, 95.6, .3, .4, 1.9, SHADE)
    # Low shoulders tie the shaft to the front.
    x, y = STACK
    for side in (-1, 1):
        m.box(x + side * 7.8, 26.4, 0, 3.8, 5.2, 30.6, BRICK, top=COPING)
        m.box(x + side * 7.8, 26.4, 30.6, 3.2, 4.6, 1.9, SHADE, top=COPING)


# The tower. Each row pairs a corner on the ground with one at the roof.
# Several ground points share a roof corner, which makes the folded facets.
TOP = 64.5
SW, SE, NE, NW = (-78.2, -66.5), (-50.6, -66.5), (-46.8, -42.5), (-74.4, -42.5)
FOLD = [((-79.8, -48.0), SW), ((-84.0, -71.8), SW), ((-67.0, -80.0), SW), ((-47.8, -89.0), SE),
        ((-37.2, -69.7), SE), ((-24.2, -45.0), NE), ((-24.2, -27.6), NE), ((-76.8, -27.6), NW)]


def ring(z, inset=0):
    points = [along(a, b, z / TOP * .999) for a, b in FOLD]
    if inset:
        cx = sum(p[0] for p in points) / len(points)
        cy = sum(p[1] for p in points) / len(points)
        points = [along(p, (cx, cy), inset / hypot(p[0] - cx, p[1] - cy)) for p in points]
    return points


def facet(m, k, z, h, s0, s1, tint, out):
    """A strip lying on one sloping facet, between two fractions of its width."""
    lo, hi = ring(z), ring(z + h)
    a, b = m.wall(lo[k], lo[(k + 1) % 8]), m.wall(hi[k], hi[(k + 1) % 8])
    m.quad(a.pt(s0 * a.length, z, out), a.pt(s1 * a.length, z, out),
           b.pt(s1 * b.length, z + h, out), b.pt(s0 * b.length, z + h, out), tint)


def slit(m, k, z, h, s0, s1, lights=()):
    facet(m, k, z, h, s0, s1, DARK, .12)
    facet(m, k, z + h, .3, s0, s1, STONE, .2)
    for a, b in lights:
        facet(m, k, z + .15, h - .3, s0 + (s1 - s0) * a, s0 + (s1 - s0) * b, LAMP, .18)
    if m.detail:
        for i in range(1, 8):
            t = s0 + (s1 - s0) * i / 8
            facet(m, k, z, h, t - .003, t + .003, FRAME, .22)


def tower(m):
    # Brick slabs parted by continuous window bands.
    bands = [(6.2, 9.4), (26.6, 28.4), (36.2, 37.9), (51.6, 52.6), (56.0, 59.0)]
    z = 0
    for low, high in bands:
        m.prism(ring(z), z, low, WEAVE, roof=ring(low), cap=COPING)
        open_air = low == 56.0
        a, b = ring(low, 2.6 if open_air else .5), ring(high, 2.6 if open_air else .5)
        m.sides(a, low, b, high, DARK)
        for k in range(8):
            facet(m, k, high, .32, 0, 1, STONE, .1)
            p, q = m.wall(a[k], a[(k + 1) % 8]), m.wall(b[k], b[(k + 1) % 8])
            if p.length < 5:
                continue
            count = max(2, round(p.length / 3.2))
            for i in range(count):
                if (i * 5 + k * 3 + round(low)) % 7 < 2:
                    u, v = (i + .08) / count, (i + .92) / count
                    m.quad(p.pt(u * p.length, low + .1, .05), p.pt(v * p.length, low + .1, .05),
                           q.pt(v * q.length, high - .1, .05), q.pt(u * q.length, high - .1, .05), LAMP)
                if m.detail and not open_air:
                    m.beam(p.pt(i / count * p.length, low, .06), q.pt(i / count * q.length, high, .06), .07, FRAME, 3)
        if open_air:                    # public terrace behind concrete columns
            rim, head = ring(low, .55), ring(high, .55)
            for (a0, a1), (b0, b1) in zip(edges(rim), edges(head)):
                length = hypot(a1[0] - a0[0], a1[1] - a0[1])
                count = round(length / 3.7)
                for i in range(count):
                    m.beam((*along(a0, a1, (i + .5) / count), low), (*along(b0, b1, (i + .5) / count), high), .34, STONE, 4)
                if m.detail and length > 1:
                    m.beam((*a0, low + 1.1), (*a1, low + 1.1), .05, IRON, 3)
        z = high
    m.prism(ring(z), z, TOP - .4, WEAVE, roof=ring(TOP - .4), cap=LEAD)
    crown = [SW, SE, NE, NW]
    for a, b in edges(crown):
        m.beam((*a, TOP - .2), (*b, TOP - .2), .2, COPING, 4)
    # Two open plant wells in the pale metal roof.
    for x in (-71, -55):
        m.box(x, -55.5, TOP - .4, 5.6, 4.6, .25, FRAME, top="5b6165")
        for d in (-1.3, 1.3):
            m.box(x + d, -55.5, TOP - .15, 1.7, 2.8, .15, "b9bfc0")
    for i in range(1, 14 if m.detail else 0):
        x, y = along(SW, SE, i / 14), along(NW, NE, i / 14)
        m.beam((*x, TOP - .4), (*y, TOP - .4), .05, "9aa1a6", 3)
    # Short slits, staggered from floor to floor and facet to facet.
    some = [(.13, .24), (.63, .74)]
    slit(m, 2, 46.2, 1.0, .02, .30, some[:1])
    slit(m, 2, 41.6, 1.2, .42, .98, some)
    slit(m, 2, 31.6, 1.3, .30, .98, some)
    slit(m, 2, 21.0, 1.3, .03, .42, some[1:])
    slit(m, 2, 15.4, 1.3, .30, .96, some)
    slit(m, 3, 41.6, 1.2, .02, .80, some[:1])
    slit(m, 3, 31.6, 1.3, .02, .92, some)
    slit(m, 3, 15.4, 1.3, .02, .55, some[1:])
    slit(m, 4, 47.6, 1.1, .35, .97, some[:1])
    slit(m, 4, 43.8, 1.1, .28, .97, some[1:])
    slit(m, 4, 40.0, 1.1, .40, .97, some[:1])
    slit(m, 4, 19.2, 1.4, .06, .86, some)
    slit(m, 0, 44.0, 1.2, .10, .85, some[:1])
    slit(m, 0, 20.6, 1.3, .20, .97, some)
    slit(m, 7, 46.4, 1.1, .20, .80, some[1:])
    slit(m, 7, 31.6, 1.3, .10, .70, some[:1])
    slit(m, 7, 18.0, 1.3, .25, .95, some)
    slit(m, 1, 31.6, 1.3, .05, .95, some[:1])
    # Entrance glazing at the foot of the terrace side.
    slit(m, 4, .3, 3.6, .12, .92, [(.05, .16), (.42, .54), (.8, .9)])
    slit(m, 2, .3, 3.6, .55, .95, [(.3, .5)])


def south_side(m):
    """The brick-woven link, then the former switch house and its substation."""
    y0, y1 = -44.7, S
    # New gallery wing with a glass roof, continuing the tower's skin.
    m.prism([(-50, y0), (3, y0), (3, y1), (-50, y1)], 0, 27.0, WEAVE, cap=GRAVEL)
    parapet(m, [((-24, y0), (3, y0)), ((3, y0), (3, y1))], 27.6)
    m.box(-22, -35.6, 27.0, 26, 11.5, .7, FROST)
    for i in range(1, 13 if m.detail else 0):
        m.box(-35 + i * 2, -35.6, 27.7, .12, 11.5, .06, FRAME)
    m.box(-3.4, -38.5, 27.0, 5, 3, 1.4, "a9aeae")
    w = m.wall((-24, y0), (3, y0))
    w.panel(8.5, 4.6, 1.7, 18.4, STONE, .06)
    w.panel(8.5, 4.8, 1.3, 18.0, DARK, .12)
    w.panel(8.5, 9.4, 1.25, 4.2, LAMP, .17)
    w.panel(8.5, 18.2, 1.25, 4.2, LAMP, .17)
    # Former switch house: long brick wall under a row of high windows.
    top = 22.4
    m.prism([(3, y0), (78.5, y0), (78.5, y1), (3, y1)], 0, top - .6, BRICK, cap="5d5b59")
    parapet(m, [((3, y0), (78.5, y0)), ((78.5, y0), (78.5, y1))], top)
    w = m.wall((3, y0), (78.5, y0))
    for i in range(13):
        s = 4 + i * 5.6
        w.panel(s, 16.9, 4.3, 1.9, DARK, .1)
        if i in (2, 7, 8):
            w.panel(s + .9, 17.05, 1.6, 1.6, LAMP, .15)
        w.box(s, 16.5, 4.8, .5, .35, STONE)
        if m.detail:
            for d in (-1.1, 0, 1.1):
                w.panel(s + d, 16.9, .1, 1.9, IRON, .18)
    for i in range(7):
        w.box(6.8 + i * 5.6, 0, .8, .8, 15.6, SHADE)
    for x in (14, 34, 54, 70):
        m.box(x, -35.8, top - .6, 7, 4.2, .9, LEAD, top="9a9f9f")
        if m.detail:
            m.box(x + 6.5, -33, top - .6, 2, 2, 1.3, "a9aeae")
    for x in (4.2, 58):                 # small brick upstands on the ridge
        m.box(x, -29.5, top - .6, 2.4, 3, 7.4, BRICK, top=COPING)
    # Substation blocks at the south-east, with cooling plant on the roof.
    h = 14.6
    low = [(45.4, -63.1), (91.3, -63.1), (91.3, -30.8), (78.5, -30.8), (78.5, y0), (45.4, y0)]
    m.prism(low, 0, h - .6, BRICK, cap="77736d")
    parapet(m, [(low[5], low[0]), (low[0], low[1]), (low[1], low[2]), (low[2], low[3])], h)
    for (a, b), n in (((low[0], low[1]), 8), ((low[1], low[2]), 5), ((low[5], low[0]), 3)):
        w = m.wall(a, b)
        w.box(w.length / 2, 4.6, w.length + .2, .4, .4, SHADE)
        for i in range(n):
            s = (i + .5) * w.length / n
            for j, z in enumerate((1.3, 7.6)):
                w.panel(s, z, 3.0, 2.5, DARK, .1)
                if (i * 3 + j * 4 + n) % 9 == 0:
                    w.panel(s - .7, z + .15, 1.3, 2.2, LAMP, .15)
                if m.detail:
                    w.box(s, z - .3, 3.4, .5, .25, STONE)
                    for d in (-.5, .5):
                        w.panel(s + d, z, .09, 2.5, FRAME, .19)
    for i in range(5):
        for j in range(2):
            x, y = 52 + i * 6.2, -58.4 + j * 6.6
            m.box(x, y, h - .6, 4.6, 4.4, 2.3, metal("9ea5a6"), top="6f7678")
            if m.detail:
                m.column(x, y, h + 1.7, 1.5, .5, "c0c5c5", 10, cap="3f4548")
    m.box(85, -47, h - .6, 6, 12, 1.6, metal("a9aeae"), top="7d8485")


def build(m):
    main_block(m)
    lightbeam(m)
    hall_roof(m)
    chimney(m)
    south_side(m)
    tower(m)
