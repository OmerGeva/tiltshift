"""NCPA Tata Theatre, Mumbai, 1980. A long foyer crossed by a fan auditorium.

Local +Y runs along the foyer toward the road entrance. The rear block and the
south lobby wall follow the campus grid, which is turned from the foyer.
"""
from math import cos, pi, radians, sin

from art import ashlar, edges, glass, metal, warm

BASALT = ashlar("8f7a61")
DARK = ashlar("6f6253")
CREAM = "e7e0cf"
COPING = "f3eee1"
ROOF = "b9b5a9"
SLOPE = "aaa79d"
WHITE = "f5f2ea"
PANE = glass("33444f")
LAMP = warm("4a4d4b")
STONE = "c9c0ae"
IRON = metal("8d9496")

W, E, S = 9.0, 16.9, -57.6              # foyer walls and south end
FOYER, BODY, REAR, STAGE = 12.5, 14.0, 18.0, 10.2
PLINTH = 7.2                            # top of the basalt
U, V = (.635, -.773), (-.773, -.635)    # along the rear block, and toward it


def at(a, b):
    """Campus-grid coordinates about the centre of the stage."""
    return (-12 + a * U[0] + b * V[0], 1 + a * U[1] + b * V[1])


def fan(r, t):
    return at(r * sin(radians(t)), -r * cos(radians(t)))


ARC = [(-5 + 21 * cos(radians(80 + 2.5 * i)), 6 + 21 * sin(radians(80 + 2.5 * i))) for i in range(25)]
SPLIT = [68 - 27.2 * i for i in range(6)]
OUTER = [fan(19.5, t) for t in SPLIT]
INNER = [fan(6.5, t) for t in SPLIT]
SOUTH = [at(16.5, 10), (W, -40.4)]
LOBBY = SOUTH + [(W, 30)] + ARC + [at(-16, 8), at(-9, 8), at(-9, 2)] + OUTER[::-1] + [at(9, 2), at(9, 8), at(16.5, 8)]
BLOCK = [at(-17.5, 14.5), at(16.5, 14.5), at(16.5, 8), at(-17.5, 8)]

PLACE = dict(
    name="NCPA Tata Theatre",
    at=[72.81924, 18.925412],
    angle=10.1,
    group="attraction",
    view=[-4, 6, 6, 18.75, 57, 128],
    detail=60,
    replace=[[(W, S), (E, S), (E, 67.5), (W, 61)], SOUTH + [(W, 30)] + ARC + [at(-17.5, 8), at(-17.5, 14.5), at(16.5, 14.5)]],
    lot=dict(ground=[[-36.6, 5.5], [-13, -23.2], [-9.5, -20.4], [7.4, -41], [7.4, -59.2],
                     [18.5, -59.2], [18.5, -9.6], [20.5, -9.6], [20.5, 9.6], [18.5, 9.6],
                     [18.5, 70.3], [7.8, 62.1], [-10.8, 34.2], [-8.3, 28.3], [-14.6, 26.5],
                     [-19.5, 23.3], [-30.4, 10.6]], surface="plaza"),
)


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward by d metres."""
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        a, b = (q[0] - p[0], q[1] - p[1]), (r[0] - q[0], r[1] - q[1])
        la, lb = (a[0]**2 + a[1]**2)**.5, (b[0]**2 + b[1]**2)**.5
        m, n = (-a[1] / la, a[0] / la), (-b[1] / lb, b[0] / lb)
        k = d / max(.3, 1 + m[0] * n[0] + m[1] * n[1])
        out.append((q[0] + (m[0] + n[0]) * k, q[1] + (m[1] + n[1]) * k))
    return out


def parapet(m, ring, top, tint=ROOF, drop=.55, width=.4):
    inner = inset(ring, width)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), COPING)
        m.quad((*d, top), (*c, top), (*c, top - drop), (*d, top - drop), CREAM)
    m.cap(inner, top - drop, tint)


def skin(m, a, b, top, base=0):
    """Basalt below, a thin pale ledge, then plain board-marked concrete."""
    m.quad((*a, base), (*b, base), (*b, PLINTH), (*a, PLINTH), BASALT)
    m.quad((*a, PLINTH), (*b, PLINTH), (*b, top), (*a, top), CREAM)
    if m.detail:
        w = m.wall(a, b)
        w.panel(w.length / 2, PLINTH - .3, w.length, .42, COPING, .06)
        n = round(w.length / 4.2)
        for i in range(1, n):                     # joints between concrete pours
            w.panel(w.length * i / n, PLINTH + .12, .07, top - PLINTH - .2, "cbc3b1", .03)


def glazing(m, w, s0, s1, z, top, bays, lit, out=.05, rows=(.27, .64)):
    """White concrete frame with a door row and two tall rows above it."""
    width, h = (s1 - s0) / bays, top - z
    w.panel((s0 + s1) / 2, z, s1 - s0, h, WHITE, out)
    cuts = [0, *rows, 1]
    for i in range(bays):
        s = s0 + width * (i + .5)
        for j, (a, b) in enumerate(zip(cuts, cuts[1:])):
            y0, y1 = z + h * a + .16, z + h * b - .16
            w.panel(s, y0, width - .5, y1 - y0, LAMP if (i, j) in lit else PANE, out + .05)
            if m.detail:
                w.panel(s, (y0 + y1) / 2 - .04, width - .5, .08, IRON, out + .09)
                if j == 0:
                    w.panel(s, y0, .08, y1 - y0, IRON, out + .1)


def foyer(m):
    # enclosed hall between the two open porches
    ring = [(W, -51.5), (E, -51.5), (E, 54), (W, 54)]
    skin(m, (E, S), (E, -7.5), FOYER)
    skin(m, (E, 7.5), (E, 67.5), FOYER)
    m.quad((E, -7.5, 10), (E, 7.5, 10), (E, 7.5, FOYER), (E, -7.5, FOYER), CREAM)
    glazing(m, m.wall((E, -7.5), (E, 7.5)), 0, 15, .9, 10, 5, {(1, 0), (2, 0), (3, 1), (0, 2)}, 0)
    m.quad((E, -7.5, 0), (E, 7.5, 0), (E, 7.5, .9), (E, -7.5, .9), STONE)
    skin(m, (W, 61), (W, 30), FOYER)
    skin(m, (W, -40.4), (W, S), FOYER)
    for a, b, lit in ((ring[0], ring[1], {(0, 0), (1, 1)}), (ring[2], ring[3], {(1, 0), (2, 0), (0, 1), (1, 2)})):
        glazing(m, m.wall(a, b), .7, 7.2, .9, 10.4, 3, lit, 0)
    parapet(m, [(W, S), (E, S), (E, 67.5), (W, 61)], FOYER)

    # porch linings, ceilings and end fascias
    for y, tip_w, tip_e in ((-51.5, S, S), (54, 61, 67.5)):
        north = y > 0
        for x, tip, k in ((W, tip_w, 1), (E, tip_e, -1)):
            i = x + .7 * k
            lip = .7 * .823 * k if north else 0
            p, q = (i, tip + lip), (i, y)
            if (k == 1) == north:
                p, q = q, p
            skin(m, p, q, 10.4)
            c = (x, tip)
            d = (i, tip + lip)
            if (k == 1) == north:
                c, d = d, c
            m.quad((*c, 0), (*d, 0), (*d, 10.4), (*c, 10.4), DARK)
        a, b = (W, tip_w), (E, tip_e)
        if north:
            a, b = b, a
        m.quad((*a, 10.4), (*b, 10.4), (*b, FOYER), (*a, FOYER), CREAM)
        under = [(W, y), (E, y), (E, tip_e), (W, tip_w)]
        if not north:
            under = under[::-1]
        m.cap(under, .9, STONE)
        m.quad(*[(*p, 10.4) for p in under[::-1]], WHITE)
        for i in range(3 if m.detail else 1):
            z = .9 - .3 * i
            t = .45 * i
            m.quad((*[a[0], a[1] + (t if north else -t)], z - (.3 if m.detail else .9)),
                   (*[b[0], b[1] + (t if north else -t)], z - (.3 if m.detail else .9)),
                   (*[b[0], b[1] + (t if north else -t)], z), (*[a[0], a[1] + (t if north else -t)], z), STONE)
            if m.detail and i < 2:
                u = t + .45
                s = 1 if north else -1
                m.quad((a[0], a[1] + s * t, z - .3), (a[0], a[1] + s * u, z - .3),
                       (b[0], b[1] + s * u, z - .3), (b[0], b[1] + s * t, z - .3), STONE)

    # broad steps to the open-air plaza
    for i in range(3):
        m.box(E + .55 + .45 * i, 0, 0, 1.1 + .9 * i, 15.6, .9 - .3 * i, STONE, bottom=False)


def lobby(m):

    skin(m, *SOUTH, BODY)
    m.quad((W, -40.4, FOYER), (W, 30, FOYER), (W, 30, BODY), (W, -40.4, BODY), CREAM)
    glass_wall = m.wall((W, 30), ARC[0])
    m.quad((W, 30, 0), (*ARC[0], 0), (*ARC[0], BODY), (W, 30, BODY), CREAM)
    glazing(m, glass_wall, .4, glass_wall.length - .3, .3, 11.4, 6,
            {(0, 1), (1, 1), (1, 0), (3, 1), (4, 2), (4, 0), (5, 1)}, .05, (.3, .66))
    for a, b in zip(ARC, ARC[1:]):
        skin(m, a, b, BODY)
    skin(m, ARC[-1], at(-16, 8), BODY)

    # tall opening beside the corner of the curved wall
    w = m.wall(ARC[-5], ARC[-1])
    s = w.length - 2.2
    w.panel(s, .2, 2.7, 11, COPING, .16)
    for z, h in ((.4, 3.2), (4.3, 3.1), (7.6, 3.3)):
        w.panel(s, z, 2.2, h, PANE, .21)

    parapet(m, LOBBY, BODY)
    for a, b in zip(LOBBY[29:38], LOBBY[30:39]):       # walls that drop to the auditorium roof
        m.quad((*a, STAGE), (*b, STAGE), (*b, BODY), (*a, BODY), CREAM)

    # skylights over the triangular lobby
    for i in range(4):
        x, y = 1.2 + 1.75 * i, 23.8 + .5 * i
        m.box(x, y, BODY - .55, .95, 5.2, .75, WHITE, bottom=False, top=PANE)


def auditorium(m):
    top = BODY - .5
    for i in range(5):
        a, b, c, d = OUTER[i], OUTER[i + 1], INNER[i + 1], INNER[i]
        m.quad((*a, top), (*b, top), (*c, STAGE), (*d, STAGE), SLOPE if i % 2 else ROOF)
    m.tri((*OUTER[0], top), (*INNER[0], STAGE), (*at(9, 2), STAGE), ROOF)
    m.tri((*OUTER[5], top), (*at(-9, 2), STAGE), (*INNER[5], STAGE), ROOF)
    m.cap([at(9, 8), at(9, 2)] + INNER + [at(-9, 2), at(-9, 8)], STAGE, ROOF)
    if m.detail:
        for o, i in zip(OUTER[1:5], INNER[1:5]):
            m.beam((*o, top + .14), (*i, STAGE + .14), .2, COPING, 4)
    angle = -.883
    for a, b, w, d, h in ((-4.5, 4.6, 4.2, 2.4, 1.9), (2.8, 4.6, 5.0, 2.4, 1.6)):
        m.box(*at(a, b), STAGE, w, d, h, IRON, angle, bottom=False)
        if m.detail:
            m.box(*at(a, b), STAGE + h, w * .7, d * .6, .25, "6f777a", angle, bottom=False)
    for y in (-27, -22.5):
        m.box(4.6, y, BODY - .55, 4.4, 2.6, 1.7, IRON, bottom=False)


def rear(m):
    """Dressing rooms and stage services, with bevelled roof edges."""
    shoulder = REAR - 1.1
    roof = [at(-17.5, 13.5), at(16.5, 13.5), at(16.5, 9), at(-17.5, 9)]
    m.prism(BLOCK, 0, shoulder, CREAM, cap=False)
    m.prism(BLOCK, shoulder, REAR, COPING, cap=ROOF, roof=roof)
    back = m.wall(BLOCK[0], BLOCK[1])
    back.panel(17, 0, 34, 3.6, BASALT, .03)
    lights = {(1, 0), (4, 1), (7, 2), (2, 3), (8, 0), (5, 3)}
    for j, (z, h) in enumerate(((4.6, 1.7), (7.7, 2.2), (11.0, 2.2), (14.2, 1.5))):
        for i in range(10):
            s = 2 + i * 3.33
            if m.detail:
                back.panel(s, z - .12, 2.24, h + .24, COPING, .05)
            back.panel(s, z, 2, h, LAMP if (i, j) in lights else PANE, .08)
        if m.detail:
            back.panel(17, z - .75, 34, .14, STONE, .05)
    end = m.wall(BLOCK[3], BLOCK[0])
    for s, rows in ((1.7, ((1.2, 1.7), (4.6, 1.7), (14.2, 1.5))),
                    (4.7, ((1.2, 2.4), (4.6, 2.6), (8.2, 3.0), (12.0, 3.0), (15.4, 1.3)))):
        for j, (z, h) in enumerate(rows):
            end.panel(s, z, 1.7, h, LAMP if (s, j) == (4.7, 2) else PANE, .06)
            if m.detail:
                end.box(s, z - .16, 1.9, .24, .16, COPING)
    if m.detail:
        end.box(-.4, 13.4, 1.0, 1.2, .25, COPING, -.4)


def grounds(m):
    yard = [(W - .05, 31), (W - .05, 59.5), (-8, 33.2), (-6.5, 28.4), (-1.5, 27.9)]
    m.prism(yard, 0, .24, COPING, cap="6f8f4c")     # raised lawn beside the lobby
    for a, b in (((8.3, 60), (-8.4, 33.6)),):       # basalt garden wall with a pale cap
        w = m.wall(a, b)
        w.box(w.length / 2, 0, w.length, .5, 2.0, DARK, 0, COPING)
    for x, y, h, kind in ((4.8, 46, 9, "palm"), (1.2, 39, 8, "palm"), (6.2, 38, 7, "tree"), (-3.6, 34.6, 6.5, "tree")):
        m.tree(x, y, .24, h, kind)


def build(m):
    foyer(m)
    lobby(m)
    auditorium(m)
    rear(m)
    grounds(m)
