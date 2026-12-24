"""Sentinel Building. The local origin is the axis of the round corner."""
from math import cos, radians, sin, tau

from art import ashlar, brass, circle, edges, glass, metal, warm, window

PLACE = dict(name="Sentinel Building", at=[-122.40509, 37.796616828], angle=9.6,
             group="building", view=[3.4, -7.6, 16.25, 19.66, 67, 146],
             anchor=[0, 0, 35.6], detail=62, replace=[[3.75, -8.75, 3, 3]])

COPPER = metal("548e7f")
RIDGE = metal("8ab7a0")
REVEAL = metal("2b5752")
IRON = metal("303b3d")
SASH = "986849"
TILE = ashlar("f3ebd9")
AWNING = "9e2036"
BASE, STOREY = 4.18, 3.82
BAY_TOP = BASE + 5 * STOREY


def pane(w, s, z, width, height, light, out=.05):
    """The same rooms are occupied at either scale."""
    if w.model.detail:
        w.panel(s, z - .08, width + .16, height + .16, REVEAL, out - .03)
    w.panel(s, z, width, height, window("62676a") if light else glass("485d6b"), out)
    if w.model.detail:
        w.panel(s, z + height * .61, width, .085, SASH, out + .025)
        w.panel(s, z - .07, width + .15, .085, RIDGE, out + .03)


def bay(m, wall, centre, width, round_bay, index):
    """Five projecting storeys, then a window set into the tile above."""
    def plan(extra):
        r = width / 2 + extra
        d = .85 + extra
        points = [(-r, -.08), (-r, d), (r, d), (r, -.08)]
        if round_bay:
            points = [(-r, -.08), (-.5*r, .86*d), (0, d), (.5*r, .86*d), (r, -.08)]
        return [wall.xy(centre + x, y) for x, y in points]

    outline = plan(0)
    m.prism(outline, BASE, BAY_TOP, COPPER, cap=False, bottom=True)
    faces = m.walls(outline)[:-1]
    front = (1, 2) if round_bay else (1,)
    for floor in range(5):
        z = BASE + STOREY * floor
        occupied = (index * 7 + floor * 3 + floor * index) % 11 < 3
        m.prism(plan(.07), z + .12, z + .29, REVEAL, cap=RIDGE, bottom=True)
        if m.detail:
            m.prism(plan(.06), z + 1.04, z + 1.16, RIDGE, bottom=True)
        for j, w in enumerate(faces):
            count = 2 if not round_bay and j == 1 else 1
            unit = w.length / count
            for i in range(count):
                s = (i + .5) * unit
                pane(w, s, z + 1.28, unit - .27, 2.16, occupied and j in front)
                if m.detail:
                    w.panel(s, z + .39, unit - .18, .53, REVEAL)
                    w.arch(s, z + .40, min(.71, unit - .26), .47, COPPER, .065, n=5)
                    w.panel(i * unit + .06, z + 1.2, .09, 2.44, RIDGE, .06)

    m.prism(plan(.12), BAY_TOP - .16, BAY_TOP + .13, REVEAL, cap=RIDGE, bottom=True)
    if round_bay:
        wall.arch(centre, BAY_TOP, width, 3.4, COPPER)
        wall.arch(centre, BAY_TOP + .12, width - .38, 3.09, glass("405468"), .085)
        for x in (-.54, .54):
            wall.panel(centre + x, BAY_TOP, .12, 3.17, COPPER, .12)
        wall.panel(centre, BAY_TOP + 1.65, width - .36, .11, SASH, .12)
    else:
        wall.panel(centre, BAY_TOP, width, 2.9, COPPER)
        for x in (-.22, .22):
            pane(wall, centre + x * width, BAY_TOP + .28, width * .39, 2.32,
                 index == 2, .105)


def escape(w, s):
    """Columbus Avenue fire escape with stacked iron landings."""
    for i in range(6):
        z = BASE + STOREY * i + .52
        w.box(s, z, 4.1, 1.33, .12, IRON, 1.35)
        if not w.model.detail:
            continue
        w.box(s, z + 1, 4.1, .075, .075, IRON, 1.98)
        for dx in (-2, 2):
            w.box(s + dx, z + 1, .075, 1.2, .075, IRON, 1.38)
            w.model.beam(w.pt(s + dx, z - .87, 0), w.pt(s + dx, z, 1.86), .06, IRON, 4)
        for j in range(13):
            w.box(s - 2 + j / 3, z + .12, .045, .05, .88, IRON, 1.98)
        if i < 5:
            for d in (1.12, 1.77):
                w.model.beam(w.pt(s - .9, z, d), w.pt(s + .9, z + STOREY, d), .066, IRON, 4)
            for j in range(1, 11):
                w.box(s - .9 + 1.8*j/11, z + STOREY*j/11, .18, .65, .052, IRON, 1.44)


def street(w, columbus):
    m = w.model
    n = 9 if columbus else 7
    step = w.length / n
    for i in range(n):
        s = step * (i + .5)
        w.panel(s, .42, step - .23, 2.67, warm("55483e") if i % 3 == 1 else glass("384245"))
        if m.detail:
            w.panel(s, 2.42, step - .18, .105, IRON, .09)
            w.panel(s, .34, .08, 2.75, SASH, .085)
    mid = w.length / 2
    for z, depth, height, paint in [(26.95, .33, .25, REVEAL), (27.2, .65, .34, COPPER),
                                    (27.54, 1.14, .19, REVEAL), (27.73, 1.28, .17, RIDGE)]:
        w.box(mid, z, w.length + .22, depth, height, paint, top=RIDGE if paint == RIDGE else False)
    for i in range(3):
        centre = w.length * (i + .5) / 3
        rounded = i != 2 if columbus else i == 1
        bay(m, w, centre, 3.85 if columbus else 3.21, rounded, i + 3 * columbus)
        w.box(centre, 28.75, 2.6, .46, .37, COPPER, -.2, top=False)
        w.box(centre, 29.12, 2.84, .61, .13, RIDGE, -.2)
    if columbus:
        escape(w, w.length * 5 / 6)


def turret(m, arc):
    for i, (a, b) in enumerate(edges(arc)):
        w = m.wall(a, b)
        glass_front = warm("533d30") if i in (2, 4) else glass("394750")
        w.panel(w.length / 2, .32, w.length - .14, 2.8, glass_front)
        if m.detail:
            w.panel(w.length / 2, 2.22, w.length, .12, IRON, .09)
            w.panel(w.length / 2, .35, .068, 1.9, SASH, .085)
            w.panel(w.length / 2, .28, w.length, .11, SASH, .09)
        for j in range(6):
            z = BASE + j * STOREY
            pane(w, w.length / 2, z + 1.22, w.length - .31, 2.26,
                 (i + 3*j) % 8 in (1, 2))
            if m.detail:
                w.panel(w.length / 2, z + .38, w.length - .24, .56, REVEAL)
                w.arch(w.length / 2, z + .39, .74, .49, COPPER, .068, n=6)
                w.panel(.06, z + 1.18, .09, 2.5, RIDGE, .06)
    for j in range(6):
        z = BASE + j * STOREY
        m.column(0, 0, z + .10, 1.97, .22, REVEAL, 18, cap=RIDGE)
        if m.detail:
            m.column(0, 0, z + 1.02, 1.95, .13, RIDGE, 18)


def cupola(m):
    n = 24 if m.detail else 12
    # Flared cornice, glazed drum, ribbed dome, lantern and gilded tip.
    m.lathe(0, 0, [(1.86, 26.95), (2.03, 27.55), (2.46, 27.89),
                   (2.46, 28.26), (1.92, 28.42), (1.92, 30.1)], COPPER, n)
    for z, r, h, tint in [(27.25, 2.1, .13, REVEAL), (27.86, 2.51, .13, REVEAL),
                          (28.21, 2.52, .14, RIDGE), (29.94, 2.13, .19, RIDGE)]:
        m.column(0, 0, z, r, h, tint, n)
    for i, w in enumerate(m.walls(circle(0, 0, 2, 12))):
        w.panel(w.length / 2, 28.85, .69, .75, window("565953") if i in (2, 5) else glass("47585a"))
    profile = [(2, 30.13), (1.9, 30.87), (1.62, 31.6), (1.16, 32.19), (.59, 32.58)]
    m.lathe(0, 0, profile, metal("73ac95"), n)
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            m.rail([(r*cos(a), r*sin(a), z) for r, z in profile], .055, REVEAL, 4)
    m.lathe(0, 0, [(.59, 32.58), (.9, 32.68), (.9, 32.82), (.58, 32.94),
                   (.58, 33.46), (.74, 33.54), (.74, 33.7)], REVEAL, 12)
    m.lathe(0, 0, [(.74, 33.7), (.45, 33.94), (.22, 34.26), (.16, 34.55)],
            brass("c99e52"), 12)
    m.ellipsoid(0, 0, 34.6, .26, .26, .25, brass("e8b94e"), 8, 4)
    m.column(0, 0, 34.8, .056, 1.04, IRON, 6, .035)


def roof(m, walls):
    for w in walls:
        m.box(*w.xy(w.length/2, -.13), 27.9, w.length, .32, 1.01, COPPER,
              w.angle, top=RIDGE, bottom=False)
    m.box(3.84, -12.77, 28.6, 2.56, 3.44, 3.29, "aba69a", top="777c77", bottom=False)
    m.box(3.84, -12.77, 31.89, 2.82, 3.64, .16, "c8c6b9", bottom=False)
    m.box(3.84, -10.26, 28.6, 2.56, 1.56, 1.92, "b7b3a8", bottom=False)
    for x, y, angle in [(3.45, -5.06, radians(40)), (.1, -9, 0)]:
        m.box(x, y, 28.6, 1.64, 3.3, .36, "b5b1a6", angle, bottom=False)
        for i in (-1, 0, 1):
            m.box(x-i*sin(angle), y+i*cos(angle), 28.96, 1.4, .87, .06, glass("72868b"), angle, bottom=False)
    if m.detail:
        for x, y in [(6.4, -13.2), (8.2, -13.2), (4.92, -8.47)]:
            m.box(x, y, 28.6, 1.5, 1.42, 1.05, "b2b3aa", bottom=False)
            m.column(x, y, 29.65, .53, .09, IRON, 10)
            m.column(x, y, 29.74, .18, .1, "c4c9bd", 8)
        for i in range(5):
            m.box(3.84, -11.02, 30.7 + i*.21, 1.88, .08, .09, IRON)


def build(m):
    # Walk counterclockwise from the shared rear wall. The arc is part of
    # the shell so the tower has no second facade behind its windows.
    def corner(r):
        return [(r*cos(radians(a)), r*sin(radians(a))) for a in range(-18, 217, 39)]

    arc = corner(1.88)
    plan = [(-1.52, -14.76), (13.51, -14.98), (13.78, -14.46)] + arc
    walls = m.walls(plan)
    m.prism(plan, -1.6, BASE, IRON, cap=False)
    for i, w in enumerate(walls):
        finish = COPPER if 3 <= i < len(walls) - 1 else TILE
        w.panel(w.length/2, BASE, w.length, 27.12 - BASE, finish, 0)
    m.prism(plan, 27.12, 28.62, COPPER, cap="d7d2bd")
    street(walls[2], True)
    street(walls[-1], False)
    turret(m, arc)
    # One continuous cafe canopy turns the corner.
    hem = [walls[2].xy(0, 1.46)] + corner(3.34) + [walls[-1].xy(walls[-1].length, 1.46)]
    for (a, b), (c, d) in zip(edges(plan[2:] + [plan[0]]), edges(hem)):
        m.quad((*a, 3.89), (*c, 3.09), (*d, 3.09), (*b, 3.89), AWNING)
        m.quad((*c, 2.78), (*d, 2.78), (*d, 3.09), (*c, 3.09), "891c31")
    roof(m, [walls[2], walls[-1]])
    cupola(m)
    m.light(-.55, 2.27, 2.36, 4.5, "ffb46c")
    for w in (walls[2], walls[-1]):
        m.light(*w.pt(w.length/2, 2.52, 1.15), 5, "ffb778")
