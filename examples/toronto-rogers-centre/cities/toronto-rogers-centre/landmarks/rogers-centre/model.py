"""Rogers Centre, roof closed. Local -Y faces Bremner Boulevard, +Y the rail corridor.

Plan positions come from the City of Toronto massing record. Heights are
rounded estimates below the published 86 m roof peak. See source.json.
"""
from math import asin, cos, degrees, radians, sin, sqrt

from art import glass, metal, warm



def outline(grow=0):
    """Ground plan, counterclockwise, with the south entrance canopies.

    The walls follow the survey. Canopy and shopfront depths are estimates.
    """
    r = 113 + grow
    out = [(r * cos(radians(t)), r * sin(radians(t))) for t in range(228, 256, 5)]
    west = [(-109.1 - grow, -8 + grow), (-115 - grow, -8 + grow), (-115 - grow, -66 - grow),
            (-101 - grow / 2, -66 - grow), (-88 - grow / 2, -83 - grow), (-81 - grow, -79.5 - grow)] + out
    shop = [(-23 - grow, -110.4 - grow), (-23 - grow, -115 - grow)]
    south = west + shop
    north = [(109.1 + grow, 106 + grow), (35.4, 103.6 + grow), (22.2, 106.8 + grow), (8, 108.7 + grow)]
    return south + [(-x, y) for x, y in south[::-1]] + north + [(-x, y) for x, y in north[::-1]]


PLACE = dict(
    name="Rogers Centre",
    at=[-79.3891447, 43.6415887],
    angle=16.93,
    group="attraction",
    view=[0, -4, 30, 16.95, 60, 12],
    detail=52,
    replace=[outline()],
    lot=dict(surface="plaza", ground=outline(1.2)),
)

CONCRETE = "bcb5a8"
PALE = "cbc5b9"
SHADE = "9c968b"
DARK = "3b4147"
DECK = "a39c91"
MEMBRANE = ("f1f3f4", "e6eaed")
PANE = glass("45687c")
HOTEL = glass("5b7c90")
LAMP = warm("c9ae80")
PEAK = 86.0

R_OUT = 105.9   # drum wall, survey
R_ROOF = 97.0   # south dome springing, just inside the 99.7 m survey track
WALL = 109.1    # outer face of the two rail walls, survey
INNER = 101.0
Y0, Y1 = -59.9, 106.0


def polar(r, a):
    return r * cos(radians(a)), r * sin(radians(a))


def arc(r, a, b, n):
    return [polar(r, a + (b - a) * i / n) for i in range(n + 1)]


def sector(m, r0, r1, a, b, n, z, top, tint, cap=None):
    m.prism(arc(r1, a, b, n) + arc(r0, a, b, n)[::-1], z, top, tint, cap)


def bow(x, half, base, crown):
    """Circular arch through (+-half, base) with its top at crown."""
    s = crown - base
    r = (half * half + s * s) / (2 * s)
    return crown - r + sqrt(r * r - x * x)


def vault(m, half, base, rows):
    """A barrel panel. `rows` lists (y, ridge height) from south to north."""
    n = 24 if m.detail else 14
    xs = [half * (2 * i / n - 1) for i in range(n + 1)]
    for j, ((y, a), (v, b)) in enumerate(zip(rows, rows[1:])):
        for i, (p, q) in enumerate(zip(xs, xs[1:])):
            m.quad((p, y, bow(p, half, base, a)), (q, y, bow(q, half, base, a)),
                   (q, v, bow(q, half, base, b)), (p, v, bow(p, half, base, b)), MEMBRANE[(i // 2) % 2])
        for x, s in ((half, 1), (-half, -1)):
            ends = [(x, y, base - 3), (x, v, base - 3), (x, v, base), (x, y, base)]
            m.quad(*ends[::s], PALE)
    return xs


def rim(m, xs, half, base, y, crown, lip, drop, floor, south=True):
    """The curved leading edge, then the shadowed gap beneath it."""
    out = y - lip if south else y + lip
    for p, q in zip(xs, xs[1:]):
        a, b = bow(p, half, base, crown), bow(q, half, base, crown)
        la, lb = max(a - 3, base - 1), max(b - 3, base - 1)
        ua, ub = max(a - drop, base - 1.5), max(b - drop, base - 1.5)
        bands = [((p, y, a), (q, y, b), (p, out, la), (q, out, lb), MEMBRANE[0]),
                 ((p, out, la), (q, out, lb), (p, out, ua), (q, out, ub), "dde2e6"),
                 ((p, out, ua), (q, out, ub), (p, y, floor), (q, y, floor), "aab2b9")]
        for ta, tb, ba, bb, tint in bands:
            m.quad(*((ba, bb, tb, ta) if south else (bb, ba, ta, tb)), tint)


def quarter(m, r, base, crown, cut, side):
    """One end dome, clipped on the straight line where it slides under a vault."""
    n, rings = (28, 6) if m.detail else (16, 4)
    a = degrees(asin(cut / r))
    first, last = (a, 180 - a) if side > 0 else (180 + a, 360 - a)
    sag = crown - base
    sphere = (r * r + sag * sag) / (2 * sag)

    def point(i, j):
        t = first + (last - first) * i / n
        inside = cut / abs(sin(radians(t)))
        d = r + (inside - r) * j / rings
        return (*polar(d, t), crown - sphere + sqrt(sphere * sphere - d * d))

    for i in range(n):
        for j in range(rings):
            v = [point(i, j), point(i + 1, j), point(i + 1, j + 1), point(i, j + 1)]
            m.quad(*v, MEMBRANE[i % 2])
    sector(m, r - 2, r + .4, first, last, n, base - 4, base, PALE, metal("c8ced2"))


def roof(m):
    # Panels 1 and 4 are the end domes, 2 and 3 the sliding vaults.
    quarter(m, R_ROOF, 42, 82, 56, -1)
    quarter(m, 94, 32, 66, 44, 1)
    top = [(-56, PEAK), (-32, PEAK - .5), (-14, PEAK - 1.7), (-2, PEAK - 3)]
    xs = vault(m, 104, 42.5, top)
    rim(m, xs, 104, 42.5, -56, PEAK, 3.6, 10, 42)
    low = [(-2, 76), (16, 73.4), (32, 69), (46, 62.5)]
    vault(m, 102, 39.5, low)
    # Closed north ends of both vaults.
    for half, base, y, crown, floor in ((104, 42.5, -2, PEAK - 3, 39), (102, 39.5, 46, 62.5, 32)):
        rim(m, xs if half == 104 else [x * 102 / 104 for x in xs], half, base, y, crown, 1.2, 6, floor, False)
    # Drive housings on the crown of each joint.
    for y, z in ((-2, PEAK - 3.2), (46, 62.3)):
        m.box(0, y - .8, z, 2.2, 3.4, 1, "b7bdc1")


def lit_bay(*key):
    n = 17
    for k in key:
        n = (n ^ (k + 11)) * 16777619 & 0xffffffff
        n ^= n >> 13
    return n % 8 == 0


def bay(m, wall, s, z, w, h, cols, rows, key, tint=PANE):
    """One dark opening, a few occupied panes and close-up mullions."""
    wall.panel(s, z, w, h, tint, .09)
    cw, rh = w / cols, h / rows
    for c in range(cols):
        for r in range(rows):
            if lit_bay(key, c, r):
                wall.panel(s - w / 2 + (c + .5) * cw, z + r * rh + rh * .16, cw * .8, rh * .66, LAMP, .16)
    if m.detail:
        for r in range(1, rows):
            wall.panel(s, z + r * rh - .12, w, .24, "aeb9bd", .2)
        for c in range(1, cols):
            wall.panel(s - w / 2 + c * cw, z, .2, h, "aeb9bd", .22)


def drum(m):
    """South half: the banded concrete wall facing Bremner Boulevard."""
    lo, hi, n = 214, 326, 28
    sector(m, 90, R_OUT, lo, hi, n, 0, 33, CONCRETE, DECK)
    sector(m, 92, 101.4, lo, hi, n, 33, 38.5, PALE, DECK)
    # Corner wedges between the drum and the rail walls.
    for s in (-1, 1):
        ring = [(s * 100, -59.9), (s * 98.4, -59.9), (s * 85.8, -76.5), (s * 81.8, -72.9), (s * 74, -58), (s * 100, -52)]
        m.prism(ring if s < 0 else ring[::-1], 0, 33.6, CONCRETE, DECK)
        a, b = (-98.4, -59.9), (-85.8, -76.5)
        wall = m.wall(a, b) if s < 0 else m.wall((85.8, -76.5), (98.4, -59.9))
        for i in range(5):
            wall.panel(wall.length / 2, 8 + i * 3.1, 9, 1.1, PANE, .09)
        wall.panel(wall.length / 2, .3, 16, 4.4, PANE, .09)
    points = arc(R_OUT, lo, hi, n)
    for i, wall in enumerate(m.walls(points + [polar(80, 270)])[:n]):
        k = i if i < n / 2 else n - 1 - i   # mirrored bay number from the corner
        if k < 2:
            continue
        mid = wall.length / 2
        if k in (4, 5, 6, 12, 13):          # tall triple bays over the gates
            bay(m, wall, mid, 7, wall.length - 1.3, 16.5, 4, 5, i)
        elif k in (3, 7, 11):               # stacked slot windows
            for r in range(4):
                wall.panel(mid, 9 + r * 3.4, wall.length - 2, 1.15, PANE, .09)
        if k % 3 == 1:                      # plant louvres below the parapet
            wall.panel(mid, 27.4, 5, 2.1, SHADE, .09)
        for z in (25.2, 31.2):
            wall.panel(mid, z, wall.length, .32, SHADE, .07)
        if m.detail:
            for z in (3.4, 5.8, 28.4) + (() if k in (4, 5, 6, 12, 13) else (12.4, 18.6)):
                wall.panel(mid, z, wall.length, .16, SHADE, .07)
            if k in (4, 5, 6, 7, 12, 13) or i == 14:
                wall.box(0, 5.6, 1.1, 1.3, 20, PALE, .3)
    # Street level: glazing behind the projecting concourse and its canopy.
    ends = arc(108.6, 235, 305, 18)
    m.prism(ends + arc(104, 235, 305, 18)[::-1], 0, 5.6, PALE, "8aa0a2")
    for i, wall in enumerate(m.walls(ends + [polar(80, 270)])[:18]):
        wall.panel(wall.length / 2, .3, wall.length - 1.2, 4, PANE, .07)
        if i % 4 == 1:
            wall.panel(wall.length / 2, .5, 3, 3, LAMP, .13)
    # Blank red fascia over the central shopfront.
    m.box(0, -109, 0, 46, 12, 8.4, PALE, top=DECK, bottom=False)
    front = m.wall((-23, -115), (23, -115))
    front.box(23, 5, 46.4, .7, 2.8, "b8322c", .2)
    front.panel(23, .3, 44, 4.2, PANE, .08)
    for x in (6, 19, 34):
        front.panel(x, .5, 3.4, 3.4, LAMP, .14)
    # Glass entrance canopies on slim posts, wrapping both south corners.
    teal = "8aa0a2"
    for s in (-1, 1):
        sector(m, R_OUT, 113, *((228, 258) if s < 0 else (282, 312)), 8, 4.9, 5.4, teal)
        for ring in ([(-115, -66), (-109.1, -59.9), (-109.1, -8), (-115, -8)],
                     [(-115, -66), (-101, -66), (-98.4, -59.9), (-109.1, -59.9)],
                     [(-101, -66), (-88, -83), (-85.8, -76.5), (-98.4, -59.9)],
                     [(-88, -83), (-81, -79.5), (-75.6, -84), (-70.9, -78.7), (-81.8, -72.9), (-85.8, -76.5)]):
            flip = [(s * abs(x), y) for x, y in ring]
            area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(flip, flip[1:] + flip[:1]))
            m.prism(flip if area > 0 else flip[::-1], 4.9, 5.4, teal)
        posts = [(s * 114.6, y) for y in (-9, -23, -37, -51, -65)] + [(s * 88, -82)]
        posts += [polar(112.6, 270 + s * d) for d in (13, 20, 27, 34, 41)]
        for x, y in posts:
            m.box(x, y, 0, .45, .45, 4.9, PALE, top=False, bottom=False)
    for a, b in ((250, 262), (278, 290)):
        for wall in m.walls(arc(R_OUT + .5, a, b, 3) + [polar(80, 270)])[:3]:
            wall.panel(wall.length / 2, 28.3, wall.length, 2.6, "d6d0c5", .1)
    # Gutter plant and parapet floodlights.
    for i in range(16):
        x, y = polar(103.6, 226 + i * 5.9)
        m.box(x, y, 33, 2 if i % 3 else 3.2, 1.7, 1.5, "a9775c" if i % 3 == 0 else "8d9294", radians(i * 5.9 - 44))
    m.column(-88, -68, 33.6, .35, 2, "d9dbda", 6)
    m.lathe(-88, -68, [(.2, 35.4), (1.7, 36), (2.2, 37)], "e8eaea", 10)


def side(m, s):
    """A rail wall: five storeys of concrete frame under the roof tracks."""
    mid = s * (WALL + INNER) / 2
    m.box(mid, (Y0 + 97) / 2, 0, WALL - INNER, 97 - Y0, 41, CONCRETE, top=DECK, bottom=False)
    for off in (-2.1, 2.1):
        m.box(mid + off, (Y0 + 104) / 2, 41, .7, 104 - Y0, .8, metal("5a6065"), bottom=False)
    wall = m.wall((WALL, Y0), (WALL, 97)) if s > 0 else m.wall((-WALL, 97), (-WALL, Y0))
    at = (lambda y: y - Y0) if s > 0 else (lambda y: 97 - y)
    length = 97 - Y0
    for i in range(14):                      # parapet lamps
        m.box(s * WALL, Y0 + 4 + i * 12, 41, .5, .7, 1.1, "5a6065", bottom=False)
    for i in range(5):                       # stair slots in the south pylon
        wall.panel(at(-53.5), 8 + i * 3.4, 5.5, 1.1, PANE, .09)
    # South half: three tall gate bays and an open gallery.
    for i in range(6):
        y = -42 + i * 11
        bay(m, wall, at(y), 7, 9.4, 13.5, 4, 4, i + 40 * (s + 2))
        wall.panel(at(y), 24.2, 9.4, 2.2, SHADE, .09)
        if i != 2:
            wall.panel(at(y), 32.4, 9.4, 3.8, DARK, .09)
    # Solid stair bay, then the frame with rows of office windows.
    for i in range(6):
        y = 36 + i * 10.4
        for r, z in enumerate((9, 16, 23)):
            bay(m, wall, at(y), z, 8.9, 4, 3, 2, i * 5 + r + 60 * (s + 2))
        wall.panel(at(y), 30.4, 8.9, 5.6, DARK, .09)
        if m.detail:
            wall.panel(at(y), 32.8, 8.9, .8, CONCRETE, .16)
    # Entrance strip, long glass canopy and blank name panel.
    wall.panel(at(18), .3, 148, 4.6, PANE, .09)
    for i in range(9):
        wall.panel(at(-46 + i * 16), .6, 3.6, 3.4, LAMP, .16)
    wall.panel(at(18), 37.4, 34, 2.4, "d6d0c5", .12)
    for z in (6, 22.4, 29.4, 36.9):
        wall.panel(length / 2, z, length, .4, PALE, .2)
    if m.detail:
        for i in range(7):
            wall.box(at(-47.5 + i * 11), 0, 1.3, 1, 37, PALE, .3)
            wall.box(at(30.8 + i * 10.4), 0, 1.3, 1, 37, PALE, .3)
        for z in (3, 14, 27, 39):
            wall.panel(length / 2, z, length, .14, SHADE, .07)
    # Tapered north pylon. The public art stays out, its ledges stay blank.
    prof = [(WALL, 0), (WALL, 41), (102.6, 41), (93, 23), (89, 0)]
    front = [(s * x, 97, z) for x, z in prof]
    back = [(s * x, Y1, z) for x, z in prof]
    for a, b, c, d in zip(front, front[1:] + front[:1], back[1:] + back[:1], back):
        m.quad(*((a, b, c, d) if s > 0 else (d, c, b, a)), CONCRETE)
    for face, turn in ((back, s > 0), (front, s < 0)):
        for i in (1, 2, 3):
            t = (face[0], face[i], face[i + 1])
            m.tri(*(t[::-1] if turn else t), CONCRETE)
    # Both end faces are drawn one way for +X, mirrored for -X.
    end = m.wall((s * WALL, Y1), (s * 95, Y1)) if s > 0 else m.wall((-95, Y1), (-WALL, Y1))
    e = (lambda d: d) if s > 0 else (lambda d: end.length - d)
    end.panel(e(7), 9, 11.4, 9, PANE, .09)
    end.panel(e(6.2), 21, 10.4, 10, SHADE, .09)
    for z in (20.4, 25.4):
        end.box(e(6.4), z, 11, 1.6, 1.4, PALE, .7)
    outer = m.wall((WALL, 97), (WALL, Y1)) if s > 0 else m.wall((-WALL, Y1), (-WALL, 97))
    for r, z in enumerate((9, 16, 23)):
        bay(m, outer, 4.2, z, 6.4, 4, 2, 2, 90 + r * 3 + s)


# Hotel and offices around the north arc: start angle, end angle, upper floors.
FLOOR, BASE = 3.4, 7.0
WINGS = [(24, 57, 8), (57, 68, 9), (68, 109, 12), (109, 124, 9), (124, 156, 8)]
LOW, STEP, TALL = (BASE + FLOOR * n for n in (8, 9, 12))


def hotel(m):
    for w, (a, b, floors) in enumerate(WINGS):
        top = BASE + FLOOR * floors
        n = max(2, round((b - a) / 5.2))
        sector(m, 96, R_OUT, a, b, n, 0, top, HOTEL, DECK)
        for i, wall in enumerate(m.walls(arc(R_OUT, a, b, n) + [polar(80, (a + b) / 2)])[:n]):
            cw = wall.length / 3
            wall.panel(wall.length / 2, top - 1.2, wall.length, 1.2, PALE, .13)
            wall.panel(wall.length / 2, 0, wall.length, 6, CONCRETE, .13)
            for f in range(floors):
                z = BASE + f * FLOOR
                if m.detail:
                    wall.panel(wall.length / 2, z - .5, wall.length, .5, "8fa9b8", .08)
                for c in range(3):
                    if lit_bay(w, i, f, c):
                        wall.panel((c + .5) * cw, z + .3, cw * .62, 1.8, LAMP, .1)
            if m.detail:
                for c in range(3):
                    wall.panel(c * cw + .1, 6, .2, top - 7.2, "8fa9b8", .09)
    # Rooftop plant.
    x, y = polar(101, 86)
    m.box(x, y, TALL, 11, 6, 4, "b9b3a8", radians(-4), top=DECK)
    for a, w, h, z in ((78, 3, 1.8, TALL), (60, 3, 1.6, STEP), (50, 2.4, 1.6, LOW), (118, 7, 2.6, STEP),
                       (138, 3, 1.8, LOW), (133, 2.4, 1.4, LOW), (150, 3, 1.4, LOW)):
        x, y = polar(101, a)
        m.box(x, y, z, w, 2.6, h, "9a9d9c", radians(a - 90))
    # Gutter behind the hotel, below the fixed dome.
    sector(m, 90, 96, 26, 154, 24, 28, 30, SHADE, DECK)
    for s in (-1, 1):
        # Low terraces and stair blocks that square off the plan.
        ring = [(s * INNER, 38), (s * INNER, 103.2), (s * 36, 103.1), (s * 52, 88), (s * 84, 55)]
        m.prism(ring if s > 0 else ring[::-1], 0, 9, CONCRETE, "aaa79f")
        m.box(s * 94, 86, 9, 13.8, 18, 18, CONCRETE, top="8a9ea0", bottom=False)


def build(m):
    drum(m)
    for s in (-1, 1):
        side(m, s)
    hotel(m)
    roof(m)
