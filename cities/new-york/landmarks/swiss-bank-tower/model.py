"""Swiss Bank Tower, with a folded ribbon of glass facing Fifth Avenue."""
from art import glass, metal, window

PLACE = dict(name="Swiss Bank Tower", at=[-73.9764795, 40.75783675],
             angle=-29.4, group="building", view=[0, 0, 91, 17.55, 56, 145],
             detail=110, replace=[[0, 0, 22, 40]])

STONE = "e2d9c8"
TRIM = "f6edd9"
ROOF = "938f88"
BRONZE = metal("785840")
DARK = glass("344859")
PANE = window("506477")

# The shoulders step back at different heights on either side of the crown.
SOUTH = [(-13.4, -24), (10.6, -24), (12.4, -21.3)]
NORTH = [(12.4, 19.5), (9.6, 22), (-11.2, 22), (-13.4, 19.5)]
FOLD = [(-8.35, 3.3), (-6.1, 1.6), (-6.1, -3.5), (-8.35, -5.7)]
CORE = [(-8.35, -15.5), (9.5, -15.5), (12.4, -12.9),
        (12.4, 10.9), (9.5, 13.45), (-8.35, 13.45)] + FOLD
WELL = [(-5.1, 8.6), (-5.1, 5.3), (-3.3, 3.8), (-3.3, .3),
        (4.6, .3), (4.6, 1.9), (10.3, 1.9), (10.3, 8.9),
        (8.7, 10.4), (-3.5, 10.4)]


def offices(m, wall, side, count, start=0, end=25, ribbon=False):
    pitch = wall.length / count
    for floor in range(start, end):
        z = 50.2 + floor * 4.19
        h = 3.55 if floor == 0 else 2.55
        for bay in range(count):
            s = (bay + .5) * pitch
            seed = (side * 1024 + floor * 32 + bay + 1) * 2654435761
            seed ^= seed >> 13
            occupied = seed % 41 < 7
            w = pitch - .05 if ribbon else min(1.78, pitch * .61)
            tint = PANE if occupied else glass("55738a") if ribbon else DARK
            if m.detail:
                if not ribbon:
                    wall.panel(s, z-.09, w+.22, h+.27, "786f64", .055)
                    wall.panel(s, z-.12, w+.22, .16, TRIM, .09)
                else:
                    wall.panel(s, z-.18, pitch, .17, metal("99836b"), .06)
            wall.panel(s, z, w, h, tint, .13 if m.detail else .09)


def podium(m):
    base = [(-15.7, -32), (-4.2, -32), (-4.2, -24), (10.6, -24),
            (10.6, -31), (14.5, -31), (14.5, 29.6), (-13.4, 29.6),
            (-13.4, -24), (-15.7, -24)]
    m.prism(base, -.6, 9.2, "c8bba6", ROOF)
    upper = SOUTH + [(12.4, 29.6), (-13.4, 29.6)]
    m.prism(upper, 9.2, 41.8, "d4c7b4", ROOF)
    for y, depth, top in [(15.9, 27.4, 48.4), (-15.45, 7.1, 57.2)]:
        m.box(13.45, y, 9.2, 2.1, depth, top-9.2, "c3b6a5", top=ROOF, bottom=False)
    front = m.wall((14.5, 29.6), (-13.4, 29.6))
    back = m.wall((-13.4, -24), (10.6, -24))
    for wall, n in [(front, 5), (back, 4)]:
        for z in (5.1, 17.6, 39.8, 41.3):
            wall.box(wall.length/2, z, wall.length, .62, .45, TRIM)
        for i in range(n):
            s = (i+.5)*wall.length/n
            door = wall is front and i == 0
            wall.panel(s, .2, 4.35, 16.9 if door else 4.6, DARK, .42)
            if door:
                for dx in (-1.5, 1.5):
                    wall.panel(s+dx, .3, .8, 2.6, PANE, .46)
            else:
                wall.panel(s, 6, 3.54, 11, glass("52606a"), .1)
                wall.box(s, 4.6, 4.5, 2.2, .24, BRONZE, .98)
            if m.detail:
                for dx in (-1, 0, 1):
                    wall.panel(s+dx, .2 if door else 6, .11, 16.9 if door else 11, BRONZE, .48)
                for z in (3, 6, 9, 12, 15):
                    wall.panel(s, z, 4.33 if door else 3.6, .12, BRONZE, .48)
                wall.box(s+2.32, 5.55, .65, .45, 12, STONE, .12)
            for j in range(5):
                wall.panel(s, 19+j*4.15, 2.86, 2.8, DARK, .1)
                if m.detail:
                    wall.panel(s, 19+j*4.15, .16, 2.8, STONE, .16)
    m.box(-10, -32, 5, 11.5, 1.7, .4, BRONZE)
    m.wall((-15.7, -32), (-4.2, -32)).row(3, .3, 4.5, 3.1, DARK)


def build(m):
    podium(m)
    full = SOUTH + NORTH
    m.prism(full, 41.8, 66.8, STONE, ROOF)
    for low, high, north, south in [(66.8, 96.4, 5.9, -7.9), (96.4, 156.8, 8.9, -11)]:
        ring = full + [(-13.4, north), (-8.35, north)] + FOLD + [
            (-8.35, south), (-13.4, south)]
        m.prism(ring, low, high, STONE, ROOF)
    m.prism([(-8.35, -15.5)] + CORE[1:3] + NORTH + [
        (-13.4, 8.9), (-8.35, 8.9)] + FOLD, 156.8, 157.4, STONE, ROOF)
    m.prism(CORE, 157.4, 170.7, "ded3c0", False)
    m.cap(CORE, 170.7, TRIM, [WELL])
    m.sides(WELL[::-1], 165.2, WELL[::-1], 170.7, "aa9d8c")
    m.cap(WELL, 165.2, ROOF)
    if m.detail:
        for x in (0, 5.5):
            m.box(x, 6, 165.2, 4.7, 5, 1.6, metal("7c817e"))
            m.column(x, 6, 166.8, 1.8, .32, "444a4b", 12)
    for i, (wall, count) in enumerate(zip(m.walls(full), (8, 1, 14, 1, 7, 1, 0))):
        if count:
            offices(m, wall, i, count)
    # Tall sky lobby overlooking the cathedral.
    lobby = m.wall((9.6, 22), (-11.2, 22))
    lobby.row(7, 42.65, 6.2, 2.1, lambda i: PANE if i == 2 else DARK, out=.12)

    def west(a, b):
        return m.wall((-13.4, a), (-13.4, b))

    offices(m, west(19.5, 8.9), 7, 3)
    offices(m, west(-11, -24), 8, 4)
    offices(m, west(8.9, -11), 9, 7, 0, 4)
    for i, (a, b) in enumerate([(8.9, 5.9), (-7.9, -11)]):
        offices(m, west(a, b), 10+i, 1, 4, 11)
    for j, (lo, hi, n, s) in enumerate([(4, 11, 5.9, -7.9), (11, 25, 8.9, -11)]):
        path = [(-13.4, n), (-8.35, n)] + FOLD + [(-8.35, s), (-13.4, s)]
        for i, wall in enumerate(m.walls(path)[:-1]):
            offices(m, wall, i+12, max(1, round(wall.length/2.5)), lo, hi, True)
