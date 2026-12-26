"""The Arts House (Old Parliament House), Singapore.

The origin is where the long axis crosses the axis of the entrance portico.
The portico faces Old Parliament Lane on the negative Y side, and the taller
north block stands at positive X. Plan extents follow two machine-inferred
Open Buildings footprints. Heights, the west wing and the tower are estimates.
"""
from math import cos, pi, sin
from zlib import crc32

from art import glass, metal, rectangle, shingle, warm, washed

OUTLINE = [(-37, -7.5), (-15.6, -7.5), (-15.6, -16.1), (-7.7, -16.1), (-7.7, -19.5), (7.7, -19.5),
           (7.7, -16.1), (15.6, -16.1), (15.6, -10.7), (32, -10.7), (32, -7), (41, -7),
           (41, 7), (32, 7), (32, 10.7), (15.6, 10.7), (15.6, 16.1), (7.7, 16.1),
           (7.7, 19.5), (-7.7, 19.5), (-7.7, 16.1), (-15.6, 16.1), (-15.6, 7.5), (-37, 7.5)]

PLACE = dict(
    name="The Arts House",
    at=[103.85111503, 1.28868888],
    angle=55.02,
    group="attraction",
    view=[1, -2, 7, 19.25, 58, -20],
    detail=70,
    replace=[OUTLINE],
    lot=dict(ground=[[-38, -8.5], [-16.6, -8.5], [-16.6, -17.1], [-8.7, -17.1], [-8.7, -20.7], [8.7, -20.7],
                     [8.7, -17.1], [16.6, -17.1], [16.6, -12], [33, -12], [33, -8], [42, -8],
                     [42, 8], [33, 8], [33, 11.7], [16.6, 11.7], [16.6, 17.1], [8.7, 17.1],
                     [8.7, 20.5], [-8.7, 20.5], [-8.7, 17.1], [-16.6, 17.1], [-16.6, 8.5], [-38, 8.5]],
             surface="plaza"),
)

WHITE = "f1efe9"
TRIM = "faf8f2"
SHADE = "cfccc4"
JOINT = "c3c0b8"
YELLOW = "f0d798"
CREAM = "eadcae"
LOUVRE = "d8c891"
TILE = shingle("a5523a")
RIDGE = "8e4632"
DECK = "a9a8a2"
PAVING = "b98672"
LIT_FLOOR = washed("946a42")      # loggia paving under its lanterns
FLOOD = washed("f6f2e8")          # portico stone, floodlit after dark
GLOW = washed("efd9a8")           # lamplit walls behind the arches
PANE = glass("39444b")
LAMP = warm("4a4a42")
IRON = metal("c9ccca")

FLOOR = 5.0                      # top of the rusticated storey
ORDER, FRIEZE, CORNICE = 9.6, 10.25, 10.7
PARAPET, ROOF = 12.0, 10.9
P_ORDER, P_CORNICE, APEX = 11.2, 12.9, 16.9

# The two-storey mass. Porticoes and the north block are separate.
MASS = [(-37, -7.5), (-15.6, -7.5), (-15.6, -16.1), (15.6, -16.1), (15.6, -10.7), (23.4, -10.7),
        (23.4, -11.1), (27.8, -11.1), (27.8, -10.7), (32, -10.7), (32, 10.7), (27.8, 10.7),
        (27.8, 11.1), (23.4, 11.1), (23.4, 10.7), (15.6, 10.7), (15.6, 16.1), (-15.6, 16.1),
        (-15.6, 7.5), (-37, 7.5)]
NORTH = [(32, -7), (41, -7), (41, 7), (32, 7)]


def lamp(*key):
    """About a quarter of the rooms are in use, the same ones at any distance."""
    return LAMP if crc32(repr(key).encode()) % 100 < 27 else PANE


def grow(ring, d):
    """Offset a ring of square corners outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        ux, uy = (x > a) - (x < a), (y > b) - (y < b)
        vx, vy = (c > x) - (c < x), (e > y) - (e < y)
        out.append((x + d * (uy + vy), y - d * (ux + vx)))
    return out


def crown(m, ring, order, frieze, cornice, top, deck, tint=DECK, out=.5):
    """Entablature, projecting cornice and panelled parapet around a mass."""
    g = lambda d: grow(ring, d)
    m.sides(g(.1), order, g(.1), frieze, WHITE)
    m.sides(g(.1), frieze, g(out), frieze + .06, SHADE)
    m.sides(g(out), frieze + .06, g(out), cornice - .12, TRIM)
    m.sides(g(out), cornice - .12, g(.02), cornice, SHADE)
    m.sides(g(0), cornice, g(0), top, WHITE)
    m.sides(g(0), top, g(-.4), top, TRIM)
    inner = g(-.4)
    m.sides(inner[::-1], deck, inner[::-1], top, SHADE)
    m.cap(inner, deck, tint)
    if not m.detail:
        return
    m.sides(g(.16), order, g(.16), order + .14, TRIM)
    m.sides(g(.07), top - .2, g(.07), top - .02, TRIM)
    for w in m.walls(g(.1)):
        n = round(w.length / .55)
        for i in range(n):
            w.panel((i + .5) * w.length / n, frieze - .2, .24, .19, JOINT, .03)
    for w in m.walls(ring):
        n = max(1, round(w.length / 4))
        if w.length > 3:
            for i in range(n + 1):
                s = min(max(i * w.length / n, .35), w.length - .35)
                w.box(s, cornice, .6, .2, top - cornice + .1, TRIM)


def leaf_shape(w, s, z, width, h, rise, tint, out, n):
    """A panel with a round or segmental head."""
    w.panel(s, z, width, h - rise, tint, out)
    p = [w.pt(s + width / 2 * cos(pi * i / n), z + h - rise + rise * sin(pi * i / n), out) for i in range(n + 1)]
    for a, b in zip(p[1:], p[2:]):
        w.model.tri(p[0], a, b, tint)


def window(m, w, s, z, width, h, rise, key, shutters=0, sill=True, tint=TRIM):
    """Arched frame, louvred head and a pair of casements."""
    n = 8 if m.detail else 3
    leaf_shape(w, s, z, width + .5, h + .25, rise + .2, tint, .05, n)
    head = max(rise, h * .24)
    leaf_shape(w, s, z, width, h, rise, LOUVRE, .09, n)
    clear = width - 2 * shutters
    w.panel(s, z + .06, clear - .1, h - head - .1, lamp(*key), .12)
    if m.detail:
        w.panel(s, z, .09, h - head, CREAM, .15)
        for i in (1, 2):
            w.panel(s, z + (h - head) * i / 3, clear, .05, CREAM, .14)
        w.panel(s, z + h - head - .08, width, .12, CREAM, .15)
        for i in range(1, 3):
            w.panel(s, z + h - head + i * rise * .27, width * .72, .04, "b9a970", .11)
        for side in (-1, 1) if shutters else ():
            for i in range(5):
                w.panel(s + side * (width - shutters) / 2, z + .3 + i * (h - head) / 5.3, shutters * .75, .05,
                        "b9a970", .11)
        if sill:
            w.box(s, z - .16, width + .7, .3, .14, TRIM)
            w.panel(s, z - .75, width + .5, .55, WHITE, .05)


def pilaster(m, w, s, z, top, width=.52, depth=.2):
    if m.detail:
        w.box(s, z, width + .18, depth + .16, .22, TRIM)
        w.box(s, z + .22, width, depth, top - z - .82, TRIM, top=False)
        w.box(s, top - .6, width + .06, depth + .06, .3, SHADE)
        w.box(s, top - .32, width + .24, depth + .22, .32, TRIM)
    else:
        w.panel(s, z, width, top - z, TRIM, .11)


def rustic(m, w, holes=(), top=FLOOR, plain=False):
    """Channelled masonry, with real openings where the arcade is open."""
    if not plain:
        w.panel(w.length / 2, 0, w.length, top, WHITE, 0)
    if m.detail:
        w.box(w.length / 2, top - .42, w.length + .16, .16, .42, TRIM)
        for i in range(9):
            z = .55 + i * .44
            at = 0
            for s, width, h in list(holes) + [(w.length + .3, .6, 9)]:
                if z > h - .15:
                    continue
                if s - width / 2 - at > .1:
                    w.panel((at + s - width / 2) / 2, z, s - width / 2 - at, .06, JOINT, .03)
                at = s + width / 2
        for s, width, h in holes:
            for k in range(-2, 3):
                x, dx = s + k * width * .19, k * .09
                z = h + .1 - abs(k) * .06 * width
                m.quad(w.pt(x - .03, z, .03), w.pt(x + .03, z, .03), w.pt(x + dx + .03, 4.5, .03),
                       w.pt(x + dx - .03, 4.5, .03), JOINT)


def arcade(m, w, holes, top=FLOOR, depth=.75):
    """A wall pierced by flat-headed elliptical arches: (centre, width, crown)."""
    n = 8 if m.detail else 4
    at = 0
    for s, width, h in holes:
        r, rise = width / 2, min(width * .42, 1.05)
        w.panel((at + s - r) / 2, 0, s - r - at, top, WHITE, 0)
        at = s + r
        arc = [(s - r * cos(pi * i / n), h - rise + rise * sin(pi * i / n)) for i in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, top), w.pt(a, top), WHITE)
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, za, -depth), w.pt(b, zb, -depth), SHADE)
        z = h - rise
        m.quad(w.pt(s - r, 0), w.pt(s - r, z), w.pt(s - r, z, -depth), w.pt(s - r, 0, -depth), SHADE)
        m.quad(w.pt(s + r, 0, -depth), w.pt(s + r, z, -depth), w.pt(s + r, z), w.pt(s + r, 0), SHADE)
    w.panel((at + w.length) / 2, 0, w.length - at, top, WHITE, 0)
    rustic(m, w, holes, top, plain=True)


def upper(m, w, bays, key, narrow=False, ends=True):
    """The yellow piano nobile between white pilasters."""
    w.panel(w.length / 2, FLOOR, w.length, ORDER - FLOOR, YELLOW, 0)
    for i in range(bays):
        s = (i + .5) * w.length / bays
        if narrow:
            window(m, w, s, 5.95, 1.0, 2.95, .5, (key, i))
        else:
            window(m, w, s, 5.9, 2.0, 2.95, .45, (key, i), .42)
    for i in range(bays + 1):
        if ends or 0 < i < bays:
            s = min(max(i * w.length / bays, .32), w.length - .32)
            pilaster(m, w, s, FLOOR, ORDER)


def ground_windows(m, w, bays, key, doors=()):
    for i in range(bays):
        s = (i + .5) * w.length / bays
        if i in doors:
            leaf_shape(w, s, .3, 2.2, 3.35, .75, CREAM, .06, 8 if m.detail else 3)
            if m.detail:
                w.panel(s, .3, .06, 2.5, "a99c70", .1)
                for d in (-.52, .52):
                    for z in (.5, 1.7):
                        w.panel(s + d, z, .7, .95, "dccb95", .09)
                w.box(s, 0, 2.8, 1.0, .15, PAVING, out=.5)
                w.box(s, .15, 2.5, .6, .15, PAVING, out=.3)
        else:
            window(m, w, s, 1.15, 1.9, 2.45, .6, (key, "g", i), .4, sill=False, tint=WHITE)


def mass(m):
    """Outer walls of the cross-shaped two-storey house."""
    for i, w in enumerate(m.walls(MASS)):
        (ax, ay), (bx, by) = w.a, w.b
        east = ay + by < 0
        if w.length < 1:
            w.panel(w.length / 2, 0, w.length, ORDER, WHITE, 0)
        elif abs(ay) == abs(by) == 16.1:
            # The loggia runs either side of the portico.
            for j, (a, b) in enumerate(((0, 7.9), (23.3, 31.2))):
                part = m.wall(w.xy(a), w.xy(b))
                holes = [(1.45 + k * 2.5, 1.6, 3.55) for k in range(3)]
                if east:
                    arcade(m, part, holes)
                else:
                    rustic(m, part)
                    ground_windows(m, part, 2, (i, j))
                upper(m, part, 3, (i, j), narrow=True)
        elif abs(ax) == abs(bx) == 15.6 and east:
            # Returns of the loggia, each with one wide arch by the corner.
            corner = w.length - 2.35 if ay > by else 2.35
            arcade(m, w, [(corner, 2.7, 3.7)])
            if w.length > 6:
                window(m, w, w.length - corner - .2, 1.15, 1.9, 2.45, .6, (i, "g"), .4, sill=False, tint=WHITE)
            upper(m, w, 2 if w.length > 6 else 1, i)
        elif abs(ax - bx) < .1 and ax == 32:
            for a, b in ((0, 3.7), (17.7, 21.4)):
                part = m.wall(w.xy(a), w.xy(b))
                rustic(m, part)
                ground_windows(m, part, 1, (i, a))
                upper(m, part, 1, (i, a))
        else:
            bays = max(1, round(w.length / 4.1))
            doors = {4.4: (0,), 4.2: (0,)}.get(round(w.length, 1), ()) if east else ()
            if ax == bx == -37:
                bays, doors = 3, (1,)
            rustic(m, w)
            ground_windows(m, w, bays, i, doors)
            upper(m, w, bays, i)
    crown(m, MASS, ORDER, FRIEZE, CORNICE, PARAPET, ROOF)


def loggia(m):
    """Floor, ceiling and back wall behind the open arches."""
    back, front = -12, -16.1
    m.quad((-15.5, -16, .2), (15.5, -16, .2), (15.5, back, .2), (-15.5, back, .2), LIT_FLOOR)
    m.quad((-7.6, -19.4, .2), (7.6, -19.4, .2), (7.6, -16, .2), (-7.6, -16, .2), LIT_FLOOR)
    m.quad((-15.5, back, 4.45), (15.5, back, 4.45), (15.5, -16, 4.45), (-15.5, -16, 4.45), WHITE)
    m.quad((-7.6, -16, 4.45), (7.6, -16, 4.45), (7.6, -19.4, 4.45), (-7.6, -19.4, 4.45), WHITE)
    w = m.wall((-15.5, back), (15.5, back))
    w.panel(15.5, 0, 31, 4.5, GLOW, 0)
    n = 8 if m.detail else 3
    for i, x in enumerate((-12.9, -9.7, -4.65, 4.65, 9.7, 12.9)):
        leaf_shape(w, 15.5 + x, .15, 1.8, 3.2, .7, CREAM, .05, n)
        leaf_shape(w, 15.5 + x, .5, 1.3, 2.6, .5, LAMP if i in (0, 3, 5) else PANE, .09, n)
        if m.detail:
            w.panel(15.5 + x, .5, .07, 2.6, CREAM, .12)
    leaf_shape(w, 15.5, .1, 3.2, 3.6, .9, TRIM, .05, n)
    leaf_shape(w, 15.5, .1, 2.6, 3.3, .8, LAMP, .09, n)
    for x in (-7.7, 7.7) if m.detail else ():
        m.box(x, front, .1, 1.1, .8, 4.4, WHITE, top=False, bottom=False)
    for x in (-11.6, 11.6):
        m.light(x, -14.2, 3.9, 3.4, "ffc27a")
    m.light(0, -17.2, 4.1, 5.0, "ffc98a")


def portico(m, side):
    """The pedimented centre. The west front repeats it in plainer form."""
    f = lambda x, y: (x * side, y * side)
    y = -19.5
    stone = FLOOD if side > 0 else TRIM
    wall = lambda a, b: m.wall(f(*a), f(*b))
    ring = [f(-7.7, y), f(7.7, y), f(7.7, -8.2), f(-7.7, -8.2)]
    w = wall((-7.7, y), (7.7, y))
    mid = w.length / 2
    holes = [(mid - 4.65, 2.35, 3.7), (mid, 3.9, 3.8), (mid + 4.65, 2.35, 3.7)]
    if side > 0:
        arcade(m, w, holes, depth=.9)
    else:
        rustic(m, w)
        ground_windows(m, w, 3, "west", (1,))
    for a, b in (((7.7, y), (7.7, -16.1)), ((-7.7, -16.1), (-7.7, y))):
        rustic(m, wall(a, b))
    m.sides(ring, FLOOR, ring, P_ORDER, YELLOW)

    # Three-part window between paired columns.
    for s in (-4.65, 4.65):
        window(m, w, mid + s, 6.35, 1.35, 3.0, .67, ("p", side, s))
        if m.detail:
            w.box(mid + s, 9.35, .28, .3, .5, TRIM)
    window(m, w, mid, 6.35, 1.95, 3.75, .97, ("p", side, 0))
    for s in (-1.62, 1.62):
        w.panel(mid + s, 6.2, 1.05, 2.95, TRIM, .05)
        w.panel(mid + s, 6.4, .42, 2.4, lamp("p", side, 0), .12)
        if m.detail:
            w.box(mid + s, 8.95, 1.25, .34, .26, TRIM)
            for d in (-.42, .42):
                w.box(mid + s + d, 6.3, .2, .26, 2.65, TRIM, top=False)
    if m.detail:
        w.box(mid, 10.1, .34, .32, .55, TRIM)

    for s in (.42, 14.98):
        w.box(s, FLOOR, .8, .5, P_ORDER - FLOOR, stone, out=.02, top=False)
    for s in (1.42, 4.6, 5.52, 9.88, 10.8, 13.98):
        x, yy = w.xy(s, .16)
        if m.detail:
            m.column(x, yy, FLOOR, .44, .22, TRIM, 10)
            m.column(x, yy, FLOOR + .22, .35, 5.13, stone, 10, upper=.31, cap=False)
            m.column(x, yy, 10.35, .32, .6, SHADE, 8, upper=.47, cap=False)
            for a in range(4):
                t = pi * a / 2 + pi / 4
                m.box(x + .36 * cos(t), yy + .36 * sin(t), 10.62, .16, .16, .3, TRIM, w.angle + pi / 4)
            m.box(x, yy, 10.95, .92, .92, .25, TRIM, w.angle)
        else:
            m.column(x, yy, FLOOR, .34, P_ORDER - FLOOR, stone, 5, cap=False)
    for a, b in (((7.7, y), (7.7, -16.1)), ((-7.7, -16.1), (-7.7, y))):
        t = wall(a, b)
        for s in (.3, t.length - .3) if m.detail else ():
            t.box(s, FLOOR, .6, .24, P_ORDER - FLOOR, TRIM, top=False)

    # Entablature with an empty sign panel, then the pediment.
    g = lambda d: grow(ring, d)
    m.sides(g(.28), P_ORDER, g(.28), 12.3, WHITE)
    w.panel(mid, P_ORDER, w.length + .56, 12.3 - P_ORDER, stone, .29)
    m.sides(ring, P_ORDER, g(.28), P_ORDER, SHADE)
    m.sides(g(.28), 12.3, g(.8), 12.42, SHADE)
    m.sides(g(.8), 12.42, g(.8), P_CORNICE, TRIM)
    if m.detail:
        w.panel(mid, 11.52, 11.4, .55, SHADE, .31)
        w.panel(mid, 11.57, 11.3, .45, TRIM, .33)
        for i in range(32):
            w.panel(.2 + i * 15 / 31, 12.1, .24, .18, JOINT, .32)
    e, back = 8.5, -7.4
    q = lambda x, yy, z: (*f(x, yy), z)
    z0 = P_CORNICE
    front = y - .8
    m.tri(q(-7.9, y + .05, z0), q(7.9, y + .05, z0), q(0, y + .05, APEX - .45), stone)
    m.quad(q(-e, front, z0), q(e, front, z0), q(e, y + .05, z0), q(-e, y + .05, z0), SHADE)
    for s in (-1, 1):
        a, b = (s * e, z0), (0, APEX)
        lo = (s * (e - 1.15), z0)
        face = [q(lo[0], front, lo[1]), q(a[0], front, a[1]), q(0, front, APEX), q(0, front, APEX - .55)]
        m.quad(*(face if s > 0 else face[::-1]), TRIM)
        soffit = [q(lo[0], front, z0), q(0, front, APEX - .55), q(0, y + .05, APEX - .55), q(lo[0], y + .05, z0)]
        m.quad(*(soffit if s > 0 else soffit[::-1]), SHADE)
        # White raking coping, then clay tile running back to a gable by the middle roof.
        for y0, y1, tint in ((front, y + .35, TRIM), (y + .35, back, TILE)):
            r = [q(a[0], y0, z0), q(a[0], y1, z0), q(0, y1, APEX), q(0, y0, APEX)]
            m.quad(*(r if s > 0 else r[::-1]), tint)
        if m.detail:
            for i in range(14):
                t = (i + .7) / 14.5
                x, z = lo[0] * (1 - t), z0 + (APEX - .6 - z0) * t
                w.panel(mid + x, z - .22, .22, .17, JOINT, -.03)
    m.tri(q(e, back, z0), q(-e, back, z0), q(0, back, APEX), WHITE)
    if m.detail:
        m.beam(q(0, y + .4, APEX), q(0, back, APEX), .12, RIDGE, 4)
        for i in range(11):
            t = pi * (i + .5) / 11
            r0, r1 = 1.75, 2.5
            zz = lambda r: 13.3 + r * sin(t) * .93
            if zz(r1) < APEX - 1.0 - abs(r1 * cos(t)) * .46 + .4:
                m.beam(q(r0 * cos(t), y - .01, zz(r0)), q(r1 * cos(t), y - .01, zz(r1)), .03, JOINT, 3)
    leaf_shape(w, mid, 13.15, 3.3, 1.65, 1.6, TRIM, .0, 10 if m.detail else 4)
    leaf_shape(w, mid, 13.25, 2.8, 1.35, 1.3, LOUVRE, .04, 10 if m.detail else 4)
    if m.detail:
        for i in range(5):
            w.panel(mid, 13.4 + i * .22, 2.5 - i * i * .09, .05, "b9a970", .07)
        for s in (-.55, .55):
            w.panel(mid + s, 13.25, .08, 1.2, CREAM, .09)


def gable(m, x0, x1, half, eave, ridge, y=0):
    """A pitched roof along the long axis."""
    m.quad((x0, y - half, eave), (x1, y - half, eave), (x1, y, ridge), (x0, y, ridge), TILE)
    m.quad((x1, y + half, eave), (x0, y + half, eave), (x0, y, ridge), (x1, y, ridge), TILE)
    if m.detail:
        m.beam((x0, y, ridge), (x1, y, ridge), .13, RIDGE, 4)


def roofs(m):
    gable(m, -32.6, 27, 6.4, 11.4, 15.7)
    for s in (-1, 1):
        a, b = -6.4 * s, s
        m.quad(*[(-32.6, a, ROOF), (31.6, a, ROOF), (31.6, a, 11.4), (-32.6, a, 11.4)][::b], SHADE)
    # Hipped against the taller north block.
    m.tri((27, -6.4, 11.4), (31.6, -6.4, 11.4), (27, 0, 15.7), TILE)
    m.tri((31.6, 6.4, 11.4), (27, 6.4, 11.4), (27, 0, 15.7), TILE)
    m.tri((31.6, -6.4, 11.4), (31.6, 6.4, 11.4), (27, 0, 15.7), TILE)
    # White coped gable towards the river, then the small south pediment.
    x = -32.75
    m.quad((x, 6.5, 10.9), (x, -6.5, 10.9), (x, -6.5, 11.7), (x, 6.5, 11.7), WHITE)
    m.tri((x, 6.5, 11.7), (x, -6.5, 11.7), (x, 0, 16.0), WHITE)
    for s in (-1, 1):
        m.beam((x + .1, s * 6.6, 11.65), (x + .1, 0, 16.0), .2, TRIM, 4)
    x, half, z0, z1 = -37.5, 4.2, CORNICE, 13.5
    m.quad((x + .4, half, z0), (x + .4, -half, z0), (x + .4, 0, z1 - .3), (x + .4, 0, z1 - .3), WHITE)
    for s in (-1, 1):
        r = [(x, s * (half + .4), z0), (-32.8, s * (half + .4), z0), (-32.8, 0, z1), (x, 0, z1)]
        m.quad(*(r if s < 0 else r[::-1]), TILE)
        m.beam((x + .1, s * (half + .4), z0), (x + .1, 0, z1), .22, TRIM, 4)
    w = m.wall((x + .4, half), (x + .4, -half))
    leaf_shape(w, half, 11.1, 1.3, .9, .6, LOUVRE, .04, 6 if m.detail else 3)


def tower(m):
    """The square lantern tower with three pairs of louvred arches a side."""
    h = 4.0
    ring = rectangle(0, 0, 2 * h, 2 * h)
    m.sides(ring, ROOF, ring, 19.6, WHITE)
    m.sides(grow(ring, .1), 15.9, grow(ring, .3), 16.1, SHADE)
    m.sides(grow(ring, .3), 16.1, grow(ring, .3), 16.3, TRIM)
    m.sides(grow(ring, .3), 16.3, ring, 16.35, TRIM)
    for w in m.walls(ring):
        for i in range(3):
            s = (i + .5) * 7.2 / 3 + .4
            for d in (-.46, .46):
                if m.detail:
                    leaf_shape(w, s + d, 16.75, .84, 2.25, .42, TRIM, .05, 6)
                leaf_shape(w, s + d, 16.85, .62, 2.0, .31, LOUVRE, .09, 6 if m.detail else 3)
                for k in range(5) if m.detail else ():
                    w.panel(s + d, 17.0 + k * .32, .5, .05, "b9a970", .12)
        for i in range(4):
            pilaster(m, w, min(max(.4 + i * 2.4, .3), 7.7), 16.35, 19.6, .42, .18)
    crown(m, ring, 19.6, 20.15, 20.55, 21.8, 20.7, TILE, out=.45)


def north(m):
    """The three-storey block facing the Supreme Court."""
    for i, w in enumerate(m.walls(NORTH)):
        if i == 3:                # above the roof of the house
            w.panel(w.length / 2, ROOF, w.length, 15.2 - ROOF, WHITE, 0)
            continue
        rustic(m, w)
        bays = 3 if i == 1 else 2
        end = 1.75 if i == 1 else .9
        step = (w.length - 2 * end) / bays
        w.panel(w.length / 2, FLOOR, w.length, 10.4 - FLOOR, YELLOW, 0)
        w.panel(w.length / 2, 11.9, w.length, 3.2, YELLOW, 0)
        for b in range(bays):
            s = end + (b + .5) * step
            leaf_shape(w, s, .15, 2.5, 3.75, 1.0, CREAM, .05, 8 if m.detail else 3)
            leaf_shape(w, s, .2, 2.2, 3.5, .9, LAMP if i == 1 else lamp("n", i, b), .09, 8 if m.detail else 3)
            if m.detail:
                for d in (-.62, .62):
                    w.panel(s + d, .2, .09, 3.15, CREAM, .13)
                w.panel(s, 2.7, 2.2, .1, CREAM, .13)
            for z, h, fl in ((5.95, 3.35, 1), (12.45, 1.85, 2)):
                w.panel(s, z - .2, 1.9, h + .45, TRIM, .05)
                w.panel(s, z, 1.35, h, CREAM, .08)
                w.panel(s, z + .06, 1.2, h - .12, lamp("n", i, b, fl), .12)
                if m.detail:
                    w.panel(s, z, .08, h, CREAM, .15)
                    for k in range(1, 5 if fl == 1 else 3):
                        w.panel(s, z + h * k / (5 if fl == 1 else 3), 1.3, .05, CREAM, .14)
                    w.box(s, z - .32, 2.0, .28, .14, TRIM)
            if m.detail:
                w.box(s, 9.65, 2.5, .36, .16, TRIM)
        posts = [end + k * step for k in range(bays + 1)]
        posts = [.4, 1.35] + posts[1:-1] + [w.length - 1.35, w.length - .4] if i == 1 else \
            [.4] + posts[1:-1] + [w.length - .4]
        for s in posts:
            pilaster(m, w, s, FLOOR, 10.4, .62, .24)
            pilaster(m, w, s, 11.9, 15.1, .56, .2)
    g = lambda d: grow(NORTH, d)
    m.sides(g(.14), 10.4, g(.14), 11.3, WHITE)
    m.sides(g(.14), 11.3, g(.75), 11.42, SHADE)
    m.sides(g(.75), 11.42, g(.75), 11.7, TRIM)
    m.sides(g(.75), 11.7, g(0), 11.9, SHADE)
    if m.detail:
        w = m.wall((41, -7), (41, 7))
        w.panel(7, 10.52, 11.2, .58, SHADE, .17)
        w.panel(7, 10.57, 11.1, .48, TRIM, .19)
        for i in range(25):
            w.panel(.3 + i * 13.4 / 24, 11.12, .24, .17, JOINT, .17)
    crown(m, NORTH, 15.1, 15.85, 16.3, 17.3, 16.4, TILE)
    m.beam((36.8, 0, 16.4), (36.8, 0, 24.2), .1, IRON, 6 if m.detail else 3, .06)
    if m.detail:
        m.dome(36.8, 0, 24.2, .13, .13, IRON, 6, 2)


def build(m):
    mass(m)
    loggia(m)
    portico(m, 1)
    portico(m, -1)
    roofs(m)
    tower(m)
    north(m)
