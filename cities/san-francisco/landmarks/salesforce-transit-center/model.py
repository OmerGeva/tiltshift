"""Salesforce Transit Center. Local metres, +X along the building toward Beale Street.

Outline, roof levels and canopy positions come from USGS returns. See source.json.
"""
from math import cos, pi, sin, sqrt, tau

from art import (ashlar, ceramic, glass, leaf, metal, pavers,
                 rectangle, window)

PLACE = dict(name="Salesforce Transit Center", at=[-122.39686755, 37.78911850], angle=45,
             group="attraction", order=60, view=[-62, 0, 14, 16.95, 52, 4], detail=58,
             anchor=[0, 0, 28],
             replace=[[[-217.5, -24], [217, -24], [217, 24], [-217.5, 24]]])

ROOF = 21.0            # park level above the street at First Street
SOFFIT = 6.4           # underside of the raised floors, clear over the cross streets
WEST, EAST = -218.6, 217.3
SIDE = 24.4            # half width at the wall's troughs
PITCH = 26.1           # one full wave of the metal wall
CREST = -109.0         # a surveyed crest, u = 10 in the survey frame
# Street level rooms stop 13.3 m from the First and Fremont Street centerlines.
ROOMS = [(-216, -7), (19.7, 102.9), (129.5, 214)]

WHITE = ceramic("eef0ec")
SHADE = ceramic("d5dad8")
SEAM = metal("bfc7c8")
STONE = ashlar("cfcbc0")
DARK = glass("34434c")
LAWN = leaf("8dab62")
BED = leaf("5d7d48")

# Surveyed canopy peaks as x, y, height. Species are illustrative.
TREES = """
-216,16,4 -207,-12,4 -207,-6,5 -207,0,4 -207,6,5 -207,12,5 -205,16,7 -204,-17,4 -199,-18,5 -199,17,5 -194,-16,4
-190,18,10 -188,-16,4 -182,-16,4 -182,14,4 -181,-22,4 -180,19,6 -176,-15,5 -176,-8,5 -176,14,6 -176,20,6 -172,20,5
-166,-23,5 -161,-18,4 -158,22,12 -154,-18,6 -146,-10,7 -145,0,6 -145,4,6 -141,-15,6 -141,18,7 -140,12,7 -136,18,7
-134,-15,5 -130,20,7 -127,19,7 -126,-12,6 -122,-12,6 -121,-17,5 -118,-23,4 -118,12,5 -114,-18,5 -114,22,8 -109,-14,4
-108,-19,5 -107,14,15 -106,-12,5 -106,6,7 -104,-2,5 -102,-18,6 -99,5,5 -96,-22,4 -95,-16,5 -94,-4,11 -94,2,12
-92,-20,4 -90,20,10 -89,-15,7 -88,-7,12 -84,-22,5 -84,-14,7 -84,18,8 -83,6,12 -82,-8,12 -81,19,9 -80,-21,6
-79,6,12 -78,-15,7 -75,10,7 -74,-12,6 -74,-4,12 -74,2,12 -74,21,12 -73,0,12 -72,-16,6 -70,-8,7 -67,2,12
-66,-18,7 -64,12,7 -60,-18,7 -60,23,11 -56,12,7 -54,-19,7 -51,-8,10 -50,6,8 -50,14,7 -48,-18,7 -46,22,11
-45,-21,6 -43,-16,7 -41,21,10 -40,10,7 -39,6,7 -37,-15,8 -37,20,8 -35,-19,6 -32,-15,6 -32,21,9 -29,20,9
-28,-20,5 -26,-10,10 -26,21,9 -25,-23,4 -24,-14,11 -22,-10,12 -20,-23,4 -18,-17,5 -18,12,9 -18,20,9 -14,-22,4
-13,-18,6 -12,-8,11 -9,23,9 -7,-19,6 -6,13,10 -3,22,11 -1,-18,6 1,-23,4 4,22,7 5,-17,6 9,21,9
10,-22,7 10,-15,8 12,-10,11 14,-7,10 14,20,10 15,-20,7 18,-12,11 18,-10,11 20,-23,7 21,19,9 23,8,10
24,-6,9 25,-12,9 26,-20,8 26,8,11 29,16,7 32,-12,10 38,-13,12 39,-8,10 40,19,4 41,-18,6 52,20,14
54,4,10 56,-8,10 56,10,10 60,-14,12 60,19,6 61,6,11 62,-10,10 66,-11,10 69,18,11 70,-12,10 72,-20,6
72,19,11 75,20,11 76,-14,9 76,-11,10 77,9,7 79,20,10 80,-22,8 81,-14,10 82,19,11 84,-20,8 84,-14,10
87,-9,10 88,-14,11 90,-4,11 90,2,11 90,12,10 90,20,11 92,-1,11 92,7,10 100,-12,11 100,10,12 101,-19,7
104,-10,11 104,8,10 108,-16,11 108,8,10 108,14,12 110,-11,11 112,-6,10 112,12,12 114,-15,10 114,2,12 115,-3,11
116,20,9 117,-8,9 120,-8,9 120,20,9 122,-22,9 122,5,12 122,9,10 126,-20,8 126,0,8 126,8,12 128,-11,11
128,4,9 129,20,9 131,-2,11 132,18,9 134,-12,8 134,8,8 136,20,8 138,5,10 140,-8,11 140,20,7 142,12,6
143,19,6 144,6,11 149,-9,11 149,-6,11 151,10,8 152,-4,11 152,2,10 156,-8,9 158,4,11 158,13,8 160,-17,8
162,18,10 164,8,7 164,12,7 166,-16,7 170,-22,7 170,-10,7 170,11,7 170,16,7 171,-14,7 172,19,8 176,-16,11
176,12,7 178,-20,7 180,20,9 181,12,7 183,-16,7 185,-22,8 185,8,8 186,14,8 188,-10,9 188,18,9 190,-23,5
191,10,9 192,-16,8 192,14,8 196,-14,8 198,-8,8 198,6,8 208,-17,10 210,-20,10 210,13,11 210,16,10 212,-16,10
"""


def oval(x, y, rx, ry, n=24, start=0, sweep=tau):
    k = n if sweep == tau else n + 1
    return [(x + rx * cos(start + sweep * i / n), y + ry * sin(start + sweep * i / n))
            for i in range(k)]


def wave(x):
    """0 in a trough, 1 at a crest. The west end of the wall is straight."""
    ease = max(0, min(1, (x + 176) / 14)) * max(0, min(1, (206 - x) / 16))
    return ease * (.5 + .5 * cos(tau * (x - CREST) / PITCH))


def outline(steps):
    """Counterclockwise stations of (x, y, normal x, normal y, wave)."""
    r = 9.5
    step = PITCH / steps
    first = CREST - 4 * PITCH
    xs = [first + i * step for i in range(int(440 / step) + 1)]
    xs = [x for x in xs if WEST + r + 1 < x < EAST - r - 1]
    path = [(x, -SIDE, 0, -1, wave(x)) for x in xs]
    n = 5 if steps > 4 else 3

    def corner(cx, cy, a):
        for i in range(n + 1):
            t = a + pi / 2 * i / n
            path.append((cx + r * cos(t), cy + r * sin(t), cos(t), sin(t), 0))
    corner(EAST - r, -SIDE + r, -pi / 2)
    ends = [(i / (steps // 2) - 1) * (SIDE - r) for i in range(1, steps)]
    path += [(EAST, y, 1, 0, 0) for y in ends]
    corner(EAST - r, SIDE - r, 0)
    path += [(x, SIDE, 0, 1, wave(x)) for x in reversed(xs)]
    corner(WEST + r, SIDE - r, pi / 2)
    path += [(WEST, -y, -1, 0, 0) for y in ends]
    corner(WEST + r, -SIDE + r, pi)
    return path


def dome(m, x, y, rx, ry, z, rise, tint, n, rows):
    last = oval(x, y, rx, ry, n)
    low = z
    for j in range(1, rows + 1):
        t = pi / 2 * j / rows
        top = z + rise * sin(t)
        if j == rows:
            for i in range(n):
                m.tri((*last[i], low), (*last[(i + 1) % n], low), (x, y, top), tint)
        else:
            ring = oval(x, y, rx * cos(t), ry * cos(t), n)
            m.sides(last, low, ring, top, tint)
            last, low = ring, top


def skylight(m, x, y, rx, ry, z, rise):
    """An oval glass roof with a fine white grid."""
    n = 28 if m.detail else 16
    m.prism(oval(x, y, rx + .5, ry + .5, n), ROOF, z, WHITE)
    dome(m, x, y, rx, ry, z, rise, glass("a9c9cd"), n, 4 if m.detail else 2)
    if not m.detail:
        return

    def on(u, v):
        return (x + rx * u, y + ry * v, z + .07 + rise * sqrt(max(0, 1 - u * u - v * v)))
    for lines, other in ((round(rx / 1.6), 0), (round(ry / 1.6), 1)):
        for i in range(-lines + 1, lines):
            a = i / lines
            w = sqrt(1 - a * a)
            pts = [on(a, w * cos(pi * k / 6)) if not other else on(w * cos(pi * k / 6), a)
                   for k in range(7)]
            for p, q in zip(pts, pts[1:]):
                m.wire(p, q, .07, "f2f4ef")


def pavilion(m, x, y, w, d, top, cabin):
    """Elevator and stair room. The planted walls keep its roof edge pale."""
    m.box(x, y, ROOF, w, d, top - ROOF - .3, ceramic("c9cfc6"), top=False, bottom=False)
    m.box(x, y, top - .3, w + .5, d + .5, .4, WHITE)
    m.box(x + cabin, y, top + .1, w * .3, d * .5, 1.1, metal("aeb7b8"), bottom=False)
    if m.detail:
        for side in (-1, 1):
            m.box(x, y + side * (d / 2 + .04), ROOF + .1, w * .55, .1, 2.6, DARK, bottom=False)


def shell(m):
    path = outline(8 if m.detail else 4)
    # Height, distance beyond the straight wall, share of the wave.
    levels = [(SOFFIT, -2.2, .15), (8.6, -.45, .45), (13.2, .1, .8), (18.4, .45, 1)]
    if not m.detail:
        levels = [levels[0], levels[1], levels[3]]

    def ring(out, share, amount=2.6):
        return [(x + nx * (out + amount * share * w), y + ny * (out + amount * share * w))
                for x, y, nx, ny, w in path]
    rings = [(ring(o, s), z) for z, o, s in levels]
    # The soffit crosses both streets. Its faces look down.
    m.cap(rings[0][0][::-1], SOFFIT, ceramic("bcc3c2"))
    for (a, z), (b, top) in zip(rings, rings[1:]):
        m.sides(a, z, b, top, WHITE)
    lip, crown = rings[-1]
    inner = ring(-.65, 1)
    m.sides(lip, crown, inner, crown + .5, WHITE)
    # A slot separates the metal wall from the garden slab at every crest.
    slab = ring(-1.0, 0)
    m.sides(inner, crown + .5, slab, crown - .7, ceramic("8d999a"))
    m.prism(slab, crown - .7, ROOF, SHADE, pavers("c9c3b5"))
    if m.detail:
        for i in range(len(path)):
            pts = [(*r[i], z) for r, z in rings]
            for p, q in zip(pts, pts[1:]):
                nx, ny = path[i][2:4]
                m.wire((p[0] + nx * .05, p[1] + ny * .05, p[2]),
                       (q[0] + nx * .05, q[1] + ny * .05, q[2]), .045, SEAM)
        for r, z in rings[1:3]:
            for i in range(len(path)):
                p, q = r[i], r[(i + 1) % len(path)]
                nx, ny = path[i][2:4]
                m.wire((p[0] + nx * .05, p[1] + ny * .05, z), (q[0] + nx * .05, q[1] + ny * .05, z),
                       .045, SEAM)


def street(m):
    """Recessed shopfronts, with the same occupied bays at both scales."""
    d = 20.6
    for k, (x0, x1) in enumerate(ROOMS):
        m.prism(rectangle((x0 + x1) / 2, 0, x1 - x0, 2 * d), -4, SOFFIT, DARK, cap=False)
        bays = round((x1 - x0) / 6.525)
        w = (x1 - x0) / bays
        for i in range(bays):
            x = x0 + (i + .5) * w
            for side in (-1, 1):
                y = side * (d + .06)
                if (i * 7 + k * 5 + (side > 0) * 3) % 11 in (0, 4):
                    a, b = (x - w * .34, x + w * .34)[::side * -1]
                    m.quad((a, y, .5), (b, y, .5), (b, y, 3.9), (a, y, 3.9), window("d9c49c"))
                if m.detail:
                    m.box(x - w / 2, side * (d + .1), -1, .28, .3, SOFFIT + 1, SHADE,
                          top=False, bottom=False)
        if m.detail:
            for side in (-1, 1):
                m.box((x0 + x1) / 2, side * (d + .12), 4.3, x1 - x0, .3, .4, WHITE, bottom=False)
    # The Beale Street entrance front has its own bays.
    x = ROOMS[-1][1]
    for i in range(6):
        y = (i - 2.5) * 6.8
        if i in (1, 4):
            m.quad((x + .06, y - 2.3, .5), (x + .06, y + 2.3, .5),
                   (x + .06, y + 2.3, 3.9), (x + .06, y - 2.3, 3.9), window("d9c49c"))
        if m.detail and i:
            m.box(x + .1, y - 3.4, -2, .3, .28, SOFFIT + 2, SHADE, top=False, bottom=False)
    if m.detail:
        m.box(x + .12, 0, 4.3, .3, 41, .4, WHITE, bottom=False)
    # Leaning columns meet the wall at each trough.
    for i in range(-4, 13):
        x = CREST + (i + .5) * PITCH
        if any(a + 1 < x < b - 1 for a, b in ROOMS):
            for side in (-1, 1):
                m.beam((x, side * 21.4, -2), (x, side * 21.9, SOFFIT), .42, WHITE,
                       8 if m.detail else 4)


def meander(x, side):
    return 18.3 + 1.5 * sin(tau * x / 78 + side) + .5 * sin(tau * x / 31)


def park(m):
    step = 6 if m.detail else 13
    # Continuous planting along both edges, with gaps at the two bridges.
    for side, parts in ((-1, ((-207, 143), (154, 203))), (1, ((-207, 44), (57, 203)))):
        for x0, x1 in parts:
            n = round((x1 - x0) / step)
            xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
            outer = [(x, side * 22.7) for x in xs]
            near = [(x, side * meander(x, side)) for x in xs]
            ring = outer + near[::-1] if side < 0 else near + outer[::-1]
            m.prism(ring, ROOF, ROOF + .95, BED)
    for x0, x1, y0, y1 in ((-215.5, -211, 8, 18), (-215.5, -211, -18, -8), (211, 214.5, -14, 14)):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, ROOF, x1 - x0, y1 - y0, .95, BED, bottom=False)

    def lawn(ring):
        m.prism(ring, ROOF, ROOF + .3, LAWN)
    # The amphitheater lawn faces a round stage beside the cafe.
    lawn([(-206, -13), (-203, -15.5), (-175, -15.5), (-174, -8), (-179, -5), (-181.5, 1),
          (-179, 7), (-174, 10), (-175, 15), (-203, 15), (-206, 12)])
    m.prism(oval(-172, 1, 8.6, 8.2, 12, pi / 2, pi), ROOF, ROOF + .22, STONE)
    lawn([(-139, -14), (-101, -14), (-98, -9), (-98, 9), (-102, 13), (-139, 13)])
    lawn([(-94, -14.2), (-26, -14.2), (-23, -9), (-23, 9), (-31, 12), (-70, 12), (-94, 9)])
    for x0, x1 in ((-9, 20), (24, 31)):
        for side in (-1, 1):
            m.box((x0 + x1) / 2, side * 11, ROOF, x1 - x0, 6, .6, BED, bottom=False)
    m.box(76, 0, ROOF, 26, 27, .6, BED, bottom=False)
    lawn([(119, -13), (156, -15), (196, -14), (203, -9), (203, 9), (196, 13), (119, 13)])

    # Two lawn domes. A narrow planted cut divides the western one.
    n, rows = (20, 4) if m.detail else (12, 2)
    dome(m, -126.5, -1, 15.5, 11.5, ROOF + .2, 4.4, LAWN, n, rows)
    dome(m, 174, -1, 14, 9.2, ROOF + .2, 3.2, LAWN, n, rows)
    dome(m, -62, -10, 7.5, 5.2, ROOF + .2, 1.5, LAWN, n, 2)
    for x in (-126.3, -122.4):
        m.box(x, 0, ROOF, 1.1, 27, 5.5, BED, bottom=False)
    m.box(-124.35, 0, ROOF, 2.8, 27, 4.55, STONE, bottom=False)
    # The planted half circle beside the children's garden.
    m.prism(oval(-22, 0, 9, 9.5, 12, pi / 2, pi), ROOF, ROOF + 3.4, leaf("9a6250"))
    m.box(-28.5, 0, ROOF, 1.3, 17, 3.5, STONE, bottom=False)

    # Cafe, roof terrace and room behind the stage.
    terrace = [(-171, -14.5), (-160, -15.7), (-149, -13.5), (-146.5, -8), (-148, 0),
               (-146.5, 8), (-150, 13.5), (-160, 15.5), (-171, 14.5)]
    m.prism(terrace, ROOF, 25.2, DARK, cap=False)
    m.prism(terrace, 25.2, 25.9, WHITE, STONE)
    m.box(-166.5, 1, 25.9, 11, 19, 4.4, ceramic("dcded7"), bottom=False)
    m.box(-156.8, 1.5, 28.7, 8.4, 19, .5, WHITE)
    if m.detail:
        m.box(-160.94, 1, 26.2, .12, 16, 2.3, DARK)
        for y in (-7.5, 1.5, 10.5):
            m.box(-153, y, 25.9, .22, .22, 2.8, SHADE)
        m.box(-167, 5, 30.3, 5, 4, .8, metal("aeb7b8"), bottom=False)
        for i in range(8):
            m.box(-146.6 - i * .9, -11 + (i % 2) * 2, 25.9, .8, .8, .7, metal("a5835c"), bottom=False)

    pavilion(m, -119, 1, 6.6, 11.4, 26.8, 0)
    pavilion(m, -16.4, 1.4, 11, 13.5, 27.2, 1)
    pavilion(m, 102, -1, 13, 14, 25.9, -3.5)
    pavilion(m, 195.6, -.8, 8, 11.6, 27.2, 0)
    m.box(-216, 0, ROOF, 5, 13, 3.4, ceramic("dcded7"), bottom=False)

    # Glass roof above the central garden walk, then the paved main plaza.
    m.box(5.5, -1, 25.0, 32, 10.4, .35, glass("bdd5d6"))
    if m.detail:
        for i in range(9):
            x = -10 + i * 3.88
            m.box(x, -1, 25.36, .16, 10.5, .12, WHITE, bottom=False)
            for y in (-5.8, 3.8):
                if i % 2 == 0:
                    m.box(x, y, ROOF, .28, .28, 4, WHITE, top=False, bottom=False)
        for y in (-6.1, -2.7, .7, 4.1):
            m.box(5.5, y, 25.36, 32, .16, .12, WHITE, bottom=False)
    m.prism(oval(46, 0, 17, 17, 24 if m.detail else 12), ROOF, ROOF + .12, STONE)
    m.box(46, 0, ROOF + .13, 33, 6.5, .1, glass("a7c2c6"), bottom=False)
    if m.detail:
        for i in range(-7, 8):
            x = 46 + i * 2.05
            reach = sqrt(max(0, 16.2 ** 2 - (i * 2.05) ** 2))
            for side in (-1, 1):
                if reach > 5:
                    m.box(x, side * (reach + 3.8) / 2, ROOF + .13, .8, reach - 3.8, .07,
                          ashlar("8f8b84"), bottom=False)
    m.box(48.5, -13.3, 23.4, 7, 8.6, .4, WHITE)
    for x in (45.7, 51.3):
        m.box(x, -13.3, ROOF, .5, 6.5, 2.4, SHADE, top=False, bottom=False)

    skylight(m, 76, 0, 12.4, 8.6, 22.4, 4.4)
    for x, y in ((-84, 0), (141, -1)):
        m.prism(oval(x, y, 11.7, 8.3, 20 if m.detail else 12), ROOF, ROOF + .8, BED)
        skylight(m, x, y, 8.6, 5.3, 22.1, 2)
        # Shorter than the surveyed grove, so its broad stock canopies clear the glass.
        for i in range(20):
            t = tau * i / 20
            m.tree(x + 10.9 * cos(t), y + 7.6 * sin(t), ROOF + .5, 4.6 + (i * 5 % 4) * .3, "poplar")
    for y in (-16.5, 16.5):
        m.prism(oval(208.5, y, 4.4, 4.4, 14), ROOF, ROOF + 1.1, STONE, BED)
        m.tree(208.5, y, ROOF + 1, 9.4, "palm")

    # Garden bridges to Salesforce Tower and 181 Fremont.
    m.box(49.5, 28.4, ROOF - 1.1, 41, 8.6, 1.1, SHADE, top=pavers("c9c3b5"))
    m.box(148.3, -27.1, ROOF - .9, 10, 5.8, .9, SHADE, top=pavers("c9c3b5"))
    if m.detail:
        for x in (143.4, 153.2):
            m.box(x, -27.1, ROOF, .1, 5.6, 1.15, glass("bcd2d4"))
        for x in (29.1, 69.9):
            m.box(x, 28, ROOF, .1, 7, 1.15, glass("bcd2d4"))
    # The gondola landing projects over Minna Street.
    m.box(102, 25.6, ROOF - .7, 7, 6.6, .7, SHADE)
    for x in (99.4, 104.6):
        m.box(x, 25.8, ROOF, .6, 6, 6, WHITE, bottom=False)
    m.box(102, 25.8, 26.4, 6, 6.4, .6, WHITE)

    kinds = ("maple", "oak", "olive", "elm")
    for i, item in enumerate(TREES.split()):
        x, y, h = map(int, item.split(","))
        if x > 202 and 10 < abs(y) < 22 or any(
                ((x - u) / 14) ** 2 + ((y - v) / 10) ** 2 < 1 for u, v in ((-84, 0), (141, -1))):
            continue
        kind = kinds[(x * 3 + y * 5) % 4]
        if -100 < x < -45 and y > 8:
            kind = "palm"
        elif h >= 9 and abs(y) > 15:
            kind = "pine"
        m.tree(x, y, ROOF + .3, min(h, 11), kind)


def ramp(m):
    """The bus deck opening. The separate cable-stayed ramp is not included."""
    m.box(-198, -26, 11.2, 18.2, 5.4, .9, SHADE)
    m.box(-198, -25.6, 12.1, 17, 1.5, 4.6, glass("26333a"), top=False, bottom=False)
    m.box(-198, -26, 16.7, 18.2, 3.6, .5, WHITE)
    for x in (-206.8, -198, -189.2):
        m.box(x, -26.3, 12.1, .6, 4.6, 4.6 if x != -198 else 1, WHITE)


def build(m):
    shell(m)
    street(m)
    park(m)
    ramp(m)
