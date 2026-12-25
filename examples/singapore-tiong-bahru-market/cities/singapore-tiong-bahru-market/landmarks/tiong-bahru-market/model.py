"""Tiong Bahru Market, Singapore. Three wings round a courtyard, parking on the roof.

Plan points are metres east and north of a survey reference, moved to the
model origin by at(). Plan positions follow machine-inferred roof strips.
Heights are estimates from storey counts.
"""
from math import cos, hypot, pi, radians, sin

from art import edges, glass, leaf, metal, standing_seam, warm


def at(points):
    return [(x + 3, y - 5) for x, y in points]


def offset(ring, d):
    """Move every edge outward by d metres. The ring runs counterclockwise."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = hypot(x - a, y - b), hypot(c - x, e - y)
        n1, n2 = ((y - b) / u, (a - x) / u), ((e - y) / v, (x - c) / v)
        k = d / max(.35, 1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append((x + k * (n1[0] + n2[0]), y + k * (n1[1] + n2[1])))
    return out


DRUM, R = at([(39.6, 33)])[0], 11


def arc(r, a, b, n):
    return [(DRUM[0] + r * cos(radians(a + (b - a) * i / n)),
             DRUM[1] + r * sin(radians(a + (b - a) * i / n))) for i in range(n + 1)]


WEST = at([(-53.2, 45.7), (-51.2, -18), (-51.4, -35.7)])
SOUTH = at([(-34.6, -50.7), (-20.7, -34.6), (40.6, 13.5)])
NORTH = at([(28.2, 44.8), (28.1, 48.4)])
OUTER = WEST + SOUTH + arc(R, -52, 82, 10) + NORTH
COURT = at([(-32.3, -10.8), (-23.5, -12.7), (18, 21.4), (21, 25.4), (19.6, 29.9),
            (-20.3, 28.5), (-33.3, 28)])
GARDEN = at([(-21, -10.7), (18, 21.4), (21, 25.4), (19.6, 29.9), (-20.3, 28.5), (-21, 28.4)])

LOT = offset(WEST + SOUTH + arc(R + .5, -52, 82, 10) + NORTH, .4)

PLACE = dict(name="Tiong Bahru Market", at=[103.83247304, 1.28484522], angle=0,
             group="attraction", view=[6, 4, 5, 18.95, 60, -134], detail=60,
             replace=[OUTER], lot=dict(ground=LOT, surface="plaza"))

WHITE, CREAM, SHADE = "eeebe3", "ddd7ca", "c5c0b6"
RED, AWNING = "b3262f", "a8242d"
DARK = glass("39424a")
SHOP = glass("4b4a48")
SLAT = metal("aeb0ac")
CANOPY = standing_seam("6f7a81")
STEEL = metal("8d969a")
DECK = "8f9190"

LEDGE, FLOOR, SILL, HEAD, ROOF, TOP = 4.2, 4.8, 6.1, 8.35, 9.0, 10.1


def band(m, ring, z, top, tint, d=0., under=False):
    """A band standing d metres proud of ring, with its own shelf."""
    outer = offset(ring, d)
    m.prism(outer, z, top, tint, cap=False)
    if d:
        m.cap(outer, top, tint, [ring])
        if under:
            m.cap(outer, z, SHADE, [offset(ring, -1.7)])


def occupied(face, bay, floor):
    return (face * 7 + bay * 5 + floor * 3) % 8 in (1, 4)


def facades(m):
    m.prism(offset(OUTER, -1.7), 0, LEDGE, SHADE, cap=False)
    band(m, OUTER, LEDGE, FLOOR, WHITE, .75, True)
    m.prism(OUTER, FLOOR, TOP, WHITE, cap=False)
    band(m, OUTER, TOP - .28, TOP, RED, .16)
    if m.detail:
        for z in (5.12, 5.48):
            band(m, OUTER, z, z + .1, RED, .09)

    for j, (face, back) in enumerate(zip(m.walls(OUTER), m.walls(offset(OUTER, -1.7)))):
        if face.length < 9:
            continue
        n = max(2, round(face.length / 6.4))
        step = face.length / n
        for i in range(n):
            s = (i + .5) * step
            t = s - (face.length - back.length) / 2
            if 1.8 < t < back.length - 1.8:
                back.panel(t, .25, step - 1.3, 3.1, SHOP, .05)
                if occupied(j, i, 0):
                    back.panel(t - .7, .45, 1.9, 2.2, warm("e5bd86"), .1)
            if i:
                x, y = face.xy(i * step, -.35)
                m.column(x, y, 0, .3, LEDGE, WHITE, 8 if m.detail else 4, cap=False)
                if m.detail:
                    m.column(x, y, 0, .33, 1.25, RED, 8, cap=False)
        # Long louvred openings, broken by plain piers, as on Seng Poh Road.
        groups = max(1, round(face.length / 13.5))
        width = face.length / groups
        for i in range(groups):
            s, w = (i + .5) * width, width - 2.6
            face.panel(s, SILL, w, HEAD - SILL, DARK, .04)
            lamps = max(1, int(w / 2.6))
            for k in range(lamps):
                if occupied(j + 2, i * 4 + k, 1):
                    face.panel(s + ((k + .5) / lamps - .5) * w, SILL + .08, 1.7, .74,
                               warm("e2bd86"), .12)
            face.box(s, HEAD, w + .9, .7, .16, WHITE, .35, top=None if m.detail else WHITE)
            for z in (6.95, 7.15, 7.35, 7.55, 7.75, 7.95, 8.15) if m.detail else (7.7, 8.05):
                if m.detail:
                    face.box(s, z, w, .16, .07, SLAT, .24)
                else:
                    face.panel(s, z, w, .16, SLAT, .2)
            if m.detail:
                for k in range(1, round(w / 3)):
                    face.box(s + (k / round(w / 3) - .5) * w, SILL, .09, .12, HEAD - SILL, SLAT, .12)


def courtyard(m):
    m.cap(offset(OUTER, -.05), ROOF, DECK, [COURT])
    m.prism(offset(OUTER, -.32), ROOF, TOP, CREAM, cap=False)
    m.cap(OUTER, TOP, RED, [offset(OUTER, -.32)])
    # Level two terrace under open sky at the west end.
    terrace = at([(-32.3, -10.8), (-23.5, -12.7), (-21, -10.7), (-21, 28.4), (-33.3, 28)])
    m.cap(terrace, FLOOR, "8d6f66")
    m.cap(GARDEN, .13, "7e9b55")

    for ring, z, low in ((GARDEN, 0, True), (COURT, FLOOR, False)):
        back = offset(ring, 2.2)
        faces = m.walls(ring[::-1])
        for j, face in enumerate(faces):
            if face.length < 6:
                continue
            # The open west side of the garden faces the space under the terrace.
            n = max(1, round(face.length / 5.6))
            step = face.length / n
            high = LEDGE - .2 if low else ROOF - .5 - z
            face.panel(face.length / 2, z, face.length, high, SHOP, -2.2)
            for i in range(n):
                if occupied(j + 4, i, 0 if low else 1):
                    face.panel((i + .5) * step, z + .9, 2.7, 1.35, warm("efc98f"), -2.1)
                if i:
                    m.column(*face.xy(i * step, -.3), z, .24, high, WHITE,
                             6 if m.detail else 4, cap=False)
        m.cap(back, z + .03, "b3a597", [ring])
    m.prism(GARDEN[::-1], LEDGE - .3, FLOOR + .1, WHITE, cap=False)
    m.prism(COURT[::-1], ROOF - .75, TOP, WHITE, cap=False)
    m.cap(offset(COURT, 1.05), TOP, leaf("6c8a48"), [COURT])
    m.prism(offset(COURT, 1.05), ROOF, TOP, CREAM, cap=False)

    for face in m.walls(COURT[::-1]):
        if face.length > 6:
            a, b, l = .15, face.length - .15, ROOF - .7
            m.quad(face.pt(a, l - .75, 1.7), face.pt(b, l - .75, 1.7),
                   face.pt(b, l + .45, .05), face.pt(a, l + .45, .05), AWNING)
            m.quad(face.pt(a, l - 1, 1.7), face.pt(b, l - 1, 1.7),
                   face.pt(b, l - .75, 1.7), face.pt(a, l - .75, 1.7), RED)
    if m.detail:
        for face in m.walls(GARDEN[::-1]):
            m.beam(face.pt(0, 5.9), face.pt(face.length, 5.9), .045, "6d5b50", 4)
            for i in range(int(face.length / .9)):
                face.box((i + .5) * .9, FLOOR, .05, .05, 1.1, "6d5b50", 0)

    # Garden paths, palms and the terrace parasols.
    m.box(*at([(-9, 13.5)])[0], .1, 21, 1.5, .08, "c9c2b2", .32)
    m.box(*at([(-13, 11)])[0], .1, 1.5, 21, .07, "c9c2b2")
    for x, y, h in [(-17, 3, 8), (-16, 20, 9), (4, 17, 9.5), (9, 22, 7.5), (1, 24, 7), (-13, 24, 6)]:
        m.tree(*at([(x, y)])[0], .13, h, "palm")
    for x, y in [(-29, -5), (-29, 3.5), (-29, 12), (-29, 20.5), (-24, -1), (-24, 7.5), (-24, 16), (-24, 24)]:
        x, y = at([(x, y)])[0]
        base = [(x + 2.1 * cos(pi * k / 2 + .8), y + 2.1 * sin(pi * k / 2 + .8)) for k in range(4)]
        for a, b in edges(base):
            m.tri((*a, 7.3), (*b, 7.3), (x, y, 8.6), "a2949b")
        m.column(x, y, FLOOR, .07, 2.6, STEEL, 4, cap=False)
        if m.detail:
            m.column(x, y, 5.5, .65, .07, "8b6b57", 8)
    for x, y in [(-29, 1), (-29, 17), (-24, 9), (-10, 25), (6, 26), (-9, -3), (8, 10)]:
        m.light(*at([(x, y)])[0], 7.1 if x < -20 else 3.4, 6.5, "ffc98c")


def strip(m, ring, high):
    """Monopitch cover for the parking bays. ring is counterclockwise and its
    first edge is the raised one."""
    z = [high, high, high - .85, high - .85]
    for d in (0, -.16):
        m.quad(*[(*p, h + d) for p, h in zip(ring, z)], CANOPY if not d else STEEL)
    for i in range(4):
        k = (i + 1) % 4
        m.quad((*ring[i], z[i] - .16), (*ring[k], z[k] - .16), (*ring[k], z[k]), (*ring[i], z[i]), STEEL)
    face = m.wall(ring[0], ring[1])
    depth = hypot(ring[2][0] - ring[1][0], ring[2][1] - ring[1][1])
    n = max(1, round(face.length / (5.4 if m.detail else 11)))
    for i in range(n + 1):
        s = .4 + (face.length - .8) * i / n
        m.beam(face.pt(s, ROOF, -depth * .5), face.pt(s, high - .55, -depth * .5), .1, STEEL, 4)
        if m.detail:
            m.beam(face.pt(s, high - .22, -.25), face.pt(s, high - 1, -depth + .2), .07, STEEL, 4)
            m.beam(face.pt(s, high - 1.35, -depth * .5), face.pt(s, high - .3, -depth * .12), .05, STEEL, 4)


def carpark(m):
    outer, inner = 12.5, 12.2
    strips = [
        ([(-52.6, 31.8), (-50.8, -17.8), (-45.9, -17.6), (-47.7, 32)], outer),
        ([(-32.6, -9.8), (-33.8, 26.8), (-39, 26.6), (-37.8, -10)], inner),
        ([(-20.1, -33.1), (4.4, -13.9), (1.4, -10), (-23.1, -29.2)], outer),
        ([(9.5, -9.9), (39.7, 13.7), (36.7, 17.6), (6.5, -6)], outer),
        ([(-7.2, -.6), (-24, -13.5), (-20.9, -17.5), (-4.1, -4.6)], inner),
        ([(19.8, 21.9), (1.9, 7.8), (5, 3.8), (22.9, 17.9)], inner),
        ([(-9.5, 46.5), (-27.2, 45.9), (-27, 41.2), (-9.3, 41.8)], outer),
        ([(27.6, 47.8), (-2.8, 46.8), (-2.6, 41.8), (27.8, 42.8)], outer),
        ([(-20.2, 29.6), (-9, 30), (-9.1, 34.4), (-20.3, 34)], inner),
        ([(-2.6, 30.2), (19.6, 31), (19.5, 35.2), (-2.7, 34.4)], inner),
    ]
    for ring, high in strips:
        ring = at(ring)
        strip(m, ring, high)
        if m.detail:
            face = m.wall(ring[0], ring[1])
            depth = hypot(ring[2][0] - ring[1][0], ring[2][1] - ring[1][1])
            for i in range(int(face.length / 2.5) + 1):
                m.quad(*[face.pt(i * 2.5 + a, ROOF + .04, -b) for a, b in
                         ((0, .9), (.11, .9), (.11, depth), (0, depth))], "dcdcd4")


def slab_roof(m, ring, z, d=.7):
    lid = offset(ring, d)
    m.prism(lid, z, z + .32, WHITE, cap="d6d3ca", bottom=True)
    band(m, lid, z + .2, z + .34, RED, .05)


def stair(m, base, angle, length):
    """Courtyard stair: a tall plain wall, round landings and a round-ended roof.
    Local v runs from the wing out into the garden."""
    ca, sa = cos(angle), sin(angle)

    def put(points):
        return [(base[0] + u * ca - v * sa, base[1] + u * sa + v * ca) for u, v in points]

    def round_end(w, start, end, n):
        return put([(-w, start), (w, start)] +
                   [(w * cos(pi * i / n), end + w * sin(pi * i / n)) for i in range(n + 1)])

    n = 12 if m.detail else 6
    m.prism(put([(-2.6, .2), (-2.15, .2), (-2.15, length), (-2.6, length)]), 0, 12.3, WHITE)
    m.prism(put([(1.2, 1.4), (1.55, 1.4), (1.55, length), (1.2, length)]), 0, 12.3, WHITE)
    m.prism(put([(-2.2, 1.4), (1.2, 1.4), (1.2, 1.7), (-2.2, 1.7)]), 0, 12.3, CREAM)
    for z in (3.1, 6.6):
        m.prism(round_end(2.6, length - 1.4, length, n), z, z + 1.25, WHITE, cap=SHADE, bottom=True)
    m.prism(round_end(3.05, -.3, length + .2, n), 12.3, 12.68, WHITE, cap="d6d3ca", bottom=True)
    m.light(*put([(0, length + .6)])[0], 6.2, 4, "ffcf96")


def rooftop(m):
    # Covered links across the parking aisle end in the two courtyard stairs.
    for ring in (at([(-8.5, 28.8), (-2.8, 29), (-3.4, 46.8), (-9.2, 46.6)]),
                 at([(4.6, -13), (9.2, -9.4), (-2.3, 5.4), (-7, 1.8)])):
        slab_roof(m, ring, 12.3, .1)
        core = offset(ring, -1)
        m.prism(core, ROOF, 12.3, CREAM, cap=False)
    stair(m, at([(-5.6, 28.8)])[0], pi + radians(2), 6.2)
    stair(m, at([(-4.6, 3.4)])[0], radians(38), 4.6)

    # North-west stair head with its wide red-edged eaves.
    head = at([(-47.8, 35), (-33.4, 35.5), (-33.6, 40.7), (-48, 40.2)])
    m.prism(head, ROOF, 12.2, WHITE, cap=False)
    slab_roof(m, head, 12.2, .8)

    # South-west plant room and louvred screen.
    plant = at([(-48.6, -35.4), (-34.8, -47.7), (-24, -35.6), (-37.8, -23.3)])
    m.prism(plant, ROOF, 12.6, metal("7f898d"), cap="a6a8a5")
    for face in m.walls(plant):
        k = round(face.length / 1.7) if m.detail else 2
        for i in range(k):
            face.box(face.length * i / k, ROOF + .2, .12, .16, 3.75, STEEL, .1)
        for z in ((10.2, 10.8, 11.4, 12, 12.75) if m.detail else (11, 12.75)):
            face.box(face.length / 2, z, face.length + .2, .12, .12, STEEL, .16)
    m.box(*at([(-36.2, -35.2)])[0], 12.6, 6, 5, .75, "c9c9c3", radians(42))


def drum(m):
    """Round corner entrance with louvres, clerestory and a dark flared roof."""
    n = 40 if m.detail else 18
    cx, cy = DRUM
    a, b = -52, 82
    for r, z in ((R + 1.5, .16), (R + 1.1, .32), (R + .7, .48)):
        ring = arc(r, a, b, 14) + [DRUM]
        m.prism(ring, 0, z, "a77f6b")
    front = arc(R - 3, a, b, 10)
    for i, (p, q) in enumerate(zip(front, front[1:])):
        face = m.wall(p, q)
        face.panel(face.length / 2, .5, face.length, 3.7, DARK, .04)
        if i in (3, 4, 6):
            face.panel(face.length / 2, .6, face.length * .72, 2.5, warm("f0c78d"), .09)
    for p in arc(R - .8, a + 10, b - 10, 5):
        m.column(*p, .4, .42, 3.9, WHITE, 12 if m.detail else 6, cap=False)
        if m.detail:
            m.column(*p, .4, .46, 1.4, RED, 12, cap=False)

    def shell(r1, z1, r2, z2, tint):
        m.column(cx, cy, z1, r1, z2 - z1, tint, n, upper=r2, cap=False)

    # Curved entrance shelf in two steps, then blank bands where the sign sits.
    for r, z, h in ((R + 1.5, 4.1, .34), (R + .9, 4.44, .34)):
        ring = arc(r, a, b, 14)
        m.prism(ring, z, z + h, WHITE, cap=WHITE, bottom=True)
        for p, q in zip(ring, ring[1:]) if r > R + 1 else ():
            m.wall(p, q).panel(hypot(q[0] - p[0], q[1] - p[1]) / 2, z + .22,
                               hypot(q[0] - p[0], q[1] - p[1]), .12, RED, .03)
    shell(R + .1, 4.78, R + .1, 6.3, WHITE)
    m.cap([(cx + (R + .1) * cos(2 * pi * i / n), cy + (R + .1) * sin(2 * pi * i / n))
           for i in range(n)], 6.3, WHITE)
    shell(R - .2, 6.3, R - .2, 8.9, DARK)
    shell(R + .1, 8.9, R + .1, 11, WHITE)
    shell(R + .19, 10.86, R + .19, 11.04, RED)
    shell(R + .19, 9.0, R + .19, 9.12, RED)
    m.cap([(cx + (R + .19) * cos(2 * pi * i / n), cy + (R + .19) * sin(2 * pi * i / n))
           for i in range(n)], 11.04, WHITE)
    shell(R - .9, 11.04, R - .9, 12.1, glass("71838c"))
    shell(R - .9, 12.05, R + 1.1, 12.75, standing_seam("59646c"))
    shell(R + 1.1, 12.75, R + 1.1, 12.95, STEEL)
    m.column(cx, cy, 12.95, R + 1.1, .75, standing_seam("6a757d"), n, upper=.01, cap=False)

    ring = arc(R + .02, a + 13, b - 13, 18 if m.detail else 9)
    for i, (p, q) in enumerate(zip(ring, ring[1:])):
        face = m.wall(p, q)
        s = face.length / 2
        if i % 5 == 2:
            face.panel(s, 6.9, min(1.1, face.length), 1.2, warm("dcbc8c"), -.12)
        for k in range(8 if m.detail else 3):
            face.box(s, 6.42 + k * (.3 if m.detail else .85), face.length, .2, .08 if m.detail else .2, SLAT)
        if m.detail:
            face.box(0, 6.3, .12, .3, 2.6, SLAT, .04)
    for lo, hi in ((a, a + 13), (b - 13, b)):
        for p, q in zip(arc(R + .1, lo, hi, 2), arc(R + .1, lo, hi, 2)[1:]):
            face = m.wall(p, q)
            face.panel(face.length / 2, 6.3, face.length, 2.6, WHITE, 0)

    # Tall red curved walls either side of the entrance.
    for deg in (a - 6, b + 7):
        x, y = arc(R - .6, deg, deg, 1)[0]
        m.column(x, y, 0, 2.7, 11.6, RED, 20 if m.detail else 10)
    x, y = arc(R - 1.3, 15, 15, 1)[0]
    m.light(x, y, 3.7, 9, "ffc584")


def build(m):
    facades(m)
    courtyard(m)
    carpark(m)
    rooftop(m)
    drum(m)
