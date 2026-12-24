"""Sutton Tower — limestone grid and nested metal crown."""
from art import ashlar, glass, lit, metal, window

PLACE = dict(name="Sutton Tower", at=[-73.96126905, 40.75827027], angle=-29.28,
             group="building", view=[0, 0, 140, 16.94, 63, 66],
             anchor=[0, 0, 258], detail=52, replace=[[0, 1, 12, 10]])

STONE = ashlar("e8decb")
FRAME = metal("413b38")
BRONZE = metal("ac8962")
ROOF = 243.54
TOP = ROOF + 14.6
RING = [(-13.11, -8.46), (13.11, -8.46), (13.11, 8.46), (-13.11, 8.46)]


def crown(m, wall, count):
    mid = wall.length / 2
    width = (wall.length - 1.2) / count
    wall.panel(mid, ROOF + .2, wall.length - 1, 13.8, FRAME)
    for i in range(count):
        x = .6 + (i + .5) * width
        wall.panel(x, ROOF + .3, width - .12, 13.6, metal("786759"), .11)
        # Successively shallower, inverted U-shaped reveals.
        for j in range(3 if m.detail else 2):
            span = width - .32 - j * 1.06
            z = ROOF + .42 + j * .55
            h = 13.22 - j * 1.1
            out = .41 - j * .09
            for sign in (-1, 1):
                u = x + sign * (span - .32) / 2
                wall.panel(u, z, .32, h, BRONZE, out)
                if j == 0:
                    wall.panel(u, z + .3, .115, h - .6, lit("ffda96"), out + .07)
            wall.panel(x, z + h - .32, span - .64, .32, BRONZE, out)


def shaft(m, wall, side, count):
    pitch = (wall.length - .6) / count
    step = (ROOF - 21) / 59
    for i in range(count):
        x = .3 + (i + .5) * pitch
        for band in range(20):
            floor = max(0, 3 * band - 1)
            rows = 2 if band == 0 else 3
            z = 21 + floor * step
            w = pitch - (1.74 if band < 13 and count == 5 else .62)
            h = step * rows - .68
            if m.detail:
                wall.panel(x, z + .2, w + .25, h + .28, FRAME, .07)
            wall.panel(x, z + .34, w, h, glass("456077"), .15)
            for j in range(rows):
                y = z + .34 + j * step
                seed = (floor + j + 7) * 137 + side * 317 + i * 79
                if (seed * seed // 37) % 17 < 4:
                    wall.panel(x + (.125 if seed % 2 else -.125) * w, y + .16, .75 * w, step - 1, window("59748a"), .23)
                if m.detail and j:
                    wall.panel(x, y - .68, w, .68, metal("364353"), .24)
            if m.detail:
                for shift in (-.25, 0, .25):
                    wall.panel(x + shift * w, z + .34, .085, h, FRAME, .31)
        if m.detail and count == 5:
            for sign in (-1, 1):
                wall.panel(x + sign * (pitch / 2 - .32), 21, .14, step * 38,
                           metal("877964"), .09)


def build(m):
    m.box(0, 0, 0, 26.22, 16.92, TOP, STONE, bottom=False)
    for side, wall in enumerate(m.walls(RING)):
        count = 3 if side % 2 else 5
        shaft(m, wall, side, count)
        crown(m, wall, count)
        if side != 2:
            for i in range(count):
                x = (i + .5) * wall.length / count
                wall.panel(x, 4, 3.15, 15.7, glass("354757"), .12)
                for j in range(1, 4):
                    wall.panel(x, 4 + j * 4, 3.15, .75, FRAME, .21)

    m.box(0, 0, TOP, 25.1, 15.8, .16, metal("505153"))
    m.box(0, 0, TOP + .16, 14, 7, .6, metal("858381"))
    # The shorter projecting frontage faces East 58th Street.
    m.box(.915, 10.745, 0, 18.29, 4.57, 20.6, STONE, bottom=False)
    front = m.wall((10.06, 13.03), (-8.23, 13.03))
    for i in range(3):
        x = 9.145 + (i - 1) * 5.52
        front.panel(x, 0, 5.4, 4.3, window("674e35") if i == 1 else glass("463c35"), .1)
        front.panel(x, 4.6, 3.6, 15.3, FRAME, .09)
        for j in range(4):
            front.panel(x, 4.8 + j * 3.85, 3.29, 3.05, glass("354857"), .18)
        if m.detail:
            for u in (-.56, .56):
                front.panel(x + u, 4.8, .11, 15, FRAME, .28)
    front.box(9.145, 4, 17.9, 2.3, .36, FRAME, 1)
    front.panel(9.145, 4.05, 16.8, .09, lit("ffcf89"), 2.22)
