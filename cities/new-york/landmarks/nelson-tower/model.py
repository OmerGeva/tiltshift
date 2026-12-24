"""Nelson Tower, with three descending street fronts around a shared core."""
from art import ashlar, brass, brick, glass, metal, window

PLACE = dict(name="Nelson Tower", at=[-73.99075089, 40.75146823], angle=-28.94,
             group="building", view=[0, 0, 90, 17.52, 60, -18],
             detail=100, replace=[[0, 0, 9, 9]])

STONE = ashlar("eee5d3")
CLAY = brick("be916e")
BRONZE = brass("c59b60")
DARK = glass("354553")
LIT = window("536372")


def wings(south, east, north, shoulder):
    plan = [(-18.9, south), (1.4, south), (1.4, -13.3), (east, -13.3),
            (east, 6.3), (shoulder, 6.3), (shoulder, 19.2), (4.4, 19.2),
            (4.4, north), (-2.7, north), (-2.7, 4.4), (-18.9, 4.4)]
    return plan if east != shoulder else plan[:4] + plan[6:]


def lobby(m, plan):
    m.prism(plan, 0, 15.5, ashlar("dbd2c2"), cap=False)
    for side in (0, 3, 6):
        wall = m.walls(plan)[side]
        count = (5 if side == 0 else 7 if side == 3 else 2)
        step = (wall.length - 1.3) / count
        for i in range(count):
            s = .65 + step * (i + .5)
            door = side == 3 and i == 3
            wall.panel(s, .2, step - .45, 10.5, "353232")
            wall.panel(s, .35, step - .8, 9.9, LIT if door or i == 1 else DARK, .1)
            wall.panel(s, 11.6, step - .8, 2.8, DARK)
            if m.detail:
                trim = BRONZE if door else metal("77685a")
                for z in (3.6, 7.6):
                    wall.box(s, z, step - .45, .38, .38, trim, .11)
                for offset in (-.28, 0, .28):
                    wall.panel(s + offset * step, .35, .12, 9.9, trim, .19)
                if door:
                    wall.box(s, 7.8, step + .35, 1.2, 1.4, BRONZE, .46)
                    for sign in (-1, 1):
                        wall.box(s + sign * step / 2, .1, .55, .52, 9.6, "302f32")
                        wall.box(s + sign * step / 2, 7, .36, .46, 2.4, LIT, .4)


def facade(m, wall, base, top, floors, seed, shaft):
    pitch = (top - base) / floors
    n = max(1, round((wall.length - .85) / 2.52))
    step = (wall.length - .85) / n
    width = step * .61
    for i in range(n):
        s = .425 + (i + .5) * step
        wall.panel(s, base, width, top - base - (13.9 if shaft else 1.4),
                   "805544" if m.detail else "65514a", .06)
        for row in range(floors):
            z = base + pitch * row
            occupied = (seed + i * 37 + row * 71 + row * i * 17 + row**2 * 3) % 101 < 19
            if m.detail or occupied:
                wall.panel(s, z + .18, width, pitch * .56,
                           LIT if occupied else DARK, .14)
            if m.detail:
                wall.panel(s, z + pitch * .42, width, .11, "27292c", .21)
                if row < floors - 1 and not (shaft and row >= floors - 4):
                    wall.panel(s, z + pitch * .69, .89, .89, "cf9872", .13)
                    wall.panel(s, z + pitch * .76, .39, .39, "754735", .21)
        if m.detail and i:
            wall.box(s - step / 2, base, step * .32, .3,
                     top - base - (6 if shaft else 1.4), CLAY, .05)
        if shaft:
            wall.panel(s, top - 13.9, width + .12, 13.9, STONE, .09)
    if m.detail:
        wall.box(wall.length / 2, top - .4, wall.length, .45, .4, STONE)
        for i in range(n):
            wall.panel(.425 + step * (i + .5), top - 1.14, .44, .44, "cbbca6", .13)


def build(m):
    foot = [(-18.9, -25.3), (1.4, -25.3), (1.4, -13.3), (19.2, -13.3),
            (19.2, 19.2), (4.4, 19.2), (4.4, 34.3), (-2.7, 34.3),
            (-2.7, 4.4), (-18.9, 4.4)]
    lobby(m, foot)
    shaft = [(-13.9, -13.3), (9.8, -13.3), (9.8, 6.3), (-2.7, 6.3),
             (-2.7, 4.4), (-13.9, 4.4)]
    tiers = [
        (foot, 62.3, 13),
        (wings(-21.5, 16.3, 32.6, 16.3), 76.2, 4),
        (wings(-18.2, 13.4, 29.3, 12.2), 90.3, 4),
        ([(-18.9, -13.3), (9.8, -13.3), (9.8, 6.3), (8.8, 6.3),
          (8.8, 19.2), (4.4, 19.2), (4.4, 25.7), (-2.7, 25.7),
          (-2.7, 4.4), (-18.9, 4.4)], 104.1, 4),
        (shaft, 163.4, 17)]
    base = 15.5
    for tier, (ring, top, floors) in enumerate(tiers):
        white = top - (6 if ring is shaft else 1.4)
        m.prism(ring, base, white, CLAY, cap=False)
        m.prism(ring, white, top, STONE, cap="92897d")
        for side, wall in enumerate(m.walls(ring)):
            if wall.length < 3:
                continue
            # Sparse punched windows above adjacent low roofs.
            if tier == 0 and side in (1, 2, 4, 5, 7, 8, 9):
                bays = round(wall.length / 3.4)
                for i in range(bays):
                    s = wall.length * (i + .5) / bays
                    for row in range(4, floors):
                        occupied = (i * 7 + row * 13 + side) % 19 < 2
                        if m.detail or occupied:
                            wall.panel(s, base + row * 3.6, 1.45, 2, LIT if occupied else DARK)
                continue
            facade(m, wall, base, top, floors, 17 * tier + side * 23, ring is shaft)
        base = top

    m.box(.4, 18.2, 104.1, 6.2, 11.6, 3.8, STONE)
    m.box(-13.2, -4.7, 163.4, 1.4, 8.4, 4.8, STONE)
    crown = [(-12.5, -12), (8.4, -12), (8.4, 4.9), (-1.7, 4.9),
             (-1.7, 2.7), (-12.5, 2.7)]
    m.prism(crown, 163.4, 171.3, STONE, cap="989186")
    for wall in m.walls(crown):
        if wall.length < 3:
            continue
        n = round(wall.length / 2.6)
        wall.row(n, 164, 2.5, .95, DARK)
        wall.row(n, 167.5, 1.52, .55, DARK)
        if m.detail:
            wall.row(n, 170, .27, 1.15, "847262")
            wall.box(wall.length / 2, 170.95, wall.length, .48, .35, STONE)
    if m.detail:
        for x in (-7, 3):
            m.box(x, -4, 171.3, 4, 5, .8, metal("787876"))
            for y in (-5, -3):
                m.column(x, y, 172.1, .84, .18, "464448", 10)
