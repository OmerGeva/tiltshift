"""M&T Bank Stadium · 1101 Russell Street, Baltimore, Maryland.

Local +X follows the long axis of the field and +Y points to the main north
entrance. Heights are metres above the field. Radii, rims and terraces were
read from the USGS survey in this rotated frame, see source.json.
"""
from math import atan2, cos, hypot, pi, radians, sin

from art import (
    along, brick, display, edges, glass, lit, metal, rectangle, seats, turf, window,
)

PLACE = dict(name="M&T Bank Stadium", at=[-76.62270697, 39.27797335], angle=-20,
             group="attraction", order=1, view=[0, 0, 16, 17.12, 49, 212],
             detail=150, anchor=[0, 0, 57], replace=[],
             area=[(120, 0), (110, 60), (97, 92), (62, 108), (0, 112), (-62, 108), (-97, 92),
                   (-110, 60), (-120, 0), (-104, -88), (-62, -103), (0, -118), (62, -103), (104, -88)])

PURPLE, DEEP = "5b50ad", "50469d"
CONCRETE, PALE = "b9b5ab", "d6d2c7"
AISLE = "aaa6b8"
BRICK = brick("a2543f")
STEEL = metal("a9b1b8")
DARK = metal("454b54")

# Surveyed radii by angle from the long axis, folded into one quadrant.
FIELD_WALL = [(0, 65), (15, 67), (25, 68.5), (30, 67), (35, 65), (40, 61.5), (45, 57.5), (50, 54),
              (55, 51), (60, 48.5), (65, 47), (75, 45.5), (90, 43.7)]
CLUB = [(0, 93.5), (15, 95.5), (25, 95.5), (35, 95), (40, 93.3), (45, 90.5), (50, 87), (55, 83.5),
        (60, 80), (65, 77.2), (70, 74.5), (75, 73), (90, 71.7)]
UPPER = [(0, 95), (10, 97), (20, 100), (38, 100.6), (45, 98), (50, 95.5), (55, 92), (60, 88.5),
         (65, 85.5), (70, 82.7), (75, 81.1), (80, 80), (90, 79)]
END_RIM = [(0, 121.5), (10, 123), (20, 125), (27, 126.5), (33, 126.8)]
SIDE_RIM = [(50, 125.7), (55, 123.5), (60, 120.7), (65, 117.5), (70, 114.7), (80, 112.7), (90, 112)]

# Outer wall of the concourse block, counterclockwise from due local east.
WALL = [(119.5, 0), (119.3, 18), (117.5, 36), (110.5, 58), (115.5, 73), (111, 79), (104, 87),
        (97, 92.5), (88, 96.7), (78, 100.5), (70, 104.3), (62, 107), (44, 110.6),
        (0, 110.8),
        (-44, 110.6), (-62, 107), (-70, 104.3), (-78, 100.5), (-88, 96.7), (-97, 92.5),
        (-104, 87), (-111, 79), (-115.5, 73), (-110.5, 58), (-117.5, 36), (-119.3, 18),
        (-119.5, 0), (-119.3, -18), (-117.5, -36), (-110.5, -58), (-99, -71), (-106, -88.5),
        (-95, -97), (-78, -96), (-62, -102), (-46, -106.5), (-38, -113), (-20, -116.6),
        (0, -117.6), (20, -116.6), (38, -113), (46, -106.5), (62, -102), (78, -96),
        (95, -97), (106, -88.5), (104, -72), (110.5, -58), (117.5, -36), (119.3, -18)]

TERRACE = 26.0


def radius(table, degrees):
    """Interpolate a surveyed radius, mirrored about both field axes."""
    d = abs((degrees + 180) % 360 - 180)
    d = min(d, 180 - d)
    for (a, r), (b, s) in zip(table, table[1:]):
        if d <= b:
            return r + (s - r) * max(0, d - a) / (b - a)
    return table[-1][1]


def polar(table, degrees, out=0):
    r = radius(table, degrees) + out
    return r * cos(radians(degrees)), r * sin(radians(degrees))


def inward(m, a, b, z, top, tint):
    """A wall seen from the field. The path runs counterclockwise."""
    m.quad((*b, z), (*a, z), (*a, top), (*b, top), tint)


def deck(m, front, back, z, top, rows, tones):
    """One raked tier with stepped rows close up and one slope at a distance."""
    count = rows if m.detail else 1
    for i, ((a, b), (c, d)) in enumerate(zip(zip(front, front[1:]), zip(back, back[1:]))):
        tone = seats(tones[i % len(tones)])
        for j in range(count):
            p, q = along(a, c, j / count), along(b, d, j / count)
            u, v = along(a, c, (j + 1) / count), along(b, d, (j + 1) / count)
            low, high = z + (top - z) * j / count, z + (top - z) * (j + 1) / count
            if m.detail:
                m.quad((*q, low), (*p, low), (*p, high), (*q, high), tone)
                low = high
            m.quad((*u, high), (*v, high), (*q, low), (*p, low), tone)


def on_deck(m, front, back, z, top, rows, i, s, t, u, width, tint, over=.08):
    """A strip lying on a tier, between depth fractions s and t."""
    a, b = along(front[i], front[i + 1], u), along(back[i], back[i + 1], u)
    n = hypot(b[0] - a[0], b[1] - a[1])
    x, y = -(b[1] - a[1]) / n * width / 2, (b[0] - a[0]) / n * width / 2
    lift = (top - z) / rows + over
    p, q = along(a, b, s), along(a, b, t)
    h, k = z + (top - z) * s + lift, z + (top - z) * t + lift
    m.quad((p[0] - x, p[1] - y, h), (q[0] - x, q[1] - y, k),
           (q[0] + x, q[1] + y, k), (p[0] + x, p[1] + y, h), tint)


def gridiron(m):
    """A plain, unlettered field with hash marks, end zones and goals."""
    white = "f4f2e6"
    # The apron climbs to the front wall so the mapped ground stays beneath it.
    ring = [polar(FIELD_WALL, d, -7) for d in range(0, 360, 10)]
    rim = [polar(FIELD_WALL, d, .1) for d in range(0, 360, 10)]
    m.cap(ring, .85, turf("4d7c43"))
    for (a, b), (c, d) in zip(edges(ring), edges(rim)):
        m.quad((*a, .85), (*c, 1.74), (*d, 1.74), (*b, .85), turf("4d7c43"))
    for j in range(10):
        m.cap(rectangle((j - 4.5) * 9.144, 0, 9.144, 48.77), .92, turf("5f9450" if j % 2 else "568a49"))
    for s in (-1, 1):
        m.cap(rectangle(s * 50.29, 0, 9.144, 48.77), .92, turf("4b4384"))
        m.cap(rectangle(0, s * 24.8, 110.8, .9), .99, white)
        m.cap(rectangle(s * 55.1, 0, .9, 50.5), .99, white)
        x = s * 56.6
        m.beam((x, 0, .8), (x, 0, 3.95), .17, "e3bd43", 5 if m.detail else 3)
        m.beam((x, 0, 3.95), (s * 54.9, 0, 3.95), .14, "e3bd43", 5 if m.detail else 3)
        m.beam((s * 54.9, -2.82, 3.95), (s * 54.9, 2.82, 3.95), .12, "f2ce55", 5 if m.detail else 3)
        for y in (-2.82, 2.82):
            m.beam((s * 54.9, y, 3.95), (s * 54.9, y, 14.6), .1, "f2ce55", 4)
    for j in range(-10, 11, 1 if m.detail else 2):
        m.cap(rectangle(j * 4.572, 0, .42 if j % 2 == 0 else .25, 48.77), 1.0, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for y in (-23.6, -2.82, 2.82, 23.6):
                    m.cap(rectangle(j * .9144, y, .14, .66), 1.0, white)


def bowl(m):
    """Lower tier, grey club tier, suite glazing and the four upper decks."""
    turn = list(range(0, 361, 5))
    front = [polar(FIELD_WALL, d) for d in turn]
    back = [polar(CLUB, d) for d in turn]
    for a, b in zip(front, front[1:]):
        inward(m, a, b, -.5, 1.8, "4a4658")
    deck(m, front, back, 1.8, 9.8, 7, (PURPLE, DEEP))
    if m.detail:
        for i in range(72):
            on_deck(m, front, back, 1.8, 9.8, 7, i, 0, 1, 0, .85, AISLE)
            on_deck(m, front, back, 1.8, 9.8, 7, i, .47, .62, .5, 2.7, PALE)
            on_deck(m, front, back, 1.8, 9.8, 7, i, .5, .61, .5, 1.7, "3d3b41", .15)
    # Club seats ring the sidelines and corners. Boards take the end sections.
    for i, d in enumerate(turn[:-1]):
        e = d + 5
        mid = (d + 2.5) % 180
        at_end = min(mid, 180 - mid) < 20
        a, b = back[i], back[i + 1]
        u, v = polar(UPPER, d), polar(UPPER, e)
        folded = min(mid, 180 - mid)
        top = 25.0 if folded < 45 else 30.0
        if at_end:
            m.quad((*u, 9.8), (*v, 9.8), (*b, 9.8), (*a, 9.8), CONCRETE)
            inward(m, u, v, 9.8, top, glass("343944"))
            continue
        inward(m, a, b, 9.8, 13.0 if m.detail else 14.3, glass("33343d"))
        if m.detail:
            inward(m, a, b, 13.0, 14.3, display("41346f"))
        deck(m, [a, b], [u, v], 14.3, 17.7, 2, ("85868e",))
        inward(m, u, v, 17.7, top - 1.15, glass("3b4450"))
        inward(m, u, v, top - 1.15, top, display("4a3a7c"))
        if d in (20, 200):
            m.quad((*polar(CLUB, d), 9.0), (*u, 9.0), (*u, 17.7), (*polar(CLUB, d), 14.3), CONCRETE)
        if e in (160, 340):
            m.quad((*v, 9.0), (*polar(CLUB, e), 9.0), (*polar(CLUB, e), 14.3), (*v, 17.7), CONCRETE)
        if m.detail:
            inward(m, along(u, (0, 0), .002), along(v, (0, 0), .002), 23.0, 23.6, PALE)
            on_deck(m, [a, b], [u, v], 14.3, 17.7, 2, 0, 0, 1, 0, .8, PALE)
        for k in range(2):
            if (i * 5 + k * 3) % 7 < 2:
                p, q = along(u, v, .18 + k * .42), along(u, v, .4 + k * .42)
                p, q = along(p, (0, 0), .003), along(q, (0, 0), .003)
                inward(m, p, q, 19.0 if (i + k) % 2 else 24.3 if top > 28 else 19.0,
                       21.6 if (i + k) % 2 else 27.2 if top > 28 else 21.6, window("7a6e62"))
    # Two taller sideline decks and two lower end decks, open at the corners.
    for middle, spread, reach, rim, low, high, n in (
            (90, 45, 39.6, SIDE_RIM, 30.0, 47.3, 18), (270, 45, 39.6, SIDE_RIM, 30.0, 47.3, 18),
            (0, 38, 32.4, END_RIM, 25.0, 39.2, 16), (180, 38, 32.4, END_RIM, 25.0, 39.2, 16)):
        f = [polar(UPPER, middle + spread * (2 * i / n - 1)) for i in range(n + 1)]
        g = [polar(rim, middle + reach * (2 * i / n - 1)) for i in range(n + 1)]
        deck(m, f, g, low, high, 8, (DEEP, PURPLE))
        for i in range(n):
            (a, b), (c, d) = f[i:i + 2], g[i:i + 2]
            # Pale soffit under the rake, then the outer parapet.
            m.quad((*a, low - .9), (*b, low - .9), (*d, high - 1.7), (*c, high - 1.7), "c4c5c8")
            m.quad((*c, high - 1.7), (*d, high - 1.7), (*d, high + .55), (*c, high + .55), PALE)
            if m.detail:
                inward(m, c, d, high, high + .55, PALE)
                on_deck(m, f, g, low, high, 8, i, .17, 1, 0 if i else .04, .85, AISLE)
                if i % 2 == 0:
                    on_deck(m, f, g, low, high, 8, i, .08, .22, .5, 3.4, PALE, .12)
                    on_deck(m, f, g, low, high, 8, i, .1, .21, .5, 2.1, "3d3b41", .2)
        for a, b, flip in ((f[0], g[0], False), (f[-1], g[-1], True)):
            side = [(*a, low - .9), (*b, high - 1.7), (*b, high + .1), (*a, low + .1)]
            m.quad(*(side[::-1] if flip else side), PALE)
        # Tapered rakers and columns carry each deck above the open terrace.
        for i in range(0, n + 1, 2 if m.detail else 4):
            a, b = f[i], g[i]
            p = along(a, b, .47)
            zp = low + (high - low) * .47 - 1.2
            tip = along(a, b, .985)
            sides = 4 if m.detail else 3
            m.beam((*p, zp - 1.2), (*tip, high - 2.1), .95, STEEL, sides, .4)
            m.beam((*p, TERRACE - .5), (*p, zp), .62, STEEL, sides)


def corner(m, sx, sy):
    """Suites in an upper deck gap below a tall field-facing video board."""
    def at(d, r):
        return r * cos(radians(d)) * sx, r * sin(radians(d)) * sy
    ring = [at(37.6, 98), at(35.8, 113), at(47.6, 113), at(45.2, 96)]
    if sx * sy < 0:
        ring.reverse()
    m.prism(ring, 13.5, 29.5, CONCRETE, "c9c6bd")
    # The terrace continues through the gap to meet both neighboring decks.
    floor = [at(31, 104), at(31, 114), at(51, 111), at(51, 96), at(44, 97), at(38.2, 101.5)]
    if sx * sy < 0:
        floor.reverse()
    m.cap(floor, TERRACE + .06, "bdb9ae")
    p, q = at(38.3, 97.4), at(44.6, 95.6)
    if sx * sy < 0:
        p, q = q, p
    inward(m, p, q, 18.2, 24.0, glass("38414e"))
    inward(m, p, q, 25.0, 28.3, glass("38414e"))
    # Published board size, 33 by 44 feet, on an estimated seat above the suites.
    c = at(41.6, 105)
    facing = atan2(-c[1], -c[0])
    w = m.wall(*[(c[0] - s * 5.35 * sin(facing), c[1] + s * 5.35 * cos(facing)) for s in (-1, 1)])
    z, h = 31.2, 14.1
    a, b = w.pt(0, z), w.pt(w.length, z)
    e, f = w.pt(w.length, z + h), w.pt(0, z + h)
    a2, b2 = w.pt(-.8, 29.4, -8.2), w.pt(w.length + .8, 29.4, -8.2)
    e2, f2 = w.pt(w.length, z + h, -1.7), w.pt(0, z + h, -1.7)
    a0, b0 = w.pt(0, 29.4), w.pt(w.length, 29.4)
    grey = metal("9aa1a8")
    m.quad(a0, b0, e, f, DARK)
    w.panel(w.length / 2, z + .35, 10.06, 13.41, display("5f4f9e"), .12)
    m.quad(b0, b2, e2, e, grey)
    m.quad(a2, a0, f, f2, grey)
    m.quad(b2, a2, f2, e2, grey)
    m.quad(f, e, e2, f2, grey)


def tower(m, x, y, w, d, top, angle=0):
    """A banded brick stair tower with an open lantern-like top room."""
    m.box(x, y, -1, w, d, top - 5.2, BRICK, angle, bottom=False)
    if m.detail:
        m.box(x, y, top - 6.2, w + .5, d + .5, .7, PALE, angle)
    m.box(x, y, top - 5.5, w - .3, d - .3, 4.3, BRICK, angle, top=False, bottom=False)
    m.box(x, y, top - 1.2, w + .5, d + .5, 1.2, PALE, angle)
    for i, face in enumerate(m.walls(rectangle(x, y, w, d, angle))):
        face.panel(face.length / 2, top - 5.1, face.length * .42, 3.3, glass("4c5766"), .1)
        if m.detail:
            for z in (12.1, 16.6, 21.1, 25.6, 30.1):
                if z < top - 7:
                    face.panel(face.length / 2, z, face.length, .5, PALE, .1)


def outer_wall(m):
    """Arched brick base, glazed or screened concourse levels and a terrace."""
    hole = [polar(UPPER, d, 9) for d in range(0, 360, 10)]
    m.sides(WALL, -2, WALL, TERRACE, BRICK)
    m.cap(WALL, TERRACE, "bdb9ae", [hole[::-1]])
    for index, w in enumerate(m.walls(WALL)):
        middle = along(w.a, w.b, .5)
        x, y = middle
        glazed = abs(x) < 42
        ramps = y > 72 and abs(x) > 60
        rail = PALE if glazed else DARK
        w.panel(w.length / 2, TERRACE, w.length, 1.2, rail, 0)
        inward(m, w.a, w.b, TERRACE, TERRACE + 1.2, rail)
        w.panel(w.length / 2, 11.0, w.length, .75, PALE, .12)
        if m.detail or glazed:
            w.panel(w.length / 2, 24.7, w.length, .95, PALE, .12)
        bays = max(1, round(w.length / 8.8))
        step = w.length / bays
        for j in range(bays):
            s = (j + .5) * step
            # Gate openings meet a street that stands three to five metres above the field.
            if m.detail:
                w.arch(s, 2.6, step * .74, 7.7, glass("373638"), .1, 5)
            if not m.detail and j:
                w.panel(j * step, 2.6, step * .16, 21.7, STEEL if glazed else BRICK, .13)
            tone = glass("546b78") if glazed else metal("767c82") if ramps else glass("4d555d")
            if m.detail:
                w.panel(s, 12.2, step * .84, 12.1, tone, .1)
            elif j == 0:
                w.panel(w.length / 2, 2.6, w.length - step * .2, 7.2, glass("373638"), .1)
                w.panel(w.length / 2, 12.2, w.length - step * .16, 12.1, tone, .1)
            for level in range(3):
                z = 12.2 + level * 4.05
                if level and m.detail:
                    w.panel(s, z - .22, step * .84, .5, PALE if not glazed else STEEL, .2)
                if (index * 7 + j * 5 + level * 3) % 8 < 2:
                    w.panel(s + step * .2 * (1 if (j + level) % 2 else -1), z + .7,
                            step * .3, 2.7, window("a68e6b"), .16)
            if m.detail:
                for k in (-1, 1):
                    w.panel(s + k * step * .14, 12.2, .2, 12.1, STEEL, .24)
                w.box(j * step, -1, 1.15, .9, 27, STEEL if glazed else BRICK, .3)
                if (j + index) % 2 == 0:
                    w.panel(s, 3.8, step * .3, 2.2, window("a88a60"), .16)
    # Surveyed roof blocks and stair towers around the outer wall.
    for s in (-1, 1):
        north = [(44.5, 103), (63.5, 101), (63.5, 108.3), (44.5, 112.3)]
        south = [(88, -97.6), (95.4, -97.6), (106.8, -88.8), (101, -80), (96, -80), (88, -89.5)]
        for plan in (north, south):
            ring = [(x * s, y) for x, y in plan][::s]
            m.prism(ring, -2, 33.7, BRICK, metal("aeb2b3"))
            for w in m.walls(ring):
                if w.length < 5:
                    continue
                w.panel(w.length / 2, 32.6, w.length, 1.1, PALE, .1)
                if m.detail:
                    for z in (11, 15.5, 20, 24.5, 29):
                        w.panel(w.length / 2, z, w.length, .5, PALE, .1)
                n = max(1, round(w.length / 9.5))
                for j in range(n):
                    at = (j + .5) * w.length / n
                    w.panel(at, 12.1, 3.5, 16.4, glass("4a4c50"), .16)
                    for level in (0, 2, 3):
                        if (j + level + (s > 0)) % 2 == 0:
                            w.panel(at, 12.6 + level * 4.1, 2.8, 2.1, window("b79868"), .22)
                    if m.detail:
                        for level in range(1, 4):
                            w.panel(at, 12.1 + level * 4.1, 3.5, .45, PALE, .26)
        tower(m, s * 39, 111, 10.4, 8.4, 39.6)
        tower(m, s * 46.3, -109.4, 8.4, 8.4, 39.6)
    tower(m, 116.3, 67.6, 10.6, 11.2, 39.6, .32)
    tower(m, 107.4, -82.6, 9.6, 10.6, 39.6, -.5)


def light_bank(m, path, base, rim, top, facing):
    """A shallow truss of field lights on arms from the upper rim."""
    white = metal("cbd0d2")
    n = len(path) - 1
    for i, (a, b) in enumerate(zip(path, path[1:])):
        mid = along(a, b, .5)
        length = hypot(b[0] - a[0], b[1] - a[1])
        angle = atan2(b[1] - a[1], b[0] - a[0])
        if m.detail:
            for z in (top - 2.3, top - .16):
                for off in (-1.1, 1.1):
                    shift = (-sin(angle) * off, cos(angle) * off)
                    m.beam((a[0] + shift[0], a[1] + shift[1], z), (b[0] + shift[0], b[1] + shift[1], z),
                           .16, white, 4)
            for k in range(3):
                p, q = along(a, b, k / 3), along(a, b, (k + 1) / 3)
                m.beam((*p, top - 2.2), (*q, top - .2), .1, white, 3)
        else:
            m.box(*mid, top - 2.3, length, 1.7, 2.3, white, angle, bottom=False)
        w = m.wall(a, b) if facing > 0 else m.wall(b, a)
        for k in range(3):
            s = length * (k + .5) / 3
            if m.detail:
                w.box(s, top - 2.0, length * .24, .5, 1.45, DARK, 1.25)
            w.panel(s, top - 1.85, length * .2, 1.15, lit("fff4d8"), 1.54)
        m.light(*w.xy(length / 2, 2), top - 1.2, 15, "fff1d2", True)
    for i in range(n + 1):
        t = path[i] if 0 < i < n else along(path[i], path[1 if i == 0 else n - 1], .12)
        r = base(t)
        sides = 4 if m.detail else 3
        m.beam((*r, rim - 1.5), (*r, top - .5), .52, STEEL, sides, .38)
        if m.detail:
            m.beam((*r, top - .45), (*t, top - .45), .34, STEEL, sides)
        else:
            m.wire((*r, top - .45), (*t, top - .45), .34, STEEL)


def roofline(m):
    """Light banks, rim cabins, masts and the blank panels on both long sides."""
    def side_rim(p):
        d = atan2(p[1], p[0]) * 180 / pi
        return along((0, 0), polar(SIDE_RIM, d), .985)

    def end_rim(p):
        d = atan2(p[1], p[0]) * 180 / pi
        return along((0, 0), polar(END_RIM, d), .985)
    for s in (-1, 1):
        for t in (-1, 1):
            path = [(s * x, t * y) for x, y in ((16, 101.8), (32.5, 100.8), (49, 98.8), (65, 95.8))]
            light_bank(m, path, side_rim, 47.3, 56.1, s * t)
            path = [(s * x, t * y) for x, y in ((111.8, 23.5), (109.3, 34), (106.8, 44.5), (104.5, 54.5))]
            light_bank(m, path, end_rim, 39.2, 47.9, -s * t)
        m.box(s * 118.5, 0, 38.0, 4.2, 9.5, 4.0, "c4c5c3", bottom=True)
        # The colour field is retained without the lettering on the real sign.
        w = m.wall((s * 20, s * 112.9), (-s * 20, s * 112.9))
        w.box(w.length / 2, 42.2, 40, .7, 5.3, metal("285f50"))
        if m.detail:
            w.panel(w.length / 2, 42.55, 39.2, 4.6, "2f705d", .42)
        for x in (-9, 9):
            m.beam((x, s * 111.2, 47), (x, s * 111.2, 56.2), .17, PALE, 5 if m.detail else 3, .08)
    m.box(0, -105.4, 44.0, 9, 4.6, 6.0, "c4c5c3", bottom=True)
    # End boards, 200 by 36 feet as published.
    for s in (-1, 1):
        w = m.wall((s * 92.9, s * 30.5), (s * 92.9, -s * 30.5))
        w.box(w.length / 2, 13.2, 61.6, .9, 11.5, DARK, -.5)
        w.panel(w.length / 2, 13.5, 60.96, 10.97, display("5c4b9b"), .12)


def build(m):
    gridiron(m)
    bowl(m)
    outer_wall(m)
    for sx in (-1, 1):
        for sy in (-1, 1):
            corner(m, sx, sy)
    roofline(m)
    for x, y in ((-38, 0), (0, 0), (38, 0)):
        m.light(x, y, 9, 40, "f3efdc")
