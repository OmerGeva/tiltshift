"""One California Plaza. Two offset glass slabs, each with one round corner.

Grand Avenue is on the negative Y side. Heights start at 117.1 m NAVD88.
"""
from math import cos, sin, pi, hypot, atan2
from zlib import crc32
from art import glass, warm, metal, lit, pavers

PLACE = dict(
    name="One California Plaza",
    group="tower",
    at=[-118.2513554, 34.0522966],
    angle=-128.1,
    view=[0, 0, 88, 17.3, 62, 208],
    detail=38,
    replace=[[(-26.9, -19.2), (-12.4, -19.2), (-12.4, -24.5), (12, -24.5), (22.6, -20),
              (27.1, -9), (27.1, 24.5), (-12, 24.5), (-22.4, 20.1), (-26.9, 9)]],
    lot=dict(ground=[-28.3, -25.9, 28.4, 25.9], surface="plaza"),
)

BLUE = glass("5c87a6")
SHADE = glass("436b88")
LINE = "29475f"
LOUVRE = "202b35"
STONE = "b39c90"
TRIM = "c5afa2"
DARK = glass("2c4354")
DECK = "dedfda"
PARAPET = metal("a9bfca")

COURSE = 1.985        # sill to head, two courses to a storey
BASE, LOW, TALL = 16.0, 170.4, 178.3
LOW_ROUND = (-11.5, 9.05, 15.0)
TALL_ROUND = (11.5, -8.9, 15.2)


def arc(x, y, r, start, n):
    return [(x + r * cos(start + pi / 2 * i / n), y + r * sin(start + pi / 2 * i / n))
            for i in range(n + 1)]


BENDS = 8            # chords in each round corner, two panes to a chord


def outline(e, n):
    """Both slabs as one counterclockwise ring, e metres outside the glass."""
    x, y, r = TALL_ROUND
    a, b, q = LOW_ROUND
    return ([(-26.5 - e, -18.8 - e), (-12 - e, -18.8 - e), (-12 - e, -24.1 - e)]
            + arc(x, y, r + e, -pi / 2, n)
            + [(26.7 + e, 19.2 + e), (12.2 + e, 19.2 + e), (12.2 + e, 24.05 + e)]
            + arc(a, b, q + e, pi / 2, n))


def upper(e, n):
    """The tall slab where it clears the low roof. Its inner corner is round too."""
    x, y, r = TALL_ROUND
    return ([(-12 - e, -24.1 - e)] + arc(x, y, r + e, -pi / 2, n)
            + [(26.7 + e, 19.2 + e)] + arc(-5.5, 12.7, 6.5 + e, pi / 2, max(3, n // 2)))


def low(e, n):
    a, b, q = LOW_ROUND
    return ([(-26.5 - e, -18.8 - e), (-12, -18.8 - e), (-12, 12.7)]
            + arc(-5.5, 12.7, 6.5, pi / 2, max(3, n // 2))[::-1][1:]
            + [(12.2 + e, 19.2), (12.2 + e, 24.05 + e)] + arc(a, b, q + e, pi / 2, n))


def band(m, ring, z, h, tint):
    m.sides(ring, z, ring, z + h, tint)


def curb(m, outer, inner, z, top, tint):
    """A parapet with a visible inside face and a flat cap."""
    for (a, b), (c, d) in zip(zip(outer, outer[1:] + outer[:1]),
                              zip(inner, inner[1:] + inner[:1])):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), tint)
        m.quad((*d, z), (*c, z), (*c, top), (*d, top), tint)


def mullions(m, ring, z, top, step):
    for w in m.walls(ring):
        n = max(1, round(w.length / step))
        for i in range(n):
            w.panel(i * w.length / n, z, .11 if m.detail else .2, top - z, LINE, .09)


def rooms(m, ring):
    """The same few occupied offices at both detail levels."""
    for k, w in enumerate(m.walls(ring)):
        bays = max(1, round(w.length / 1.49))
        size = w.length / bays
        for j in range(74):
            if 27 < j < 31:
                continue
            for i in range(bays):
                if crc32(f"{k}/{j}/{i}".encode()) % 1000 < 34:
                    w.panel((i + .5) * size, 17.15 + j * COURSE + .2, size - .16,
                            COURSE - .3, warm("7898ad"), .05)


def louvre(m):
    # A single plant storey opens on the low slab, short of its two square corners.
    n = BENDS
    a, b, q = LOW_ROUND
    path = [(8.2, 24.05 + .16)] + arc(a, b, q + .16, pi / 2, n) + [(-26.66, -15.7)]
    for p, r in zip(path, path[1:]):
        m.quad((*p, 72.75), (*r, 72.75), (*r, 76.55), (*p, 76.55), LOUVRE)
        if m.detail:
            w = m.wall(p, r)
            for z in (73.7, 74.65, 75.6):
                w.panel(w.length / 2, z, w.length, .1, "46535d", .06)


def shaft(m):
    n = BENDS
    ring = outline(0, n)
    for i, w in enumerate(m.walls(ring)):
        # The two re-entrant returns sit in shade.
        tint = SHADE if i in (1, n + 5) else BLUE
        w.panel(w.length / 2, BASE, w.length, LOW - BASE, tint, 0)
    band(m, upper(0, n), LOW - .45, TALL - LOW + .45, BLUE)
    step = 1 if m.detail else 4
    for j in range(0, 78, step):
        z = 17.15 + j * COURSE
        if z < LOW - .3:
            band(m, outline(.07, n), z, .15 if m.detail else .24, LINE)
    for z in ((172.4, 174.35, 176.3) if m.detail else (174.35,)):
        band(m, upper(.07, n), z, .15 if m.detail else .24, LINE)
    pitch = 1.49 if m.detail else 2.98
    mullions(m, ring, BASE, LOW, pitch)
    mullions(m, upper(0, n), LOW, TALL, pitch)
    louvre(m)
    rooms(m, ring)


def places(ring, step):
    """Even positions along a ring, with the direction of the face there."""
    parts = []
    for (ax, ay), (bx, by) in zip(ring, ring[1:] + ring[:1]):
        parts.append((ax, ay, bx - ax, by - ay, hypot(bx - ax, by - ay)))
    runs, run = [], [parts[0]]
    for p, q in zip(parts, parts[1:]):
        turn = atan2(p[2] * q[3] - p[3] * q[2], p[2] * q[2] + p[3] * q[3])
        if abs(turn) > 1:
            runs.append(run)
            run = []
        run.append(q)
    runs.append(run)
    for run in runs:
        total = sum(p[4] for p in run)
        count = max(1, round(total / step))
        for i in range(count + 1):
            s = total * i / count
            for x, y, dx, dy, size in run:
                if s <= size + 1e-6:
                    break
                s -= size
            # Corner piers stay inside the ends of their own face.
            end = 1 if i == 0 else -1 if i == count else 0
            yield x + dx * s / size, y + dy * s / size, atan2(dy, dx), end


def base(m):
    n = BENDS
    wall, face = outline(-.35, n), outline(.45, n)
    band(m, wall, 0, 15.5, DARK)
    # Plinth, spandrel and head courses in warm stone, then a shadowed clerestory.
    for z, top in ((0, .55), (7.4, 8.9), (11.7, 13.1)):
        band(m, face, z, top - z, STONE)
        for (a, b), (c, d) in zip(zip(face, face[1:] + face[:1]),
                                  zip(wall, wall[1:] + wall[:1])):
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), TRIM)
            if z and m.detail:
                m.quad((*c, z), (*d, z), (*b, z), (*a, z), STONE)
    lip = outline(.55, n)
    band(m, lip, 15.5, .5, TRIM)
    m.cap(lip, 16, TRIM)
    m.cap(lip[::-1], 15.5, STONE)
    for x, y, a, end in places(outline(.05, n), 4.9):
        for z, top, w in ((.55, 7.4, 1.5), (8.9, 11.7, 2.7), (13.1, 15.5, .7)):
            k = end * (w / 2 - .4)
            m.box(x + k * cos(a), y + k * sin(a), z, w, .8 if z < 13 else .3,
                  top - z, STONE, a, top=False, bottom=False)
    # The low stone wing fills the return on the plaza side.
    m.box(19.75, 21.95, 0, 14.8, 5.4, 8.6, STONE, top=TRIM)
    for x in (15, 19.75, 24.5):
        m.box(x, 24.68, .6, 3.1, .12, 6.1, DARK, top=False)
    # Lobby doors on Grand Avenue and in the corner return.
    for x in (-4.99, -.28, 4.43):
        m.box(x, -23.86, .55, 2.9, .1, 3.1, warm("91a6ac"), top=False)
        m.light(x, -25.2, 3.6, 5, "ffc98d")
    m.box(-19.3, -18.56, .55, 2.9, .1, 3.1, warm("91a6ac"), top=False)
    m.light(-19.3, -20.2, 3.6, 5, "ffc98d")


def roofs(m):
    n = BENDS
    m.cap(low(-.5, n), 170.0, DECK)
    m.cap(upper(-.8, n), 175.97, DECK)
    curb(m, low(0, n), low(-.5, n), 170, LOW, PARAPET)
    curb(m, upper(0, n), upper(-.8, n), 175.97, TALL, PARAPET)
    # Raised landing deck and its western step. No numerals or lettering.
    m.box(4.2, -1.35, 175.98, 17.6, 18.5, .97, "c9cbc8")
    m.box(-7.3, 3.9, 175.98, 5.4, 8, .97, "c9cbc8")
    m.box(4.2, -1.35, 176.96, 15.4, 15.4, .06, "b5534a")
    m.box(4.2, -1.35, 177.03, 14.6, 14.6, .06, "f0f0ec")
    if m.detail:
        for r, tint in ((4.3, "b5534a"), (3.8, "f0f0ec")):
            m.column(4.2, -1.35, 177.1, r, .05 if r > 4 else .1, tint, 24)
    # Window-washing rig near the round inner corner.
    m.box(-.6, 16.6, 175.98, 4.4, 2, 2.9, "7c8a91")
    for x, dx in ((-2.6, -.9), (1.4, .9)):
        m.beam((x, 16.2, 178.7), (x + dx, 17.9, 181.35), .22, "66757d", 4)
    for x, y in ((-7.5, 11.2), (-6, 5.2), (18.2, .7), (20.8, -.2)):
        m.box(x, y, 175.98, 2.3, 1.2, 1.1, "a4afb2")
    # Two slim aerials. Lidar misses them, so they stay at the measured roof maximum.
    for x, y in ((16.5, 14.5), (-8.4, -19.8)):
        m.beam((x, y, 175.98), (x, y, 181.3), .11, "d8dcda", 4)
        m.box(x, y, 181.2, .3, .3, .25, lit("ff6257"))
    # Open mechanical well on the low roof: a plant house and six cooling fans.
    m.box(-18.3, -5.6, 170.02, 10.4, 17.6, .1, "a9afae")
    m.box(-18.2, -.9, 170.1, 8.6, 3.7, 2.8, "87969a", top="a8b4b5")
    m.box(-20.2, -5.3, 170.1, 2, 5.2, 2.8, "87969a", top="a8b4b5")
    for x in (-22.3, -18.9, -15.5):
        for y in (-12.3, -15.6):
            m.box(x, y, 170.1, 2.3, 2.3, 1.9, "718185", top="97a5a7")
            if m.detail:
                m.column(x, y, 172.0, .85, .16, "3c4b51", 10)
    if m.detail:
        a, b, q = LOW_ROUND
        track = [(4, 21.6)] + arc(a, b, q - 2.6, pi / 2, n) + [(-23.9, 4.5)]
        m.rail([(*p, 170.55) for p in track], .09, "87969a", 4)


def build(m):
    m.box(.05, 0, 0, 56.4, 51.5, .07, pavers("c1b3a7"), bottom=False)
    base(m)
    shaft(m)
    roofs(m)
