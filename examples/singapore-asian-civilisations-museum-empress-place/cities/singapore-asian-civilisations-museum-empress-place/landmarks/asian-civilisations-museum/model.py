"""Asian Civilisations Museum, 1 Empress Place, Singapore.

+X runs along the building to the Cavenagh Bridge front, -Y faces the river.
The plan is regularised from approximate machine-inferred footprints. Heights
are estimates from storey counts and proportion.
"""
from math import cos, pi, sin

from art import clay, clear_glass, glass, metal, rectangle, warm, washed

NORTH_PORCH = (-17.6, 26.8, -3.6, 32.6)
CUBE = (-35.6, 12.0, -23.6, 35.2)
RIVER = (-31.2, -27.6, 25.7, -3.1)        # 2015 riverfront gallery

# Three-storey outline, counterclockwise from the river end of the long wing.
PLAN = [(25.7, -45), (42, -45), (42, -15.8), (58.4, -15.8), (58.4, -10.5), (65.2, -10.5),
        (65.2, 7.5), (58.4, 7.5), (58.4, 12.7), (42, 12.7), (42, 20.5), (25.7, 20.5),
        (25.7, 12.3), (-.4, 12.3), (-.4, 27), (-20.8, 27), (-20.8, 9.9), (-39.7, 9.9),
        (-39.7, 34.1), (-58.3, 34.1), (-58.3, 10), (-65.2, 10), (-65.2, -5.3), (-58.3, -5.3),
        (-58.3, -17), (-43.2, -17), (-43.2, -29.5), (-31.2, -29.5), (-31.2, -5.7),
        (-20.8, -5.7), (-20.8, -23.9), (-4, -23.9), (-4, -3.1), (25.7, -3.1)]
TALL = [(-43.2, -29.5), (-31.2, -29.5), (-31.2, -5.7), (-43.2, -5.7)]


def grow(ring, d):
    """Offset a right-angled counterclockwise outline."""
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        def normal(a, b):
            return ((b[1] > a[1]) - (b[1] < a[1]), (b[0] < a[0]) - (b[0] > a[0]))
        n, k = normal(p, q), normal(q, r)
        out.append((q[0] + d * (n[0] + k[0]), q[1] + d * (n[1] + k[1])))
    return out


PLACE = dict(
    name="Asian Civilisations Museum", at=[103.851466, 1.2874877], angle=-34.7,
    group="attraction", view=[4, -1, 6, 18.65, 54, -80], detail=60,
    replace=[PLAN, [-39.7, 9.9, -20.8, 35.2], [-17.6, 26.8, -3.6, 32.6], [-31.2, -27.6, 25.7, -3.1]],
    lot=dict(surface="plaza", ground=[
        (24.5, -46.2), (43.2, -46.2), (43.2, -17), (59.6, -17), (59.6, -11.7), (70.2, -11.7),
        (70.2, 8.7), (59.6, 8.7), (59.6, 13.9), (43.2, 13.9), (43.2, 21.7), (.8, 21.7), (.8, 33.8), (-19.6, 33.8), (-19.6, 36.4), (-59.5, 36.4),
        (-59.5, 11.2), (-66.4, 11.2), (-66.4, -6.5), (-59.5, -6.5), (-59.5, -18.2),
        (-44.4, -18.2), (-44.4, -30.7), (-30, -30.7), (-30, -28.8), (14, -28.8), (24.5, -41)]),
)

BAND, CORNICE, PARAPET = 6.1, 14.05, 15.15
WALL = washed("f2d483")
BASE = washed("e8dfc8")
TRIM = washed("efe8d4")
JOINT = "cfc4aa"
SHUTTER = "bcbcae"
PANE = glass("46525a")
LAMP = warm("56605f")
ROOF = clay("b4553a")
DECK = "bdb8aa"
DARK = metal("44484a")
TITAN = metal("73777a")
VOID = "8c7c62"


def ring(m, plan, z0, z1, out, tint=TRIM):
    """A projecting course with its weathering top and soffit."""
    o, u = grow(plan, out), grow(plan, out * .65)     # undercut, so no sliver shows from above
    m.sides(u, z0, o, z1, tint)
    n = len(plan)
    for i in range(n):
        j = (i + 1) % n
        m.quad((*o[i], z1), (*o[j], z1), (*plan[j], z1), (*plan[i], z1), tint)
        if m.detail:
            m.quad((*u[j], z0), (*u[i], z0), (*plan[i], z0), (*plan[j], z0), tint)


def hip(m, x0, y0, x1, y1, z, rise):
    """Clay hips on all four sides, ridge along the longer axis."""
    h = min(x1 - x0, y1 - y0) / 2
    if x1 - x0 > y1 - y0:
        a, b = (x0 + h, y0 + h, z + rise), (x1 - h, y0 + h, z + rise)
        c = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
        m.quad(c[0], c[1], b, a, ROOF)
        m.quad(c[2], c[3], a, b, ROOF)
        m.tri(c[1], c[2], b, ROOF)
        m.tri(c[3], c[0], a, ROOF)
    else:
        a, b = (x0 + h, y0 + h, z + rise), (x0 + h, y1 - h, z + rise)
        c = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
        m.quad(c[1], c[2], b, a, ROOF)
        m.quad(c[3], c[0], a, b, ROOF)
        m.tri(c[0], c[1], a, ROOF)
        m.tri(c[2], c[3], b, ROOF)


def dormer(m, x, y, dx, dy, z=15.6):
    """Small gabled dormer. (dx, dy) points out of the roof."""
    w, back, h = .85, 3.0, 1.25
    def p(s, t, u):
        return (x + dx * t - dy * s, y + dy * t + dx * s, z + u)
    m.quad(p(-w, 0, -.6), p(w, 0, -.6), p(w, 0, h), p(-w, 0, h), TRIM)
    m.tri(p(-w, 0, h), p(w, 0, h), p(0, 0, h + .65), TRIM)
    m.quad(p(w, 0, -.6), p(w, -back, -.6), p(w, -back, h), p(w, 0, h), TRIM)
    m.quad(p(-w, -back, -.6), p(-w, 0, -.6), p(-w, 0, h), p(-w, -back, h), TRIM)
    e = w + .3
    m.quad(p(e, .3, h - .2), p(e, -back, h - .2), p(0, -back, h + .7), p(0, .3, h + .7), ROOF)
    m.quad(p(-e, -back, h - .2), p(-e, .3, h - .2), p(0, .3, h + .7), p(0, -back, h + .7), ROOF)
    if m.detail:
        m.quad(p(-.5, .04, .1), p(.5, .04, .1), p(.5, .04, 1.1), p(-.5, .04, 1.1), PANE)


def on(k, i, floor):
    """The same few occupied rooms at both levels."""
    return (k * 37 + i * 23 + floor * 41 + k * i * 7) % 11 < 2


def french(m, w, s, z, h, lit):
    if m.detail:
        w.panel(s, z - .05, 1.82, h + .25, TRIM, .05)
        w.panel(s, z, 1.42, h * .36, SHUTTER, .09)
        w.panel(s, z + h * .36, 1.42, h * .64, LAMP if lit else PANE, .09)
        w.panel(s, z, .12, h, SHUTTER, .12)
        w.panel(s, z + h * .68, 1.42, .09, SHUTTER, .12)
        w.box(s, z + h + .32, 2.4, .5, .2, TRIM)
    else:
        w.panel(s, z + h * .3, 1.45, h * .7, LAMP if lit else PANE, .09)


def attic(m, w, s, z, lit, h=1.35):
    if m.detail:
        w.panel(s, z - .2, 1.8, h + .4, TRIM, .05)
        w.panel(s, z, 1.4, h, LAMP if lit else PANE, .09)
        w.panel(s, z, .1, h, SHUTTER, .12)
    else:
        w.panel(s, z, 1.4, h, LAMP if lit else PANE, .09)


def facade(m, k, a, b, ground=True, upper=True):
    w = m.wall(a, b)
    if w.length < 5:
        return
    n = max(1, round(w.length / 4.35))
    porch = k == 5
    if porch:
        n = 3
    if ground:
        if m.detail:
            for j in range(7):
                w.panel(w.length / 2, 1.0 + j * .7, w.length, .055, JOINT, .025)
    for i in range(n):
        s = w.length * (i + .5) / n
        if porch:
            wide = 3.3 if i == 1 else 2.8
            w.arch(s, .1, wide + .7, 5.35 if i == 1 else 5.0, TRIM, .06, 10 if m.detail else 5)
            w.arch(s, .1, wide, 5.0 if i == 1 else 4.6, VOID, .1, 10 if m.detail else 5)
            w.arch(s, .5, 1.7, 3.5, LAMP, .14, 6)
        elif ground:
            if m.detail:
                w.arch(s, .75, 2.1, 4.2, TRIM, .05, 7)
                w.arch(s, .75, 1.5, 3.85, LAMP if on(k, i, 0) else PANE, .09, 7)
                w.panel(s, .75, 1.5, 1.1, SHUTTER, .11)
                w.panel(s, .75, .11, 3.1, SHUTTER, .13)
            else:
                w.panel(s, 1.85, 1.45, 2.5, LAMP if on(k, i, 0) else PANE, .09)
        if not upper:
            continue
        french(m, w, s, 6.75, 3.15, on(k, i, 1))
        attic(m, w, s, 11.2, on(k, i, 2))
    if m.detail and upper:
        for i in range(n + 1):
            s = min(max(w.length * i / n, .55), w.length - .55)
            w.panel(s, 6.4, .74, 6.65, TRIM, .11)
            w.panel(s, 6.4, .96, 1.35, TRIM, .15)
            w.panel(s, 12.75, .92, .3, TRIM, .15)
        t = round(w.length / .95)                    # modillions under the cornice
        for i in range(t):
            w.panel(w.length * (i + .5) / t, 13.72, .36, .3, JOINT, .19)


def historic(m):
    m.sides(PLAN, 0, PLAN, BAND, BASE)
    m.sides(PLAN, BAND, PLAN, PARAPET, WALL)
    m.sides(grow(PLAN, .02), 13.05, grow(PLAN, .02), 13.7, TRIM)
    m.sides(grow(PLAN, .03), CORNICE, grow(PLAN, .03), PARAPET, TRIM)
    m.cap(PLAN, PARAPET, DECK)
    if m.detail:
        ring(m, PLAN, BAND - .1, BAND + .25, .28)
    else:
        m.sides(grow(PLAN, .2), BAND - .1, grow(PLAN, .02), BAND + .3, TRIM)
    ring(m, PLAN, CORNICE, CORNICE + .34, .75)
    if m.detail:
        ring(m, PLAN, 0, .65, .14, BASE)
        ring(m, PLAN, PARAPET - .16, PARAPET + .05, .12)
    for k, (a, b) in enumerate(zip(PLAN, PLAN[1:] + PLAN[:1])):
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        hidden = -31.3 < x < 25.8 and y < -3 and not (a[0] < -20.7 and b[0] < -31)
        facade(m, k, a, b, not hidden and not (9 < y < 34 and -39.8 < x < -20.7))
    # The long wing stands clear of the gallery at its river end.
    facade(m, 40, (25.7, -27.8), (25.7, -45), upper=False)


def roofs(m):
    z = PARAPET - .05
    hip(m, 26.9, -43.8, 40.8, 19.3, z, 3.6)
    hip(m, 39.0, -14.4, 55.0, 11.3, z, 3.3)
    hip(m, -18.0, -1.9, 39.6, 11.1, z, 3.35)
    hip(m, -19.5, -22.6, -5.2, 25.8, z, 3.55)
    hip(m, -50, -4.4, -12, 8.6, z, 3.35)
    hip(m, -57.0, -15.7, -41.6, 32.8, z, 3.8)
    for y in (-41, -36.4, -31.8, -27.2):
        dormer(m, 39.8, y, 1, 0)
        dormer(m, 27.9, y, -1, 0)
    for x, y, dx, dy in ((54, -1.5, 1, 0), (-6.2, -13, 1, 0), (-6.2, 18, 1, 0), (6, 10, 0, 1),
                         (13, -.8, 0, -1), (-18.5, 18, -1, 0), (-42.6, 14, 1, 0), (-42.6, 26, 1, 0),
                         (-56, 9, -1, 0), (-35, 7.6, 0, 1)):
        dormer(m, x, y, dx, dy)
    # Square glazed lantern over the inner stair.
    x, y = -25.6, 2.1
    body = rectangle(x, y, 7.2, 7.2)
    m.prism(body, z, 19.2, TRIM, cap=False)
    m.box(x, y, 19.2, 8.1, 8.1, .3, TRIM)
    m.prism(rectangle(x, y, 7.3, 7.3), 19.5, 21.6, glass("9fb3a8"), cap=False, roof=rectangle(x, y, .3, .3))
    if m.detail:
        for u, v in rectangle(x, y, 7.3, 7.3):
            m.beam((u, v, 19.55), (x, y, 21.65), .08, "dcdccf", 3)
        for w in m.walls(body):
            w.row(3, 17.5, 1.2, 1.5, PANE, .4)
    # Rooftop condensers on the flat gutters.
    for x, y in ((41.3, 16.5), (-2.2, 15), (-2.2, 21.6), (-2.2, 23.2)) if m.detail else ():
        m.box(x, y, PARAPET, .8, 1.1, .9, "d5d6d1", bottom=False)
    # Unlettered sign rail on the river parapet of the centre pavilion.
    m.box(-12.4, -23.6, PARAPET, 13, .15, .8, DARK)
    # Antennas behind the entrance parapet.
    for x, y, h in ((59.6, -6, 2.1), (60.4, -1, 2.6), (59.8, 3.6, 1.9)):
        m.wire((x, y, PARAPET), (x, y, PARAPET + h), .04, DARK)


def pavilion(m):
    """Four-storey block nearest the river, hipped on the river end only."""
    z, top = PARAPET, 20.6
    m.sides(TALL, z, TALL, top, WALL)
    m.cap(TALL, top, DECK)
    ring(m, TALL, 19.5, 19.85, .65)
    m.sides(grow(TALL, .03), 19.85, grow(TALL, .03), top, TRIM)
    hip(m, -42.3, -28.6, -32.1, -19.6, top - .05, 2.0)
    m.box(-33.6, -8.0, top, 2.2, 2.2, 1.7, DECK)
    for k, (a, b) in enumerate(zip(TALL, TALL[1:] + TALL[:1])):
        w = m.wall(a, b)
        n = round(w.length / 4.2)
        for i in range(n):
            french(m, w, w.length * (i + .5) / n, 15.85, 2.6, on(k + 50, i, 3))
        if m.detail:
            for i in range(n + 1):
                w.panel(min(max(w.length * i / n, .5), w.length - .5), 15.4, .9, 4.0, TRIM, .08)
    m.wire((-39, -10, top), (-39, -10, top + 2.6), .04, DARK)


def riverfront(m):
    """Low gallery of 2015 under a paved terrace with round rooflights."""
    x0, y0, x1, y1 = RIVER
    top = 5.35
    m.quad((x0, y0, 4.75), (x1, y0, 4.75), (x1, y0, top), (x0, y0, top), TITAN)
    m.quad((x0, y0, top), (x1, y0, top), (x1, y1, top), (x0, y1, top), "aaa89f")
    m.quad((x1, y0, 0), (x1, y0 + 4, 0), (x1, y0 + 4, top), (x1, y0, top), TITAN)
    back = y0 + 2.6
    m.quad((x0, back, 0), (x1, back, 0), (x1, back, 4.75), (x0, back, 4.75), glass("33403f"))
    m.quad((x0, back, 4.75), (x1, back, 4.75), (x1, y0, 4.75), (x0, y0, 4.75), DARK)
    m.quad((x0, y0, .12), (x1, y0, .12), (x1, back, .12), (x0, back, .12), "a09f98")
    w = m.wall((x0, back), (x1, back))
    for i, s in enumerate((3.4, 8.2, 14.8, 21.6, 40.2, 44.4, 48.6)):
        if i in (1, 3, 5):
            w.panel(s, .2, 2.4, 3.9, LAMP, .06)
    for s, c in ((29, 8), (54.4, 5)):               # solid portal cheeks
        w.box(s, .12, c, 2.2, 4.63, TITAN, out=1.1)
    if m.detail:
        for i in range(27):
            w.panel(.5 + i * 2.15, 0, .13, 4.75, DARK, .1)
    for i in range(5):
        for j in range(3):
            x, y = -.5 + i * 5.4, -22.5 + j * 6.5
            if y > -9 or x > -3.5:
                c = [(x + 1.05 * cos(pi * t / 4), y + 1.05 * sin(pi * t / 4)) for t in range(0, 8, 1 if m.detail else 2)]
                m.cap(c, top + .05, warm("c8d2cc") if (i + j) % 3 == 0 else glass("a5b5b0"))
    rail = clear_glass("bdd3cf")
    m.quad((x0, y0 + .2, top), (x1, y0 + .2, top), (x1, y0 + .2, top + 1.05), (x0, y0 + .2, top + 1.05), rail)
    m.box((x0 + x1) / 2, y0 + .2, top + 1.05, x1 - x0, .08, .07, DARK)


def cube(m):
    """Titanium box of 2015 raised over the old arcaded link."""
    a, s, b, n = CUBE
    # Arcaded link and dark glazed atrium behind the box.
    m.prism(rectangle(-30.25, 19.5, 18.9, 19.2), 0, 5.2, BASE, TRIM)
    w = m.wall((-20.8, 29.1), (-39.7, 29.1))
    for i in range(3):
        w.arch(3.2 + 6.25 * i, .1, 4.6, 4.5, TRIM, .05, 8 if m.detail else 5)
        w.arch(3.2 + 6.25 * i, .1, 3.9, 4.1, LAMP if i == 1 else VOID, .1, 8 if m.detail else 5)
    m.box(-30.25, 17.4, 5.2, 18.9, 15, 7.7, glass("52655f"), top=glass("8ba29b"), bottom=False)
    m.box((a + b) / 2, (s + n) / 2, 5.6, b - a, n - s, 8.1, TITAN, top=metal("8b8f90"))
    w = m.wall((b, n), (a, n))
    for i in range(6):
        w.panel(3.3 + i * 1.05, 6.6, .2, 6.1, LAMP if i in (1, 4) else "202426", .05)
    if m.detail:
        for x in range(1, 12):
            if not 2 < x < 10:
                w.panel(x, 5.6, .04, 8.1, "54585b", .03)
        w.panel(w.length / 2, 9.9, w.length, .04, "54585b", .03)
        for w in (m.wall((b, 29), (b, n)), m.wall((a, n), (a, 29))):
            w.panel(3.1, 5.6, .05, 8.1, "54585b", .03)
        for i in range(8):
            y = 11 + i * 1.9
            m.box(-30.25, y, 12.9, 18.9, .1, .1, DARK, bottom=False)


def porch(m):
    """Rusticated carriage porch on the Empress Place side."""
    x0, y0, x1, y1 = NORTH_PORCH
    r = rectangle((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)
    m.prism(r, 0, BAND, BASE, DECK)
    ring(m, r, BAND - .1, BAND + .25, .3)
    for i, w in enumerate(m.walls(r)):
        if i == 0:
            continue
        n = 3 if i == 2 else 1
        for j in range(n):
            s = w.length * (j + .5) / n
            wide = 3.2 if n == 3 else 4.0
            w.arch(s, .05, wide + .7, 5.3, TRIM, .05, 9 if m.detail else 5)
            w.arch(s, .05, wide, 4.95, VOID, .1, 9 if m.detail else 5)
        if m.detail:
            for j in range(7):
                w.panel(w.length / 2, 1 + j * .7, w.length, .055, JOINT, .025)
        w.box(w.length / 2, BAND + 1.05, w.length, .3, .18, TRIM, out=-.2)
        w.box(w.length / 2, BAND + .25, w.length, .14, .8, "ddd4be", out=-.2)
        for s in (.35, w.length - .35):
            w.box(s, BAND + .25, .7, .5, 1.1, TRIM, out=-.25)


def grounds(m):
    # Balcony and thin canopy at the river end of the long wing.
    m.box(33.85, -45.55, 6.2, 15.4, 1.1, .16, DARK)
    m.box(33.85, -46.0, 7.2, 15.4, .06, .07, DARK)
    if m.detail:
        for i in range(27):
            m.box(26.3 + i * .58, -46.0, 6.36, .05, .05, .84, DARK, top=False, bottom=False)
    # Entrance steps and the pair of flagpoles.
    for i in range(2):
        m.box(65.4, -1.5, 0, 1.6 - i * .5, 13.2, .14 * (i + 1), "a6a49d", bottom=False)
    for y in (-7.4, 4.4):
        m.beam((69.2, y, 0), (69.2, y, 14.6), .09, metal("a9adae"), 5 if m.detail else 3, .05)
    y = -7.4
    for z, tint in ((12.7, "f4f2ec"), (13.5, "cf2f37")):
        m.quad((69.2, y, z), (69.2, y + 2.2, z - .25), (69.2, y + 2.2, z + .55), (69.2, y, z + .8), tint)
        m.quad((69.18, y + 2.2, z - .25), (69.18, y, z), (69.18, y, z + .8), (69.18, y + 2.2, z + .55), tint)
    for y in (-7.5, -1.5, 4.5):
        m.light(66.4, y, 2.6, 4.2, "ffc27a")
    for x, y in ((-10.6, 33), (-30, 31), (12, -26.5), (-24, -26.5)):
        m.light(x, y, 2.6, 4.6, "ffd09a")


def build(m):
    historic(m)
    roofs(m)
    pavilion(m)
    riverfront(m)
    cube(m)
    porch(m)
    grounds(m)
