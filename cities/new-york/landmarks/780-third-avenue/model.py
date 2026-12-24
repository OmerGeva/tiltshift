"""780 Third Avenue, a polished rose stone slab with a low rear wing."""
from art import glass, metal, window

PLACE = dict(name="780 Third Avenue", at=[-73.97185135, 40.75502916],
             angle=-29.1, group="building", view=[2, 2, 93, 17.6, 55, -43],
             detail=115, replace=[[0, 0, 9, 12]])

SLAB = [(-7.5, -16.6), (13.45, -16.6), (13.45, 21.1), (-7.5, 21.1)]
WELL = [(1.05, -14.85), (10.3, -14.85), (11.55, -13.7),
        (11.55, -1.55), (1.05, -1.55)]
WING = [(-13.4, -28.1), (-7.5, -28.1), (-7.5, 2.4), (-13.4, 2.4)]
STONE = metal("c38d7d")
BRONZE = metal("513c39")
PANE = glass("4c5059")
LIT = window("645b55")


def lobby(m, wall, count, entry):
    step = wall.length / count
    for i in range(count):
        s = step * (i + .5)
        door = entry and abs(s - wall.length / 2) < step * 1.1
        w = step * (.93 if door else .68)
        if m.detail:
            wall.panel(s, 0, w, 4.45, BRONZE, .06)
        wall.panel(s, .1, w-.26, 4.15, LIT if door else PANE, .12)
        if m.detail:
            wall.panel(s, .08, .09, 4.25, BRONZE, .18)
            wall.panel(s, 3, w, .12, BRONZE, .18)
            if door:
                wall.box(s, 4.35, step, 1.45, .2, BRONZE, .66)
                m.light(*wall.xy(s, 1), 4.2, 4, "ffd59d", True)


def elevation(m, wall, face, count, rows, ceiling):
    step = wall.length / count
    pitch = (ceiling - 5) / rows
    width = step * .54
    for floor in range(rows):
        z = 5 + floor * pitch
        if m.detail:
            wall.panel(wall.length/2, z, wall.length, .055, "96685e", .04)
        for bay in range(count):
            s = (bay + .5) * step
            if face == 3 and floor < 6 and wall.xy(s)[1] < 2.4:
                continue
            seed = (floor * 71 + bay * 37 + face * 59 + floor * bay * 11)
            paint = LIT if (seed ^ (seed >> 3)) % 13 < 2 else PANE
            if m.detail:
                wall.panel(s, z+.49, width+.18, 2.42, BRONZE, .085)
                wall.panel(s, z+.49, width+.18, .095, "e7b5a1", .12)
            wall.panel(s, z+.59, width, 2.20, paint, .15)


def build(m):
    m.prism(SLAB, 0, 173.5, STONE, cap=False)
    m.cap(SLAB, 173.5, "ab948c", holes=[WELL])
    m.sides(WELL[::-1], 166.2, WELL[::-1], 173.5, "705d58")
    m.cap(WELL, 166.2, "554f50")
    for i, wall in enumerate(m.walls(SLAB)):
        count = 13 if i % 2 else 7
        if i == 3:
            lobby(m, m.wall(SLAB[3], (-7.5, 2.4)), 6, False)
        else:
            lobby(m, wall, count, i in (1, 2))
        elevation(m, wall, i, count, 46, 166)
        if m.detail:
            for j in range(1, count):
                wall.panel(j * wall.length/count, 0, .045, 173.5, "a27669", .035)
            wall.panel(wall.length/2, 172.95, wall.length, .32, "d9a795", .07)

    m.prism(WING, 0, 26.4, metal("ac786b"), cap="857976")
    for i, wall in enumerate(m.walls(WING)):
        if i == 1:
            wall = m.wall(WING[1], SLAB[0])
        count = (2, 4, 2, 10)[i]
        lobby(m, wall, count, False)
        elevation(m, wall, i+4, count, 6, 26.2)

    for y in (-11, -5):
        m.box(6.1, y, 166.2, 6.8, 4.5, 3.6, metal("807978"))
        if m.detail:
            for x in (4.5, 7.7):
                m.column(x, y, 169.8, 1.32, .38, "aaa29a", 12, cap="433f40")
    if m.detail:
        m.box(-10.5, -10, 26.4, 3, 7, 1.3, metal("938883"))
