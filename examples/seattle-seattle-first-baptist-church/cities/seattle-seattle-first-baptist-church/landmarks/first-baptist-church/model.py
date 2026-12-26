"""Seattle First Baptist Church, 1912: a spired belfry, a second square tower
and a broad sanctuary that turns the corner of Harvard and Seneca. The
attached 1960s parish wing and former hospital extend south to Spring Street.

Harvard Avenue is on the negative Y side and Seneca Street on the positive X
side. Zero height is the ground beside the Harvard porch. Plan, roof planes
and heights follow the 2021 federal lidar. Openings and ornament are by eye.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, glass, leaf, metal, rectangle, shingle, warm

OUTLINE = [[-53.0, -20.0], [-42.4, -20.0], [-42.4, -20.7], [-36.4, -20.7], [-36.4, -21.4], [-16.2, -21.4],
           [-16.2, -19.6], [-14.4, -19.6], [-14.4, -16.7], [-9.1, -16.7], [-9.1, -21.7], [-.9, -21.7],
           [-.9, -18.1], [9.7, -18.1], [16.5, -11.3], [16.5, -.1], [19.9, -.1], [19.9, 7.5], [15.4, 7.5],
           [15.4, 15.2], [-53.0, 15.2], [-53.0, 4.4], [-46.8, 4.4], [-46.8, -7.9], [-53.0, -7.9]]

PLACE = dict(
    name="Seattle First Baptist Church",
    at=[-122.32215, 47.61225],
    angle=121.5,
    group="attraction",
    view=[-12, -3, 12, 18.3, 60, -148],
    detail=60,
    replace=[OUTLINE],
    lot=dict(ground=[[-53.8, -21.6], [-36.8, -21.6], [-36.8, -22.2], [13, -22.2], [20.4, -14.8],
                     [20.4, 12.3], [17.2, 15.3], [-53.8, 15.3]], surface="plaza"),
)

BRICK = brick("765044")
DARK = "553a32"
STONE = ashlar("d3ccbc")
TRIM = "d3ccbd"
SHADE = "a9a294"
MAROON = "6e2f38"
PANE = glass("39424b")
LAMP = warm("4a4a4c")
SLATE = shingle("565456")
DARKROOF = shingle("55585a")
ROOF = shingle("70746f")
DECK = "b3b4ae"
COPPER = metal("6fa893")
IRON = metal("2a2b2d")
BLANK = "c2baa9"
RED = brick("8a5244")                    # parish wing and former hospital
PANEL = "dcd9cf"
GREEN = "9fab92"
GILT = metal("d2a544")
GREENS = [leaf("4f6b3c"), leaf("60783f"), leaf("456043")]

EAST = [(-1, -18), (9.7, -18)]            # Harvard side of the sanctuary
CORNER = [(9.7, -18), (16.4, -11.3)]
NORTH = [(16.4, -11.3), (16.4, 0)]        # Seneca side
HIGH = [(-13.3, 6.8), (-13.3, -5.8), (-8.8, -10.4), (-1, -14.75), (8, -14.75), (13.1, -9.2),
        (13.1, -3.75), (9.2, -.4), (9, 7.5), (5, 11.8), (-8.3, 11.8)]


def pointed(w, s, z, width, h, tint, out, rise=.42, n=8):
    """An opening with a softly pointed head, as one fan of triangles."""
    m, r = w.model, width * rise
    n = n if m.detail else 4 if width > 1.1 else 2
    spring = z + h - r
    w.panel(s, z, width, spring - z, tint, out)
    def at(i):
        t = pi * i / n
        return w.pt(s + width / 2 * cos(t), spring + r * (.86 * sin(t) + .14 * (1 - abs(cos(t)))), out)
    for i in range(n):
        m.tri(w.pt(s, spring, out), at(i), at(i + 1), tint)


def course(w, z, depth, h):
    """A projecting stone course along a whole wall."""
    if w.model.detail:
        w.box(w.length / 2, z, w.length, depth, h, TRIM)
    else:
        w.panel(w.length / 2, z, w.length, h, TRIM, .04)


def quoins(m, w, s, z, width, h, step=.62):
    if m.detail:
        for i in range(int(h / step)):
            if i % 2 == 0:
                for side in (-1, 1):
                    w.panel(s + side * (width / 2 + .32), z + i * step, .3, step, TRIM, .055)


def tall_window(m, w, s, z, width, h, lit=False, lights=4):
    """Leaded lights over a maroon spandrel, in a quoined stone surround."""
    n = 10 if m.detail else 6
    pointed(w, s, z - .22, width + .56, h + .5, TRIM, .05, n=n)
    quoins(m, w, s, z, width, h * .74)
    pointed(w, s, z, width, h, MAROON, .08, n=n)
    pane = LAMP if lit else PANE
    band = z + h * .43
    pointed(w, s, band + .62, width - .26, z + h - band - .75, pane, .11, n=n)
    w.panel(s, z + .12, width - .26, band - z - .12, pane, .11)
    if m.detail:
        for i in range(1, lights):
            x = s - width / 2 + width * i / lights
            top = z + h - (.5 if abs(x - s) < width * .2 else .85)
            w.panel(x, z, .09, top - z, MAROON, .14)
        w.panel(s, z + h * .25, width, .08, MAROON, .145)
        w.panel(s, z + h * .77, width - .05, .07, MAROON, .145)
        w.box(s, z - .3, width + .8, .3, .16, TRIM)
        shield(w, s, z + h + .12, .42)


def shield(w, s, z, size, out=.1):
    """A plain block where the original carries carved ornament."""
    if w.model.detail:
        w.box(s, z, size, .22, size * 1.1, TRIM, out)


def square_window(m, w, s, z, width, h, lit=False):
    w.panel(s, z - .2, width + .55, h + .45, TRIM, .05)
    quoins(m, w, s, z, width, h, .5)
    w.panel(s, z, width, h, MAROON, .08)
    for side in (-1, 1):
        w.panel(s + side * width / 4, z + .1, width / 2 - .16, h - .2, LAMP if lit else PANE, .11)
    if m.detail:
        w.panel(s, z + h * .62, width, .08, MAROON, .14)
        for side in (-1, 1):
            w.panel(s + side * width / 4, z, .06, h, MAROON, .14)


def spike(m, x, y, z, r, h, crockets=0):
    """Pinnacle: a small gabled collar and a crocketed point."""
    if not m.detail:
        m.column(x, y, z, r * 1.2, h * .92, TRIM, 4, .05, cap=False, phase=pi / 4)
        return
    m.column(x, y, z, r * 1.25, h * .1, TRIM, 4, r * 1.25, phase=pi / 4)
    m.column(x, y, z + h * .1, r, h * .82, TRIM, 4 if crockets < 3 else 6, .05, phase=pi / 4)
    if m.detail:
        for i in range(crockets):
            t = .22 + .56 * i / crockets
            q = r * (1 - t) * 1.12
            m.box(x, y, z + h * t, 2 * q, 2 * q, .13, TRIM, angle=pi / 4 * (i % 2), bottom=False)
        m.box(x, y, z + h * .9, .2, .2, .16, TRIM, bottom=False)


def pier(m, w, s, z, top, width=.62, out=.12, point=1.3):
    """A stone shaft standing against the parapet, with a pinnacle."""
    m.box(*w.xy(s, out), z, width, .62, top - z, STONE, w.angle, top=False, bottom=m.detail)
    if m.detail:
        w.box(s, z - .3, width * .7, .4, .3, TRIM, out - .06)
    x, y = w.xy(s, out)
    spike(m, x, y, top, width * .56, point, 2)


def battlement(m, w, z, low, high, bays, solid=.5, thick=.4, inset=.14, tint=None):
    """Coped parapet with a raised merlon centred on each bay."""
    tint = tint or BRICK
    if not m.detail:
        x, y = w.xy(w.length / 2, -inset)
        m.box(x, y, z, w.length, thick, low - z, tint, w.angle, top=TRIM, bottom=False)
        for i in range(bays):
            x, y = w.xy((i + .5) * w.length / bays, -inset)
            m.box(x, y, low, w.length / bays * solid, thick, high - low, tint, w.angle, top=TRIM, bottom=False)
        return
    w.box(w.length / 2, z, w.length, thick, low - z - .12, tint, -inset, top=False)
    w.box(w.length / 2, low - .12, w.length, thick + .14, .14, TRIM, -inset)
    step = w.length / bays
    for i in range(bays):
        s = (i + .5) * step
        w.box(s, low + .02, step * solid, thick, high - low - .14, tint, -inset, top=False)
        w.box(s, high - .12, step * solid + .12, thick + .14, .14, TRIM, -inset)


def sanctuary(m):
    aisle = [(-1.2, -18), (9.7, -18), (16.4, -11.3), (16.4, .2), (9, .2), (-1.2, -10.3)]
    m.prism(aisle, 0, 10.3, BRICK, cap=DECK)
    lit = iter((True, False, True, True, False, True))
    for (a, b), spots in ((EAST, (.29, .75)), (CORNER, (.26, .74)), (NORTH, (.24, .70))):
        w = m.wall(a, b)
        course(w, 3.55, .26, .24)
        course(w, 9.98, .3, .2)
        battlement(m, w, 10.18, 10.95, 11.45, 4 if m.detail else 3, .46)
        for f in spots:
            s = w.length * f
            tall_window(m, w, s, 4.25, 2.55, 5.1, next(lit))
            shield(w, s, 10.45, .72, .12)
            if a != CORNER[0]:
                w.panel(s, 1.0, 2.3, 1.65, MAROON, .05)
                w.panel(s, 1.12, 2.05, 1.4, PANE, .08)
                if m.detail:
                    for i in (-1, 0, 1):
                        w.panel(s + i * .52, 1.12, .07, 1.4, MAROON, .11)
        for f in (sum(spots) / 2, .015, .985):
            if not (f < .1 and a == EAST[0]) and not (f > .9 and b == NORTH[1]) and not (f < .1 and a != EAST[0]):
                pier(m, w, w.length * f, 8.75, 11.7)
        pier(m, w, .75, 8.75, 11.6) if a == EAST[0] else None
        if b == NORTH[1]:
            pier(m, w, w.length - .75, 8.75, 11.6)

    # The higher walls round the auditorium, and the four-lobed roof.
    m.prism(HIGH, 0, 13.6, BRICK, cap=False)
    for i, w in enumerate(m.walls(HIGH)):
        if i in (3, 4, 5, 6):
            battlement(m, w, 13.5, 14.0, 14.4, 2 if w.length < 8 else 3, .5, .32, .16)
        else:
            w.box(w.length / 2, 13.5, w.length, .34, .32, TRIM, -.1)
        if i in (3, 4, 5):
            x, y = w.xy(w.length, -.05)
            m.box(x, y, 11.6, .6, .6, 2.9, STONE, w.angle, bottom=False)
            spike(m, x, y, 14.5, .34, 1.1, 2)
        if i in (1, 8):                  # wide arched lights over the low wings
            s = w.length / 2
            pointed(w, s, 8.6, 4.5, 3.9, TRIM, .05, .38, 8)
            pointed(w, s, 8.8, 4.0, 3.45, MAROON, .08, .38, 8)
            pointed(w, s, 8.95, 3.75, 3.15, LAMP if i == 8 else PANE, .11, .38, 8)
            if m.detail:
                for j in range(1, 5):
                    w.panel(s - 2 + j * .8, 8.8, .09, 3.0 - .5 * abs(j - 2.5), MAROON, .14)
                w.panel(s, 10.2, 4.0, .08, MAROON, .145)
    top, eave = (-1, -.3, 17.4), 13.65
    n, e, s, w = (-1.6, 11.8), (9.1, -.4), (-1, -14.75), (-13.3, -.3)
    lobes = [((4.6, -6.2, 17.2), [s, (8, -14.75), (13.1, -9.2), (13.1, -3.75), (9.2, -.4)]),
             ((4, 4.6, 17.2), [e, (9, 7.5), (5, 11.8), n]),
             ((-6, 4.6, 17.2), [n, (-8.3, 11.8), (-13.3, 6.8), w]),
             ((-6.4, -3.6, 17.2), [w, (-13.3, -5.8), (-8.8, -10.4), s])]
    for peak, rim in lobes:
        ring = [top] + [(*p, eave) for p in rim]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            m.tri(peak, a, b, ROOF)


def louvers(m, w, s, z, width, h):
    n = 10 if m.detail else 6
    pointed(w, s, z - .2, width + .6, h + .55, TRIM, .06, .6, n)
    pointed(w, s, z, width, h, "2c2425", .09, .6, n)
    count = 13
    if not m.detail:
        pointed(w, s, z + .3, width - .3, h - .55, MAROON, .12, .6, n)
        return
    for i in range(count):
        t = i / count
        k = z + .15 + t * (h - .95)
        w.panel(s, k, width - .06, (h - .95) / count * .5, MAROON, .12)
    w.panel(s, z, .13, h - .1, TRIM, .16)
    if m.detail:
        for side in (-1, 1):
            w.panel(s + side * width * .24, z + h - .95, .34, .34, TRIM, .15)
        quoins(m, w, s, z, width, h * .6)


def corner_shafts(m, ring, size, brick_top, stone_top):
    for x, y in ring:
        m.box(x, y, 0, size, size, brick_top, BRICK, bottom=False)
        if m.detail:
            m.column(x, y, brick_top, size * .72, .5, TRIM, 4, size * .5, phase=pi / 4)
        m.box(x, y, brick_top, size * .72, size * .72, stone_top - brick_top, STONE, bottom=False)


def belfry(m):
    cx, cy = -5, -14.4
    core = rectangle(cx, cy, 7.1, 6.9)
    m.prism(core, 0, 24.4, BRICK, cap=DECK)
    corners = rectangle(cx, cy, 6.5, 6.3)
    corner_shafts(m, corners, 1.45, 16.6, 24.2)
    for x, y in corners:
        r = .74
        if not m.detail:
            m.column(x, y, 24.2, r + .04, 3.7, STONE, 6, cap=False)
            m.column(x, y, 27.9, r + .04, 3.6, TRIM, 6, .08)
            continue
        m.column(x, y, 24.2, r + .14, .3, TRIM, 8, phase=pi / 8)
        m.column(x, y, 24.5, r, 3.1, STONE, 8, phase=pi / 8)
        m.column(x, y, 27.6, r + .15, .3, TRIM, 8, phase=pi / 8)
        m.column(x, y, 27.9, r * .82, 3.6, TRIM, 8, .08, phase=pi / 8)
        if m.detail:
            for i in range(5):
                q = r * .82 * (1 - i / 5.6) * 2.05
                m.box(x, y, 28.35 + i * .58, q, q, .16, TRIM, angle=pi / 4 * (i % 2), bottom=False)
            m.box(x, y, 31.3, .32, .32, .24, TRIM, bottom=False)
    for i, w in enumerate(m.walls(core)):
        mid = w.length / 2
        course(w, 16.6, .36, .28)
        course(w, 23.95, .34, .26)
        battlement(m, w, 24.2, 25.4, 26.0, 3, .5, .4, .1)
        for side in (-1, 1):
            louvers(m, w, mid + side * 1.35, 17.5, 1.55, 5.3)
            w.panel(mid + side * 1.35, 13.75, .95, 1.75, DARK, .04)
            w.panel(mid + side * 1.35, 13.9, .72, 1.45, LAMP if (i, side) in ((0, -1), (1, 1)) else PANE, .08)
        w.box(mid, 16.9, .42, .36, 6.0, STONE, .08)
        spike(m, *w.xy(mid, .1), 22.9, .26, 1.1, 1)
        if i == 0:
            tall_window(m, w, mid, 8.9, 2.5, 3.8, True)
        elif i in (1, 3):
            tall_window(m, w, mid - .4 * (i - 2), 11.6 if i == 1 else 8.9, 1.7, 1.75 if i == 1 else 3.8, False, 3)

    # Slate spire, with copper lucarnes, cap and cross.
    foot = 3.05 / cos(pi / 8)
    def r(z):
        return foot * (48.4 - z) / 24
    m.column(cx, cy, 24.4, r(24.4), 20.4, SLATE, 8, r(44.8), cap=False, phase=pi / 8)
    m.column(cx, cy, 44.8, r(44.8) + .07, 2.6, COPPER, 8, .1, phase=pi / 8)
    if m.detail:
        for i in range(8):
            a = tau * i / 8 + pi / 8
            m.beam((cx + r(24.6) * cos(a), cy + r(24.6) * sin(a), 24.6),
                   (cx + r(44.8) * cos(a), cy + r(44.8) * sin(a), 44.8), .05, "47474a", 3)
    m.dome(cx, cy, 47.3, .2, .3, COPPER, 6, 2)
    m.beam((cx, cy, 47.2), (cx, cy, 49.75), .06, IRON, 4)
    m.beam((cx - .42, cy, 49.05), (cx + .42, cy, 49.05), .055, IRON, 4)
    for i in range(4):
        a = tau * i / 4
        lucarne(m, cx, cy, a, 3.0, 25.0, 1.25, 4.4)
        lucarne(m, cx, cy, a + pi / 4, r(39.4) * cos(pi / 8) + .03, 39.2, .42, 1.25)


def lucarne(m, cx, cy, a, reach, z, width, h):
    """A gabled copper dormer facing outward from the spire axis."""
    if not m.detail and width < 1:
        return
    c, s = cos(a), sin(a)
    def at(u, d, k):
        return (cx + d * c - u * s, cy + d * s + u * c, k)
    half, eave, back = width / 2, z + h * .5, reach - width * 1.1
    f = [at(-half, reach, z), at(half, reach, z), at(half, reach, eave), at(0, reach, z + h), at(-half, reach, eave)]
    m.quad(f[0], f[1], f[2], f[4], COPPER)
    m.tri(f[4], f[2], f[3], COPPER)
    for side in (-1, 1):
        q = [at(side * half, reach, z), at(side * half, back, z), at(side * half, back, eave), at(side * half, reach, eave)]
        p = [at(side * half, reach, eave), at(side * half, back, eave), at(0, back, z + h), at(0, reach, z + h)]
        for v in (q, p):
            m.quad(*(v if side > 0 else v[::-1]), COPPER)
    d = reach + .03
    m.quad(at(-half * .6, d, z + h * .12), at(half * .6, d, z + h * .12), at(half * .6, d, eave), at(-half * .6, d, eave), "26302f")
    m.tri(at(-half * .6, d, eave), at(half * .6, d, eave), at(0, d, eave + h * .2), "26302f")
    if m.detail and width > 1:
        m.beam(at(0, d + .02, z + h * .12), at(0, d + .02, eave + h * .15), .05, COPPER, 4)
        for side in (-1, 1):
            m.beam(at(side * half * 1.15, d, z), at(side * half * 1.15, d, eave + .55), .1, COPPER, 4, .02)
            m.beam(at(side * half * 1.1, d, eave), at(0, d, z + h + .1), .07, COPPER, 4)
        m.beam(at(0, reach, z + h), at(0, reach, z + h + .6), .07, COPPER, 4, .02)


def square_tower(m):
    cx, cy = 12.8, 3.7
    core = rectangle(cx, cy, 6.9, 6.7)
    m.prism(core, 0, 19.4, BRICK, cap=DECK)
    corners = rectangle(cx, cy, 6.3, 6.1)
    for x, y in corners:
        m.box(x, y, 0, 1.4, 1.4, 14.2, BRICK, bottom=False)
        if not m.detail:
            m.box(x, y, 14.2, 1.12, 1.12, 5.6, STONE, bottom=False, top=False)
            m.box(x, y, 19.8, 1.05, 1.05, 1.93, BRICK, top=TRIM)
            continue
        m.column(x, y, 14.2, 1.0, .5, TRIM, 4, .8, phase=pi / 4)
        m.box(x, y, 14.2, 1.12, 1.12, 5.6, STONE, bottom=False)
        m.column(x, y, 19.8, .8, .5, TRIM, 4, .3, phase=pi / 4)
        m.box(x, y, 19.8, .98, .98, 1.75, BRICK, bottom=False, top=False)
        m.box(x, y, 21.55, 1.14, 1.14, .18, TRIM)
    for i, w in enumerate(m.walls(core)):
        mid = w.length / 2
        course(w, 14.0, .3, .22)
        course(w, 19.75, .3, .2)
        battlement(m, w, 19.9, 21.1, 21.7, 3, .5, .42, .1)
        shield(w, mid, 20.9, .8)
        for side in (-1, 1):
            s = mid + side * 1.2
            on = (i, side) in ((1, -1), (0, 1), (2, 1))
            pointed(w, s, 15.1, 1.5, 3.9, TRIM, .05, .5)
            quoins(m, w, s, 15.3, .95, 2.7)
            pointed(w, s, 15.3, .98, 3.45, MAROON, .08, .5)
            pointed(w, s, 15.42, .76, 3.2, LAMP if on else PANE, .11, .5)
            if m.detail:
                w.panel(s, 15.3, .06, 3.3, MAROON, .14)
                w.panel(s, 16.9, .95, .07, MAROON, .145)
        if i in (1, 2):
            tall_window(m, w, mid, 8.9, 2.2 if i == 1 else 1.7, 4.2, i == 1)


def porch(m, a, b, depth, stairs):
    """Two-storey Tudor porch. The name panel over its door stays blank."""
    w = m.wall(a, b)
    mid, length = w.length / 2, w.length
    ring = [w.xy(0), w.xy(length), w.xy(length, -depth), w.xy(0, -depth)]
    m.prism(ring, 0, 7.1, BRICK, cap=DECK)
    for side in m.walls(ring)[:2] + m.walls(ring)[3:]:
        if m.detail:
            course(side, 2.75, .2, .2)
        course(side, 6.75, .24, .18)
        bays = 3 if m.detail else 2 if side.length > 5 else 1
        battlement(m, side, 7.0, 7.5, 7.85, bays, .5, .32, .14)
    # Raised gable over the loggia.
    m.prism([w.xy(mid - 1.9, .04), w.xy(mid + 1.9, .04), w.xy(mid + 1.9, -.36), w.xy(mid - 1.9, -.36)], 7, 8.1, BRICK, cap=TRIM)
    w.box(mid, 8.1, 2.3, .4, .38, BRICK, -.16, top=TRIM)
    w.box(mid, 8.48, 2.45, .5, .14, TRIM, -.16)
    shield(w, mid, 7.95, .75, .12)
    for s, top in ((.38, 7.7), (1.5, 8.2), (length - 1.5, 8.2), (length - .38, 7.7)):
        if m.detail:
            w.box(s, 0, .62, 1.0, 2.9, STONE, .18)
        w.box(s, 2.9 if m.detail else 0, .54, .74, top - (2.9 if m.detail else 0), STONE, .1)
        spike(m, *w.xy(s, .1), top, .33, 1.35, 2)
    n = 10 if m.detail else 6
    pointed(w, mid, 0, 3.3, 3.0, TRIM, .06, .34, n)
    pointed(w, mid, 0, 2.6, 2.62, "33282a", .1, .34, n)
    w.panel(mid, .05, 1.5, 2.0, MAROON, .13)
    for side in (-1, 1):
        w.panel(mid + side * .36, .75, .46, 1.0, LAMP, .16)
    w.box(mid, 3.18, 3.2, .22, .72, TRIM, .02)
    w.panel(mid, 3.28, 2.95, .52, BLANK, .16)
    pointed(w, mid, 4.0, 3.45, 2.95, TRIM, .06, .4, n)
    pointed(w, mid, 4.25, 2.8, 2.4, LAMP, .1, .4, n)
    for i in range(1, 5):
        w.panel(mid - 1.4 + .56 * i, 4.25, .13, 2.1 - .22 * abs(i - 2.5), TRIM, .16)
    if m.detail:
        w.box(mid, 5.55, 2.7, .1, .1, TRIM, .12)
        w.box(mid, 4.05, 3.3, .36, .16, TRIM)
        for side in (-1, 1):
            w.panel(mid + side * 1.95, 1.35, .3, .7, IRON, .05)
    m.light(*w.xy(mid, .7), 2.3, 3.4, "ffc987")
    for end in stairs:
        side = m.walls(ring)[1 if end > 0 else 3]
        s = side.length / 2
        pointed(side, s, 2.2, 2.3, 3.7, TRIM, .06, .45, n)
        pointed(side, s, 2.2, 1.7, 3.2, "33282a", .1, .45, n)
        side.panel(s, 2.25, 1.1, 2.1, MAROON, .13)
        base = length if end > 0 else 0
        steps = 11 if m.detail else 3
        run, rise = 3.4, 2.2
        for i in range(steps):
            u = run * (i + .5) / steps
            m.box(*w.xy(base + end * u, -s), 0, run / steps, 1.7, rise * (1 - i / steps), STONE, w.angle, bottom=False)
        for d in (-s - 1.0, -s + 1.0):
            if not m.detail:
                m.box(*w.xy(base + end * 1.8, d), 0, 3.6, .34, 1.5, BRICK, w.angle, top=TRIM)
                continue
            for i, k in enumerate((2.75, 1.85, .95)):
                m.box(*w.xy(base + end * (.6 + 1.2 * i), d), 0, 1.2, .34, k, BRICK, w.angle, bottom=False, top=TRIM)
            m.box(*w.xy(base + end * 3.75, d), 0, .6, .5, .95, STONE, w.angle, bottom=False)


def corner_porch(m):
    """Low terracotta porch across the chamfered corner."""
    w = m.wall(*CORNER)
    a, b, depth = .55, w.length - .55, 3.05
    ring = [w.xy(a, depth), w.xy(b, depth), w.xy(b, 0), w.xy(a, 0)]
    m.prism(ring, 0, 2.8, STONE, cap=DECK)
    faces = m.walls(ring)
    n = 6 if m.detail else 4
    for k in (0, 1, 3):
        f = faces[k]
        course(f, 2.62, .26, .16)
        battlement(m, f, 2.75, 3.3, 3.62, 4 if k == 0 else 2 if m.detail else 1, .45, .3, .13, STONE)
        if k:
            pointed(f, f.length / 2, 0, 1.75, 2.5, SHADE, .04, .5, n)
            pointed(f, f.length / 2, 0, 1.4, 2.25, "33282a", .07, .5, n)
    f = faces[0]
    for c in (.26, .74):
        for i in (-1, 0, 1):
            s = f.length * c + i * .88
            if m.detail:
                pointed(f, s, .55, .8, 1.85, SHADE, .04, .5, n)
            pointed(f, s, .6, .64, 1.7, LAMP if (c < .5) == (i == 0) else PANE, .07, .5, n)
        shield(f, f.length * c, 2.95, .6, .12)
    for s in (.25, f.length / 2, f.length - .25):
        f.box(s, 0, .62, .7, 3.75, STONE, .05)
        spike(m, *f.xy(s, .05), 3.75, .34, 1.15, 2)


def wings(m):
    # Seneca wing beyond the square tower.
    ring = [(2.7, 7.2), (15.3, 7.2), (15.3, 15.2), (2.7, 15.2)]
    m.prism(ring, 0, 7.2, BRICK, cap=DECK)
    front, alley = m.walls(ring)[1:3]
    course(front, 3.0, .24, .22)
    course(front, 6.95, .26, .18)
    battlement(m, front, 7.1, 7.75, 8.15, 3, .46)
    battlement(m, alley, 7.1, 7.75, 8.15, 5 if m.detail else 3, .46)
    for i, s in enumerate((2.35, 5.9)):
        square_window(m, front, s, 3.9, 1.65, 2.2, i == 1)
        front.panel(s, 1.15, 1.6, 1.1, PANE, .06)
        shield(front, s, 7.45, .62, .12)
    for s in (4.15, 7.65):
        pier(m, front, s, 5.9, 8.3, point=1.15)
    for i in range(3):
        square_window(m, alley, 2.3 + 4 * i, 3.9, 1.4, 2.0, i == 1)

    # Harvard wing beside the spire tower.
    ring = [(-16.3, -16.7), (-8.5, -16.7), (-8.5, -5), (-13, 0), (-16.3, 0)]
    m.prism(ring, 0, 7.1, BRICK, cap=DECK)
    w = m.walls(ring)[0]
    course(w, 3.0, .24, .22)
    course(w, 6.85, .26, .18)
    battlement(m, m.wall((-16.3, -16.7), (-9.1, -16.7)), 7.0, 7.7, 8.1, 3, .46)
    for i, s in enumerate((2.0, 5.2)):
        square_window(m, w, s, 3.9, 1.6, 2.2, i == 0)
        w.panel(s, 1.1, 1.5, 1.1, PANE, .06)
    pier(m, w, 3.6, 5.9, 8.2, point=1.15)

    # Tall rear link on the alley.
    ring = [(-16.3, 0), (-13, 0), (-13, 7), (-8, 11.6), (-2.6, 11.6), (-2.6, 15.4), (-16.3, 15.4)]
    m.prism(ring, 0, 12.1, BRICK, cap=DECK)
    for i, w in enumerate(m.walls(ring)):
        if i in (0, 4, 5, 6):
            w.box(w.length / 2, 12.0, w.length, .36, .36, TRIM, -.12)
    w = m.walls(ring)[5]
    for floor, z in enumerate((3.2, 7.6)):
        for i in range(4):
            square_window(m, w, 2 + 3.2 * i, z, 1.35, 2.1, (i, floor) in ((1, 0), (2, 1)))
    m.box(-1.9, 12.4, 0, 1.4, 1.4, 17.2, BRICK, bottom=False)
    m.box(-1.9, 12.4, 17.2, 1.6, 1.6, .35, TRIM)


def hip(m, west, south, east, north, z, ridge, a, b, tint=DARKROOF):
    """Hipped roof over a rectangle. a and b are the ends of its ridge."""
    p = [(west, south, z), (east, south, z), (east, north, z), (west, north, z)]
    a, b = (*a, ridge), (*b, ridge)
    if a[1] == b[1]:
        m.quad(p[0], p[1], b, a, tint)
        m.quad(p[2], p[3], a, b, tint)
        m.tri(p[1], p[2], b, tint)
        m.tri(p[3], p[0], a, tint)
    else:
        m.quad(p[1], p[2], b, a, tint)
        m.quad(p[3], p[0], a, b, tint)
        m.tri(p[0], p[1], a, tint)
        m.tri(p[2], p[3], b, tint)
    m.quad(*p[::-1], "8f918c")
    ring = [q[:2] for q in p]
    m.sides(ring, z - .02, ring, z + .16, "5d625f")


def parish_wing(m):
    """The 1960s offices, classrooms and gymnasium beside the church."""
    front = [(-36.3, -21.3), (-16.3, -21.3), (-16.3, -14.2), (-36.3, -14.2)]
    m.prism(front, 0, 10.7, RED, cap=DECK)
    m.prism([(-16.4, -19.5), (-14.5, -19.5), (-14.5, -16.6), (-16.4, -16.6)], 0, 10.8, RED, cap=DECK)
    w = m.walls(front)[0]
    for k in m.walls(front)[:2] + m.walls(front)[3:]:
        k.box(k.length / 2, 10.7, k.length, .3, .22, PANEL, -.12)
    # Six glazed bays between pale fins, with green panels between floors.
    a, b, bay = .75, 11.55, 1.8
    w.panel((a + b) / 2, .8, b - a, 9.0, GREEN, .04)
    for floor, z in enumerate((1.0, 4.45, 7.9)):
        for i in range(6):
            on = (i, floor) in ((4, 0), (5, 0), (1, 1), (3, 2))
            w.panel(a + bay * (i + .5), z, bay - .3, 1.8, LAMP if on else PANE, .08)
            if m.detail:
                w.panel(a + bay * (i + .5), z, .07, 1.8, PANEL, .11)
                w.panel(a + bay * (i + .5), z + .62, bay - .3, .07, PANEL, .115)
    for i in range(7):
        x, y = w.xy(a + bay * i, .1)
        m.box(x, y, .8, .3, .24, 9.0, PANEL, w.angle, bottom=False)
    # Pale entrance bay with a tall window and a gilded cross.
    w.panel(14.7, 3.1, 5.0, 7.5, PANEL, .06)
    w.panel(14.7, 0, 5.0, 3.1, "3a3836", .05)
    w.panel(14.7, .1, 4.2, 2.3, LAMP, .09)
    for i in range(5 if m.detail else 0):
        w.panel(12.6 + 1.05 * i, .1, .1, 2.4, PANEL, .12)
    w.box(14.7, 2.75, 5.1, .9, .3, PANEL, .3)
    w.panel(14.5, 4.9, 2.5, 4.9, PANE, .09)
    w.panel(14.5, 6.5, 2.5, 1.7, GREEN, .11)
    w.box(14.6, 4.7, .2, .2, 5.4, GILT, .28)
    w.box(14.6, 8.5, 2.2, .2, .2, GILT, .28)
    w.panel(14.7, 3.35, 2.4, .55, BLANK, .1)          # name panel, left blank

    hall = [(-33.1, -14.2), (-16.3, -14.2), (-16.3, 15.2), (-33.1, 15.2)]
    m.prism(hall, 0, 12.4, RED, cap=False)
    for y, flip in ((-14.2, 1), (15.2, -1)):
        t = [(-33.1, y, 12.4), (-16.3, y, 12.4), (-24.9, y, 14.6)]
        m.tri(*t[::flip], RED)
    m.quad((-33.1, -14.2, 12.4), (-24.9, -14.2, 14.6), (-24.9, 15.2, 14.6), (-33.1, 15.2, 12.4), DECK)
    m.quad((-24.9, -14.2, 14.6), (-16.3, -14.2, 12.4), (-16.3, 15.2, 12.4), (-24.9, 15.2, 14.6), DECK)
    for y in (-5.7, 7.6):
        m.box(-23.9, y, 14.2, 1.1, 1.1, 1.3, metal("a9aeae"), bottom=False)
    w = m.walls(hall)[2]
    for i in range(6):
        for floor, z in enumerate((4.4, 8.2)):
            on = (i, floor) in ((1, 0), (4, 1))
            if m.detail:
                w.panel(1.9 + 2.6 * i, z, 1.6, 1.7, PANEL, .04)
            if m.detail or on:
                w.panel(1.9 + 2.6 * i, z + .1, 1.4, 1.5, LAMP if on else PANE, .08)
    m.box(-34.9, .5, 0, 3.8, 29.4, 10.6, RED, top=DECK, bottom=False)
    m.box(-34.9, 7.5, 10.6, 3.8, 4.6, 2.2, RED, top=DECK, bottom=False)


def hospital(m):
    """The former hospital: brick floors under a glazed attic and broad eaves."""
    ring = [(-52.5, -19.4), (-37.4, -19.4), (-37.4, 14.9), (-52.5, 14.9), (-52.5, 4.9), (-46.3, 4.9),
            (-46.3, -8.4), (-52.5, -8.4)]
    m.prism(ring, 0, 4.1, "7a3540", cap=False)
    m.prism(ring, 4.1, 10.7, RED, cap=False)
    m.prism(ring, 10.7, 13.1, "a3a9a6", cap=False)
    for k, w in enumerate(m.walls(ring)):
        if k == 1:
            continue
        if m.detail:
            w.box(w.length / 2, 4.05, w.length, .2, .16, "8a5244")
            w.box(w.length / 2, 10.6, w.length, .24, .16, "6e463b")
        n = max(2, round(w.length / 2.55))
        for i in range(n):
            s = (i + .5) * w.length / n
            for floor, (z, h) in enumerate(((2.55, .9), (5.0, 1.75), (8.2, 1.75))):
                if (k, floor) == (0, 0) and i % 2:
                    continue
                on = (i * 5 + floor * 3 + k * 2) % 9 == 0
                if m.detail:
                    w.panel(s, z - .1, 1.2, h + .2, PANEL, .04)
                    w.panel(s, z - .24, 1.4, .16, "b0a99c", .06)
                if m.detail or floor or on:
                    w.panel(s, z, 1.0, h, LAMP if on else PANE, .08)
                if m.detail and floor:
                    w.panel(s, z + h * .5, 1.0, .07, PANEL, .11)
            on = (i + 2 * k) % 5 == 1
            w.panel(s, 11.3, w.length / n - .35, 1.35, LAMP if on else PANE, .06)
    hip(m, -46.9, -13, -36.9, 9, 13.1, 14.6, (-41.9, -12), (-41.9, 8))
    hip(m, -53.0, 4.4, -36.9, 15.2, 13.12, 15.2, (-47.7, 9.8), (-42.3, 9.8))
    hip(m, -53.0, -19.9, -36.9, -7.9, 13.12, 15.2, (-47.4, -14), (-42.3, -14))
    m.box(-39.7, -19.4, 0, 5.2, 2.4, 14.9, "bdb5a6", top=DECK, bottom=False)


def garden(m):
    soil = "6b6a4c"
    for bed in ([(3.4, -21.5), (12.7, -21.5), (13.4, -20.8), (10.2, -18.4), (3.4, -18.4)],
                [(14.0, -20.2), (19.7, -14.5), (19, -14.0), (13.4, -19.6)],
                [(16.8, -10.9), (19.7, -13.4), (19.7, -4.3), (16.8, -4.3)]):
        m.prism(bed, 0, .1, soil)
    spots = [(4.4, -20.4, .75), (6.1, -19.8, .85), (7.7, -20.6, .7), (9.3, -20.0, .9), (11.2, -20.7, .8),
             (14.4, -19.5, .6), (16, -17.9, .6), (17.7, -16.2, .6), (19.0, -14.9, .55),
             (18.2, -11.4, .85), (18.5, -9.3, .75), (18, -7.4, .85), (18.4, -5.5, .7)]
    for i, (x, y, r) in enumerate(spots):
        h = r * (1.15 + .25 * sin(i * 2.3))
        if m.detail:
            m.dome(x, y, .05, r, h, GREENS[i % 3], 7, 3)
        elif i % 3:
            m.column(x, y, .05, r, h, GREENS[i % 3], 4, r * .55)
    # The corner notice board, left blank.
    w = m.wall((15.0, -19.3), (17.0, -17.3))
    for s in (.15, w.length - .15):
        w.box(s, 0, .2, .2, 2.2, MAROON)
    w.box(w.length / 2, .75, w.length - .4, .18, 1.2, "2d2f34")


def without_bottoms(m):
    """Boxes seen from far away never show their undersides."""
    draw = m.box
    def box(x, y, z, w, d, h, tint, angle=0, top=None, bottom=True):
        draw(x, y, z, w, d, h, tint, angle, top, False)
    m.box = box


def build(m):
    if not m.detail:
        without_bottoms(m)
    sanctuary(m)
    belfry(m)
    square_tower(m)
    porch(m, (-8.7, -21.5), (-1.3, -21.5), 3.6, (1,))
    porch(m, (19.7, 0), (19.7, 7.4), 3.4, (-1, 1))
    corner_porch(m)
    wings(m)
    parish_wing(m)
    hospital(m)
    garden(m)
