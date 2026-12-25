"""Cardozo Hotel, 1300 Ocean Drive, Miami Beach. Henry Hohauser, 1939.

A three-storey U around a courtyard that opens south to 13th Street. The
origin is the middle of the plan and Ocean Drive is on the negative Y side,
so +X runs north along the front. Extents and heights follow the 2024 lidar.
"""
from math import cos, pi, sin, tau

from art import ashlar, glass, leaf, metal, pavers, warm, washed

FRONT, BACK = -19.0, 19.0                 # Ocean Drive and alley walls
SOUTH, NORTH = -13.7, 13.7                # 13th Street and north walls
WING = -10.7                              # south end of the rear wing
COURT0, COURT1, COURTN = -3.0, 6.8, .9    # courtyard walls
PORCH = 2.6                               # depth of the recessed porch
SOLID = 6.7                               # where the porch stops on the front

PLACE = dict(
    name="Cardozo Hotel",
    at=[-80.13022342, 25.78415774],
    angle=82,
    group="attraction",
    view=[-1, -5, 5, 20.1, 58, -48],
    detail=60,
    replace=[[[-13.7, -19], [13.7, -19], [13.7, 19], [-10.7, 19],
              [-10.7, 6.8], [.9, 6.8], [.9, -3], [-13.7, -3]]],
    lot=dict(ground=[-15.1, -20.4, 14.6, 20.1], surface="plaza"),
)

WALL = "f3f0e8"
TRIM = "fbf9f3"
SHADE = "d9d4c9"
BAND = "e4ddd1"
CORAL = ashlar("c2a195")
CORAL_DARK = "a98579"
DISC = "e9d694"
DISC_LOW = "d3bd77"
PANE = glass("3b4c59")
LAMP = warm("3b4c59")                     # the same glass by day, lit at night
AWNING = "ea7434"
VALANCE = "f3a070"
DECK = "d3c9b7"
STEEL = metal("b3b6b4")
RAIL = metal("d8dad8")

BASE, ROOF, TOP, BLOCK, PEAK = 4.05, 11.35, 12.4, 12.58, 12.85
EYEBROWS = (4.05, 6.95, 10.05)            # upper faces
SILLS = (5.32, 8.42)                      # second and third floor windows
HIGH = 1.45

PLAN = [(SOUTH, FRONT, 2.6), (NORTH, FRONT, 2.4), (NORTH, BACK, 0), (WING, BACK, 2.0),
        (WING, COURT1, 1.7), (COURTN, COURT1, 0), (COURTN, COURT0, 0), (SOUTH, COURT0, 2.2)]
SE, NE, SW, REAR_W, REAR_E = 0, 1, 7, 3, 4


def side(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = abs(dx) + abs(dy)
    return dx / d, dy / d


def corner(i, out, n):
    """Points round one corner of the plan, pushed out from the wall."""
    x, y, r = PLAN[i]
    u = side(PLAN[i - 1], PLAN[i])
    v = side(PLAN[i], PLAN[(i + 1) % len(PLAN)])
    x, y = x + out * (u[1] + v[1]), y - out * (u[0] + v[0])
    if not r:
        return [(x, y)]
    r += out
    cx, cy = x - r * u[0] + r * v[0], y - r * u[1] + r * v[1]
    p = []
    for k in range(n + 1):
        a = pi / 2 * k / n
        p.append((cx + r * (u[1] * cos(a) + u[0] * sin(a)), cy + r * (-u[0] * cos(a) + u[1] * sin(a))))
    return p


def outline(out, n):
    return [p for i in range(len(PLAN)) for p in corner(i, out, n)]


def sweep(i, before, after, out, n):
    """A corner with a straight run before and after it."""
    u = side(PLAN[i - 1], PLAN[i])
    v = side(PLAN[i], PLAN[(i + 1) % len(PLAN)])
    p = corner(i, out, n)
    a, b = p[0], p[-1]
    return ([(a[0] - u[0] * before, a[1] - u[1] * before)] + p + [(b[0] + v[0] * after, b[1] + v[1] * after)])


def ribbon(m, path, z, h, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, z + h), (*a, z + h), tint)


def shelf(m, inner, outer, top, h, tint=TRIM):
    """A thin concrete eyebrow between two parallel paths."""
    z = top - h
    for a, b, c, d in zip(inner, inner[1:], outer[1:], outer):
        m.quad((*d, top), (*c, top), (*b, top), (*a, top), tint)
        m.quad((*a, z), (*b, z), (*c, z), (*d, z), SHADE)
    ribbon(m, outer, z, h, tint)
    for a, b in ((inner[0], outer[0]), (outer[-1], inner[-1])):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def lites(m, w, s, z, width, h, n, lit=False, out=.0):
    """Casements in a white frame. Muntins cross the whole opening."""
    w.panel(s, z, width, h, TRIM, out + .035)
    t = .09
    one = (width - t) / n
    if m.detail:
        for i in range(n):
            w.panel(s - width / 2 + t / 2 + one * (i + .5), z + t, one - t, h - 2 * t, LAMP if lit else PANE, out + .06)
        for k in range(1, 5):
            w.panel(s, z + t + (h - 2 * t) * k / 5 - .02, width - t, .04, TRIM, out + .08)
    else:
        w.panel(s, z + t, width - 2 * t, h - 2 * t, LAMP if lit else PANE, out + .07)


def bow(m, i, z, lit=()):
    """The ribbon window that follows a rounded corner."""
    n = 8 if m.detail else 4
    ribbon(m, corner(i, .035, n), z, HIGH, TRIM)
    path = corner(i, .07, n)
    for k, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        half = k * 8 // n // 4
        tint = LAMP if half in lit else PANE
        w.panel(w.length / 2, z + .09, w.length - .13, HIGH - .18, tint, 0)
        if m.detail:
            for q in range(1, 5):
                w.panel(w.length / 2, z + .09 + (HIGH - .18) * q / 5 - .02, w.length - .1, .04, TRIM, .02)


def flutes(m, path_at, z):
    """A pale sill course under a run of windows, with two scored lines."""
    ribbon(m, path_at(.05), z, .38, BAND)
    if m.detail:
        for k in (1, 2):
            ribbon(m, path_at(.07), z + k * .127 - .02, .04, "cfc6b8")


def disc(m, w, s, z, out):
    n = 20 if m.detail else 10
    for r, d, tint in ((.66, .05, DISC), (.44, .1, DISC_LOW), (.3, .15, DISC), (.13, .2, DISC_LOW)):
        if not m.detail and r in (.3, .13):
            continue
        hub = w.pt(s, z, out + d)
        ring = [w.pt(s + r * cos(tau * k / n), z + r * sin(tau * k / n), out + d) for k in range(n)]
        for k in range(n):
            m.tri(hub, ring[k], ring[(k + 1) % n], tint)


def shell(m):
    n = 8 if m.detail else 4
    ring = outline(0, n)
    inner = outline(-.28, n)
    m.sides(ring, BASE - .2, ring, TOP, WALL)
    m.cap(inner, ROOF, DECK)
    for (a, b), (c, d) in zip(zip(ring, ring[1:] + ring[:1]), zip(inner, inner[1:] + inner[:1])):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), TRIM)
        m.quad((*d, ROOF), (*c, ROOF), (*c, TOP), (*d, TOP), SHADE)
    # Shallow parapet moulding, the line above the third-floor eyebrows.
    if m.detail:
        ribbon(m, sweep(SE, 0, 5.1, .04, n), 12.2, .07, BAND)
        ribbon(m, sweep(NE, 5.4, 0, .04, n), 12.2, .07, BAND)


def eyebrows(m):
    n = 8 if m.detail else 4
    # (corner, run before, run after) between the raised blocks
    for i, before, after in ((SE, 0, 5.05), (NE, 5.7, .3), (SW, .3, .4)):
        for top in EYEBROWS[1:]:
            shelf(m, sweep(i, before, after, 0, n), sweep(i, before, after, .7, n), top, .16)
        for z in SILLS:
            flutes(m, lambda out: sweep(i, before, after, out, n), z - .55)
    # One continuous slab over the ground floor of the front block.
    def rim(out):
        return corner(SW, out, n) + corner(SE, out, n) + corner(NE, out, n)
    shelf(m, rim(0), rim(1.0), EYEBROWS[0], .2)
    # Courtyard and rear wing, with slabs at all three floors.
    for k, top in enumerate(EYEBROWS):
        def rear(out):
            return corner(REAR_W, out, n) + corner(REAR_E, out, n) + corner(5, out, n) + corner(6, out, n) + [(SOUTH + 2.6, COURT0 + out)]
        shelf(m, rear(0), rear(.8), top, .16)
    # Separate hoods over the alley windows.
    w = m.wall((NORTH, BACK), (WING, BACK))
    for a, b in ALLEY:
        for top in EYEBROWS:
            w.box(NORTH - (a + b) / 2, top - .14, b - a, .7, .14, TRIM, .35)


ALLEY = [(-7.4, -4.1), (-3.0, .6), (1.2, 4.2), (6.5, 9.6), (11.5, 13.6)]


def front(m):
    """The raised centre of the Ocean Drive elevation."""
    a, b, mid, out = -6.0, 5.6, -.2, .22
    m.box((a + b) / 2, FRONT + .04, BASE, b - a, 2 * out + .08, BLOCK - BASE, WALL, bottom=False)
    w = m.wall((SOUTH, FRONT), (NORTH, FRONT))
    s = mid - SOUTH
    # A low gable steps forward over the entrance.
    y, half = FRONT - out - .1, 1.55
    p = [(-half, BASE + 1), (half, BASE + 1), (half, 12.66), (.55, PEAK), (-.55, PEAK), (-half, 12.66)]
    face = [w.pt(s + u, z, out + .1) for u, z in p]
    for k in range(1, 5):
        m.tri(face[0], face[k], face[k + 1], WALL)
    rear = [w.pt(s + u, z, -.28) for u, z in p]
    for k in range(1, 6):
        q = (k + 1) % 6
        m.quad(face[k], rear[k], rear[q], face[q], TRIM)
        if k < 5:
            m.tri(rear[0], rear[k + 1], rear[k], SHADE)
    if m.detail:
        for u in (-2.5, 2.5):
            w.panel(s + u, 5.1, .06, 7.4, SHADE, out + .02)
        w.panel(s, 10.6, 2.35, 1.9, TRIM, out + .115)
    # Keystone surround and its base course.
    w.box(s, 5.0, 2.75, .18, 5.05, CORAL, out + .15)
    w.box(s, 4.72, b - a, .14, .32, CORAL, out + .06)
    if m.detail:
        w.panel(s, 6.95, 1.95, 1.3, CORAL_DARK, out + .25)
        w.panel(s, 7.05, 1.8, 1.1, CORAL, out + .265)
        for u in (-1.2, 1.2):
            w.panel(s + u, 5.05, .05, 4.95, CORAL_DARK, out + .25)
    hood(m, w, s, 10.05, 3.1, out, .85, CORAL)
    for f, z in enumerate(SILLS):
        lites(m, w, s, z, 1.8, HIGH, 4, f == 1, out + .24)
        for u in (-1.98, 1.98):
            lites(m, w, s + u, z, .42, HIGH, 1, False, out)
        for u in (-3.95, 3.95):
            lites(m, w, s + u, z, 1.85, HIGH, 4, (f, u > 0) in ((0, True), (1, False)), out)
            hood(m, w, s + u, EYEBROWS[f + 1], 2.5, out, .5, TRIM)
        # Small bath windows to the south, one broad window to the north.
        for u in (-8.15, -6.45):
            lites(m, w, s + u, z + .35, .5, HIGH - .45, 1, f == 0 and u > -7)
        lites(m, w, s + 8.0, z, 1.75, HIGH, 4, f == 1)
        bow(m, SE, z, (0,) if f else (1,))
        bow(m, NE, z, (0,) if not f else ())
        bow(m, SW, z, (1,) if f else ())
    for u in (-3.95, 3.95):
        disc(m, w, s + u, 11.35, out)
    if m.detail:
        for u in (-8.0, 8.4):
            w.panel(s + u, 11.05, .5, .11, "5d5c58", .03)
    # Blank name panel above the porch.
    w.panel(s, 4.2, 5.4, .4, "c6c8c4", out + .03)
    for u, foot, tip in ((-1.98, 10.75, 14.9), (0, 10.7, 17.0), (1.98, 10.75, 14.9)):
        x, y = w.xy(s + u, out + .42)
        for r, z, h in ((.42, foot, .16), (.34, foot - .16, .16), (.24, foot - .3, .14)):
            m.column(x, y, z, r, h, TRIM, 10 if m.detail else 6)
        w.box(s + u, foot - .55, .16, .45, .3, TRIM, out + .15)
        m.beam((x, y, foot + .1), (x, y, tip), .055, RAIL, 6 if m.detail else 4, .035)
        m.dome(x, y, tip, .08, .12, DISC, 6, 2)


def hood(m, w, s, top, width, out, reach, tint):
    """A slab with rounded front corners."""
    n = 4 if m.detail else 1
    h, r = .16, min(reach, .5)
    e = width / 2
    p = [(-e, 0), (-e, reach - r)]
    p += [(-e + r - r * cos(pi / 2 * k / n), reach - r + r * sin(pi / 2 * k / n)) for k in range(1, n + 1)]
    p += [(e - r + r * sin(pi / 2 * k / n), reach - r + r * cos(pi / 2 * k / n)) for k in range(n + 1)]
    p += [(e, 0)]
    m.prism([w.xy(s + u, out + d) for u, d in p], top - h, top, tint, bottom=True)


def south(m):
    """The 13th Street end of the front block."""
    a, b, mid, out = -16.55, -5.35, -11.0, .22
    m.box(SOUTH + .04, (a + b) / 2, BASE, 2 * out + .08, b - a, BLOCK - BASE, WALL, bottom=False)
    w = m.wall((SOUTH, COURT0), (SOUTH, FRONT))
    s = COURT0 - mid
    p = [(-1.9, BASE), (1.9, BASE), (1.9, 12.64), (.7, PEAK - .02), (-.7, PEAK - .02), (-1.9, 12.64)]
    face = [w.pt(s + u, z, out + .1) for u, z in p]
    rear = [w.pt(s + u, z, -.28) for u, z in p]
    for k in range(1, 5):
        m.tri(face[0], face[k], face[k + 1], WALL)
        m.tri(rear[0], rear[k + 1], rear[k], SHADE)
    for k in range(1, 6):
        q = (k + 1) % 6
        m.quad(face[k], rear[k], rear[q], face[q], TRIM)
    w.box(s, 5.0, 3.1, .16, 5.35, CORAL, out + .14)
    w.box(s, 4.72, 7.0, .14, .32, CORAL, out + .08)
    w.box(s, 10.2, 3.2, .24, .16, CORAL_DARK, out + .16)
    for f, z in enumerate(SILLS):
        for u in (-.78, .78):
            lites(m, w, s + u, z, .95, HIGH, 2, f == 0, out + .22)
        for u in (-2.75, 2.75):
            lites(m, w, s + u, z, .95, HIGH, 2, f == 1 and u > 0, out)
    for u in (-4.35, 4.35):
        disc(m, w, s + u, 11.35, out)


def porch(m):
    """Recessed terrace, coral piers and a pierced balustrade."""
    x0, y0, end = SOUTH + PORCH, FRONT + PORCH, -5.6
    floor = .5
    # Terrace floor, soffit, and the walls behind.
    m.quad((SOUTH + .15, FRONT + .15, floor), (SOLID, FRONT + .15, floor), (SOLID, y0, floor), (SOUTH + .15, y0, floor), pavers("cdb1a0"))
    m.quad((SOUTH + .15, y0, floor), (x0, y0, floor), (x0, end, floor), (SOUTH + .15, end, floor), pavers("cdb1a0"))
    soffit = BASE - .2
    m.quad((SOUTH, y0, soffit), (SOLID, y0, soffit), (SOLID, FRONT, soffit), (SOUTH, FRONT, soffit), SHADE)
    m.quad((SOUTH, end, soffit), (x0, end, soffit), (x0, y0, soffit), (SOUTH, y0, soffit), SHADE)
    m.box((SOUTH + SOLID) / 2, FRONT + .15, 0, SOLID - SOUTH - .3, .22, floor, CORAL)
    m.box(SOUTH + .15, (FRONT + end) / 2, 0, .22, end - FRONT - .3, floor, CORAL)
    w = m.wall((x0, y0), (SOLID, y0))
    w.panel(w.length / 2, 0, w.length, soffit, WALL, 0)
    for i, s in enumerate((1.9, 4.9, 7.9, 12.9, 16.0)):
        lites(m, w, s, floor + .2, 1.9, 2.5, 3, i != 1)
    w.panel(w.length - 7.4 + .2, floor, 1.7, 2.8, LAMP, .05)
    v = m.wall((x0, end), (x0, y0))
    v.panel(v.length / 2, 0, v.length, soffit, WALL, 0)
    for i, s in enumerate((2.0, 5.4, 8.8)):
        lites(m, v, s, floor + .2, 1.8, 2.5, 3, i == 1)
    for a, b in (((SOLID, FRONT), (SOLID, y0)), ((SOUTH, end), (x0, end))):
        q = m.wall(b, a)
        q.panel(q.length / 2, 0, q.length, soffit, WALL, 0)
    # Piers. The entrance sits between the two north of centre.
    front_x = [-11.1, -8.2, -5.3, -2.4, .35, 3.0, SOLID - .35]
    south_y = [-16.4, -13.7, -11.0, -8.3, end - .1]
    y, x = FRONT + .32, SOUTH + .32
    for px in front_x:
        m.box(px, y, 0, .58, .58, soffit, CORAL, bottom=False, top=False)
    for py in south_y:
        m.box(x, py, 0, .58, .58, soffit, CORAL, bottom=False, top=False)
    spans = [((a, y), (b, y)) for a, b in zip(front_x, front_x[1:]) if a != .35]
    spans += [((x, b), (x, a)) for a, b in zip(south_y, south_y[1:])]
    spans += [((x, south_y[0]), (front_x[0], y))]
    for a, b in spans:
        q = m.wall(a, b)
        mid, length = q.length / 2, q.length
        q.box(mid, 1.22, length, .34, .16, CORAL)
        if m.detail:
            count = max(3, round(length / .48))
            for k in range(count):
                q.box(length * (k + .5) / count, floor, .22, .2, .72, CORAL)
        else:
            q.box(mid, floor, length, .12, .72, CORAL_DARK)
    for k in range(2):
        m.box(1.68, FRONT - .3 * k - .05, 0, 2.1, .7, .33 - .16 * k, CORAL)
    for px in (-9.6, -3.8, 1.7, 5.0):
        m.light(px, FRONT + 1.3, 3.3, 3.6, "ffc78a")
    for py in (-13, -8.2):
        m.light(SOUTH + 1.3, py, 3.3, 3.4, "ffc78a")


def awnings(m):
    """Orange canvas on the Ocean Drive side only."""
    for a, b in ((-11.0, -6.75), (-6.55, -2.3), (-2.1, 2.15), (2.35, 6.6), (8.5, 11.6)):
        small = a > 8
        y0, y1, z0, z1 = FRONT - .95, FRONT - (1.75 if small else 2.25), 3.86, 3.2 if small else 2.8
        m.quad((a, y1, z1), (b, y1, z1), (b, y0, z0), (a, y0, z0), AWNING)
        m.quad((a, y0, z0 - .03), (b, y0, z0 - .03), (b, y1, z1 - .03), (a, y1, z1 - .03), "b9592a")
        m.quad((a, y1, z1 - .24), (b, y1, z1 - .24), (b, y1, z1), (a, y1, z1), VALANCE)


def ground_floor(m):
    n = 8 if m.detail else 4
    top = BASE - .2
    path = [(SOLID, FRONT)] + corner(NE, 0, n) + [(NORTH, BACK)] + corner(REAR_W, 0, n) + corner(REAR_E, 0, n)
    path += [(COURTN, COURT1), (COURTN, COURT0)] + corner(SW, 0, n) + [(SOUTH, -5.6)]
    ribbon(m, path, 0, top, WALL)
    w = m.wall((SOLID, FRONT), (NORTH, FRONT))
    lites(m, w, 1.2, .5, 1.5, 2.9, 3, True)
    lites(m, w, 3.4, .5, 1.5, 2.9, 3, False)
    # Glass block follows the curve at the courtyard corner.
    bend = corner(SW, .05, n)
    ribbon(m, bend[n // 4:n - n // 4 + 1], .9, 2.5, glass("9fb7b8"))
    if m.detail:
        for k in range(1, 8):
            ribbon(m, corner(SW, .07, n)[n // 4:n - n // 4 + 1], .9 + 2.5 * k / 8, .035, TRIM)


def rear(m):
    """Rear wing, courtyard faces, alley and north side."""
    w = m.wall((WING, BACK), (WING, COURT1))
    mid = w.length / 2
    m.box(WING + .06, (BACK + COURT1) / 2, BASE, .3, 6.2, 12.55 - BASE, WALL, bottom=False)
    for f, z in enumerate((1.3, *SILLS)):
        for u in (-1.9, 1.9):
            lites(m, w, mid + u, z, 1.5, HIGH, 3, (f, u > 0) in ((1, False), (2, True)), .09)
        n = 8 if m.detail else 4
        if f:
            bow(m, REAR_W, z, (1,) if f == 1 else ())
            bow(m, REAR_E, z, (0,) if f == 2 else (1,))
    faces = (
        (m.wall((SOUTH, COURT0 + 0), (COURTN, COURT0)), None),
        (m.wall((WING, COURT1), (COURTN, COURT1)), (2.9, 5.6, 8.6)),
        (m.wall((COURTN, COURT1), (COURTN, COURT0)), (1.8, 4.9, 8.0)),
        (m.wall((COURTN, COURT0), (SOUTH, COURT0)), (1.7, 4.6, 7.5, 10.4)),
        (m.wall((NORTH, FRONT), (NORTH, BACK)), (6.5, 10.4, 14.3, 18.2, 22.1, 26.0, 29.9, 34.2)),
        (m.wall((NORTH, BACK), (WING, BACK)), tuple(NORTH - (a + b) / 2 for a, b in ALLEY)),
    )
    for j, (w, bays) in enumerate(faces):
        if not bays:
            continue
        if j == 1:                        # this face looks into the courtyard
            w = m.wall((WING, COURT1), (COURTN, COURT1))
        for f, z in enumerate((1.3, *SILLS)):
            for i, s in enumerate(bays):
                if f == 0 and j == 2 and i == 2:
                    continue
                lites(m, w, s, z, 1.3, HIGH, 2, (i * 5 + f * 3 + j * 2) % 7 < 2)
    # Courtyard entrance under a small barrel canopy.
    w = m.wall((COURTN, COURT1), (COURTN, COURT0))
    w.panel(8.0, .6, 1.7, 2.4, LAMP, .06)
    n = 6 if m.detail else 3
    for k in range(n):
        a, b = pi * k / n, pi * (k + 1) / n
        p = [(COURTN - d, COURT0 + 1.75 + 1.35 * cos(t), 3.0 + .6 * sin(t)) for t, d in ((a, .1), (b, .1), (b, 2.7), (a, 2.7))]
        m.quad(*p, "e7ddca")
        m.quad(*p[::-1], "c9bda8")
    for k in range(3):
        m.box(COURTN - .6 - .35 * k, COURT0 + 1.75, 0, 1.2, 2.6, .54 - .18 * k, CORAL)
    m.light(COURTN - 1.6, COURT0 + 1.75, 2.6, 3.5, "ffc78a")
    m.light(-6, 2, 2.6, 4.2, "ffc78a")
    m.quad((SOUTH, COURT0, .05), (COURTN, COURT0, .05), (COURTN, COURT1, .05), (SOUTH, COURT1, .05), pavers("d9c4b4"))


def roof(m):
    m.box(3.7, -7.6, ROOF, 3.0, 3.5, 14.7 - ROOF, WALL, top="c3bfb4", bottom=False)
    m.box(3.7, -7.6, 14.62, 3.2, 3.7, .12, TRIM)
    lites(m, m.wall((5.2, -5.85), (2.2, -5.85)), 1.5, ROOF + .2, 1.0, 2.1, 1)
    # Low parapet that rounds off the front block from the connecting range.
    n = 5 if m.detail else 2
    path = [(4.3, -1.5), (11.2, -1.5)] + [(11.2 + 2.1 * sin(pi / 2 * k / n), -3.6 + 2.1 * cos(pi / 2 * k / n)) for k in range(1, n + 1)]
    for a, b in zip(path, path[1:]):
        w = m.wall(b, a)
        w.box(w.length / 2, ROOF, w.length + .1, .38, 1.4, WALL, top=TRIM)
    units = [(8.2, -12, 1.8, 1.1, 1.85), (-2.8, -6.5, 3.0, 1.0, 1.7), (10.6, -12, 1.2, .9, 1.45),
             (12.1, 4.2, 3.0, .8, 1.75), (12.3, .7, 2.4, .8, 1.65), (12.3, 7.4, 2.4, .8, 1.6),
             (9.6, 11, 1.3, 1.8, 1.7), (4.0, 9.6, .8, 2.8, 1.45), (-5.8, 14.6, .8, 3.0, 1.35),
             (-7.0, -8.3, 1.2, .9, 1.25), (2.1, 14, 1.0, .9, 1.7)]
    for x, y, a, b, h in units:
        m.box(x, y, ROOF, a, b, h, STEEL, bottom=False)
        if m.detail:
            m.box(x, y, ROOF + h, a * .55, b * .55, .1, metal("7d8181"), bottom=False)


def planting(m):
    # The garden strip stands between the wings and 13th Street.
    m.box(-12.75, 12.6, 0, 2.6, 11.6, .35, CORAL, top="6d5a48")
    m.box(-12.75, 12.6, .35, 2.2, 11.2, .75, leaf("567a42"), bottom=False)
    for x, y, h in ((-12.8, 17.3, 6.4), (-12.9, 9.3, 7.4), (-10.4, 4.3, 8.0), (-9.4, -.4, 6.6), (-4.6, 4.6, 5.6)):
        m.tree(x, y, .05, h, "palm")


def build(m):
    shell(m)
    eyebrows(m)
    front(m)
    south(m)
    ground_floor(m)
    porch(m)
    awnings(m)
    rear(m)
    roof(m)
    planting(m)
