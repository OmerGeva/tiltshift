"""Pennsylvania Hospital, Pine Building: 1755 east wing, 1796 west wing, 1804 center.

The origin is the middle of the center block. The Pine Street lawn is on the
negative Y side, and Z starts at the lawn. Extents, roof heights, dormers,
chimneys and cupolas follow federal lidar. Facade openings are set by eye.
"""
from math import cos, hypot, pi, sin

from art import ashlar, brick, circle, glass, metal, shingle, warm

# Eave-line outline of the whole building, counterclockwise.
OUTLINE = [
    (-43.3, -24.6), (-33.3, -24.6), (-33.3, -5.85), (-10.4, -5.85), (-10.4, -10), (10.4, -10),
    (10.4, -5.85), (33.4, -5.85), (33.4, -24.6), (42.9, -24.6), (42.9, -5.2), (43.8, -5.2),
    (43.8, 5.7), (42.9, 5.7), (42.9, 17.9), (33.4, 17.9), (33.4, 11.2), (29.7, 11.2),
    (29.7, 5.85), (10.4, 5.85), (10.4, 9.7), (2.5, 9.7), (2.5, 15.4), (-2.5, 15.4),
    (-2.5, 9.7), (-10.4, 9.7), (-10.4, 5.85), (-29.4, 5.85), (-29.4, 9.9), (-33.3, 9.9),
    (-33.3, 17.9), (-43.3, 17.9), (-43.3, 5.8), (-44.1, 5.8), (-44.1, -5.3), (-43.3, -5.3)]

PLACE = dict(
    name="Pennsylvania Hospital Pine Building",
    at=[-75.15576758, 39.94492220],
    angle=-9.45,
    group="attraction",
    view=[0, -7, 7, 18.55, 60, -14],
    detail=70,
    replace=[OUTLINE],
    lot=dict(ground=[[-46.2, -43], [46.2, -43], [46.2, 18.2], [32.8, 18.2], [32.8, 11.9], [28.9, 11.9],
                     [28.9, 10.5], [3.1, 10.5], [3.1, 15.6], [-3.1, 15.6], [-3.1, 10.5],
                     [-32.6, 10.5], [-32.6, 18.2], [-46.2, 18.2]], surface="lawn"),
)

RED = brick("a4503f")             # the brighter brick of the center block
BROWN = brick("875043")           # the older wings
MARBLE = ashlar("dedbd2")
SHADE = "bdbab2"
TRIM = "f1ede2"
WHITE = "f4f1e8"
SLATE = shingle("59646e")
COPPER = metal("8db8aa")
TIN = metal("8f9ba3")
IRON = metal("25282b")
STONE = "d5d0c4"
PANE = glass("35434f")
LAMP = warm("35434f")
GRAVEL = "d6d0c1"

EAVE = 9.8                        # wings and connecting ranges
SOUTH, NORTH, SIDE = -9.5, 9.2, 9.85
FLOORS = ((2.4, 2.2), (6.25, 2.1))  # wing window sills and heights


def occupied(i, floor, side):
    """A fixed, scattered set of lit rooms, the same at both detail levels."""
    return (i * 7 + floor * 5 + side * 3) % 11 in (1, 6, 8)


def strip(w, s, z, width, depth, h, tint, out=0):
    """A belt course or eave: solid close up, front and top faces at a distance."""
    if w.model.detail:
        w.box(s, z, width, depth, h, tint, out)
        return
    face = out + depth / 2
    w.panel(s, z, width, h, tint, face)
    if depth > .3:
        a, b = s - width / 2, s + width / 2
        w.model.quad(w.pt(a, z + h, face), w.pt(b, z + h, face), w.pt(b, z + h, 0), w.pt(a, z + h, 0), tint)


def sash(m, w, s, z, width, h, lit=False, across=3, up=4, trim=.13, hood=None, key=True):
    far = .3 if hood == "stone" and not m.detail else 0    # frame and lintel in one
    w.panel(s, z - trim, width + 2 * trim, h + 2 * trim + far, TRIM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .09)
    if hood == "stone" and m.detail:
        w.panel(s, z + h + trim, width + .6, .32, STONE, .06)
        if key:
            w.panel(s, z + h + trim, .2, .38, TRIM, .1)
    elif hood == "marble":
        strip(w, s, z + h + trim, width + .75, .32, .26, TRIM, .1)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .035, h, TRIM, .115)
        for i in range(1, up):
            w.panel(s, z + h * i / up - .018, width, .07 if 2 * i == up else .035, TRIM, .12)
        w.panel(s, z - trim - .1, width + .45, .12, STONE, .13)


def bays(m, w, places, side, south=False):
    for i, s in enumerate(places):
        for f, (sill, h) in enumerate(FLOORS):
            sash(m, w, s, sill, .95, h, occupied(i, f, side), hood="stone", key=south)
        if m.detail:
            w.panel(s, .14, .95, .72, TRIM, .05)
            w.panel(s, .22, .8, .56, PANE, .09)


def cornice(m, ring, top, out, h=.42, tint=TRIM):
    """A projecting eave: ring is the outer edge, the soffit runs back to the wall."""
    m.sides(ring, top - h * .55, ring, top, tint)
    n = len(ring)
    for i in range(n):
        a, b = ring[i], ring[(i + 1) % n]
        w = m.wall(a, b)
        p, q = w.xy(out * .55, -out * .55), w.xy(w.length - out * .55, -out * .55)
        m.quad((*p, top - h), (*q, top - h), (*b, top - h * .55), (*a, top - h * .55), tint)
        if not m.detail:
            continue
        p2, q2 = w.xy(out, -out), w.xy(w.length - out, -out)
        m.quad((*p2, top - h), (*q2, top - h), (*q, top - h), (*p, top - h), SHADE)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def dormer(m, cx, cy, d, face, ridge, slope, peak):
    """One gabled dormer. d points down the slope from the ridge point (cx, cy)."""
    dx, dy = d
    ux, uy = -dy, dx

    def at(u, v, z):
        return (cx + ux * u + dx * v, cy + uy * u + dy * v, z)

    half, eave = .72, peak - .52
    foot = ridge - slope * face
    back, top = (ridge - eave) / slope, (ridge - peak) / slope
    m.quad(at(-half, face, foot), at(half, face, foot), at(half, face, eave), at(-half, face, eave), TRIM)
    m.tri(at(-half - .1, face + .03, eave), at(half + .1, face + .03, eave), at(0, face + .03, peak + .04), TRIM)
    m.tri(at(half, face, foot), at(half, back, eave), at(half, face, eave), SLATE)
    m.tri(at(-half, face, foot), at(-half, face, eave), at(-half, back, eave), SLATE)
    e = half + .12
    m.quad(at(e, face + .15, eave - .06), at(e, back, eave - .06), at(0, top, peak), at(0, face + .15, peak), SLATE)
    m.quad(at(-e, back, eave - .06), at(-e, face + .15, eave - .06), at(0, face + .15, peak), at(0, top, peak), SLATE)
    w = m.wall(at(-half, face, 0)[:2], at(half, face, 0)[:2])
    h = eave - foot - .32
    w.panel(half, foot + .22, .82, h, PANE, .05)
    if m.detail:
        for s in (-.14, .14):
            w.panel(half + s, foot + .22, .035, h, TRIM, .07)
        for t in (.33, .66):
            w.panel(half, foot + .22 + h * t, .82, .04, TRIM, .075)


def chimney(m, x0, y0, x1, y1, z, top, tint=BROWN):
    if not m.detail:
        m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, tint, top=STONE, bottom=False)
        return
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z - .22, tint, top=False, bottom=False)
    m.box((x0 + x1) / 2, (y0 + y1) / 2, top - .22, x1 - x0 + .16, y1 - y0 + .16, .22, STONE)
    if m.detail:
        n = max(1, round(max(x1 - x0, y1 - y0) / 1.1))
        for i in range(n):
            t = (i + .5) / n
            wide = x1 - x0 > y1 - y0
            m.column(x0 + (x1 - x0) * (t if wide else .5), y0 + (y1 - y0) * (.5 if wide else t),
                     top, .16, .1, "3a3431", 5)


# Center block

def arched(m, w, s, z, width, h, tint, out, n):
    w.arch(s, z, width, h, tint, out, n if m.detail else 4)


def south_front(m):
    w = m.wall((-SIDE, SOUTH), (SIDE, SOUTH))
    w.panel(SIDE, 0, 2 * SIDE, 6.2, MARBLE, 0)
    w.panel(SIDE, 6.2, 2 * SIDE, 8.2, RED, 0)
    strip(w, SIDE, 6.02, 2 * SIDE + .3, .34, .3, TRIM)
    strip(w, SIDE, 1.02, 2 * SIDE + .12, .2, .16, STONE)
    lit_top = (0, 2, 3, 4)
    for i, x in enumerate((-7.5, -3.75, 0, 3.75, 7.5)):
        s = SIDE + x
        if i != 2:
            arched(m, w, s, 1.18, 2.55, 4.55, STONE, .05, 10)
            arched(m, w, s, 1.18, 2.1, 4.3, SHADE, .07, 10)
            arched(m, w, s, 1.5, 1.42, 3.5, TRIM, .09, 10)
            arched(m, w, s, 1.6, 1.22, 3.3, LAMP if i == 1 else PANE, .11, 10)
            if m.detail:
                for d in (-.2, .2):
                    w.panel(s + d, 1.6, .04, 3.05, TRIM, .13)
                for k in range(1, 7):
                    w.panel(s, 1.6 + k * .45, 1.22, .04, TRIM, .135)
            w.panel(s, .2, 1.2, .62, PANE, .06)
        sash(m, w, s, 7.25, 1.3, 2.55, i == 4, 4, 6, .22, "marble")
        sash(m, w, s, 11.9, 1.3, 1.75, i in lit_top, 4, 4, .2)
    # Entrance: a fanlight over paneled doors with sidelights.
    arched(m, w, SIDE, 1.3, 3.0, 4.35, STONE, .05, 14)
    arched(m, w, SIDE, 1.3, 2.5, 4.05, TRIM, .08, 14)
    c, r = 4.1, 1.12
    n = 12 if m.detail else 6
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        m.tri(w.pt(SIDE, c, .11), w.pt(SIDE + r * cos(a), c + r * sin(a), .11),
              w.pt(SIDE + r * cos(b), c + r * sin(b), .11), LAMP)
    for s in (-.98, .98):
        w.panel(SIDE + s, 1.75, .24, 2.0, LAMP, .11)
    if m.detail:
        for i in range(1, 6):
            a = pi * i / 6
            p, q = (SIDE + .3 * cos(a), c + .3 * sin(a)), (SIDE + r * cos(a), c + r * sin(a))
            m.beam(w.pt(*p, .13), w.pt(*q, .13), .025, TRIM, 3)
        w.panel(SIDE, 1.32, .03, 2.55, SHADE, .12)
        for s in (-.37, .37):
            for z, h in ((1.5, .55), (2.2, .7), (3.05, .6)):
                w.panel(SIDE + s, z, .5, h, "dcd8cc", .115)
    # Six marble pilasters over the arcade.
    for x in (-9.4, -5.65, -1.9, 1.9, 5.65, 9.4):
        s = SIDE + x
        if m.detail:
            w.box(s, 6.32, 1.05, .5, .32, MARBLE)
        w.box(s, 6.64, .84, .36, 6.8, MARBLE) if m.detail else w.panel(s, 6.3, .84, 7.15, MARBLE, .18)
        strip(w, s, 13.44, .9, .42, .5, TRIM)
        strip(w, s, 13.94, 1.12, .56, .26, TRIM)
        if m.detail:
            for d in (-.3, 0, .3):
                w.box(s + d, 13.5, .2, .54, .36, STONE)
    # Steps with iron rails.
    for i in range(6):
        d = 1.0 + .38 * (5 - i)
        m.box(0, SOUTH - d / 2, .217 * i, 3.6, d, .217, MARBLE, bottom=False)
    for x in (-1.7, 1.7) if m.detail else ():
        m.rail([(x, SOUTH - .1, 2.2), (x, SOUTH - 1, 2.2), (x, SOUTH - 2.9, 1.1)], .03, IRON, 4)
        for d, z in ((1, 1.3), (1.65, .85), (2.3, .45), (2.9, 0)):
            m.box(x, SOUTH - d, z, .04, .04, .95, IRON)


def center(m):
    ring = rect(-SIDE, SOUTH, SIDE, NORTH)
    walls = m.walls(ring)
    south_front(m)
    for k in (1, 3):
        w = walls[k]
        w.panel(w.length / 2, 0, w.length, 14.4, RED, 0)
        strip(w, w.length / 2, 6.02, w.length, .24, .26, TRIM)
        front = -SOUTH - 7.7 if k == 1 else NORTH + 7.7
        rear = -SOUTH + 7.5 if k == 1 else NORTH - 7.5
        for j, s in enumerate((front, rear)):
            sash(m, w, s, 2.2, 1.0, 2.5, False, 3, 6, .16)
            sash(m, w, s, 7.25, 1.1, 2.4, j == 0 and k == 3, 4, 6, .18, "stone")
            sash(m, w, s, 11.9, 1.1, 1.7, j == 1 and k == 1, 4, 4, .18)
    w = walls[2]
    w.panel(w.length / 2, 0, w.length, 14.4, RED, 0)
    strip(w, w.length / 2, 6.02, w.length, .24, .26, TRIM)
    for i, x in enumerate((-7.5, -3.75, 0, 3.75, 7.5)):
        if i != 2:
            sash(m, w, SIDE + x, 2.2, 1.2, 2.6, i == 3, 4, 6, .16, "stone")
        sash(m, w, SIDE + x, 7.25, 1.2, 2.45, i == 0, 4, 6, .18, "stone")
        sash(m, w, SIDE + x, 11.9, 1.2, 1.7, i in (1, 4), 4, 4, .18)
    # Entablature all round.
    for w in walls:
        strip(w, w.length / 2, 14.2, w.length + .3, .5, .36, TRIM)
        strip(w, w.length / 2, 14.56, w.length + .16, .36, .5, TRIM)
        if m.detail:
            count = round(w.length / .8)
            for i in range(count):
                w.panel(w.length * (i + .5) / count, 14.84, .3, .2, SHADE, .2)
    eave = rect(-10.35, -9.98, 10.35, 9.68)
    cornice(m, eave, 15.65, .5, .5)
    top = rect(-5.5, -5.5, 5.5, 5.5)
    m.sides(eave, 15.65, top, 17.8, SLATE)
    # Pediments south and north, each with a ridge back to the attic.
    for y, back, side in ((-9.98, -5.4, -1), (9.68, 5.4, 1)):
        half, base, peak = 5.95, 15.66, 18.22
        inner = y - side * .35
        p = [(-half, base), (half, base), (0, peak)]
        a, b, c = [(u, inner, z) for u, z in p]
        m.tri(*((a, b, c) if side < 0 else (b, a, c)), RED)
        for u in (-half, half):
            q = [(u, y, base), (0, y, peak), (0, back, peak), (u, back, base)]
            m.quad(*(q if u > 0 else q[::-1]) if side > 0 else (q if u < 0 else q[::-1]), SLATE)
            m.beam((u, y + side * .02, base + .02), (0, y + side * .02, peak - .02), .24, TRIM, 4)
            m.beam((u * .93, inner + side * .06, base), (0, inner + side * .06, peak - .42), .13, TRIM, 4)
            if m.detail:
                for i in range(1, 9):
                    t = i / 9
                    m.box(u * (1 - t) * .95, inner + side * .17, base + (peak - base) * t - .36, .2, .3, .16, TRIM)
        n = 20 if m.detail else 10
        for rx, rz, tint, out in ((1.42, .62, TRIM, .04), (1.24, .46, LAMP, .07)):
            for i in range(n):
                a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n
                pts = [(0, inner + side * out, 16.72)] + [
                    (rx * cos(t), inner + side * out, 16.72 + rz * sin(t)) for t in (a, b)]
                m.tri(*(pts if side < 0 else (pts[0], pts[2], pts[1])), tint)
        if m.detail:
            for i in range(8):
                t = pi * i / 8
                m.beam((-1.24 * cos(t), inner + side * .1, 16.72 - .46 * sin(t)),
                       (1.24 * cos(t), inner + side * .1, 16.72 + .46 * sin(t)), .022, TRIM, 3)
    for side in (-1, 1):
        m.box(side * 7.6, .2, 15.9, 4.2, 2.2, 2.05, SLATE, bottom=False)
    chimney(m, -9.9, 1.6, -8.7, 4.1, 15.9, 20.9, RED)
    chimney(m, -9.9, -3.75, -8.9, -1.3, 15.9, 18.6, RED)
    chimney(m, 8.6, 1.75, 10, 4.2, 15.9, 20.05, RED)
    chimney(m, 8.95, -3.65, 10, -1.3, 15.9, 18.6, RED)
    attic(m)


def attic(m):
    """The white square attic and round balustraded drum over the amphitheater."""
    h = 5.2
    ring = rect(-h, -h, h, h)
    m.sides(ring, 17.2, ring, 20, WHITE)
    m.box(0, 0, 17.75, 2 * h + .3, 2 * h + .3, .25, WHITE, bottom=False)
    m.box(0, 0, 20, 2 * h + .35, 2 * h + .35, .22, WHITE)
    m.box(0, 0, 20.22, 2 * h + .8, 2 * h + .8, .26, WHITE)
    for w in m.walls(ring):
        for s in (1.35, 5.2, 9.05):
            w.panel(s, 18.75, 2.1, .75, SHADE, .03)
            if m.detail:
                w.panel(s, 18.81, 1.98, .63, TRIM, .05)
        for s in (1.35, 9.05):
            pts = [w.pt(s + .42 * cos(2 * pi * i / 10), 19.12 + .2 * sin(2 * pi * i / 10), .08) for i in range(10)]
            for i in range(1, 9):
                m.tri(pts[0], pts[i], pts[i + 1], PANE)
    n = 40 if m.detail else 16
    m.column(0, 0, 20.48, 5.0, .82, WHITE, n, cap=False)
    m.lathe(0, 0, [(5.12, 21.3), (5.12, 21.42), (4.75, 21.42)], WHITE, n)
    # Balustrade: a real gap between base and rail.
    m.lathe(0, 0, [(4.8, 22.08), (5.08, 22.08), (5.08, 22.24), (4.8, 22.24), (4.8, 22.08)], WHITE, n)
    if m.detail:
        for i in range(60):
            a = 2 * pi * i / 60
            m.column(4.94 * cos(a), 4.94 * sin(a), 21.42, .2 if i % 10 == 0 else .07, .66, WHITE, 4, cap=False)
    else:
        for i in range(16):
            a = 2 * pi * i / 16
            m.column(4.94 * cos(a), 4.94 * sin(a), 21.42, .19, .66, WHITE, 3, cap=False)
    m.lathe(0, 0, [(4.8, 21.42), (4.8, 20.8), (2.2, 21.12)], TIN, n)
    m.lathe(0, 0, [(2.2, 21.12), (1.1, 21.92), (.3, 22.52), (0, 22.6)], glass("8ba0ab"), 16 if m.detail else 8)


# Wings

def connector(m, side):
    a, b = sorted((side * 9.85, side * 33.8))
    for wall, sign in ((m.wall((a, -5.4), (b, -5.4)), -1), (m.wall((b, 5.4), (a, 5.4)), 1)):
        wall.panel(wall.length / 2, 0, wall.length, 9.5, BROWN, 0)
        strip(wall, wall.length / 2, 5.32, wall.length, .16, .26, STONE)
        strip(wall, wall.length / 2, .98, wall.length, .12, .14, STONE)
        strip(wall, wall.length / 2, 9.36, wall.length, .5, .22, TRIM, .1)
        strip(wall, wall.length / 2, 9.58, wall.length, .9, .22, TRIM, .02)
        if m.detail:
            n = round(wall.length / 1.2)
            for i in range(n):
                wall.panel(wall.length * (i + .5) / n, 9.41, .5, .13, SHADE, .37)
        xs = [11.6, 15.1, 18.6, 22.1, 25.6, 29.1, 32.3]
        if sign > 0:
            xs = xs[:5] + ([28.1] if side > 0 else [28.2])
        places = [side * x - a if sign < 0 else b - side * x for x in xs]
        bays(m, wall, places, (side + 1) * 2 + (sign > 0), sign < 0)
    slope = (12.95 - EAVE) / 5.85
    for sign in (-1, 1):
        e = 5.86 * sign
        q = [(a, e, EAVE), (b, e, EAVE), (b, 0, 12.95), (a, 0, 12.95)]
        m.quad(*(q if sign < 0 else q[::-1]), SLATE)
    m.beam((a, 0, 12.97), (b, 0, 12.97), .07, COPPER, 4)
    dormers = {(-1, -1): (-28.8, -21.9, -15), (-1, 1): (-28.3, -21.9, -14.2, -11.3),
               (1, -1): (11.9, 17.1, 22.4, 27.5, 32.3), (1, 1): (12, 17.1, 22.4, 27.6)}
    for s in (-1, 1):
        for x in dormers[side, s]:
            dormer(m, x, 0, (0, s), 4.65, 12.95, slope, 12.3)


def range_roof(m, x0, x1, y0, y1, ridge, south=None, north=None):
    """A ridge along Y. south and north are the ends of the ridge where hipped."""
    mid = (x0 + x1) / 2
    a, b = y0 if south is None else south, y1 if north is None else north
    m.quad((x1, y0, EAVE), (x1, y1, EAVE), (mid, b, ridge), (mid, a, ridge), SLATE)
    m.quad((x0, y1, EAVE), (x0, y0, EAVE), (mid, a, ridge), (mid, b, ridge), SLATE)
    m.tri((x0, y0, EAVE), (x1, y0, EAVE), (mid, a, ridge), SLATE if south is not None else BROWN)
    m.tri((x1, y1, EAVE), (x0, y1, EAVE), (mid, b, ridge), SLATE if north is not None else BROWN)


def portico(m, x0, x1, ridge):
    """The open south end: two storeys of glazed porch behind two columns."""
    y, mid, w = -24.2, (x0 + x1) / 2, m.wall((x0, -24.2), (x1, -24.2))
    n = w.length
    w.panel(n / 2, 0, n, 1.55, BROWN, 0)
    w.box(n / 2, 1.5, n + .2, .34, .24, STONE)
    for s in (.75, n - .75):
        w.box(s, 1.74, 1.5, .1, 6.9, BROWN)
    back = y + 1.1
    m.quad((x0 + 1.5, back, 1.74), (x1 - 1.5, back, 1.74), (x1 - 1.5, back, 8.65), (x0 + 1.5, back, 8.65), TRIM)
    m.quad((x0 + 1.5, y, 1.74), (x1 - 1.5, y, 1.74), (x1 - 1.5, back, 1.74), (x0 + 1.5, back, 1.74), STONE)
    m.quad((x0 + 1.5, y, 1.74), (x0 + 1.5, back, 1.74), (x0 + 1.5, back, 8.65), (x0 + 1.5, y, 8.65), BROWN)
    m.quad((x1 - 1.5, back, 1.74), (x1 - 1.5, y, 1.74), (x1 - 1.5, y, 8.65), (x1 - 1.5, back, 8.65), BROWN)
    m.box(mid, y + .5, 5.1, n - 3, 1.0, .3, TRIM)
    g = m.wall((x0 + 1.5, back), (x1 - 1.5, back))
    third = g.length / 3
    for i in range(3):
        for f, z in enumerate((1.95, 5.6)):
            on = (i + f + (x0 > 0)) % 3 == 0
            g.panel(third * (i + .5), z, third - .45, 2.75, LAMP if on else PANE, .05)
            if m.detail:
                for d in (-.5, 0, .5):
                    g.panel(third * (i + .5) + d, z, .05, 2.75, TRIM, .08)
                for h in (.7, 1.4, 2.05):
                    g.panel(third * (i + .5), z + h, third - .45, .05, TRIM, .085)
        s = 1.5 + third * (i + .5)
        arched(m, w, s, .2, 1.35, 1.0, STONE, .04, 8)
        arched(m, w, s, .28, 1.05, .82, PANE, .07, 6)
        if m.detail:
            for z in (1.74, 5.4):
                w.box(s, z + .85, third - .5, .05, .05, IRON, -.2)
                for k in range(7):
                    w.panel(s + (k - 3) * (third - .6) / 6, z, .03, .86, IRON, -.2)
    for s in (1.5 + third, 1.5 + 2 * third):
        x, _ = w.xy(s)
        sides = 14 if m.detail else 7
        m.column(x, y + .33, 1.74, .36, 6.5, MARBLE, sides, upper=.3, cap=False)
        m.box(x, y + .33, 1.74, .86, .8, .2, MARBLE)
        m.box(x, y + .33, 8.24, .8, .8, .4, MARBLE)
    w.box(n / 2, 8.62, n + .14, .3, .74, TRIM)
    m.box(mid, y - .1, 9.36, n + .8, .75, .44, TRIM)
    m.tri((x0, y - .06, EAVE), (x1, y - .06, EAVE), (mid, y - .06, ridge - .1), BROWN)
    for u in (x0 - .4, x1 + .4):
        m.beam((u, y - .3, EAVE + .02), (mid, y - .3, ridge), .16, TRIM, 4)
    n = 12 if m.detail else 7
    for r, tint, out in ((.55, TRIM, .1), (.36, PANE, .13)):
        c = (mid, y - out, 10.55)
        ring = [(mid + r * cos(2 * pi * i / n), y - out, 10.55 + r * sin(2 * pi * i / n)) for i in range(n)]
        for i in range(n):
            m.tri(c, ring[i], ring[(i + 1) % n], tint)


def cross_wing(m, side):
    west = side < 0
    x0, x1 = (-42.85, -33.7) if west else (33.8, 42.5)
    e0, e1 = x0 - .43, x1 + .4
    ridge, low = (12.75, 11.88) if west else (12.4, 11.55)
    ps, pn = (-5.3, 5.8) if west else (-5.15, 5.7)
    for y0, y1, label in ((-24.2, ps, "s"), (pn, 17.45, "n")):
        for wall, k in ((m.wall((x0, y1), (x0, y0)), 0), (m.wall((x1, y0), (x1, y1)), 1)):
            n = wall.length
            wall.panel(n / 2, 0, n, 9.5, BROWN, 0)
            strip(wall, n / 2, 5.32, n, .16, .26, STONE)
            strip(wall, n / 2, .98, n, .12, .14, STONE)
            strip(wall, n / 2, 9.36, n, .5, .22, TRIM, .1)
            strip(wall, n / 2, 9.58, n, .85, .22, TRIM)
            # Old wing: three bays. South extension: two large glazed bays.
            spots = (-7.5, -10.2, -12.9) if label == "s" else (7.6, 11.4, 15.2)
            inner = (k == 1) == west
            if label == "n" and inner:
                spots = (13.6, 16) if west else (12.7, 15.4)
            along = [(y1 - y if k == 0 else y - y0) for y in spots]
            bays(m, wall, along, 5 + k + (2 if label == "s" else 0) + side)
            if label == "s":
                for j, y in enumerate((-17.4, -20.8)):
                    s = y1 - y if k == 0 else y - y0
                    for f, (z, h) in enumerate(((2.2, 2.6), (6.0, 2.7))):
                        sash(m, wall, s, z, 2.3, h, (j + f + k) % 4 == 1, 6, 4, .16, "stone", False)
    w = m.wall((x1, 17.45), (x0, 17.45))
    w.panel(w.length / 2, 0, w.length, 9.5, BROWN, 0)
    strip(w, w.length / 2, 5.32, w.length, .16, .26, STONE)
    strip(w, w.length / 2, 9.36, w.length + .6, .8, .44, TRIM)
    bays(m, w, [w.length * t for t in (.2, .5, .8)], 9 + side)
    range_roof(m, e0, e1, -14.2, ps, ridge, south=-13.9)
    range_roof(m, e0, e1, -24.55, -14.2, low)
    range_roof(m, e0, e1, pn, 17.88, ridge - .25, north=17.05)
    portico(m, x0, x1, low)
    mid = (e0 + e1) / 2
    slope = (ridge - EAVE) / ((e1 - e0) / 2)
    south = (-9.5,) if west else (-7.9, -11.8)
    north = (6.6, 10.2, 13.6) if west else (8.6, 12.7)
    for k in (-1, 1):
        for y in south + north:
            inner = k == -side
            if inner and west and y == 6.6:
                continue                      # behind the stair block
            if inner and not west and y == 8.6:
                continue
            r = ridge if y < 0 else ridge - .25
            dormer(m, mid, y, (k, 0), 3.95, r, slope, ridge - .5)
    pavilion(m, side, ps, pn)
    if west:
        chimney(m, -39.5, 9.55, -36.85, 11.8, 11.5, 14.95)
        stair(m, -32.95, 5.4, -29.6, 9.7, 14.05)
        chimney(m, -34.75, 1.3, -32.75, 5.7, 12, 15.8)
        chimney(m, -13.55, -.62, -12.5, .55, 12.4, 15.5)
    else:
        chimney(m, 37.2, 9.75, 39.5, 11.7, 11.3, 16)
        stair(m, 29.9, 5.4, 33.9, 11.0, 13.3)
        chimney(m, 32.2, .85, 34.85, 4.8, 12, 15.55)
        chimney(m, 29.75, 3.3, 31.65, 6, 11, 15.5)
        chimney(m, 33.4, 6.5, 34.7, 8.15, 13, 15.65)
        chimney(m, 38.65, -4.55, 41.35, -2.5, 13.8, 15.6)


def stair(m, x0, y0, x1, y1, top):
    ring = rect(x0, y0, x1, y1)
    m.sides(ring, 0, ring, top - .35, BROWN)
    m.box((x0 + x1) / 2, (y0 + y1) / 2, top - .35, x1 - x0 + .3, y1 - y0 + .3, .35, TRIM, top=TIN)
    w = m.wall((x1, y1), (x0, y1))
    for z in (2.4, 6.25, 10.5):
        sash(m, w, w.length / 2, z, .95, 1.9, z == 6.25, hood="stone")


def pavilion(m, side, y0, y1):
    west = side < 0
    top = 14.12 if west else 13.75
    x0, x1 = (-43.55, -33.8) if west else (33.95, 43.25)
    a, b = y0 + .45, y1 - .45
    ring = rect(x0, a, x1, b)
    m.sides(ring, 0, ring, top - .3, BROWN)
    eave = rect(x0 - .5, y0, x1 + .5, y1)
    cornice(m, eave, top, .45, .5)
    mid = (x0 + x1) / 2
    cy = 0 if west else .12
    cx = -38.6 if west else 38.65
    m.sides(eave, top, rect(cx - 1.6, cy - 1.6, cx + 1.6, cy + 1.6), top + .3, COPPER if west else TIN)
    walls = m.walls(ring)
    street = walls[3] if west else walls[1]
    n = street.length
    strip(street, n / 2, 5.32, n, .16, .26, STONE)
    strip(street, n / 2, 9.4, n, .16, .22, STONE)
    third = (10.7, 1.9)
    for i, s in enumerate((n * .2, n * .5, n * .8)):
        for f, (z, h) in enumerate(FLOORS + (third,)):
            if i != 1 or f:
                sash(m, street, s, z, .95, h, occupied(i, f, 4 + side), hood="stone")
    # Street entrance, landing and steps.
    s = n / 2
    if west:
        street.box(s, 1.3, 2.5, .3, 3.5, TRIM)
        arched(m, street, s, 1.35, 1.7, 3.05, TRIM, .19, 10)
        arched(m, street, s, 3.6, 1.45, .75, LAMP, .21, 10)
        street.panel(s, 1.35, 1.35, 2.1, "4d5a55", .21)
    else:
        street.panel(s, 1.3, 1.75, 2.85, TRIM, .07)
        street.panel(s, 1.35, 1.35, 2.1, "4d5a55", .1)
        street.panel(s, 3.55, 1.35, .42, LAMP, .1)
    for i in range(4):
        street.box(s, .325 * i, 2.6 + .7 * (3 - i), 1.55, .325, STONE, .78)
    if m.detail:
        x, y = street.xy(s, 1.5)
        for d in (-1.25, 1.25):
            p, q = street.pt(s + d, 2.2, .1), street.pt(s + d, 2.2, 1.5)
            m.beam(p, q, .03, IRON, 4)
            m.beam(street.pt(s + d, 1.3, 1.5), q, .03, IRON, 4)
    # Upper storey, seen over the lower roofs.
    for k, wall in ((0, walls[0]), (2, walls[2])):
        for i, t in enumerate((.17, .83)):
            sash(m, wall, wall.length * t, 11.6, .9, 1.35, i == 1 and k == 0 and west, 3, 4, .12)
    (west_cupola if west else east_cupola)(m, cx, cy, top + .25)


def octagon(r):
    return circle(0, 0, r / cos(pi / 8), 8, pi / 8)


def lantern(m, cx, cy, r, z, top, openings):
    ring = [(cx + x, cy + y) for x, y in octagon(r)]
    m.prism(ring, z, top, WHITE, cap=False)
    for w in m.walls(ring):
        s = w.length / 2
        width = w.length * .58
        if m.detail:
            arched(m, w, s, z + .35, width, top - z - .6, TRIM, .04, 6)
        arched(m, w, s, z + .45, width - .18, top - z - .82, PANE, .07, 6)
        if m.detail:
            w.panel(s, z + .45, .05, top - z - .9, TRIM, .09)
            for i in range(1, openings):
                w.panel(s, z + .45 + i * .5, width - .18, .045, TRIM, .095)
    if m.detail:
        for x, y in ring:
            m.column(x, y, z, .13, top - z, WHITE, 6, cap=False)


def vane(m, x, y, z, ball, top):
    gold = metal("8a7b52")
    m.column(x, y, z, .07, top - z, IRON, 5)
    m.ellipsoid(x, y, ball, .24, .24, .24, gold, 8 if m.detail else 4, 5 if m.detail else 2)
    m.beam((x - .75, y, top - .2), (x + .7, y, top - .2), .045, gold, 4)
    m.box(x - .6, y, top - .4, .45, .05, .4, gold)


def west_cupola(m, x, y, z):
    def at(r):
        return [(x + a, y + b) for a, b in octagon(r)]
    n = 24 if m.detail else 10
    m.prism(at(2.3), z - .3, 15.6, WHITE)
    lantern(m, x, y, 1.95, 15.6, 18.45, 5)
    m.prism(at(2.05), 18.4, 18.7, WHITE)
    m.prism(at(2.3), 18.7, 18.95, WHITE, bottom=True)
    m.prism(at(2.55), 18.95, 19.2, WHITE, bottom=True)
    m.dome(x, y, 19.2, 2.15, 2.3, COPPER, n, 7 if m.detail else 4)
    m.lathe(x, y, [(.5, 21.38), (.34, 21.7), (.2, 22.4), (.07, 23.2)], WHITE, 8)
    vane(m, x, y, 22.4, 24.0, 25.2)


def east_cupola(m, x, y, z):
    def at(r):
        return [(x + a, y + b) for a, b in octagon(r)]
    m.prism(at(2.6), z - .3, 15.0, WHITE)
    lantern(m, x, y, 2.2, 15.0, 17.95, 5)
    m.prism(at(2.35), 17.9, 18.15, WHITE)
    m.prism(at(2.9), 18.15, 18.5, WHITE, bottom=True)
    # Bell-shaped roof.
    m.lathe(x, y, [(2.85, 18.5), (2.1, 18.72), (1.65, 19.02), (1.36, 19.6), (1.22, 20.25),
                   (.92, 20.75), (.5, 21.0), (.12, 21.3)], SLATE, 16 if m.detail else 8)
    vane(m, x, y, 21.1, 22.05, 23.1)


# Grounds

def ribbon(m, path, width, z, tint):
    """A flat walk with mitred joints."""
    left, right = [], []
    for i, (x, y) in enumerate(path):
        a, b = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
        d = hypot(b[0] - a[0], b[1] - a[1])
        nx, ny = -(b[1] - a[1]) / d * width / 2, (b[0] - a[0]) / d * width / 2
        left.append((x + nx, y + ny))
        right.append((x - nx, y - ny))
    for i in range(len(path) - 1):
        m.quad((*right[i], z), (*right[i + 1], z), (*left[i + 1], z), (*left[i], z), tint)


def figure(m, y, lead):
    for x in (-.13, .15):
        m.column(x, y, 1.38, .09, .8, lead, 6, upper=.12)
    m.column(0, y, 1.95, .33, .55, lead, 8, upper=.25)
    m.column(0, y, 2.5, .25, .5, lead, 8, upper=.27)
    m.box(.38, y - .1, 1.95, .34, .08, .45, lead)
    m.beam((.3, y, 2.9), (.4, y - .05, 2.35), .08, lead, 5)
    m.beam((-.3, y, 2.9), (-.3, y - .15, 2.3), .08, lead, 5)
    m.ellipsoid(0, y, 3.15, .13, .13, .17, lead, 6, 4)
    m.column(0, y, 3.24, .28, .04, lead, 10)
    m.column(0, y, 3.28, .15, .14, lead, 8)


def grounds(m):
    for side in (-1, 1):
        ribbon(m, [(0, -13.3), (side * 5, -14.2), (side * 10, -17.4), (side * 14.6, -23),
                   (side * 17.6, -30), (side * 18.9, -37), (side * 19.4, -41.5)], 2.6, .09, GRAVEL)
    ribbon(m, [(0, -11.9), (0, -27)], 2.4, .06, GRAVEL)
    n = 32 if m.detail else 14
    outer, inner = circle(0, -31.2, 5, n), circle(0, -31.2, 2.7, n)
    for i in range(n):
        j = (i + 1) % n
        m.quad((*outer[i], .07), (*outer[j], .07), (*inner[j], .07), (*inner[i], .07), GRAVEL)
    # The lead figure of 1774 on its marble pedestal, reduced to simple masses.
    y, lead = -31.2, metal("565c60")
    m.box(0, y, 0, 1.45, 1.45, .2, MARBLE)
    m.box(0, y, .2, 1.1, 1.1, 1.0, MARBLE)
    m.box(0, y, 1.2, 1.35, 1.35, .18, MARBLE)
    if m.detail:
        figure(m, y, lead)
    else:
        m.column(0, y, 1.38, .3, 2, lead, 5, upper=.16)
    for x in (-3.4, 3.4):
        m.box(x, SOUTH - 3.9, 0, .1, .1, 2.5, IRON)
        m.box(x, SOUTH - 3.9, 2.5, .3, .3, .42, warm("d8c9a0"))
        m.light(x, SOUTH - 3.9, 2.75, 4.5, "ffbf7c")
    m.light(0, -29.6, .4, 3.5, "ffe2b4")
    if m.detail:
        for side in (-1, 1):
            for i in range(5):
                m.dome(side * (3.2 + 1.45 * i), -10.55, 0, .75, .85 + .12 * (i % 2), "5b7440", 6, 2)
    for x, y, h in ((-20.5, -27.5, 19.6), (-26.5, -24, 17.4), (28.4, -33.5, 21.5), (38.5, -34.5, 22.5)):
        m.tree(x, y, 0, h, "sycamore")


def link(m):
    ring = rect(-2.3, 9.2, 2.3, 15.35)
    m.sides(ring, 0, ring, 6.35, BROWN)
    m.box(0, 12.3, 6.35, 4.8, 6.2, .3, TRIM, top=TIN)
    for w in m.walls(ring)[1::2]:
        for s in (1.7, 4.4):
            w.panel(s, 1.5, 1.2, 2.6, PANE, .05)


def build(m):
    center(m)
    for side in (-1, 1):
        connector(m, side)
        cross_wing(m, side)
    link(m)
    grounds(m)
