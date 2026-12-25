"""Seattle Art Museum, First Avenue. The stone hall of 1991 and the steel addition of 2007.

x runs up University Street toward Second Avenue and y along First Avenue
toward Union Street. Heights are metres above 25.0 m NAVD88, the middle of the
sloping First Avenue frontage. Wall lines and roofs follow the federal lidar.
"""
from math import cos, hypot, pi, sin

from art import ashlar, ceramic, glass, leaf, metal, pavers, rectangle, turf, warm

SCREEN, WEST, NORTH = -18.6, -16.0, 59.2       # First Avenue and Union Street walls
JOIN = 33.8                                    # where the two steel volumes meet
SOUTH, STEP, EAST = -8.3, -11.2, 16.6
TOP, FLOOR = 71.7, 4.2
LEDGE = TOP - 4 * FLOOR                        # four office floors step in above this
SOFFIT = TOP - 6 * FLOOR                       # deep reveal in the First Avenue screen
SILL = 41.2
STONE_TOP, HALL = 22.9, 26.2

# Outer wall of the 1991 hall, from First Avenue round the corner to Second Avenue
FRONT = [(-18.3, -8.4), (-18.3, -20.2), (-16.8, -22.4), (-16.8, -28.2), (-15, -31), (-13, -33.2),
         (-11, -34.9), (-9, -36.4), (-6.5, -38), (-4, -39.1), (-1, -40.2), (3, -40.7), (8, -41.1),
         (14, -41.4), (53.3, -41.4), (53.3, -11.3)]
BACK = [(48.2, -11.3), (48.2, -15.7), (37.4, -15.7), (37.4, -11.3), (-7, -11.3), (-7, -8.4)]
ADDITION = [(SCREEN, SOUTH), (-7, SOUTH), (-7, STEP), (EAST, STEP), (EAST, 54.7), (EAST, NORTH),
            (WEST, NORTH), (WEST, JOIN), (SCREEN, JOIN)]

PLACE = dict(
    name="Seattle Art Museum", at=[-122.33826075, 47.60744987], angle=31, group="attraction",
    view=[4, 4, 27, 17.95, 58, 7], anchor=[0, 24, 74], detail=70,
    replace=[ADDITION, FRONT + BACK],
    lot=dict(ground=[(-19.6, -20.7), (-18, -22.8), (-18, -28.6), (-16, -31.7), (-11.7, -35.8),
                     (-6.9, -39), (-1.3, -41.3), (8, -42.2), (14, -42.5), (54.4, -42.5), (54.4, -10.5),
                     (52.6, -10.5), (52.6, 59.5), (6, 59.5), (6, 60.3), (-17.1, 60.3), (-21, 56), (-21, 33), (-20.4, 20), (-20.4, -8)],
             surface="plaza"),
)

STEEL = metal("b4b5b1")
BRIGHT = metal("d3d7d8")
SHADOW = metal("7d8182")
REVEAL = metal("4b5155")
PANE = glass("4d6f8c")
DARK = glass("2f3d48")
SLOT = glass("27323b")
LAMP = warm("56758d")
LOBBY = warm("5a6468")
LIME = ashlar("cabda6")
JOINT = "a4977f"
GRANITE = ashlar("9c5a4e")
ROSE = ashlar("b87465")
WHITE = metal("dfe4e2")
TEAL = glass("6f9fa1")
TEALLAMP = warm("7ca5a5")
NAVY = ceramic("26334f")
OCHRE = ceramic("dba53c")
DECK = "c3b9a6"
PAVING = pavers("cfcabd")


def occupied(*key):
    """The same few rooms are lit at both detail levels."""
    n = 17
    for k in key:
        n = (n * 131 + k * 71 + 29) % 9973
    n = (n ^ n >> 5) * 7919 % 10007
    return (n ^ n >> 7) % 100 < 16


def grid(length, pitch):
    n = max(1, round(length / pitch))
    return n, length / n


def office(m, w, z, floors, seed):
    """Blue glass with bright strips that shift sideways on each floor."""
    n, step = grid(w.length, 3.0)
    for f in range(floors):
        for i in range(n):
            if occupied(seed, f, i):
                w.panel((i + .5) * step, z + f * FLOOR + .7, step * .8, 2.9, LAMP, .05)
            for j in (0, 1):
                s = (i + (j + .28 + .44 * (f % 2)) / 2) * step
                w.panel(s, z + f * FLOOR + .12, .5, FLOOR - .24, BRIGHT, .12)
        if m.detail:
            w.panel(w.length / 2, z + f * FLOOR - .1, w.length, .22, SHADOW, .09)


def ribbons(m, w, seed):
    """Steel cladding with a row of tall panes on each gallery and office floor."""
    n, step = grid(w.length, 1.55)
    for f in range(5):
        z = 20.7 + f * 6.6
        w.panel(w.length / 2, z, w.length, 3.3, DARK if f == 0 else PANE, .04)
        for i in range(n):
            if occupied(seed, f, i // 2):
                w.panel((i + .5) * step, z + .12, step * .86, 3.06, LAMP, .08)
            if m.detail:
                w.panel((i + .24 * (f % 2)) * step + .2, z, .3, 3.3, BRIGHT, .12)
    w.panel(w.length / 2, 12.6, w.length, 4.2, DARK, .1)
    if m.detail:
        for i in range(n + 1):
            s = min(max(i * step, .05), w.length - .05)
            w.box(s, 9.6, .09, .26, LEDGE - 9.6, SHADOW, .13)
        for z in (12.6, 16.8):
            w.panel(w.length / 2, z - .1, w.length, .2, BRIGHT, .15)


def slots(m, w, z, top, seed, start=0, end=None):
    """Upright steel blades with narrow openings of different lengths."""
    end = w.length if end is None else end
    n, step = grid(end - start, 1.5)
    levels = max(1, round((top - z) / 6.2))
    rise = (top - z) / levels
    for i in range(n):
        s = start + (i + .5) * step
        for f in range(levels):
            short = (i * 5 + f * 3 + seed) % 7 < 2
            low = z + f * rise + (.35 if not short else rise * .4)
            h = z + (f + 1) * rise - .35 - low
            on = occupied(seed, f, i // 2) and i % 2
            w.panel(s, low, .56, h, LAMP if on else SLOT, .05)
        if m.detail:
            w.box(s + step / 2, z, .16, .5, top - z, BRIGHT if i % 3 else STEEL, .2)


def street(m, w, z, seed, pitch=3.0):
    """Lobby and shop glass, one bay at a time."""
    n, step = grid(w.length, pitch)
    for i in range(n):
        s = (i + .5) * step
        w.panel(s, .25, step - .3, z - .5, LOBBY if (i * 3 + seed) % 5 < 2 else DARK, .06)
        if m.detail:
            w.panel(s, 2.75, step - .3, .12, BRIGHT, .1)
            w.panel(s, .25, .1, z - .5, BRIGHT, .1)


def addition(m):
    lower = [(SCREEN + .02, SOUTH), (-7, SOUTH), (-7, STEP), (EAST, STEP), (EAST, JOIN), (SCREEN + .02, JOIN)]
    # The screen volume is cut back behind the long First Avenue reveal.
    back = [(SCREEN + 2.2, SOUTH), (-7, SOUTH), (-7, STEP), (EAST, STEP), (EAST, JOIN), (SCREEN + 2.2, JOIN)]
    m.prism(lower, 0, SILL, STEEL, SHADOW)
    m.prism(back, SILL, SOFFIT, PANE, cap=False)
    m.prism(lower, SOFFIT, TOP, PANE, PAVING)
    m.quad((SCREEN + .02, SOUTH, SOFFIT), (SCREEN + .02, JOIN, SOFFIT),
           (SCREEN + 2.2, JOIN, SOFFIT), (SCREEN + 2.2, SOUTH, SOFFIT), REVEAL)
    for y, d in ((SOUTH + 1.3, 2.6), (JOIN - .7, 1.4)):
        m.box(SCREEN + 1.11, y, SILL, 2.18, d, SOFFIT - SILL, STEEL, top=False, bottom=False)

    first = m.wall((SCREEN, JOIN), (SCREEN, SOUTH))
    first.panel(.7, 0, 1.4, TOP, STEEL, .16)
    first.panel(first.length - 1, 0, 2, SOFFIT, STEEL, .16)
    first.panel(first.length / 2, SOFFIT, first.length, .7, REVEAL, .18)
    slots(m, first, 4.9, SILL, 3, 1.5, first.length - 2.1)
    office(m, first, SOFFIT, 6, 11)
    base = m.wall((SCREEN, JOIN - 1.5), (SCREEN, SOUTH + 2.2))
    street(m, base, 4.5, 1)
    first.panel(30.2, 14.2, 8.8, 2.7, DARK, .5)
    if m.detail:
        for z in (14, 16.9):
            first.box(30.2, z, 9.2, .7, .2, BRIGHT, .35)
        for i in range(5):
            first.panel(26.2 + 2 * i, 14.2, .1, 2.7, BRIGHT, .54)
    m.box(SCREEN - .75, 9, 4.2, 1.5, 20, .3, BRIGHT)

    # Glass slot between the two volumes, looking north
    joint = m.wall((WEST, JOIN), (SCREEN, JOIN))
    joint.panel(joint.length / 2, 0, joint.length, TOP, PANE, .05)
    for f in range(17):
        if m.detail:
            joint.panel(joint.length / 2, f * FLOOR + .3, joint.length, .5, BRIGHT, .1)
        if occupied(5, f, 1):
            joint.panel(joint.length * .4, f * FLOOR + .95, joint.length * .7, 2.9, LAMP, .09)

    # South walls, seen above the older hall
    for a, b, seed in (((SCREEN, SOUTH), (-7, SOUTH), 21), ((-7, STEP), (EAST, STEP), 24)):
        w = m.wall(a, b)
        w.panel(w.length / 2, SILL - .1, w.length, SOFFIT - 1.3 - SILL, STEEL, .03)
        slots(m, w, HALL + .6, SOFFIT - 1.4, seed)
        office(m, w, SOFFIT, 6, seed)
    side = m.wall((-7, SOUTH), (-7, STEP))
    side.panel(side.length / 2, HALL, side.length, TOP - HALL, STEEL, .04)

    # Entrance volume at Union Street. The four top floors step in.
    m.prism([(WEST, JOIN), (EAST, JOIN), (EAST, 54.7), (5, 54.7), (5, NORTH), (WEST, NORTH)],
            0, LEDGE, STEEL, SHADOW)
    m.prism([(-14.6, JOIN), (EAST, JOIN), (EAST, 54.3), (5, 54.3), (5, 58.2), (-14.6, 58.2)],
            LEDGE, TOP, PANE, PAVING)
    m.box((5 + EAST) / 2, (54.7 + NORTH) / 2, 0, EAST - 5, NORTH - 54.7, 10.6, STEEL, top=DECK, bottom=False)
    # Garage opening at Union Street
    gate = m.wall((EAST, NORTH), (5, NORTH))
    gate.panel(gate.length / 2, 0, 8.4, 5, SLOT, .04)
    if m.detail:
        gate.box(gate.length / 2, 5, 9, .5, .35, BRIGHT, .1)
        for z in (7, 8.8):
            gate.panel(gate.length / 2, z, gate.length, .1, SHADOW, .05)
    avenue = m.wall((WEST, NORTH - 2.9), (WEST, JOIN))
    union = m.wall((5, NORTH), (WEST + 2.9, NORTH))
    ribbons(m, avenue, 31)
    ribbons(m, union, 37)
    street(m, avenue, 7.8, 2)
    street(m, union, 6.6, 4, 3.6)
    for a, b, seed in (((-14.6, 58.2), (-14.6, JOIN), 41), ((5, 58.2), (-14.6, 58.2), 43),
                       ((EAST, 54.3), (5, 54.3), 47), ((5, 54.3), (5, 58.2), 51)):
        office(m, m.wall(a, b), LEDGE, 4, seed)
    recess = m.wall((EAST, 54.7), (5, 54.7))
    n, step = grid(recess.length, 2.9)
    for f in range(9):
        recess.panel(recess.length / 2, 12 + f * 4.7, recess.length, 2.7, PANE, .04)
        for i in range(n):
            if occupied(53, f, i):
                recess.panel((i + .5) * step, 12.1 + f * 4.7, step * .8, 2.5, LAMP, .08)
    # Clear corner bay
    for a, b in (((WEST, NORTH), (WEST, NORTH - 2.9)), ((WEST + 2.9, NORTH), (WEST, NORTH))):
        w = m.wall(a, b)
        w.panel(1.45, 8.8, 2.9, LEDGE - 8.8, PANE, .3)
        if m.detail:
            for f in range(11):
                w.panel(1.45, 9 + f * 4.2, 2.9, .16, BRIGHT, .34)
            for s in (.05, 1.45, 2.85):
                w.panel(s, 8.8, .1, LEDGE - 8.8, BRIGHT, .36)
    m.box(WEST - 2.3, 44.7, 8.5, 4.6, 21.4, 1, STEEL, top=SHADOW)
    m.box(WEST - 2.3, 44.7, 8.42, 4.3, 21, .05, WHITE, top=False)
    for y in (38, 44.5, 51):
        m.light(WEST - 2, y, 6, 6.5, "ffd9a0")

    garden(m)


def garden(m):
    """Planted terrace. Bed outlines are our own and only suggest the layout."""
    ring = [(SCREEN + .02, SOUTH), (-7, SOUTH), (-7, STEP), (EAST, STEP), (EAST, 54.3), (5, 54.3),
            (5, 58.2), (-14.6, 58.2), (-14.6, JOIN), (SCREEN + .02, JOIN)]
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        if i == 3:                                 # the tower wall closes this side
            continue
        w = m.wall(a, b)
        w.box(w.length / 2, TOP, w.length, .36, .9 if m.detail else .85, WHITE, -.19)
    m.box(15.6, 16.5, TOP, 1.9, 33, 1.3, WHITE)
    beds = [([(-15.8, -5.6), (-6, -7.4), (3.6, -7.2), (6.4, -1), (2.4, 4.6), (-4, 6.2), (-10, 9.4), (-15.8, 11)], "8d8752"),
            ([(-15.6, 15), (-9.6, 12.4), (-3.4, 9.2), (3.4, 7.2), (9, 5), (9.6, 14), (8.8, 23), (1, 28.8), (-4.6, 27.4)], "758149"),
            ([(-15.8, 18.4), (-7.6, 27.8), (-7.8, 31.6), (-15.6, 31.8)], "98895a"),
            ([(-11.8, 36.2), (-3, 35.4), (3.6, 37), (4.2, 44.6), (1, 51.2), (-6, 53.6), (-11.8, 52.6)], "879055")]
    for path, tint in beds:
        m.prism(rounded(path) if m.detail else path, TOP, TOP + .3, SHADOW, turf(tint))
    if m.detail:
        # A second planting colour in drifts, then low shrubs along the walk
        for path, tint in (([(-13, -3), (-5, -5.4), (-3, 0), (-9, 3.4), (-13.4, 3)], "a08a55"),
                           ([(-1, 11), (6, 9), (7, 17), (1, 19)], "667742"),
                           ([(-9.6, 39), (-2.4, 38), (-1, 44), (-8, 47)], "a6a35c")):
            m.cap(rounded(path), TOP + .36, turf(tint))
        for i in range(34):
            x, y = ((-4, 22), (2, 24), (4, 13), (-9, 16), (-12, 26), (-6, 0), (-12, -2), (2, -4), (-6, 43), (0, 46),
                    (-8, 50))[i % 11]
            x, y = x + (i * 37 % 11 - 5) * .42, y + (i * 53 % 13 - 6) * .4
            m.ellipsoid(x, y, TOP + .5, .75 + i % 4 * .22, .7 + i % 3 * .25, .55 + i % 5 * .13,
                        leaf("8f7750" if i % 5 == 0 else "687a45" if i % 2 else "7f8a4c"), 6, 3)
        for x, y in ((12.6, 0), (12.6, 9), (12.6, 24), (11, 43)):
            m.box(x, y, TOP, 1.2, 4.2, .5, STEEL)


def rounded(path):
    for _ in range(2):
        path = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                for a, b in zip(path, path[1:] + path[:1]) for t in (.25, .75)]
    return path


def inset(chain, d):
    out = []
    for i, p in enumerate(chain):
        a, b = chain[max(i - 1, 0)], chain[min(i + 1, len(chain) - 1)]
        pairs = [q for q in ((a, p), (p, b)) if q[0] != q[1]]
        n = [((q[1] - o[1]) / hypot(q[0] - o[0], q[1] - o[1]), -(q[0] - o[0]) / hypot(q[0] - o[0], q[1] - o[1]))
             for o, q in pairs]
        x, y = sum(v[0] for v in n), sum(v[1] for v in n)
        k = 2 * d / (x * x + y * y) if len(n) == 2 else d
        out.append((p[0] - x * k, p[1] - y * k))
    return out


def capital(m, w, s, z, width, out):
    """Glazed bands over a granite pier. Plain colour, without the tile artwork."""
    w.panel(s, z, width, .5, OCHRE, out)
    if m.detail:
        w.panel(s, z - .42, width, .2, WHITE, out)
    w.panel(s, z + .5, width, .95, NAVY, out)


def portal(m, w, s, radius, spring, out, lit=True):
    """A round granite arch on two piers, standing clear of the glass behind it."""
    n = 16 if m.detail else 8
    ring, deep = 1.35, out - .1
    side = radius + ring / 2
    w.arch(s, .1, 2 * radius, spring + radius - .1, LOBBY if lit else DARK, .12, n)
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        p = [w.pt(s - r * cos(t), spring + r * sin(t), o) for t in (a, b)
             for r, o in ((radius, out), (radius + ring, out), (radius, deep - out + .1), (radius + ring, .05))]
        m.quad(p[0], p[4], p[5], p[1], ROSE)
        m.quad(p[1], p[5], p[7], p[3], ROSE)
        m.quad(p[2], p[6], p[4], p[0], GRANITE)
        if m.detail and 0 < i < n - 1:
            t = (a + b) / 2
            r = radius + .42
            x, z = s - r * cos(t), spring + r * sin(t)
            w.panel(x, z - .11, .24, .22, NAVY if i % 2 else WHITE, out + .04)
    for t in (-side, side):
        w.box(s + t, 0, ring, out, spring, GRANITE, out / 2)
        capital(m, w, s + t, spring - 1.7, ring, out + .04)
    # Blank stone lintel. The real one carries the museum's name.
    w.box(s, spring - .35, 2 * radius + .1, .6, .8, LIME, out - .3)
    if m.detail:
        for t in (-radius / 3, radius / 3):
            w.panel(s + t, .1, .12, spring - .5, WHITE, .18)
        w.panel(s, 2.7, 2 * radius, .14, WHITE, .18)
    m.light(*w.xy(s, out + 1), 3.6, 6, "ffcf92")


def hall(m):
    m.prism(FRONT + BACK, 0, STONE_TOP, LIME, WHITE)
    crown = inset(FRONT, .7)
    crown[0], crown[-1] = (crown[0][0], -8.4), (crown[-1][0], -11.3)
    m.prism(crown + BACK, STONE_TOP, HALL, WHITE, DECK)
    walls = [m.wall(a, b) for a, b in zip(FRONT, FRONT[1:])]

    # Clerestory below the roof, in white frames
    bay = 0
    for a, b in zip(crown, crown[1:]):
        w = m.wall(a, b)
        n, step = grid(w.length, 3.4)
        for i in range(n):
            bay += 1
            s, width = (i + .5) * step, step - .36
            w.panel(s, STONE_TOP + .35, width, 2.35, TEALLAMP if occupied(61, bay) else TEAL, .04)
            if m.detail:
                for t in range(1, 3):
                    w.panel(s - width / 2 + width * t / 3, STONE_TOP + .35, .08, 2.35, WHITE, .08)
                w.panel(s, STONE_TOP + 1.48, width, .08, WHITE, .085)

    # Grooves run in uneven groups up the stone. The incised name is left out.
    if m.detail:
        k = 0
        for j, w in enumerate(walls):
            n, step = grid(w.length, 2.7)
            for i in range(n):
                k += 1
                low = 7.6 + (k * 5 % 4) * .75
                for t in (-.3, 0, .3)[:2 + k % 2]:
                    w.panel((i + .5) * step + t, low, .1, STONE_TOP - low - .5 - k % 3 * .5, JOINT, .03)
            for z in (8.1, 13.1, 18.1):
                w.panel(w.length / 2, z, w.length, .06, JOINT, .04)

    # Stacked windows on First Avenue
    side = walls[0]
    for z, h in ((2.4, 4.6), (9.2, 4.4), (15.2, 4.6)):
        side.panel(9.4, z, 3.7, h, WHITE, .06)
        for i in range(3):
            side.panel(8.22 + i * 1.18, z + .15, 1.02, h - .3, TEALLAMP if (i + int(z)) % 5 == 0 else TEAL, .1)
    side.panel(3.6, 0, 3.4, 4.2, DARK, .07)

    # Tall glazing on the curved corner, between the two arches
    for j in (6, 7, 8):
        w = walls[j]
        w.panel(w.length / 2, .1, w.length, 9.3, WHITE, .05)
        for f in range(3):
            w.panel(w.length / 2, .3 + f * 3.05, w.length - .22, 2.8, LOBBY if (f, j) in ((0, 7), (1, 6)) else DARK, .09)

    portal(m, m.wall((-16.9, -28), (-12.2, -34.1)), 3.85, 2.55, 4.5, 1.5)
    south = walls[-2]
    portal(m, m.wall((-2, -40.55), (7, -41.15)), 4.5, 2.4, 3.6, 1)

    # Granite arcade along University Street
    link = walls[-3]
    link.panel(link.length / 2, 4.4, link.length, 1.1, ROSE, .22)
    link.panel(link.length / 2, .7, link.length - 2, 3.7, DARK, .1)
    link.panel(link.length / 2, 0, link.length, .7, GRANITE, .2)
    n, step = grid(south.length, 4.36)
    for i in range(n):
        s = (i + .5) * step
        if i == 4:
            portal(m, south, s, 1.5, 3.5, .8, False)
            continue
        south.panel(s, 4.4, step, 1.1 if i % 2 else 1.7, ROSE, .22)
        south.panel(s, 0, step, .7, GRANITE, .2)
        south.panel(s, .7, step - 1.2, 3.7, LOBBY if i in (1, 6, 7, 11) else DARK, .1)
        if m.detail:
            for t in (-.18, .18):
                south.panel(s + t * step, .7, .1, 3.7, WHITE, .14)
            south.panel(s, 2.7, step - 1.2, .1, WHITE, .145)
        south.panel(s, 10.6, .95, .95, DARK, .07)
    for i in range(n + 1):
        if i in (4, 5):
            continue
        s = min(max(i * step, .6), south.length - .6)
        south.box(s, 0, 1.2, .7, 4.4, GRANITE, .15)
        capital(m, south, s, 2.95, 1.2, .54)

    # Second Avenue entrance
    east = walls[-1]
    east.panel(5.2, 0, 8.6, 7.2, GRANITE, .12)
    for i in range(3):
        east.panel(2.6 + i * 2.6, .2, 2.3, 5.6, LOBBY if i == 1 else DARK, .17)
    for i in range(4):
        east.panel(13 + i * 4.4, .7, 3, 3.6, DARK, .08)
        if m.detail:
            east.panel(13 + i * 4.4, 4.3, 4.4, 1.2, ROSE, .1)
    m.light(*east.xy(5.2, 1), 3.5, 5.5, "ffcf92")

    # Plant rooms and skylight monitors on the roof
    for x0, x1, y0, y1, z in ((-7, 6, -19, -11.4, 27.7), (-4.6, 5, -28.2, -19, 30.2), (5, 25, -34.2, -11.4, 30.8),
                              (25, 37.4, -34.8, -11.4, 32.3), (37.4, 52.4, -34, -23, 29.6),
                              (39.8, 47.6, -21.8, -15.8, 31.7), (48.3, 52.4, -23, -11.4, 29.7)):
        m.box((x0 + x1) / 2, (y0 + y1) / 2, HALL, x1 - x0, y1 - y0, z - HALL, WHITE, top=DECK, bottom=False)
    m.box(15, -28, 30.8, 20, 2, 1.7, WHITE, bottom=False)
    for x, y, w, d, z, h in ((30, -17, 4, 5, 32.3, 1.3), (33.5, -25, 2.6, 6, 32.3, 1.2), (19, -17.5, 3, 3, 30.8, 1.5),
                             (0, -24, 4, 4, 30.2, .8)):
        m.box(x, y, z, w, d, h, STEEL, bottom=False)
        if m.detail:
            m.column(x, y, z + h, min(w, d) * .32, .25, SHADOW, 10)
    if m.detail:                                   # roof stair seen from University Street
        for i in range(8):
            m.box(6.4 + i * .42, -34.9, HALL + i * .55, .42, 1.1, .12, SHADOW)
        for y in (-35.4, -34.4):
            m.beam((6.2, y, HALL), (9.6, y, 30.6), .08, SHADOW, 4)


def podium(m):
    """Plain base of the attached office tower, which the map supplies above it.

    The map stores the whole block at street level as one shape. It goes when the
    museum is replaced, so this keeps the tower on the ground.
    """
    tall = [(EAST, STEP), (37.6, STEP), (37.6, -15.5), (48, -15.5), (48, STEP), (51.7, STEP), (51.7, 46),
            (EAST, 46)]
    m.prism(tall, 0, 35, LIME, DECK)
    m.prism([(EAST, 46), (51.6, 46), (51.6, 59), (EAST, 59)], 0, 18.4, LIME, DECK)
    for a, b, top, seed in (((51.7, STEP), (51.7, 46), 35, 71), ((51.6, 46), (51.6, 59), 18.4, 73),
                            ((51.6, 59), (EAST, 59), 18.4, 79)):
        w = m.wall(a, b)
        n, step = grid(w.length, 5.2)
        for i in range(n):
            s = (i + .5) * step
            w.panel(s, .3, step - 1, 4.9, LOBBY if occupied(seed, i) else DARK, .05)
            for f in range(int((top - 7) // 5.4)):
                w.panel(s, 7 + f * 5.4, step - 1, 3.9, LAMP if occupied(seed, i, f) else PANE, .05)
                if m.detail:
                    w.panel(s, 7 + f * 5.4, .12, 3.9, SHADOW, .09)
        if m.detail:
            w.panel(w.length / 2, 5.7, w.length, .35, WHITE, .08)


def build(m):
    addition(m)
    podium(m)
    hall(m)
