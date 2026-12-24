"""Brazos Hall and 208 East Fourth Street · Austin, Texas.

A painted brick rail-side warehouse with a steel pavilion on its roof, and the
three-storey brick office sharing its survey outline. Z=0 is 146.5 m NAVD88.
"""
from art import ashlar, brick, glass, lit, metal, standing_seam, warm

PLACE = {'name': 'Brazos Hall',
 'at': [-97.7416401, 30.2659577],
 'angle': -16.7,
 'group': 'building',
 'order': 74,
 'view': [-3, -8, 4.2, 19.4, 50, 31],
 'detail': 62,
 'replace': [[0, -0.6, 3, 3]],
 'anchor': [-15, -3, 12.2]}

CREAM = brick("ddd6c6")
TRIM = ashlar("ece6d8")
CAP = "c9c7bf"
STEEL = metal("e3e3dc")
IRON = metal("55504b")
DARK = glass("39464c")
ROOM = warm("5b5344")
OXIDE = metal("7e3d35")
TAN = brick("b29274")
STONE = ashlar("dbcdb2")

SOUTH, NORTH, WEST, EAST = -17.4, 22.2, -32.7, 9.35


def opening(f, s, z, w, h, paint, *, out=.05, rise=0):
    """Rectangular or low segmental-arched opening."""
    f.panel(s, z, w, h-rise, paint, out)
    if rise:
        n = 6 if f.model.detail else 3
        arc = [f.pt(s+w*(.5-i/n), z+h-rise*(2*i/n-1)**2, out) for i in range(n+1)]
        middle = f.pt(s, z+h-rise, out)
        for a, b in zip(arc, arc[1:]):
            f.model.tri(middle, a, b, paint)


def arched_window(m, f, s, z, w, h, paint):
    opening(f, s, z, w, h, paint, rise=.24)
    if m.detail:
        f.box(s, z-.17, w+.3, .2, .17, TRIM, .08)
        f.panel(s, z, .07, h-.05, IRON, .09)
        f.panel(s, z+h*.52, w, .07, IRON, .09)
        for i in range(6):
            t = w*(.5-(i+.5)/6)
            f.box(s+t, z+h-.24*(2*t/w)**2+.02, w/6+.03, .1, .21, TRIM, .06)


def parapet(m, a, b, z, top, paint, thick=.36, coping=CAP):
    """Freestanding wall above a roof, placed inside the outer face."""
    f = m.wall(a, b)
    f.box(f.length/2, z, f.length, thick, top-z, paint, -thick/2, top=coping)
    return f


def handrail(m, points, z, h=1.05, cables=3, paint=STEEL):
    """Slim posts and horizontal lines around a deck."""
    for a, b in zip(points, points[1:]):
        f = m.wall(a, b)
        f.box(f.length/2, z+h-.06, f.length, .07, .06, paint)
        if m.detail:
            n = max(1, round(f.length/2.4))
            for i in range(n+1):
                f.box(f.length*i/n, z, .06, .06, h-.06, paint)
            for j in range(cables):
                f.box(f.length/2, z+h*(j+.6)/(cables+.6), f.length, .025, .025, paint)


def warehouse(m):
    # The shell steps back at the northeast wing. Its roof drains to the north.
    main = [(WEST, SOUTH), (EAST, SOUTH), (EAST, 4.4), (10.2, 4.4), (10.2, NORTH), (WEST, NORTH)]
    m.sides(main, -2.4, main, 4.3, CREAM)
    south, north = 5.05, 4.3
    grade = lambda y: north+(south-north)*(NORTH-y)/(NORTH-SOUTH)
    for x0, x1, y0, y1 in ((WEST, EAST, SOUTH, 4.4), (WEST, 10.2, 4.4, NORTH)):
        m.quad((x0, y0, grade(y0)), (x1, y0, grade(y0)), (x1, y1, grade(y1)), (x0, y1, grade(y1)), "bdbbb4")
    # Slightly raised upper walls enclose the shallow roof slope.
    walls = [parapet(m, (WEST, SOUTH), (EAST, SOUTH), 4.3, 5.92, CREAM),
             parapet(m, (WEST, NORTH), (WEST, SOUTH+.36), 4.3, 5.92, CREAM)]
    parapet(m, (10.2, NORTH), (WEST+.36, NORTH), 4.3, 4.75, CREAM)
    parapet(m, (10.2, 10.7), (10.2, NORTH-.36), 4.3, 4.95, CREAM)

    # Corbelled courses and blank rectangular tablets above the upper lights.
    for f in walls:
        f.box(f.length/2, 5.82, f.length+.1, .16, .13, TRIM, .04)
        for z, d in ((4.92, .07), (5.05, .11), (5.18, .15)) if m.detail else ((5.05, .13),):
            f.box(f.length/2, z, f.length, d, .08 if m.detail else .3, TRIM, d/2)
        if m.detail:
            n = 4 if f is walls[0] else 3
            for i in range(n):
                s, w = f.length*(i+.5)/n, f.length/n*.66
                for z in (5.38, 5.7):
                    f.panel(s, z, w, .05, TRIM, .045)
                for e in (-1, 1):
                    f.panel(s+e*w/2, 5.38, .05, .37, TRIM, .045)

    front = walls[0]
    # Dock-level openings follow three building phases, with irregular spacing.
    plan = [(2.0, "window", 0), (5.35, "door", 0), (10.4, "cargo", 0), (14.8, "door", 1),
            (18.6, "cargo", 1), (22.6, "window", 0), (26.1, "window", 1), (29.7, "door", 0),
            (34.7, "cargo", 0), (39.4, "window", 0)]
    dock = .68
    for s, kind, occupied in plan:
        pane = ROOM if occupied else DARK
        if kind == "window":
            arched_window(m, front, s, dock+.72, 1.18, 2.12, pane)
        elif kind == "door":
            opening(front, s, dock, 1.3, 2.5, pane)
            if m.detail:
                front.box(s, dock+2.5, 1.5, .12, .13, IRON, .06)
                for e in (-.68, 0, .68):
                    front.box(s+e, dock, .08, .1, 2.5, IRON, .06)
        else:
            opening(front, s, dock, 2.85, 2.72, OXIDE)
            if m.detail:
                for e in (-.72, 0, .72):
                    front.panel(s+e, dock+.1, .05, 2.52, IRON, .085)
                front.box(s, dock+2.72, 3.1, .13, .12, IRON, .06)
        for e in ((-.8, .8) if kind == "cargo" else (0,)):
            front.panel(s+e, 4.02, 1.05, .7, DARK, .05)
            if m.detail:
                front.box(s+e, 3.9, 1.3, .15, .12, TRIM, .07)
                front.box(s+e, 4.72, 1.3, .13, .1, TRIM, .06)
                front.panel(s+e, 4.02, .06, .7, IRON, .08)

    # The street-side windows sit lower than the loading platform's openings.
    side = walls[1]
    end = side.length+.36
    for from_corner, kind, occupied in ((2.1, "arch", 0), (4.9, "arch", 1), (8.5, "blind", 0), (11.4, "blind", 0),
                                      (15.4, "arch", 0), (19.2, "arch", 0), (24.4, "cargo", 0),
                                      (29.4, "arch", 1), (33, "arch", 0), (36.4, "arch", 0)):
        s = end-from_corner
        if kind == "arch":
            arched_window(m, side, s, 1.22, 1.24, 2.4, ROOM if occupied else DARK)
        elif kind == "blind":
            side.panel(s, 1.42, 1.5, 1.8, "c3bcae", .035)
            if m.detail:
                side.box(s, 1.28, 1.74, .17, .14, TRIM, .07)
        else:
            opening(side, s, .02, 3.1, 3.25, OXIDE)
            if m.detail:
                for j in range(5):
                    side.panel(s, .5+j*.55, 3.0, .05, IRON, .08)
                side.box(s, 3.27, 3.5, .18, .24, TRIM, .08)

    # Alley-facing service openings.
    alley = m.wall((10.2, NORTH), (WEST, NORTH))
    for i, s in enumerate((3, 7.8, 13.4, 19.5, 26, 32.2, 38.4)):
        alley.panel(s, 1.05, 2.3 if i == 2 else 1.1, 2.05, IRON if i == 2 else DARK, .05)

    # Raised concrete platform, ramp and steps along Fourth Street.
    concrete = ashlar("a9a59b")
    m.box(-9.5, SOUTH-1.05, -2.4, 36.4, 2.1, 3.08, concrete, top="b9b5aa", bottom=False)
    y0, y1 = SOUTH-1.45, SOUTH
    a, b, z0, z1 = -32.1, -27.7, -.42, .68
    m.quad((a, y0, z0), (b, y0, z1), (b, y1, z1), (a, y1, z0), "b1ada2")
    m.tri((a, y0, z0), (b, y0, z0-1.6), (b, y0, z1), concrete)
    m.tri((a, y0, z0), (a+.01, y0, z0-1.6), (b, y0, z0-1.6), concrete)
    for i in range(4 if m.detail else 0):
        m.box(8.83, SOUTH-1.05, -2.4, .28, 2.1, 1.55+i*.3, concrete, bottom=False)
    handrail(m, [(-27.7, SOUTH-2.0), (8.6, SOUTH-2.0)], .68, cables=1, paint=IRON)
    if m.detail:
        m.beam((a, y0+.05, z0+1), (b, y0+.05, z1+1), .04, IRON, 4)
        m.beam((a, y0+.05, z0), (a, y0+.05, z0+1), .035, IRON, 4)

    # Thin corrugated canopy on diagonal rods. Lidar places the outer edge at 3.45 m.
    x0, x1 = -29.2, 8.85
    inner, outer = (SOUTH-.02, 3.8), (SOUTH-2.45, 3.45)
    m.quad((x0, outer[0], outer[1]), (x1, outer[0], outer[1]), (x1, inner[0], inner[1]), (x0, inner[0], inner[1]),
           standing_seam("a8afad"))
    m.quad((x0, inner[0], inner[1]-.09), (x1, inner[0], inner[1]-.09), (x1, outer[0], outer[1]-.09),
           (x0, outer[0], outer[1]-.09), metal("6f7370"))
    m.box((x0+x1)/2, outer[0], outer[1]-.15, x1-x0, .09, .18, metal("8b9290"))
    for e in (x0, x1):
        m.box(e, (inner[0]+outer[0])/2, 3.44, .08, 2.43, .2, metal("8b9290"))
    if m.detail:
        for i in range(10):
            x = x0+.5+(x1-x0-1)*i/9
            m.beam((x, SOUTH-.05, 2.35), (x, outer[0]+.35, 3.4), .035, IRON, 4)
    for x in (-24.8, -17.6, -10.4, -3.2, 4.8):
        if m.detail:
            m.box(x, SOUTH-.62, 3.44, .32, .18, .1, lit("ffd49a"))
        m.light(x, SOUTH-.95, 1.5, 2, "ffc182")


def pavilion(m):
    """Open event deck under a metal roof, set back from both streets."""
    z = 5.75
    wood = "77604d"
    m.box(-15.8, .75, 4.5, 25.6, 26.9, z-4.5, metal("9b9a94"), top=wood, bottom=False)
    x0, x1, y0, y1 = -27.1, -3.25, -9.75, 14.35
    west, east = 11.32, 10.86
    height = lambda x: west+(east-west)*(x-x0)/(x1-x0)
    a, b, c, d = (x0, y0), (x1, y0), (x1, y1), (x0, y1)
    top = [(*p, height(p[0])) for p in (a, b, c, d)]
    low = [(*p, height(p[0])-.46) for p in (a, b, c, d)]
    m.quad(*top, "d3d5d4")
    m.quad(*low[::-1], metal("8f938f"))
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], top[j], top[i], STEEL)
    xs, ys = (-26.55, -19, -11.4, -3.8), (-9.2, -1.6, 6, 13.8)
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            if m.detail or i in (0, 3) or j in (0, 3):
                m.box(x, y, z, .3, .3, height(x)-.4-z, STEEL, top=False, bottom=False)
    # Service side and north end are closed with ribbed metal.
    ribbed = standing_seam("bfc3c0")
    m.box(-3.45, 4.6, z, .16, 19, 4.75, ribbed, bottom=False)
    m.box(-15.2, 14.1, z, 22.8, .16, 4.85, ribbed, bottom=False)
    service = m.wall((-3.37, -4.9), (-3.37, 14.1))
    service.panel(12.3, z+.02, 2.6, 2.4, DARK, .04)
    # Shallow horizontal sunshades leave the lower two thirds open.
    louvres = 7 if m.detail else 3
    for f in (m.wall((x0+.3, y1-.4), (x0+.3, y0+.3)), m.wall((x0+.3, y0+.3), (-10.4, y0+.3))):
        for j in range(louvres):
            f.box(f.length/2, 9.05+j*(1.68/louvres), f.length-.25, .1, .085 if m.detail else .13, STEEL)
    # Stair and lift enclosure meets the southern edge of the roof.
    m.box(-7.15, -11.85, 4.6, 5.9, 4.25, 3.9, standing_seam("c5c5be"), top="b9bab5", bottom=False)
    lift = m.wall((-10.1, -9.72), (-10.1, -13.97))
    lift.panel(2, z, 1.9, 2.2, DARK, .05)
    handrail(m, [(-26.8, 14.1), (-28.4, 14.1), (-28.4, -12.5), (-10.2, -12.5)], z)
    if m.detail:
        for y in (-7, -2, 3, 8):
            m.box(-27.75, y, z, .6, 1.8, .58, metal("8b7768"), top="65804f")
        for x in (-24, -18.5, -13):
            m.box(x, -11.95, z, 1.8, .6, .58, metal("8b7768"), top="65804f")
        for y in (-5.4, 2.2, 9.8):
            for x in (-22.8, -15.2, -7.6):
                m.box(x, y, 10.25, .34, .34, .12, lit("ffe0ae"))
    for y in (-5.4, 2.2, 9.8):
        m.light(-15.2, y, 6.6, 3.9, "ffcf94")

    # Screened equipment platform behind the pavilion.
    m.box(-18.3, 18.2, 4.3, 15.7, 7.5, 1.45, metal("a3a49f"), top="9a9b96", bottom=False)
    for x, w in ((-22.9, 2.6), (-17.4, 3.2), (-12.85, 2.3)):
        for y, d in ((16.25, 1.9), (20.05, 2.4)):
            m.box(x, y, 5.75, w, d, 1.5, metal("b9bcb8"), top="8c908e", bottom=False)
            if m.detail:
                m.column(x, y, 7.25, .62, .13, "566065", 10)
    parapet(m, (-10.45, 21.95), (-26.15, 21.95), 5.75, 7.1, standing_seam("adb0ab"), .1)

    # Low rear terrace, with an outside stair to the parking court.
    m.box(5.02, 7.45, 4.45, 16.05, 6, 1.3, metal("a5a39c"), top="8e7a65")
    handrail(m, [(-2.9, 4.55), (13, 4.55), (13, 10.35), (-2.9, 10.35)], z)
    for y in (4.8, 10.1):
        m.box(12.85, y, -2, .18, .18, 6.5, IRON)
    for i in range(12 if m.detail else 0):
        m.box(12.3, 4.3-i*.37, 5.35-i*.42, 1.15, .4, .12, IRON)
    if m.detail:
        for x in (11.76, 12.84):
            m.beam((x, 4.4, 5.35), (x, .1, .5), .06, IRON, 4)
            m.beam((x, 4.4, 6.35), (x, .1, 1.5), .035, IRON, 4)
    # Condensers on the lower roof between the pavilion and office.
    for x in (-1.2, .9, 3, 5.1, 7.2):
        m.box(x, 2.5, 4.6, 1.3, 1.2, 1.05, metal("bfc2be"), top="82888a", bottom=False)
        if m.detail:
            m.column(x, 2.5, 5.65, .42, .08, "566065", 9)


def office(m):
    """Three floors of brick, with cut-stone lines and small metal canopies."""
    south, north, west, east = -18.8, -5, 9.4, 52.2
    plan = [(west, south), (east, south), (east, north), (19.9, north), (19.9, -.9), (west, -.9)]
    m.sides(plan, -3, plan, 12.52, TAN)
    m.cap(plan, 11.85, "d0cec5")
    # Inner parapet faces and a thin coping, without covering the roof.
    inside = [(west+.35, south+.35), (east-.35, south+.35), (east-.35, north-.35),
              (19.55, north-.35), (19.55, -1.25), (west+.35, -1.25)]
    m.sides(inside[::-1], 11.85, inside[::-1], 12.52, "b8b0a2")
    m.cap(plan, 12.52, STONE, [inside])
    walls = m.walls(plan)
    lit_rooms = {(0, 1, 2), (0, 1, 7), (0, 2, 4), (0, 0, 5), (0, 2, 9), (1, 1, 1),
                 (2, 1, 3), (2, 2, 6), (2, 0, 1), (4, 1, 0)}
    for k, bays in ((0, 11), (1, 3), (2, 8), (3, 1), (4, 2)):
        f = walls[k]
        step = f.length/bays
        for z, h, d in ((3.02, .28, .1), (7.2, .2, .08), (11.42, .3, .15)):
            f.box(f.length/2, z, f.length+(.1 if k in (0, 1) else 0), d, h, STONE, d/2)
        for floor, z, h in ((0, .1, 2.55), (1, 4.2, 2.1), (2, 8.25, 2.1)):
            for j in range(bays):
                s = (j+.5)*step
                pane = ROOM if (k, floor, j) in lit_rooms else DARK
                entrance = k == 0 and floor == 0 and j in (2, 8)
                w, base, tall = (2.3, -.55, 3.1) if entrance else (1.85, z, h)
                f.panel(s, base, w, tall, pane, .045)
                if not m.detail:
                    continue
                f.box(s, base+tall, w+.36, .13, .22, STONE, .06)
                if not entrance:
                    f.box(s, base-.14, w+.25, .19, .14, STONE, .08)
                f.panel(s, base, .08, tall, IRON, .085)
                f.panel(s, base+tall*.69, w, .07, IRON, .085)
                if floor < 2 and k == 0 and j % 2 == 0:
                    f.box(s, base+tall+.26, w+.6, .85, .09, metal("4c5b5b"), .43)
                    for e in (-1, 1):
                        u = s+e*w*.5
                        m.beam(f.pt(u, base+tall+1, .05), f.pt(u, base+tall+.34, .75), .025, IRON, 4)
        if m.detail:
            for j in range(1, bays):
                if j % 2 and k in (0, 2):
                    f.box(j*step, -1.6, .42, .13, 13.1, TAN, .06)
    # Low rear annex toward San Jacinto.
    annex = [(44.4, -5), (51.2, -5), (51.2, 2.8), (44.4, 2.8)]
    m.prism(annex, -2.6, 4.5, TAN, "d2d0c8")
    for f in m.walls(annex)[1:]:
        f.box(f.length/2, 4.25, f.length+.12, .16, .3, STONE, .05)
        f.panel(f.length/2, .5, 2.1, 2.25, DARK, .05)
    # Survey-located plant and narrow roof walkways.
    for x, y, w, d, h in ((35.2, -8.3, 4.2, 2.3, 1.75), (28.4, -8, 1.8, 1.5, 1.2), (26, -12.1, 1.8, 1.8, .8),
                          (16, -5.8, 2, 1.5, .9), (43.8, -8.6, 1.7, 1.5, .8), (21.8, -8.1, 1.6, 1.4, .8)):
        m.box(x, y, 11.85, w, d, h, metal("aeb5b3"), top="858d8c", bottom=False)
        if m.detail:
            m.column(x, y, 11.85+h, min(w, d)*.34, .1, "566065", 10)
    if m.detail:
        for x, y, w, d in ((30.5, -10.4, 34, .55), (47.3, -13.1, .55, 4.9), (15, -7.9, .55, 4.5)):
            m.box(x, y, 11.86, w, d, .07, "657f73", bottom=False)
    front = walls[0]
    for j in (2, 8):
        s = front.length*(j+.5)/11
        m.light(*front.pt(s, 2.4, .8), 3.8, "ffcf96")


def build(m):
    warehouse(m)
    pavilion(m)
    office(m)
