"""Trinity Parish Church, First Hill, Seattle.

The origin is under the fleche, where the nave and transept ridges cross.
Eighth Avenue is on the negative Y side and James Street on the negative X side.
Plan, roof planes and the spire profile follow the 2021 federal lidar. Zero is
the Eighth Avenue sidewalk. The connected 1930 parish house is kept plain. It is
included because the live map draws it and the church as one building.
"""
from math import cos, pi, sin, sqrt, tau

from art import ashlar, brick, glass, leaf, metal, rectangle, shingle, warm

PLACE = dict(
    name="Trinity Parish Church",
    at=[-122.326426351, 47.605119152],
    angle=121.25,
    group="attraction",
    view=[9, -6, 7.5, 18.95, 60, -114],
    detail=60,
    replace=[[[-13.1, -23.9], [-6.1, -23.9], [-6.1, -23.3], [8, -23.3], [8, -4.7], [14.2, -4.7],
              [14.2, 4.7], [12.4, 4.7], [12.4, 11.8], [4.8, 11.8], [4.8, 16], [-4.8, 16],
              [-4.8, 11.8], [-13, 11.8], [-13, 4.7], [-14.6, 4.7], [-14.6, -4.7], [-8, -4.7],
              [-8, -16.8], [-13.1, -16.8]],
             [[16, -4.8], [24.2, -4.8], [24.2, -23.2], [39.7, -23.2], [39.7, 14], [16, 14]]],
    lot=dict(ground=[-15.6, -27.2, 41.2, 17.2],
             driveway=dict(path=[[-9.6, -26.3], [-9.6, -27.1]], width=3.4, color="b7b2a8")),
)

STONE = ashlar("cdbda4")
RUBBLE = ("ab9a82", "dccdb5", "b6a797", "d0b28f")
PIER = ashlar("beae95")
DRESSED = ashlar("ddd2bd")
COPING = "aaa69c"
ROOF = shingle("a59d8d")
SIDING = shingle("b9b2a2")
SPIRE = shingle("aba18c")
FRAME = "d9d4c7"
WHITE = "eeebe2"
DARK = "2b2e30"
SLAT = "aaa698"
DOOR = "b3262b"
IRON = metal("25282b")
PATH = "b7b2a8"
BRICK = brick("8b7466")
OXBLOOD = "8f3135"
HALL_ROOF = shingle("9a968b")
PANE = glass("3d464f")
LAMP = warm("4a4a4c")          # the same leaded glass by day, lit at night

EAVE, RIDGE, HALF = 11.15, 16.55, 4.7      # nave
CROSS_EAVE, CROSS_RIDGE, ARM = 9.1, 14.6, 4.65   # transepts
FRONT, BACK = -23.3, 16.0
AISLE, AISLE_TOP, AISLE_EAVE = 7.85, 8.5, 5.05
TX, TY = -9.6, -20.3                         # tower axis
BAYS = [-20.9, -16.25, -11.6, -7.0]


# --- openings ---------------------------------------------------------------

def pointed(width, h, n):
    """Half outline of an equilateral pointed arch, right spring to left spring."""
    spring, half = h - width * sqrt(3) / 2, width / 2
    right = [(-half + width * cos(pi / 3 * i / n), spring + width * sin(pi / 3 * i / n)) for i in range(n + 1)]
    return right + [(-x, z) for x, z in right[-2::-1]]


def lancet(w, s, z, width, h, tint, out, n=None):
    m = w.model
    n = n or (4 if m.detail else 2)
    arc = pointed(width, h, n)
    ring = [(-width / 2, 0), (width / 2, 0)] + arc
    c = w.pt(s, z + h * .45, out)
    for (a, b), (d, e) in zip(ring, ring[1:] + ring[:1]):
        if (a, b) != (d, e):
            m.tri(c, w.pt(s + a, z + b, out), w.pt(s + d, z + e, out), tint)


def disc(w, s, z, r, tint, out, n=None):
    n = n or (10 if w.model.detail else 6)
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        w.model.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out),
                    w.pt(s + r * cos(b), z + r * sin(b), out), tint)


def surround(w, s, z, width, h, trim=.28):
    lancet(w, s, z - .12, width + 2 * trim, h + trim * 1.8, DRESSED, .035)
    if w.model.detail:
        w.box(s, z - .28, width + .7, .4, .2, DRESSED)


def rose_window(w, s, z, width, h, lights, lit=()):
    """Tall pointed window with a wheel over a row of cusped lancets."""
    surround(w, s, z, width, h, .34)
    lancet(w, s, z, width, h, FRAME, .07, 6 if w.model.detail else 3)
    step = (width - .24) / lights
    for i in range(lights):
        lancet(w, s - width / 2 + .12 + step * (i + .5), z + .14, step - .15, h * .45,
               LAMP if i in lit else PANE, .11)
    r = width * .345
    c = z + h * .65
    petals = 6
    disc(w, s, c, r * .32, LAMP if 9 in lit else PANE, .11)
    for i in range(petals):
        a = tau * (i + .5) / petals
        disc(w, s + r * .68 * cos(a), c + r * .68 * sin(a), r * .29, LAMP if 10 + i in lit else PANE, .11,
             8 if w.model.detail else 5)


def paired(w, s, z, width=1.9, h=2.9, lit=()):
    """An aisle window: two lancets below one foiled light."""
    surround(w, s, z, width, h, .3)
    lancet(w, s, z, width, h, FRAME, .07)
    for i, d in enumerate((-.25, .25)):
        lancet(w, s + d * width * .94, z + .13, width * .4, h * .62, LAMP if i in lit else PANE, .11)
    disc(w, s, z + h * .73, width * .15, PANE, .11, 6)


def quartet(w, s, z, lit=()):
    """A clerestory group of four lancets in one pale frame."""
    w.panel(s, z, 2.75, 1.85, FRAME, .05)
    for i in range(4):
        lancet(w, s - .96 + .64 * i, z + .14, .5, 1.55, LAMP if i in lit else PANE, .09, 2)


def red_door(w, s, z, width, h, out=.08):
    """Paired red doors under a pale traceried transom."""
    lancet(w, s, z, width, h, FRAME, out)
    leaf_h = h * .57
    w.panel(s, z, width, leaf_h, DOOR, out + .03)
    n = 5 if width > 2 else 3
    for i in range(n):
        d = (i - (n - 1) / 2) * width / (n + .4)
        top = h * (.33 if d == 0 else .27 if abs(d) < width * .25 else .15)
        lancet(w, s + d, z + leaf_h + .1, width / (n + 1.6), top, LAMP, out + .03, 2)
    if w.model.detail:
        w.panel(s, z, .05, leaf_h, "5a1719", out + .05)
        for d in (-1, 1):
            for v in (.12, .8):
                w.panel(s + d * width * .36, z + leaf_h * v, width * .26, .09, "33292a", out + .05)


# --- masonry ----------------------------------------------------------------

def face(w, profile, tint, z=0):
    """A wall below a stepped or raking top line, given as (distance, height)."""
    for (a, za), (b, zb) in zip(profile, profile[1:]):
        if b - a > .01:
            w.model.quad(w.pt(a, z), w.pt(b, z), w.pt(b, zb), w.pt(a, za), tint)


def coping(w, a, b, thick=.62, rise=.24, lip=.13):
    """A raking stone cap that stands a little proud of the wall and roof."""
    m, (s, z), (t, y) = w.model, a, b
    f, g = lip, lip - thick
    m.quad(w.pt(s, z + rise, f), w.pt(t, y + rise, f), w.pt(t, y + rise, g), w.pt(s, z + rise, g), COPING)
    m.quad(w.pt(s, z - .06, f), w.pt(t, y - .06, f), w.pt(t, y + rise, f), w.pt(s, z + rise, f), COPING)
    m.quad(w.pt(t, y - .35, g), w.pt(s, z - .35, g), w.pt(s, z + rise, g), w.pt(t, y + rise, g), COPING)
    for (p, q), flip in (((s, z), False), ((t, y), True)):
        c = [w.pt(p, q - .06, g), w.pt(p, q - .06, f), w.pt(p, q + rise, f), w.pt(p, q + rise, g)]
        m.quad(*(c[::-1] if flip else c), COPING)


def buttress(w, s, h, width=.95, depth=.62):
    """Wall pier with a sloped weathering at its head."""
    w.box(s, 0, width, depth, h - .7, PIER, depth / 2 - .02, top=False)
    a, b, m = s - width / 2, s + width / 2, w.model
    o = depth - .02
    m.quad(w.pt(a, h - .7, o), w.pt(b, h - .7, o), w.pt(b, h, 0), w.pt(a, h, 0), COPING)
    m.tri(w.pt(b, h - .7, o), w.pt(b, h - .7, 0), w.pt(b, h, 0), PIER)
    m.tri(w.pt(a, h - .7, 0), w.pt(a, h - .7, o), w.pt(a, h, 0), PIER)


def rubble(w, s0, s1, z0, z1, count, seed, avoid=()):
    """Scatter some lighter and darker blocks through the irregular coursing."""
    if not w.model.detail:
        return
    rows = int((z1 - z0) / .42)
    for i in range(count):
        k = (i * 7919 + seed * 104729) % 100003
        width = .5 + .06 * (k % 7)
        s = s0 + width / 2 + (s1 - s0 - width) * ((k * 37) % 997) / 997
        z = z0 + .42 * ((k * 13) % rows)
        if any(a - width / 2 < s < b + width / 2 and c - .4 < z < d for a, b, c, d in avoid):
            continue
        w.panel(s, z, width, .34, ashlar(RUBBLE[k % 4]), .02)


def gable_cross(m, x, y, z, across_x):
    """Plain stone finial cross on a gable peak."""
    m.box(x, y, z - .1, .5, .5, .5, DRESSED)
    m.box(x, y, z + .4, .24, .24, 1.0, DRESSED)
    w, d = (.78, .22) if across_x else (.22, .78)
    m.box(x, y, z + .85, w, d, .24, DRESSED)


# --- body of the church -----------------------------------------------------

def roof(m, points, tint=ROOF):
    for i in range(1, len(points) - 1):
        m.tri(points[0], points[i], points[i + 1], tint)


def nave(m):
    e, low = HALF + .28, EAVE - .32
    a, b = FRONT + .45, BACK - .45
    m.quad((e, a, low), (e, b, low), (0, b, RIDGE), (0, a, RIDGE), ROOF)
    m.quad((-e, b, low), (-e, a, low), (0, a, RIDGE), (0, b, RIDGE), ROOF)
    m.beam((0, a, RIDGE), (0, b, RIDGE), .1, COPING, 4)
    for side in (-1, 1):
        w = m.wall((side * HALF, FRONT if side > 0 else BACK), (side * HALF, BACK if side > 0 else FRONT))
        w.panel(w.length / 2, 0, w.length, EAVE, SIDING, 0)
        w.panel(w.length / 2, low - .02, w.length - .9, .2, COPING, .27)
        for i, y in enumerate(BAYS):
            s = y - FRONT if side > 0 else BACK - y
            quartet(w, s, 8.95, ((1, 2), (), (0,), ())[i] if side > 0 else ((), (2,), (), (0, 1))[i])
        # Stone base of the chancel, west of the vestries.
        s = w.length - 2.1 if side > 0 else 2.1
        w.panel(s, 0, 4.2, 5.3, STONE, .03)


def fronts(m):
    # Eighth Avenue gable. The aisle roofs continue its rake below the shoulders.
    x0 = -6.7
    w = m.wall((x0, FRONT), (8.05, FRONT))
    p = [(x - x0, z) for x, z in ((x0, 6.75), (-5, 8.75), (-5, 11.0), (0, RIDGE + .2), (5, 11.0), (5, 8.75),
                                   (8.05, 5.3))]
    face(w, p, STONE)
    for i in (0, 2, 3, 5):
        coping(w, p[i], p[i + 1])
    for side in (-1, 1):
        x = side * 5
        m.quad(*[(x, y, z) for y, z in ((FRONT, 8.4), (FRONT + .5, 8.4), (FRONT + .5, 11.1), (FRONT, 11.1))]
               [::side], STONE)
        w.box(side * 4.55 - x0, 0, .95, .42, 11.05, PIER, .16)
    mid = -x0
    rose_window(w, mid, 3.5, 4.0, 5.7, 4, (1, 2, 9, 11, 12))
    for i, d in enumerate((-1.45, 0, 1.45)):
        surround(w, mid + d, .95, .8, 1.75, .18)
        lancet(w, mid + d, .95, .8, 1.75, LAMP if i == 2 else PANE, .08)
    lancet(w, mid, 12.9, .62, 1.55, DRESSED, .035, 2)
    lancet(w, mid, 13.0, .36, 1.25, DARK, .07, 2)
    buttress(w, 7.6 - x0, 4.6)
    rubble(w, .6, 14, .2, 5, 46, 3, [(mid - 2.5, mid + 2.5, 0, 9.8), (mid - 5.1, mid - 4, 0, 12),
                                       (mid + 4, mid + 5.1, 0, 12), (mid + 5.6, 15, 0, 9)])
    rubble(w, mid - 3.6, mid + 3.6, 5, 11.4, 60, 5, [(mid - 2.4, mid + 2.4, 0, 9.8)])
    rubble(w, mid - 1.5, mid + 1.5, 11.2, 14.4, 14, 8, [(mid - .5, mid + .5, 12.6, 14.7)])
    gable_cross(m, 0, FRONT + .2, RIDGE + .4, True)

    # Chancel gable, facing the neighbor to the west.
    w = m.wall((5, BACK), (-5, BACK))
    p = [(0, 11.0), (5, RIDGE + .2), (10, 11.0)]
    face(w, p, STONE)
    coping(w, p[0], p[1])
    coping(w, p[1], p[2])
    for s, h in ((3.1, 4.3), (5, 5.3), (6.9, 4.3)):
        surround(w, s, 4.4, 1.25, h, .22)
        lancet(w, s, 4.4, 1.25, h, LAMP if s == 5 else PANE, .08)
    for s in (.5, 9.5):
        buttress(w, s, 9.2)


def aisles(m):
    e, drop = AISLE + .25, 1.08
    for side in (-1, 1):
        x = side * AISLE
        y0 = FRONT + .4 if side > 0 else TY + 3
        q = [(side * e, y0, AISLE_EAVE - .2), (side * e, -ARM, AISLE_EAVE - .2),
             (side * HALF, -ARM, AISLE_TOP), (side * HALF, y0, AISLE_TOP)]
        m.quad(*(q if side > 0 else q[::-1]), ROOF)
        if side < 0:
            # A narrow strip of the aisle roof passes behind the tower.
            u, z = -6.9, AISLE_TOP - drop * 2.2
            m.quad((u, y0, z), (u, FRONT + .4, z), (-HALF, FRONT + .4, AISLE_TOP), (-HALF, y0, AISLE_TOP), ROOF)
        w = m.wall((x, FRONT if side > 0 else -ARM), (x, -ARM if side > 0 else FRONT))
        w.panel(w.length / 2, 0, w.length, AISLE_EAVE, STONE, 0)
        span = -ARM - y0
        s = w.length - span / 2 if side > 0 else span / 2
        w.panel(s, AISLE_EAVE - .36, span, .18, COPING, .24)
        at = (lambda y: y - FRONT) if side > 0 else (lambda y: -ARM - y)
        for i, y in enumerate(BAYS):
            if i == 0:
                if side > 0:
                    red_door(w, at(y), .95, 1.95, 3.3)
                continue
            if side < 0 and i == 1:
                y += .75
            paired(w, at(y), 1.45, lit=((), (), (0, 1), ())[i] if side > 0 else ((), (0,), (), (1,))[i])
        for y in (-18.6, -13.95, -9.3):
            if side > 0 or y > -16:
                buttress(w, at(y), 4.75)
        rubble(w, .4, w.length - .4 if side > 0 else 12, .1, 4.5, 60, 11 + side,
               [(at(y) - 1.4, at(y) + 1.4, 0, 5) for y in BAYS] +
               [(at(y) - .5, at(y) + .5, 0, 5) for y in (-18.6, -13.95, -9.3)])


def transepts(m):
    for side, end in ((-1, 14.6), (1, 14.2)):
        inner = end - .45
        eave, reach = CROSS_EAVE - .3, ARM + .26
        # Each slope stops along the valley with the taller nave roof.
        t = (CROSS_RIDGE - EAVE) / (CROSS_RIDGE - eave) * reach
        for back in (-1, 1):
            q = [(side * inner, back * reach, eave), (side * inner, 0, CROSS_RIDGE),
                 (side * (RIDGE - CROSS_RIDGE) / 1.149, 0, CROSS_RIDGE), (side * HALF, back * t, EAVE),
                 (side * HALF, back * reach, eave)]
            roof(m, q if side * back > 0 else q[::-1])
            a, b = (side * HALF, back * ARM), (side * end, back * ARM)
            w = m.wall(*((a, b) if (side > 0) == (back < 0) else (b, a)))
            w.panel(w.length / 2, 0, w.length, 5.35, STONE, 0)
            w.panel(w.length / 2, 5.35, w.length, CROSS_EAVE - 5.35, SIDING, .03)
            w.panel(w.length / 2, eave - .05, w.length - .4, .18, COPING, .25)
            if back < 0:
                door = w.length - 2.6 if side > 0 else 2.6
                red_door(w, door, 1.0, 1.5, 3.0)
                steps(m, *w.xy(door, 0), side, 2.1, .95)
                rubble(w, .4, w.length - .4, .2, 4.9, 20, 23 + side, [(door - 1, door + 1, 0, 5)])
        m.beam((side * 1.7, 0, CROSS_RIDGE), (side * inner, 0, CROSS_RIDGE), .09, COPING, 4)
        w = m.wall((side * end, -side * 4.95), (side * end, side * 4.95))
        p = [(0, CROSS_EAVE), (4.95, CROSS_RIDGE + .25), (9.9, CROSS_EAVE)]
        face(w, p, STONE)
        coping(w, p[0], p[1])
        coping(w, p[1], p[2])
        rose_window(w, 4.95, 3.7, 3.5, 5.2, 3, (0, 9, 12) if side < 0 else (1, 13))
        for s in (.5, 9.4):
            w.box(s, 0, .95, .45, 8.9, PIER, .16)
        rubble(w, 1.2, 8.7, .2, 8.6, 74, 31 + side, [(2.7, 7.2, 3.1, 9.6)])
        gable_cross(m, side * (end - .2), 0, CROSS_RIDGE + .42, False)


def vestries(m):
    """Low rooms in the angles between the chancel and the transepts."""
    y0, y1 = ARM, 11.75
    for side, end, top in ((-1, 13.0, 6.2), (1, 12.4, 5.75)):
        x = side * end
        ring = rectangle(side * (end + HALF) / 2, (y0 + y1) / 2, end - HALF, y1 - y0)
        m.prism(ring, 0, top - .25, STONE, cap="8f8c84")
        w = m.wall((x, y0 if side > 0 else y1), (x, y1 if side > 0 else y0))
        rear = m.wall((max(x, side * HALF), y1), (min(x, side * HALF), y1))
        for v in (w, rear):
            v.box(v.length / 2, top - .3, v.length + .1, .34, .36, COPING, -.1)
            n = 3
            for i in range(n):
                s = v.length * (i + .5) / n
                lancet(v, s, 1.7, 1.15, 2.3, DRESSED, .035)
                lancet(v, s, 1.85, .8, 1.95, LAMP if (i + side + (v is w)) % 4 == 1 else PANE, .08)
    # The south room has a lean-to roof against the chancel.
    m.quad((-9.0, y1 - .1, 6.0), (-9.0, y0, 6.0), (-HALF, y0, 8.6), (-HALF, y1 - .1, 8.6), ROOF)
    m.tri((-HALF, y1 - .1, 5.9), (-9.0, y1 - .1, 6.0), (-HALF, y1 - .1, 8.6), SIDING)
    m.box(9.5, 8.6, 5.5, 1.5, 1.2, .8, metal("a7aaa8"))


# --- tower and spire --------------------------------------------------------

def stage(m, z0, z1, core, outer, pier, cap=.4):
    """Square shaft held between four corner piers, each with a sloped offset."""
    m.box(TX, TY, z0, 2 * core, 2 * core, z1 - z0, STONE, bottom=False)
    c = outer - pier / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = TX + sx * c, TY + sy * c
            base = rectangle(x, y, pier, pier)
            m.prism(base, z0, z1 - cap, PIER, cap=False)
            k = cap * .75
            m.prism(base, z1 - cap, z1, COPING,
                    roof=rectangle(x - sx * k / 2, y - sy * k / 2, pier - k, pier - k))


def tower(m):
    stage(m, 0, 5.3, 2.95, 3.42, 1.55)
    stage(m, 5.2, 10.9, 2.78, 3.16, 1.5)
    stage(m, 10.7, 16.35, 2.6, 2.95, 1.42, .02)
    walls = lambda r: m.walls(rectangle(TX, TY, 2 * r, 2 * r))    # front, north, back, south
    for i, w in enumerate(walls(2.6)):
        s = w.length / 2
        w.box(s, 10.72, 3.1, .5, .24, COPING, .05)
        surround(w, s, 11.05, 2.1, 4.15, .3)
        lancet(w, s, 11.05, 2.1, 4.15, FRAME, .07)
        for d in (-.5, .5):
            lancet(w, s + d, 11.12, .84, 3.05, DARK, .10)
            for k in range(8 if m.detail else 4):
                step = 2.4 / (8 if m.detail else 4)
                w.panel(s + d, 11.2 + step * k, .82, step * .52, SLAT, .13)
        disc(w, s, 14.35, .3, DARK, .10)
        # Battlements between the taller corner blocks.
        w.box(s, 15.95, 3.1, .5, .35, PIER, -.1)
        for d in (-1.2, -.4, .4, 1.2):
            w.box(s + d, 16.3, .46, .5, .38, PIER, -.1, COPING)
        if m.detail:
            rubble(w, 1.1, 4.1, 11, 15.8, 34, 41 + i, [(1.2, 4.0, 10.8, 15.7)])
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = TX + sx * 2.24, TY + sy * 2.24
            m.box(x, y, 16.35, 1.42, 1.42, .33, PIER, top=False, bottom=False)
            m.box(x, y, 16.66, 1.56, 1.56, .18, COPING)
    for i, w in enumerate(walls(2.78)):
        s = w.length / 2
        if i in (0, 3):
            rubble(w, 1.2, 4.4, 5.6, 10.4, 40, 51 + i, [(1.7, 3.9, 5, 9.8)] if i else [])
        if i == 3:
            surround(w, s, 7.2, .62, 2.0, .2)
            lancet(w, s, 7.2, .62, 2.0, LAMP, .08, 2)
    w = walls(2.95)[3]
    surround(w, w.length / 2, 1.5, 1.3, 2.7, .24)
    lancet(w, w.length / 2, 1.5, 1.3, 2.7, PANE, .08)
    portal(m)
    spire(m)


def spire(m):
    profile = [(2.62, 16.15), (2.12, 17.55), (1.72, 19.4), (1.27, 21.9), (.8, 24.7), (.1, 28.45)]
    n = 8
    for (r, z), (q, y) in zip(profile, profile[1:]):
        m.column(TX, TY, z, r, y - z, SPIRE, n, q, cap=False, phase=tau / 16)
    if m.detail:
        # Shadowed butts of the shingle courses.
        for i in range(24):
            z = 16.9 + i * .47
            for (r, a), (q, b) in zip(profile, profile[1:]):
                if a <= z < b:
                    k = r + (q - r) * (z - a) / (b - a)
                    m.column(TX, TY, z, k + .025, .07, shingle("91886f"), n, k + .02, cap=False, phase=tau / 16)
        for i in range(4):
            a = tau / 8 + tau * i / 4
            x, y = TX + 2.25 * cos(a), TY + 2.25 * sin(a)
            m.column(x, y, 16.5, .5, 1.6, SPIRE, 4, .03, cap=False, phase=a)
    m.column(TX, TY, 28.4, .16, .45, WHITE, 6, .1)
    m.beam((TX, TY, 28.8), (TX, TY, 30.4), .05, IRON, 4)
    m.beam((TX - .42, TY, 29.85), (TX + .42, TY, 29.85), .05, IRON, 4)
    if m.detail:
        ring = [(TX + .27 * cos(tau * i / 10), TY, 29.85 + .27 * sin(tau * i / 10)) for i in range(10)]
        m.rail(ring, .025, IRON, 3, True)


def portal(m):
    """Gabled porch with a deep pointed arch and red doors."""
    y, back, floor = TY - 4.05, TY - 3.0, 1.12
    half, low, peak = 2.3, 4.55, 7.0
    w = m.wall((TX - half, y), (TX + half, y))
    top = lambda s: peak - abs(s) * (peak - low) / half
    width, h, n = 2.75, 4.1, 5 if m.detail else 3
    arc = [(x, floor + z) for x, z in pointed(width, h, n)][::-1]
    face(w, [(0, low), (half - width / 2, top(width / 2))], DRESSED)
    face(w, [(half + width / 2, top(width / 2)), (2 * half, low)], DRESSED)
    jamb = PIER
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        if b - a > .001:
            m.quad(w.pt(half + a, za), w.pt(half + b, zb), w.pt(half + b, top(b)), w.pt(half + a, top(a)), DRESSED)
            m.quad(w.pt(half + b, zb), w.pt(half + a, za), w.pt(half + a, za, y - back), w.pt(half + b, zb, y - back),
                   jamb)
    spring = arc[0][1]
    for x, flip in ((-width / 2, False), (width / 2, True)):
        q = [w.pt(half + x, floor, 0), w.pt(half + x, floor, y - back), w.pt(half + x, spring, y - back),
             w.pt(half + x, spring, 0)]
        m.quad(*(q[::-1] if flip else q), jamb)
    m.quad((TX - width / 2, y, floor), (TX + width / 2, y, floor), (TX + width / 2, back, floor),
           (TX - width / 2, back, floor), PATH)
    inner = m.wall((TX - half, back), (TX + half, back))
    red_door(inner, half, floor, width, h, .02)
    for side in (-1, 1):
        x = TX + side * half
        q = [(x, y, 0), (x, back, 0), (x, back, low), (x, y, low)]
        m.quad(*(q if side > 0 else q[::-1]), STONE)
        q = [(x + side * .15, y - .1, low - .1), (x + side * .15, back + .4, low - .1),
             (TX, back + .4, peak + .06), (TX, y - .1, peak + .06)]
        m.quad(*(q if side > 0 else q[::-1]), COPING)
        # Raised voussoir line and raking cap on the porch gable.
        m.beam((x + side * .1, y - .06, low), (TX, y - .06, peak + .08), .13, COPING, 4)
    if m.detail:
        ring = pointed(width + .5, h + .42, n)
        m.rail([(TX + a, y - .03, floor + z) for a, z in ring], .07, PIER, 4)
        m.box(TX, y + .35, floor + 2.95, .28, .28, .42, IRON)
    m.light(TX, y - .2, 3.6, 4.4, "ffc987")
    steps(m, TX, y, 0, 3.4, floor, 7)


def steps(m, x, y, side, width, floor, count=5):
    """Broad stone steps running toward the avenue."""
    run = .29
    m.box(x, y - .3, 0, width, .6, floor, PATH, bottom=False)
    n = count if m.detail else 3
    for i in range(n):
        depth = run * (count - 1) * (i + 1) / n
        m.box(x, y - .6 - depth / 2, 0, width - .01 * i, depth, floor * (1 - (i + 1) / (n + 1)), PATH, bottom=False)
    if m.detail:
        far = y - .6 - run * (count - 1)
        for d in (-width / 2 + .08, width / 2 - .08):
            m.beam((x + d, y - .4, floor + .92), (x + d, far, 1.0), .035, IRON, 4)
            for i in range(4):
                t = i / 3
                v = y - .4 + (far - y + .4) * t
                m.beam((x + d, v, floor * (1 - t)), (x + d, v, floor + .92 + (.08 - floor) * t), .025, IRON, 4)


def fleche(m):
    """The small white louvered lantern over the crossing."""
    m.prism(rectangle(0, 0, 2.3, 2.3), 15.0, 17.0, ROOF, roof=rectangle(0, 0, 1.75, 1.75))
    m.box(0, 0, 16.95, 1.85, 1.85, .16, WHITE)
    body = rectangle(0, 0, 1.45, 1.45)
    m.prism(body, 17.1, 18.35, WHITE, cap=False)
    for w in m.walls(body):
        s = w.length / 2
        lancet(w, s, 17.2, .72, 1.02, DARK, .03, 2)
        for k in range(4 if m.detail else 2):
            w.panel(s, 17.26 + (.18 if m.detail else .36) * k, .66, .1, WHITE, .05)
    m.box(0, 0, 18.3, 1.8, 1.8, .12, WHITE)
    m.box(0, 0, 18.42, 2.15, 2.15, .13, WHITE)
    m.prism(rectangle(0, 0, 2.05, 2.05), 18.55, 19.3, SPIRE, cap=False, roof=rectangle(0, 0, 1.25, 1.25))
    m.prism(rectangle(0, 0, 1.25, 1.25), 19.3, 21.5, SPIRE, roof=rectangle(0, 0, .14, .14))
    m.beam((0, 0, 21.45), (0, 0, 22.5), .045, IRON, 4)
    m.beam((-.24, 0, 22.05), (.24, 0, 22.05), .035, IRON, 4)


# --- close surroundings -----------------------------------------------------

def garden(m):
    """Entry walk, courtyard walk and low planting inside the lot line."""
    m.box(TX, -26.8, 0, 3.4, .8, .05, PATH, bottom=False)
    x, y = AISLE + 1.3, BAYS[0]
    # Landing and steps from the avenue to the courtyard door.
    m.box(x - .05, y + .1, 0, 2.5, 2.6, .95, PATH, bottom=False)
    for i in range(4):
        m.box(x, y - 1.35 - .15 * (i + 1), 0, 2.1, .3 * (i + 1), .95 - .19 * (i + 1), PATH, bottom=False)
    m.box(x, -24.95, 0, 1.8, 4.5, .13, PATH, bottom=False)
    m.box(17.5, -16.5, 0, 1.6, 21.3, .13, PATH, bottom=False)
    green = [(-3.9, -24.6, .85), (-1.9, -24.5, .7), (.3, -24.6, .75), (2.4, -24.5, .7), (4.6, -24.6, .8),
             (-14.1, -22.4, .8), (-14.2, -20.3, .7), (-14.1, -18.2, .8), (-10.6, -13.7, .9), (-10.4, -10.8, 1.0),
             (-10.7, -7.9, .8), (9.6, -16.4, .9), (9.8, -12.4, 1.0), (9.5, -8.4, .9), (13, -22.6, .8), (21, -22.8, .9), (22.6, -16, 1.0), (22.4, -11, .9), (26.6, -24.4, .7), (37.4, -24.4, .7)]
    for i, (x, y, r) in enumerate(green):
        if m.detail:
            m.ellipsoid(x, y, r * .5, r * 1.15, r * .85, r * .72, leaf(("56703f", "66794a", "4d6840")[i % 3]), 7, 4,
                        i * .7)
        else:
            m.column(x, y, 0, r, r * 1.1, leaf("56703f"), 5, r * .5)
    m.tree(12.3, -11.5, 0, 6.2)
    m.tree(-12.4, -11.6, 0, 7.0)
    if m.detail:
        for a, b in ((10.6, 16.6), (18.4, 24.1)):
            for z in (.25, 1.05):
                m.wire((a, -24.4, z), (b, -24.4, z), .025, IRON)
            n = round((b - a) / .42)
            for i in range(n + 1):
                x = a + (b - a) * i / n
                m.wire((x, -24.4, 0), (x, -24.4, 1.2), .018, IRON)


# --- parish house -----------------------------------------------------------

def casement(w, s, z, width, h, lit=False):
    w.panel(s, z - .08, width + .16, h + .16, OXBLOOD, .04)
    n = max(2, round(width / .8))
    for i in range(n):
        w.panel(s - width / 2 + width * (i + .5) / n, z, width / n - .1, h, LAMP if lit else PANE, .07)
    if w.model.detail:
        w.panel(s, z + h * .62, width, .07, OXBLOOD, .09)


def parish_house(m):
    """Low brick hall with its gable to the avenue, and a cross range behind."""
    ridge, top, eave, low = 32.0, 10.35, 2.6, 24.35
    far = 2 * ridge - low
    front, back = -23.2, .29
    crest = 9.45
    # Hall roof runs back to the range. Its lower part closes on the range walls.
    m.quad((far, front + .1, eave), (far, 4.2, eave), (ridge, 4.2, top), (ridge, front + .1, top), HALL_ROOF)
    m.quad((low, 4.2, eave), (low, front + .1, eave), (ridge, front + .1, top), (ridge, 4.2, top), HALL_ROOF)
    m.beam((ridge, front, top), (ridge, 4.2, top), .09, COPING, 4)
    w = m.wall((low + .25, front), (far - .25, front))
    face(w, [(0, eave), (w.length / 2, top - .15), (w.length, eave)], BRICK)
    for side in (-1, 1):
        x = ridge + side * (ridge - low + .05)
        m.beam((x, front - .08, eave), (ridge, front - .08, top + .03), .16, OXBLOOD, 4)
    casement(w, w.length / 2, 2.1, 4.2, 3.4, True)
    for s in (2.9, w.length - 2.9):
        casement(w, s, 1.0, 1.5, 1.5)
    rear = m.wall((far - .25, 4.2), (low + .25, 4.2))
    face(rear, [(0, eave), (rear.length / 2, top), (rear.length, eave)], BRICK)
    for side in (-1, 1):
        x = ridge + side * (ridge - low - .25)
        w = m.wall((x, front if side > 0 else -5.9), (x, 4.2 if side > 0 else front))
        w.panel(w.length / 2, 0, w.length, eave + .2, BRICK, 0)
        for i in range(4):
            s = w.length * (i + .5) / 4
            if side < 0 and i == 1:
                w.panel(s, .1, 2.3, 2.2, DOOR, .05)
                w.panel(s, 1.35, 1.8, .75, LAMP, .08)
            else:
                casement(w, s, .95, 2.0, 1.25, lit=(i + side) % 4 == 2)
        for i in range(1, 4):
            w.box(w.length * i / 4, 0, .5, .5, 2.2, BRICK, .2, COPING)
    # Two-storey cross range and the lean-to that faces the courtyard.
    a, b, e, foot = 16.0, 27.5, -3.9, 5.67
    pitch = (top - eave) / (ridge - low)
    meet = lambda z: low + (z - eave) / pitch + .06      # where this roof dies into the hall
    m.quad((a, e - .2, foot - .2), (meet(foot - .2), e - .2, foot - .2), (meet(crest), back, crest),
           (a, back, crest), HALL_ROOF)
    m.quad((meet(5.4), 4.2, 5.4), (a, 4.2, 5.4), (a, back, crest), (meet(crest), back, crest), HALL_ROOF)
    m.quad((a, -5.9, 2.65), (b, -5.9, 2.65), (b, e, 3.6), (a, e, 3.6), HALL_ROOF)
    w = m.wall((a, e), (b, e))
    w.panel(w.length / 2, 3.4, w.length, 2.2, BRICK, 0)
    w.panel(w.length / 2, foot - .28, w.length, .16, OXBLOOD, .22)
    casement(w, 3.1, 3.95, 2.6, 1.25)
    casement(w, 7.1, 3.95, 1.0, 1.25, True)
    w = m.wall((a, -5.75), (low + .3, -5.75))
    w.panel(w.length / 2, 0, w.length, 2.75, BRICK, 0)
    w.panel(w.length / 2, 2.55, w.length, .14, OXBLOOD, .17)
    casement(w, 2.7, .75, 3.9, 1.5)
    w.panel(6.7, .05, 1.4, 2.2, DOOR, .06)
    w = m.wall((a, 4.2), (a, -5.75))
    face(w, [(0, 5.4), (4.2 - back, crest), (4.2 - e, foot), (4.2 - e + .01, 3.6), (w.length, 2.7)], BRICK)
    m.box(a + .8, -.5, 7.6, 1.0, 1.5, 3.7, BRICK)
    m.box(a + .8, -.5, 11.3, 1.2, 1.7, .2, COPING)
    # Flat-roofed service wing toward the alley.
    ring = [(16, 4.15), (39.2, 4.15), (39.2, 13.9), (16, 13.9)]
    m.prism(ring, 0, 5.3, BRICK, cap="cfccc4")
    for w in m.walls(ring)[1:]:
        w.box(w.length / 2, 5.2, w.length, .3, .3, COPING, -.12)
        n = max(2, round(w.length / 4.2))
        for i in range(n):
            for z in (.9, 3.4):
                casement(w, w.length * (i + .5) / n, z, 1.5, 1.2, (i * 5 + int(z)) % 7 == 1)
    # Covered passage to the north transept.
    m.box(15.1, 1.2, 2.45, 1.9, 9.0, .2, COPING)
    m.box(15.1, 5.5, 0, 1.7, .2, 2.45, BRICK)


def build(m):
    nave(m)
    fronts(m)
    aisles(m)
    transepts(m)
    vestries(m)
    tower(m)
    fleche(m)
    parish_house(m)
    garden(m)
