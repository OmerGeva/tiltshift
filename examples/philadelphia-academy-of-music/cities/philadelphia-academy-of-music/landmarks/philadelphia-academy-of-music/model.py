"""Academy of Music, Philadelphia, 1857.

Broad Street is on the negative Y side and Locust Street on the positive X
side. Extents, roof planes and heights follow the 2015 federal lidar.
"""
from math import cos, pi, sin, tau

from art import brick, glass, metal, rectangle, standing_seam, warm

PLACE = dict(
    name="Academy of Music",
    at=[-75.16517448, 39.94802423],
    angle=81.05,
    group="attraction",
    view=[2, -20, 9, 19.0, 62, -106],
    detail=60,
    replace=[[(-21.9, -34.2), (-13.8, -35.2), (13.8, -35.2), (21.4, -34.2), (21.4, 37), (-25.1, 37),
              (-25.1, 13.3), (-22, 13.3), (-22, 1.3), (-28.2, 1.3), (-28.2, -15.3), (-22, -15.3)]],
    lot=dict(
        ground=[(-22.9, -38.2), (22.9, -38.2), (22.9, 37.4), (-25.5, 37.4), (-25.5, 12.7),
                (-22.9, 12.7), (-22.9, 1.9), (-28.7, 1.9), (-28.7, -15.9), (-22.9, -15.9)],
        surface="plaza"),
)

BRICK = brick("a9503b")
MOLD = "8f4030"                      # molded brick in shade
RIB = brick("b55b45")                # pilasters and archivolts
STONE = "9a867a"
JOINT = "7d6c62"
PALE = "a99a8d"
SHADE = "5b4a42"
TRIM = "c8c0b2"
DARK = "4c4b47"                      # painted frames on Locust Street
CORNICE = "5d534b"
EDGE = metal("a9a69e")
PANE = glass("35424b")
LAMP = warm("35424b")                # the same glass by day, lit at night
GLOBE = warm("f0d3a0")
IRON = metal("25282b")
ROOF = standing_seam("aaa79d")
DECK = "b9b5aa"
SLOPE = "6f6b66"
CREAM = "d6cba6"

SOUTH, NORTH, REAR = -21.9, 21.35, 37.0
WING, FRONT, HALF = -34.15, -35.2, 13.75
DOOR = 1.05                          # entrance landing
BELT = 6.45
BASE = 7.05                          # bottom of the brick story
IMPOST = 12.75
HEAD = 14.15
TOP = 16.9                           # wall, under the cornice
EAVE = 18.2
RIDGE = 28.1
STAGE = 13.9                         # line of the wall in front of the stage
MID = 1.4                            # middle of the Locust Street front
STEP = 4.54


def arc(s, spring, r, n):
    return [(s + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]


def pierced(m, w, a, b, s, low, high, sill, width, head, tint, reveal, depth=.45, n=8):
    """One bay of wall with a real round-headed opening."""
    r = width / 2
    spring = head - r
    for u, v in ((a, s - r), (s + r, b)):
        w.panel((u + v) / 2, low, v - u, high - low, tint, 0)
    if sill > low + .01:
        w.panel(s, low, width, sill - low, tint, 0)
    pts = arc(s, spring, r, n)
    for (u, zu), (v, zv) in zip(pts, pts[1:]):
        m.quad(w.pt(v, zv), w.pt(u, zu), w.pt(u, high), w.pt(v, high), tint)
        m.quad(w.pt(u, zu), w.pt(v, zv), w.pt(v, zv, -depth), w.pt(u, zu, -depth), reveal)
    m.quad(w.pt(s - r, sill), w.pt(s - r, sill, -depth), w.pt(s - r, spring, -depth), w.pt(s - r, spring), reveal)
    m.quad(w.pt(s + r, sill, -depth), w.pt(s + r, sill), w.pt(s + r, spring), w.pt(s + r, spring, -depth), reveal)
    m.quad(w.pt(s - r, sill), w.pt(s + r, sill), w.pt(s + r, sill, -depth), w.pt(s - r, sill, -depth), STONE)


def ring(m, w, s, spring, r0, r1, tint, out, n):
    """A flat arched molding."""
    for (a, za), (b, zb), (c, zc), (d, zd) in zip(arc(s, spring, r1, n), arc(s, spring, r1, n)[1:],
                                                  arc(s, spring, r0, n)[1:], arc(s, spring, r0, n)):
        m.quad(w.pt(a, za, out), w.pt(b, zb, out), w.pt(c, zc, out), w.pt(d, zd, out), tint)


def disc(m, w, s, z, r, tint, out, n=8):
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out), w.pt(s + r * cos(b), z + r * sin(b), out), tint)


def tall(m, w, s, trim, lit):
    """Paired round-headed lights under a rose, in the upper story."""
    width, sill = 2.45, 7.65
    r = width / 2
    spring = HEAD - r
    glazing = LAMP if lit else PANE
    if not m.detail:
        ring(m, w, s, spring, r, r + .62, RIB, .05, 5)
        w.arch(s, sill, width, HEAD - sill, trim, .04, 5)
        for d in (-.56, .56):
            w.panel(s + d, sill + .1, .92, 4.35, glazing, .08)
        disc(m, w, s, 13.3, .5, PANE, .08, 5)
        return
    back = -.45
    ring(m, w, s, spring, r + .06, r + .32, MOLD, .02, 8)
    ring(m, w, s, spring, r + .32, r + .8, RIB, .07, 8)
    w.arch(s, sill, width, HEAD - sill, trim, back, 8)
    for d in (-.56, .56):
        w.arch(s + d, sill + .1, .92, 4.75, glazing, back + .04, 5)
        w.panel(s + d, sill + .1, .06, 4.5, trim, back + .07)
    for z in (8.75, 9.8, 10.9):
        w.panel(s, z, 2.1, .06 if z != 9.8 else .13, trim, back + .08)
    w.box(s, 12.5, width, .2, .24, trim, out=back + .1)
    disc(m, w, s, 13.33, .62, PANE, back + .05)
    disc(m, w, s, 13.33, .26, trim, back + .08, 6)
    # Carved panel under the sill, simplified to a row of dark lobes.
    w.box(s, 7.5, width + .3, .3, .16, STONE)
    w.panel(s, BASE + .05, width, .4, PALE, .06)
    for i in range(5):
        disc(m, w, s - .92 + i * .46, BASE + .25, .15, JOINT, .08, 5)


def low(m, w, s, sill, width, trim, lit, door):
    """A ground-floor arch, holding glazed doors or a blank display case."""
    head, r = 5.7, width / 2
    out = -.45 if m.detail else .04
    n = 8 if m.detail else 5
    glazing = LAMP if lit else PANE
    if door:
        w.arch(s, sill, width, head - sill, glazing, out, n)
        w.panel(s, 4.0, width, .16, IRON, out + .04)
        if m.detail:
            for d in (-width / 4, 0, width / 4):
                w.panel(s + d, sill, .1, 3.0, IRON, out + .05)
            for i in range(1, 6):
                a = pi * i / 6
                x, z, p, q = s + .45 * cos(a), 4.35 + .45 * sin(a), s + r * cos(a), 4.35 + r * sin(a)
                u, v = .03 * sin(a), .03 * cos(a)
                m.quad(w.pt(x + u, z - v, out + .05), w.pt(p + u, q - v, out + .05),
                       w.pt(p - u, q + v, out + .05), w.pt(x - u, z + v, out + .05), IRON)
        return
    w.arch(s, sill, width, head - sill, trim, out, n)
    w.panel(s, sill + .55, 1.15, 2.1, glazing, out + .06)
    for d in (-.86, .86):
        w.panel(s + d, sill + .3, .26, 2.6, PANE, out + .05)
    if m.detail:
        for d in (-.66, 0, .66):
            disc(m, w, s + d, 4.62 + (.32 if d == 0 else 0), .3, PANE, out + .05, 6)
        w.box(s, 4.02, width, .16, .16, trim, out=out + .08)


def quoins(m, w, a, b, tint=STONE):
    """Rusticated stone pier with sunk joints."""
    w.box((a + b) / 2, .9, b - a, .3, BELT - .9, tint)
    for i in range(9 if m.detail else 0):
        w.panel((a + b) / 2, 1.45 + i * .55, b - a, .09, JOINT, .165)


def pilasters(m, w, a, b):
    """Two panelled brick strips, broken by the stone impost."""
    if not m.detail:
        w.panel((a + b) / 2, BASE, b - a, TOP - BASE, RIB, .06)
        return
    width = (b - a - .2) / 2
    for s in (a + width / 2, b - width / 2):
        for z, h in ((BASE, IMPOST - .3 - BASE), (IMPOST + .3, 2.35)):
            w.box(s, z, width, .36, h, RIB, top=False)
            w.panel(s, z + .4, width * .42, h - .8, MOLD, .195)


def front(m, a, b, centers, piers, trim, door, lit_up, lit_low, base, posts=(), sill=None):
    """One wall of the public front. Centers and piers are wall positions."""
    w = m.wall(a, b)
    at = [0] + [(p + q) / 2 for p, q in zip(centers, centers[1:])] + [w.length]
    if m.detail:
        for i, s in enumerate(centers):
            doors = i in door
            pierced(m, w, at[i], at[i + 1], s, 0, BELT, DOOR if doors else .95, 2.65 if doors else 2.35, 5.7, base,
                    SHADE if base == STONE else MOLD)
            pierced(m, w, at[i], at[i + 1], s, BASE, TOP, 7.65, 2.45, HEAD, BRICK, MOLD)
    else:
        w.panel(w.length / 2, 0, w.length, BELT, base, 0)
        w.panel(w.length / 2, BASE, w.length, TOP - BASE, BRICK, 0)
    for i, s in enumerate(centers):
        doors = i in door
        low(m, w, s, DOOR if doors else .95, 2.65 if doors else 2.35, trim, i in lit_low, doors)
        tall(m, w, s, trim, i in lit_up)
        if m.detail:
            w.box(s, 5.65, .5, .36, .75, STONE)
            r = 1.33 if doors else 1.18
            ring(m, w, s, 5.7 - r, r + .02, r + .34, PALE if base == STONE else RIB, .05, 8)
    for p, q in piers:
        quoins(m, w, p, q)
        pilasters(m, w, p, q)
    # Stone bands run between the arches at both imposts.
    stops = sorted([(s - 1.24, s + 1.24) for s in centers])
    edge = 0
    for u, v in stops + [(w.length, 0)]:
        if u - edge > .2:
            w.box((edge + u) / 2, IMPOST - .3, u - edge, .56 if m.detail else .3, .32, STONE)
            if m.detail:
                w.box((edge + u) / 2, 3.95, u - edge, .34, .28, STONE)
        edge = v
    # Water table, at the foot of the wall, and the molded frieze.
    if m.detail:
        edge = 0
        for i, s in enumerate(centers):
            if i in door:
                w.box((edge + s - 1.33) / 2, 0, s - 1.33 - edge, .4, .9, STONE)
                edge = s + 1.33
        w.box((edge + w.length) / 2, 0, w.length - edge, .4, .9, STONE)
        n = round(w.length / .92)
        w.panel(w.length / 2, 15.52, w.length, .1, MOLD, .02)
        w.panel(w.length / 2, 16.62, w.length, .28, MOLD, .03)
        for i in range(n):
            s = (i + .5) * w.length / n
            m.quad(w.pt(s - .3, 16.1, .05), w.pt(s, 15.8, .05), w.pt(s + .3, 16.1, .05), w.pt(s, 16.4, .05), MOLD)
    else:
        w.panel(w.length / 2, 15.75, w.length, .75, MOLD, .08)
    for s in posts:
        lantern(m, w, s)


def lantern(m, w, s):
    x, y = w.xy(s, .75)
    if m.detail:
        m.beam(w.pt(s, 2.75, .1), w.pt(s, 3.05, .75), .04, IRON, 4)
    m.column(x, y, 3.05, .17, .7, GLOBE, 6 if m.detail else 4, upper=.26, cap=IRON)
    if m.detail:
        m.column(x, y, 3.75, .3, .4, IRON, 6, upper=.03, cap=False)
        m.light(x, y, 3.4, 3.2, "ffbf84")


def sweep(m, path, profile, paints):
    """A molding along a run of square corners. The wall is on the left."""
    dirs = [((c - a) / (abs(c - a) + abs(d - b)), (d - b) / (abs(c - a) + abs(d - b)))
            for (a, b), (c, d) in zip(path, path[1:])]
    offs = []
    for i in range(len(path)):
        near = {dirs[max(i - 1, 0)], dirs[min(i, len(dirs) - 1)]}
        offs.append((sum(v for _, v in near), -sum(u for u, _ in near)))
    def at(i, k):
        o, z = profile[k]
        return path[i][0] + offs[i][0] * o, path[i][1] + offs[i][1] * o, z
    for i in range(len(path) - 1):
        for k in range(len(profile) - 1):
            m.quad(at(i, k), at(i + 1, k), at(i + 1, k + 1), at(i, k + 1), paints[k])


OUTLINE = [(SOUTH, -31.5), (SOUTH, WING), (-HALF, WING), (-HALF, FRONT), (HALF, FRONT), (HALF, WING),
           (NORTH, WING), (NORTH, REAR)]


def cornice(m):
    if m.detail:
        sweep(m, OUTLINE, [(0, BELT), (.22, BELT + .1), (.32, BASE - .15), (.32, BASE), (0, BASE + .04)],
              [STONE, STONE, PALE, PALE])
        profile = [(0, 16.9), (.16, 17.0), (.16, 17.15), (.3, 17.2), (.3, 17.62), (1.02, 17.66), (1.12, 17.9),
                   (1.25, 18.0), (1.25, EAVE), (-.6, EAVE + .05)]
        paints = [MOLD, BRICK, CORNICE, CORNICE, CORNICE, CORNICE, CORNICE, EDGE, EDGE]
    else:
        sweep(m, OUTLINE, [(0, BELT), (.3, BELT + .1), (.3, BASE), (0, BASE + .04)], [STONE, STONE, PALE])
        profile = [(0, 16.9), (.3, 17.3), (1.1, 17.66), (1.25, EAVE), (-.6, EAVE + .05)]
        paints = [CORNICE, CORNICE, CORNICE, EDGE]
    sweep(m, OUTLINE, profile, paints)
    # Close the end of the return on the south wall.
    m.quad((SOUTH, -31.5, 16.9), (SOUTH, -31.5, EAVE), (SOUTH - 1.25, -31.5, EAVE), (SOUTH - 1.1, -31.5, 17.66), CORNICE)
    if not m.detail:
        return
    for a, b in zip(OUTLINE[1:], OUTLINE[2:]):
        w = m.wall(a, b)
        if w.length < 2:
            continue
        n = round(w.length / .86)
        for i in range(n):
            s = (i + .5) * w.length / n
            p = [w.pt(s + d, z, o) for d in (-.13, .13) for z, o in ((17.2, .3), (17.36, .82), (17.64, .92), (17.64, .3))]
            m.quad(p[0], p[4], p[5], p[1], CORNICE)
            m.quad(p[1], p[5], p[6], p[2], "776b60")
            m.quad(p[3], p[0], p[1], p[2], CORNICE)
            m.quad(p[4], p[7], p[6], p[5], CORNICE)


def balcony(m, w, mid, half, depth, bays):
    w.box(mid, 6.62, 2 * half, depth, .46, STONE, out=depth / 2)
    w.box(mid, BASE + .85, 2 * half, .3, .14, PALE, out=depth - .15)
    w.box(mid, BASE, 2 * half - .1, .14, .85, STONE, out=depth - .15, top=False)
    for side in (-1, 1):
        w.box(mid + side * (half - .15), BASE, .2, depth - .3, .95, STONE, out=depth / 2 - .1)
    posts = 2 * bays + 1
    for i in range(posts):
        s = mid - half + .2 + (2 * half - .4) * i / (posts - 1)
        w.box(s, BASE, .4, .4, 1.12, PALE, out=depth - .17)
        if m.detail and i < posts - 1:
            step = (2 * half - .4) / (posts - 1)
            for k in range(4):
                disc(m, w, s + step * (.2 + .2 * k), BASE + .42, .17, SHADE, depth - .06, 5)
    for i in range(bays + 1 if m.detail else 0):
        s = mid - half + .5 + (2 * half - 1) * i / bays
        p = [w.pt(s + d, z, o) for d in (-.22, .22) for z, o in ((5.7, .1), (6.2, .9), (6.62, depth - .1), (6.62, .1))]
        m.quad(p[0], p[4], p[5], p[1], STONE)
        m.quad(p[1], p[5], p[6], p[2], STONE)
        m.quad(p[3], p[0], p[1], p[2], STONE)
        m.quad(p[4], p[7], p[6], p[5], STONE)


def steps(m, x0, x1, y0, y1, side, n, rise, rails):
    """A flight against the wall. Side is 0 for Broad Street, 1 for Locust."""
    for i in range(n):
        reach = 1.0 + .3 * (n - 1 - i)
        if side:
            m.box(x0 + reach / 2, (y0 + y1) / 2, rise * i, reach, y1 - y0, rise, PALE, bottom=False)
        else:
            m.box((x0 + x1) / 2, y1 - reach / 2, rise * i, x1 - x0, reach, rise, PALE, bottom=False)
    for t in rails if m.detail else ():
        far = 1.0 + .3 * n
        p = ((x0 + 1, t, n * rise + .9), (x0 + far, t, 1.0)) if side else ((t, y1 - 1, n * rise + .9), (t, y1 - far, 1.0))
        m.beam(*p, .035, IRON, 4)
        for x, y, z in p:
            m.beam((x, y, 0), (x, y, z), .035, IRON, 4)


def flags(m, w):
    for s in (HALF - 1.5 * STEP, HALF + 1.5 * STEP):
        a, b = w.pt(s, 8.9, .1), w.pt(s, 12.6, 2.9)
        m.beam(a, b, .06, IRON, 5 if m.detail else 3)
        # The cloth hangs from the upper part of the pole.
        def at(u, v):
            t = .52 + .46 * u
            p = [q + (r - q) * t for q, r in zip(a, b)]
            return p[0] + .12 * sin(5 * v), p[1], p[2] - 2.3 * v
        n = 7
        for i in range(n):
            tint = "b33a3f" if i % 2 == 0 else "ece6da"
            for back in (False, True):
                q = [at(i / n, 0), at(i / n, 1), at((i + 1) / n, 1), at((i + 1) / n, 0)]
                m.quad(*(q[::-1] if back else q), tint)
        for dx in (-.03, .03):
            q = [at(.45, 0), at(.45, .42), at(1, .42), at(1, 0)]
            q = [(x + dx, y, z) for x, y, z in q]
            m.quad(*(q[::-1] if dx > 0 else q), "35466f")


def attic(m):
    """Low brick parapet over the middle bays, with a blank gabled panel."""
    y, d = FRONT + .3, .6
    m.box(0, y, EAVE, 27.6, d, 1.55, BRICK, top=False, bottom=False)
    m.box(0, y, 19.75, 27.7, d + .16, .15, EDGE)
    for side in (-1, 1):
        m.box(side * 12.6, y + .2, EAVE, 2.7, 1.0, 1.95, RIB, bottom=False)
        m.box(side * 12.6, y + .2, 20.15, 2.95, 1.25, .15, EDGE)
        for x in (3.0, 7.7):
            m.box(side * x, y - .02, EAVE, .75, d + .2, 1.8, RIB, bottom=False)
            m.box(side * x, y - .02, 20.0, .9, d + .36, .12, EDGE)
    gable = [(-2.7, EAVE), (2.7, EAVE), (2.7, 19.95), (0, 20.7), (-2.7, 19.95)]
    for k, (yy, flip) in enumerate(((FRONT - .08, 1), (FRONT + .62, 0))):
        p = [(x, yy, z) for x, z in gable]
        p = p if flip else p[::-1]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i + 1], BRICK)
    for side in (-1, 1):
        q = [(0, FRONT - .22, 20.8), (side * 2.8, FRONT - .22, 20.02), (side * 2.8, FRONT + .7, 20.02), (0, FRONT + .7, 20.8)]
        m.quad(*(q[::-1] if side < 0 else q), EDGE)
        e = [(0, FRONT - .22, 20.62), (side * 2.8, FRONT - .22, 19.84), (side * 2.8, FRONT - .22, 20.02), (0, FRONT - .22, 20.8)]
        m.quad(*(e if side > 0 else e[::-1]), EDGE)
    p = [(x, FRONT - .12, z) for x, z in ((-2.1, 18.65), (2.1, 18.65), (2.1, 19.7), (0, 20.3), (-2.1, 19.7))]
    for i in range(1, 4):
        m.tri(p[0], p[i], p[i + 1], STONE)


def slope(x, y):
    """Height of the main hipped roof."""
    return min(RIDGE - .46 * abs(x), RIDGE - .476 * max(0, -13.3 - y))


PROFILE = [(-25.2, 17.1), (-15.7, 21.1), (-15.7, 26.0), (-5.6, 26.2), (0, 28.15), (5.6, 26.2), (10.2, 26.05),
           (14.9, 23.1), (14.9, 21.2), (21.4, EAVE + .05)]


def roofs(m):
    e, y = 21.4, -34.1
    low = EAVE + .05
    m.tri((-e, y, low), (e, y, low), (0, -13.3, RIDGE), ROOF)
    m.quad((e, y, low), (e, STAGE, low), (0, STAGE, RIDGE), (0, -13.3, RIDGE), ROOF)
    m.quad((-e, STAGE, low), (-e, y, low), (0, -13.3, RIDGE), (0, STAGE, RIDGE), ROOF)
    m.quad((-HALF, FRONT + .2, low), (HALF, FRONT + .2, low), (HALF, y, low), (-HALF, y, low), DECK)
    # Narrow eave on the plain south side.
    m.box(-21.95, (STAGE - 31.5) / 2, 17.98, 1.3, STAGE + 31.5, .3, EDGE)
    # Raised roof behind the rooftop plant on the south slope.
    def lift(x, y):
        return (x, y, min(slope(x, y) + 1.25, 25.5))
    a, b, c, d, f = lift(-21.9, -16.2), lift(-8.7, -16.2), (-5.8, -16.2, 25.45), (-5.8, -11.8, 25.45), lift(-21, -3.4)
    m.quad(a, b, lift(-8.7, -8.9), f, ROOF)
    m.quad(b, c, d, lift(-8.7, -8.9), ROOF)
    m.quad(a, (-21.9, -16.2, 18.1), (-5.8, -16.2, 25.3), c, SLOPE)
    m.quad(d, (-5.8, -11.8, 25.3), (-21, -3.4, 18.3), f, SLOPE)
    m.quad((-21.9, -3.4, 18.1), (-21.9, -16.2, 18.1), a, f, SLOPE)
    # The stage house, drawn from its cross section.
    paints = [ROOF, BRICK, DECK, SLOPE, SLOPE, DECK, SLOPE, SLOPE, ROOF]
    for (a, za), (b, zb), tint in zip(PROFILE, PROFILE[1:], paints):
        m.quad((b, STAGE, zb), (b, REAR, zb), (a, REAR, za), (a, STAGE, za), tint)
        if b - a > .01:
            m.quad((b, REAR, 0), (a, REAR, 0), (a, REAR, za), (b, REAR, zb), BRICK)
            m.quad((a, STAGE, 17), (b, STAGE, 17), (b, STAGE, zb), (a, STAGE, za), BRICK)
    # Fire wall between the house and the stage.
    for side in (-1, 1):
        a, b, z, t = side * 21.9, 0, 19.3, 29.0
        for yy, flip in ((STAGE - .25, side > 0), (STAGE + .35, side < 0)):
            q = [(b, yy, 17), (a, yy, 17), (a, yy, z), (b, yy, t)]
            m.quad(*(q if flip else q[::-1]), BRICK)
        q = [(b, STAGE - .32, t), (a, STAGE - .32, z), (a, STAGE + .42, z), (b, STAGE + .42, t)]
        m.quad(*(q if side > 0 else q[::-1]), EDGE)
        e = [(a, STAGE - .25, 17.5), (a, STAGE + .35, 17.5), (a, STAGE + .35, z), (a, STAGE - .25, z)]
        m.quad(*(e if side > 0 else e[::-1]), BRICK)
    # Tall screen at the southwest corner of the stage roof.
    m.box(-15.5, 34, 20, .4, 6, 12.1, BRICK, bottom=False)
    m.box(-12, 36.8, 25.9, 7, .4, 6.2, BRICK, bottom=False)
    # Skylights, dormers and the hatch behind the front parapet.
    for yy in (17.5, 22.2, 26.8, 32.3):
        for x in (-8, 7.8):
            m.box(x, yy, 26.0, 2.0, 1.7, .55, TRIM, top=glass("a9bcc2"), bottom=False)
    m.box(18.6, -3.6, 18.6, 4.0, 4.3, 2.75, metal("8f8f88"), top=ROOF, bottom=False)
    m.box(17.6, -11.6, 19, 1.3, 1.6, 2.7, SLOPE, bottom=False)
    m.box(0, -31.8, 19, 1.6, 1.2, 2.15, metal("8f8f88"), bottom=False)


def cupola(m):
    """Octagonal ventilator on the ridge above the auditorium."""
    x, y, n = 0, -.8, 8
    ph = pi / 8
    m.column(x, y, 26.6, 3.0, 1.5, CREAM, n, cap=False, phase=ph)
    m.column(x, y, 28.1, 2.7, 3.7, CREAM, n, cap=False, phase=ph)
    m.column(x, y, 31.8, 2.85, .5, CREAM, n, upper=3.55, cap=False, phase=ph)
    m.column(x, y, 32.3, 3.65, .35, CREAM, n, cap=False, phase=ph)
    m.column(x, y, 32.65, 3.65, 1.0, "cfc79f", n, upper=.25, phase=ph)
    pts = [(x + 2.7 * cos(ph + tau * i / n), y + 2.7 * sin(ph + tau * i / n)) for i in range(n)]
    for w in m.walls(pts):
        s = w.length / 2
        w.arch(s, 28.7, 1.35, 2.8, "57564c", .05, 6 if m.detail else 3)
        for i in range(7 if m.detail else 0):
            w.panel(s, 28.85 + i * .3, 1.3, .07, "9c9678", .08)
    if m.detail:
        for px, py in [(x + 3.1 * cos(tau * i / 16), y + 3.1 * sin(tau * i / 16)) for i in range(16)]:
            m.box(px, py, 31.95, .22, .22, .35, "a89f7c", top=False)


def plant(m):
    """Brick service tower on the south side, with rooftop machinery."""
    x0, x1, y0, y1 = -28.1, -21.9, -15.3, 1.2
    m.box((x0 + x1) / 2, (y0 + y1) / 2, 0, x1 - x0, y1 - y0, 21.5, BRICK, top=DECK, bottom=False)
    m.box(-25, -13.2, 21.5, 6.2, 4.0, 1.3, BRICK, top=DECK, bottom=False)
    m.box(-24.6, -7, 21.5, 5.4, 7.2, 3.7, metal("8b908f"), top=metal("a5aaa8"), bottom=False)
    for y in (-8.8, -5.2):
        m.column(-24.2, y, 25.2, 1.55, 1.0, metal("b8bcba"), 12 if m.detail else 6, cap="3e4345")
    if m.detail:
        w = m.wall((-27.3, -3.4), (-27.3, -10.6))
        for i in range(8):
            w.panel(3.6, 21.8 + i * .42, 6.9, .16, "5e6463", .04)


def plain(m):
    """South and rear walls, in ordinary brick with closed openings."""
    y0, y1 = WING, STAGE
    m.quad((SOUTH, y1, 0), (SOUTH, y0, 0), (SOUTH, y0, EAVE), (SOUTH, y1, EAVE), BRICK)
    m.quad((-25.1, STAGE, 0), (SOUTH, STAGE, 0), (SOUTH, STAGE, 18.4), (-25.1, STAGE, 17.1), BRICK)
    m.quad((-25.1, REAR, 0), (-25.1, STAGE, 0), (-25.1, STAGE, 17.1), (-25.1, REAR, 17.1), BRICK)
    m.box(-25.1, (STAGE + REAR) / 2, 16.95, .5, REAR - STAGE, .22, EDGE)
    w = m.wall((SOUTH, y1), (SOUTH, y0))
    # Wall positions run from the stage toward Broad Street.
    for j, s in enumerate((35.5, 39.3, 43.1, 46.1, 9.7, 5.2)):
        for k, (z, h) in enumerate(((2.6, 2.4), (7.7, 3.3), (12.2, 2.0), (15.0, 1.7))):
            lit = (j, k) in ((3, 1), (1, 2), (4, 1))
            shut = (j + k) % 3 and not lit
            if m.detail:
                w.box(s, z - .16, 1.6, .24, .16, STONE)
            if k == 0:
                w.arch(s, z, 1.3, h, "6a4438", .04, 6 if m.detail else 3)
            else:
                w.panel(s, z, 1.25, h, LAMP if lit else "6a4438" if shut else PANE, .04)
    w = m.wall((-25.1, REAR), (-25.1, STAGE))
    for s in (4, 9.7, 15.4, 20.5):
        w.panel(s, 10.6, 1.4, 2.6, "6a4438", .04)
    w = m.wall((10, REAR), (-25.1, REAR))
    for s in (6, 13, 20, 27):
        for z in (6.5, 12.5):
            w.panel(s, z, 1.4, 2.4, LAMP if (s, z) == (20, 6.5) else "6a4438", .04)


def build(m):
    # Broad Street: the south wing, the five-arch center and the north wing.
    front(m, (SOUTH, WING), (-HALF, WING), [5.15], [(0, 2.3)], TRIM, (), (0,), (), STONE)
    front(m, (-HALF, FRONT), (HALF, FRONT), [HALF + STEP * i for i in range(-2, 3)],
          [(.05, 2.3), (25.2, 27.45)], TRIM, range(5), (1, 2, 4), (0, 2, 3), STONE,
          [HALF + STEP * (i - 2.5) for i in range(6)])
    front(m, (HALF, WING), (NORTH, WING), [2.85], [(5.3, 7.6)], TRIM, (), (), (0,), STONE)
    for x in (-HALF, HALF):
        p = [(x, WING, 0), (x, FRONT, 0), (x, FRONT, TOP), (x, WING, TOP)]
        q = [(a, b, min(z, BELT)) for a, b, z in p]
        r = [(a, b, max(z, BELT)) for a, b, z in p]
        for ring_, tint in ((q, STONE), (r, BRICK)):
            m.quad(*(ring_ if x < 0 else ring_[::-1]), tint)
    # Locust Street: three, seven and three bays between paired pilasters.
    mid = MID - WING
    centers = [mid + STEP * i for i in range(-3, 4)]
    ends = [21.05, 25.5, 29.95]
    centers = sorted(centers + [mid + s * e for e in ends for s in (-1, 1)])
    piers = [(0, 2.4), (mid - 18.75, mid - 16.4), (mid + 16.4, mid + 18.75), (2 * mid - 2.4, 2 * mid)]
    front(m, (NORTH, WING), (NORTH, REAR), centers, piers, DARK, range(4, 9), (0, 5, 10), (1, 5, 7), BRICK,
          [(centers[i] + centers[i + 1]) / 2 for i in (0, 1, 10, 11)])
    south = m.wall((-HALF, FRONT), (HALF, FRONT))
    balcony(m, south, HALF, 12.3, 1.5, 5)
    balcony(m, m.wall((NORTH, WING), (NORTH, REAR)), mid + .4, 12.1, 1.35, 5)
    steps(m, -13.2, 13.2, 0, FRONT, 0, 6, .175, (-9.1, -4.5, 0, 4.5, 9.1))
    steps(m, NORTH, 0, MID - 11.2, MID + 11.2, 1, 3, .35, (-7.7, -3.1, 1.4, 5.9, 10.5))
    flags(m, south)
    cornice(m)
    attic(m)
    plain(m)
    roofs(m)
    cupola(m)
    plant(m)
