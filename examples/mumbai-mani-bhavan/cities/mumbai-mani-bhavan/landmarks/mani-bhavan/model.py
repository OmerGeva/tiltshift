"""Mani Bhavan, 19 Laburnum Road. The street is on the negative Y side."""
from math import cos, pi, sin

from art import ashlar, clay, glass, pavers, rectangle, warm

W, D = 10.87, 21.31
PLACE = dict(name="Mani Bhavan", at=[72.8114273, 18.9599805], angle=-33.78,
             group="attraction", view=[0, -3, 6, 20.65, 62, 64], detail=60,
             replace=[[-W / 2, -D / 2, W / 2, D / 2]],
             lot=dict(ground=[-9, -13.45, 7.1, 12.4], surface="plaza"))

FIRST, SECOND, TERRACE, COPING = 4.225, 7.77, 11.385, 12.39
MAROON, DEEP, CREAM = "78514b", "5b3b36", "ece6c9"
TRIM, WOOD, WHITE = "d8d0b2", "6d4434", "f3eee0"
TILE = clay("b65a3e")
BASE = ashlar("8d887e")
PANE = glass("3f4d50")
LOUVRE = "51372e"
LAMP = warm("a08d70")


def slab(m, x, y, z, w, d, h, tint, top=None):
    """A box standing on something, so its underside is never seen."""
    m.box(x, y, z, w, d, h, tint, top=top, bottom=False)


def opening(m, wall, s, z, w, h, ground=False, key=0, louvre=False):
    trim = DEEP if ground else TRIM
    lamp = key % 7 == 2
    paint = LAMP if lamp else LOUVRE if louvre else PANE
    if not m.detail:
        wall.panel(s, z, w, h, paint, .06)
        return
    wall.panel(s, z - .02, w + .36, h + .24, trim, .04)
    wall.panel(s, z, w, h, WOOD, .07)
    wall.box(s, z - .15, w + .5, .3, .13, trim, .1)
    wall.box(s, z + h + .12, w + .44, .22, .14, trim, .08)
    upper = h * .74
    if louvre:
        wall.panel(s, z + .07, w - .16, h - .14, paint, .09)
        for i in range(1, 6):
            wall.panel(s, z + h * i / 6, w - .16, .04, WOOD, .11)
        return
    # Two casements below a crossed fanlight.
    for side in (-1, 1):
        wall.panel(s + side * w * .235, z + .08, w * .39, upper - .12, paint, .09)
        for t in (.36, .68):
            wall.panel(s + side * w * .235, z + upper * t, w * .39, .04, WOOD, .11)
    wall.panel(s, z + upper + .04, w * .86, h - upper - .12, paint, .09)
    wall.panel(s, z + h + .02, .24, .3, trim, .2)


def balcony(m, wall, s, z, w, top, bays=2, out=1.22, screens=False, trim=(.34, .34)):
    """Timber gallery with a tiled hip. A stack carries one roof over two floors."""
    left, right = s - w / 2, s + w / 2
    floors = (z, SECOND) if screens else (z,)
    eave = top - .68
    for floor in floors:
        wall.box(s, floor - .3, w + .16, out + .08, .3, DEEP, out / 2)
        wall.box(s, floor - .1, w + .34, out + .17, .12, MAROON, out / 2 + .02)
        if m.detail:
            for i in range(5):
                wall.box(left + w * (i + .5) / 5, floor - .42, .1, out - .1, .13, WOOD, out / 2)
        rail(m, wall, left, right, floor, out, bays)
    for i in range(bays + 1):
        t = left + .06 + (w - .12) * i / bays
        wall.box(t, z, .13, .13, eave - z, WOOD, out - .06, top=False)
    for t in (left + .06, right - .06):
        if m.detail:
            wall.box(t, z, .1, .1, eave - z, WOOD, .06, top=False)
    wall.box(s, eave - .24, w, .12, .24, WOOD, out - .06)
    for t in (left + .06, right - .06):
        wall.box(t, eave - .24, .12, out - .12, .24, WOOD, out / 2 - .06)
    if screens:
        # The upper part of the lower gallery is closed with dark timber lattice.
        wall.panel(s, SECOND - 1.18, w - .2, .8, LOUVRE, out - .03)
        for t, sign in ((left + .02, 1), (right - .02, -1)):
            q = [wall.pt(t, SECOND - 1.18, 0), wall.pt(t, SECOND - 1.18, out),
                 wall.pt(t, SECOND - .38, out), wall.pt(t, SECOND - .38, 0)]
            m.quad(*(q if sign > 0 else q[::-1]), LOUVRE)
        if m.detail:
            for i in range(1, 6):
                wall.panel(left + w * i / 6, SECOND - 1.18, .05, .8, MAROON, out)
    a, b = left - trim[0], right + trim[1]
    lip = out + .38
    p, q = wall.pt(a, eave, lip), wall.pt(b, eave, lip)
    u, v = wall.pt(left + .62, top, .03), wall.pt(right - .62, top, .03)
    aa, bb = wall.pt(a, eave, 0), wall.pt(b, eave, 0)
    m.quad(p, q, v, u, TILE)
    m.tri(aa, p, u, TILE)
    m.tri(q, bb, v, TILE)
    m.quad(aa, bb, q, p, DEEP)
    wall.box(s + (trim[1] - trim[0]) / 2, eave - .09, b - a, .06, .13, DEEP, lip)
    if m.detail:
        for e, f in ((p, u), (q, v)):
            m.beam(e, f, .055, TILE, 4)


def rail(m, wall, left, right, z, out, bays):
    """White geometric timber rails. Thin strands keep the pattern at a distance."""
    runs = [((left + (right - left) * i / bays, out), (left + (right - left) * (i + 1) / bays, out))
            for i in range(bays)] + [((left, 0), (left, out)), ((right, 0), (right, out))]
    for (s1, o1), (s2, o2) in runs:
        def at(t, h):
            return wall.pt(s1 + (s2 - s1) * t, z + h, o1 + (o2 - o1) * t)
        m.wire(at(0, .96), at(1, .96), .055, WOOD)
        m.wire(at(0, .8), at(1, .8), .035, WHITE)
        m.wire(at(0, .12), at(1, .12), .035, WHITE)
        m.wire(at(.18, .12), at(.82, .8), .026, WHITE)
        m.wire(at(.18, .8), at(.82, .12), .026, WHITE)
        if m.detail:
            for t in (.18, .82):
                m.wire(at(t, .12), at(t, .8), .026, WHITE)
            for t in (.09, .91):
                m.wire(at(t, .12), at(t, .8), .02, WHITE)
            m.wire(at(0, .46), at(.18, .46), .02, WHITE)
            m.wire(at(.82, .46), at(1, .46), .02, WHITE)


def entrance(m, front):
    s = W / 2
    front.panel(s, .7, 1.6, 2.7, DEEP, .05)
    front.panel(s, .72, 1.26, 1.95, "3b2925", .09)
    front.panel(s, 2.78, 1.26, .48, LAMP, .09)
    for side in (-1, 1):
        x, y = front.xy(s + side * 1.12, .5)
        slab(m, x, y, 0, .56, .56, .72, MAROON)
        m.column(x, y, .72, .2, 2.24, MAROON, 10 if m.detail else 6, .165, cap=False)
        m.column(x, y, 2.96, .17, .3, "8d6258", 8 if m.detail else 4, .3)
        if m.detail:
            front.panel(s + side * .8, .74, .34, 1.9, "a5653b", .3)
            for z in (.95, 1.8):
                front.panel(s + side * .8, z, .2, .62, "834b2c", .32)
    front.box(s, 3.26, 2.95, .84, .5, MAROON, .42)
    front.box(s, 3.76, 3.3, 1.02, .14, DEEP, .5)
    # A shallow segmental pediment. The carving is reduced to a plain fan.
    n, half, rise = (12 if m.detail else 6), 1.6, .74
    arc = [(s - half * cos(pi * i / n), 3.9 + rise * sin(pi * i / n) ** .8) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(front.pt(a, 3.9, .72), front.pt(b, 3.9, .72),
               front.pt(b, zb, .72), front.pt(a, za, .72), MAROON)
        m.quad(front.pt(a, za, .95), front.pt(b, zb, .95),
               front.pt(b, zb, 0), front.pt(a, za, 0), DEEP)
        m.quad(front.pt(a, max(3.9, za - .13), .95), front.pt(b, max(3.9, zb - .13), .95),
               front.pt(b, zb, .95), front.pt(a, za, .95), DEEP)
    if m.detail:
        for i in range(1, 6):
            t = pi * i / 6
            m.beam(front.pt(s, 3.98, .76), front.pt(s - .95 * cos(t), 3.98 + .42 * sin(t), .76),
                   .04, "966a60", 4)
    for i in range(2):
        front.box(s, 0, 1.6, .8 - i * .35, .24 + i * .23, BASE, .5 - i * .17)
    m.light(*front.xy(s, .62), 3.1, 3.2, "ffcf94", True)


def facades(m):
    front, right, rear, left = walls = m.walls(rectangle(0, 0, W, D))
    # Front, around the porch and the three upper middle windows.
    for i, s in enumerate((1.32, 3.35, W - 3.35, W - 1.32)):
        opening(m, front, s, 1.55, 1.05, 1.9, True, i + 1)
    for i in range(3):
        opening(m, front, W / 2 + (i - 1) * 1.88, 5.15, 1.0, 1.72, key=i + 8)
    for i, s in enumerate((1.18, W - 1.18)):
        opening(m, front, s, 8.6, 1.08, 1.82, key=i + 4)
        opening(m, front, s, FIRST + .1, 1.08, 2.2, key=i + 1)
    for i in range(3):
        opening(m, front, W / 2 + (i - 1) * 1.88, SECOND + .1, 1.08, 2.2, key=i)
    for i, s in enumerate((1.23, W - 1.23)):
        balcony(m, front, s, FIRST, 2.42, 7.42, 1, trim=((.08, .34) if i == 0 else (.34, .08)))
    balcony(m, front, W / 2, SECOND, 6.1, 11.02, 3)

    # The long sides. Distances run back from the street corner.
    for j, wall in enumerate((left, right)):
        def at(d):
            return D - d if j == 0 else d
        last = [(20.05, 1.05, False)] if j == 0 else [(19.45, .66, True), (20.55, .66, True)]
        bays = [(1.3, 1.08, False), (4.05, 1.08, False), (6.45, 1.1, False), (11.35, 1.1, False),
                (13.0, .74, False), (14.65, 1.1, False)] + last
        for f, z in enumerate((1.55, 5.05, 8.6)):
            for i, (d, w, louvre) in enumerate(bays):
                if j == 1 and f == 0 and i == 2:
                    continue
                if f == 1 and i == 0:
                    opening(m, wall, at(d), FIRST + .1, w, 2.2, key=j)
                    continue
                opening(m, wall, at(d), z, w, 1.84, f == 0, i * 3 + f * 5 + j * 4, louvre)
            for i, d in enumerate((8.95, 17.2)):
                if f == 0:
                    opening(m, wall, at(d), 1.55, 1.1, 1.84, True, i + j * 3)
                else:
                    opening(m, wall, at(d), (FIRST, SECOND)[f - 1] + .1, 1.1, 2.2, key=i + f * 4 + j)
        for d in (8.95, 17.2):
            balcony(m, wall, at(d), FIRST, 2.3, 11.05, 1, 1.18, True)
        balcony(m, wall, at(1.23), FIRST, 2.42, 7.42, 1,
                trim=((.34, .08) if j == 0 else (.08, .34)))
    # Side door and round window on the right.
    right.panel(6.45, .45, 1.5, 2.45, MAROON, .05)
    right.panel(6.45, .5, 1.1, 2.1, WOOD, .09)
    right.box(6.45, 2.9, 1.8, .44, .16, DEEP, .2)
    right.box(6.45, 0, 1.6, .7, .42, BASE, .35)
    if m.detail:
        x, z = 6.45, 3.55
        for i in range(14):
            a, b = 2 * pi * i / 14, 2 * pi * (i + 1) / 14
            m.tri(right.pt(x, z, .08), right.pt(x + .34 * cos(a), z + .34 * sin(a), .08),
                  right.pt(x + .34 * cos(b), z + .34 * sin(b), .08), PANE)
            m.beam(right.pt(x + .4 * cos(a), z + .4 * sin(a), .1),
                   right.pt(x + .4 * cos(b), z + .4 * sin(b), .1), .08, DEEP, 4)

    # Plain rear, with service doors in the middle.
    for f, z in enumerate((1.55, 5.05, 8.6)):
        for i, (s, w) in enumerate(((1.6, 1.05), (3.45, 1.05), (7.25, .66), (8.45, .58), (9.65, .58))):
            opening(m, rear, s, z, w, 1.84, f == 0, i * 2 + f * 3, i > 1)
        rear.panel(5.45, (.45, FIRST, SECOND)[f] + .05, 1.05, 2.25, WOOD, .06)
    return walls


def shell(m):
    slab(m, 0, 0, 0, W + .2, D + .2, .7, BASE)
    slab(m, 0, 0, .7, W, D, FIRST - .7, MAROON, False)
    slab(m, 0, 0, FIRST, W, D, TERRACE - FIRST, CREAM, False)
    m.box(0, 0, 4.0, W + .36, D + .36, .2, DEEP)
    m.box(0, 0, SECOND - .14, W + .12, D + .12, .13, TRIM)
    m.box(0, 0, 11.12, W + .3, D + .3, .14, TRIM)
    m.box(0, 0, 11.26, W + .62, D + .62, .16, CREAM)


def roof(m, walls):
    m.box(0, 0, TERRACE + .04, W - .4, D - .4, .05, pavers("bcb09d"), bottom=False)
    for i, wall in enumerate(walls):
        size = wall.length
        # Side parapets fit between the front and rear pair.
        inset = 0 if i in (0, 2) else .26
        span = size - 2 * inset
        if i == 2:
            groups = []
        elif i == 0:
            groups = [size / 2 + (k - 1) * 2.05 for k in range(3)]
        else:
            groups = [(3.45 + k * 2.08) for k in range(8)]
            if i == 3:
                groups = [size - g for g in groups]
            # The stair room closes the parapet behind these two openings.
            if i == 1:
                groups = [g for g in groups if not 4.6 < g < 8.4]
        wall.box(size / 2, TERRACE + .03, span, .26, .27, CREAM, -.13)
        wall.box(size / 2, COPING - .2, span, .4, .2, CREAM, -.13)
        cursor = inset
        for g in sorted(groups) + [size - inset + .84]:
            end = g - .84
            wall.box((cursor + end) / 2, 11.68, end - cursor, .24, .52, CREAM, -.13, top=False)
            cursor = g + .84
        for g in groups:
            n = 7 if m.detail else 3
            for k in range(n):
                x, y = wall.xy(g + ((k + .5) / n - .5) * 1.62, -.13)
                r = .075 if m.detail else .13
                m.column(x, y, 11.68, r, .52, WHITE, 4, cap=False, phase=pi / 4)

    # Stair room beside the right parapet, below an uneven tiled gable.
    x0, x1, y0, y1 = .82, W / 2 - .27, -D / 2 + 4.95, -D / 2 + 8.05
    slab(m, (x0 + x1) / 2, (y0 + y1) / 2, TERRACE, x1 - x0, y1 - y0, 1.0, CREAM, False)
    ridge, low = (1.72, 14.17), (W / 2 + .02, 12.5)
    west = (.12, 13.42)
    base = TERRACE + 1.0
    edge = west[1] + (ridge[1] - west[1]) * (x0 - west[0]) / (ridge[0] - west[0])
    profile = [(x0, base), (x1, base), (x1, 12.55), ridge, (x0, edge)]
    for y, flip in ((y0, False), (y1, True)):
        p = [(x, y, z) for x, z in profile]
        for a, b in zip(p[1:], p[2:]):
            m.tri(*((p[0], a, b) if not flip else (p[0], b, a)), CREAM)
    m.quad((x0, y1, base), (x0, y0, base), (x0, y0, edge), (x0, y1, edge), CREAM)
    a, b = y0 - .18, y1 + .18
    for p, q in ((west, ridge), (ridge, low)):
        m.quad((p[0], a, p[1]), (q[0], a, q[1]), (q[0], b, q[1]), (p[0], b, p[1]), TILE)
        m.quad((p[0], b, p[1] - .08), (q[0], b, q[1] - .08),
               (q[0], a, q[1] - .08), (p[0], a, p[1] - .08), WOOD)
        for y, flip in ((a, False), (b, True)):
            r = [(p[0], y, p[1] - .08), (q[0], y, q[1] - .08), (q[0], y, q[1]), (p[0], y, p[1])]
            m.quad(*(r[::-1] if flip else r), DEEP)
    m.quad((west[0], b, west[1] - .08), (west[0], a, west[1] - .08),
           (west[0], a, west[1]), (west[0], b, west[1]), DEEP)
    slab(m, x0 - .02, (y0 + y1) / 2, TERRACE + .1, .1, 1.5, 1.8, WOOD)
    if m.detail:
        m.beam((ridge[0], a, ridge[1]), (ridge[0], b, ridge[1]), .07, TILE, 5)
    # Low water tank near the rear.
    slab(m, W / 2 - 2.2, D / 2 - 1.75, TERRACE + .09, 2.1, 2.07, .58, "b9b7aa")
    if m.detail:
        slab(m, W / 2 - 1.8, D / 2 - 1.5, TERRACE + .67, .6, .6, .08, "77807c")


def court(m):
    y = -13.05
    slab(m, 0, y, 0, 9.25, .3, 1.18, MAROON)
    slab(m, 0, y, 1.18, 9.3, .4, .1, DEEP)
    for x in (-8.55, -4.93, 4.93):
        slab(m, x, y, 0, .66, .66, .42, DEEP)
        slab(m, x, y, .42, .54, .54, 1.75, MAROON)
        slab(m, x, y, 2.17, .78, .78, .15, DEEP)
        if m.detail:
            m.lathe(x, y, [(.13, 2.32), (.2, 2.42), (.31, 2.6), (.25, 2.74),
                           (.09, 2.82), (.12, 2.94), (0, 3.04)], DEEP, 8)
        else:
            m.column(x, y, 2.32, .28, .7, DEEP, 4, 0)
    iron = "252829"
    for a, b, foot, top in ((-8.2, -5.25, .12, 1.95),
                            (-4.6, -1.0, 1.32, 2.0), (1.0, 4.6, 1.32, 2.0)):
        for z in (foot, top - .18):
            m.wire((a, y, z), (b, y, z), .03, iron)
        n = 13 if m.detail else 5
        for i in range(n + 1):
            x = a + (b - a) * i / n
            m.wire((x, y, foot), (x, y, top), .018, iron)
    # The memorial sign stays blank.
    slab(m, 0, y - .06, .95, 1.95, .34, 1.35, DEEP)
    m.quad((-.85, y - .25, 1.06), (.85, y - .25, 1.06), (.85, y - .25, 2.19), (-.85, y - .25, 2.19), WHITE)
    # The other side yard is left to the live map, whose neighbor stands closer.
    slab(m, -8.75, -.45, 0, .22, 24.5, 1.45, "8c6b61")
    for x in (-3.0, 3.0):
        slab(m, x, -12.5, 0, 2.8, .6, .26, BASE, "5d4d3c")
    if m.detail:
        for i in range(8):
            x = (-1 if i < 4 else 1) * (1.95 + (i % 4) * .7)
            m.dome(x, -12.5, .26, .36, .62 + .12 * sin(i * 2), "5f8145", 6, 2)
    m.tree(3.95, -12.45, .26, 9.2, "palm")


def build(m):
    shell(m)
    roof(m, facades(m))
    entrance(m, m.wall((-W / 2, -D / 2), (W / 2, -D / 2)))
    court(m)
