"""401 Broadway, looking up the stepped Walker Street elevation."""
from art import ashlar, brick, glass, metal, rectangle, warm, window

PLACE = dict(name="401 Broadway", at=[-74.002795, 40.71892], angle=-31,
             group="building", view=[0, 0, 51, 18.09, 53, -33],
             anchor=[0, 3, 109], detail=66,
             replace=[[-1, 0, 40, 13], [-15, 12, 13, 11]])

STONE = ashlar("dfcdb0")
BUFF = brick("d6b995")
TRIM = "efdab1"
ROOF = "817974"
SPANDREL = brick("765246")
FRAME = metal("493e39")


def facade(m, wall, side, first, count, bottom, top, bays, street):
    pitch = wall.length / bays
    step = (top - bottom) / count
    base = first == 0
    for i in range(bays):
        s = (i + .5) * pitch
        width = pitch * (.78 if base else .72 if street else .58)
        if street:
            wall.panel(s, bottom + .24, width, top - bottom - .66,
                       FRAME if base else SPANDREL, .055)
            if m.detail:
                wall.box(s - pitch/2 + .16, bottom, .31, .28, top-bottom,
                         STONE if base else BUFF, .06)
                wall.panel(s, top-.59, width+.19, .24, TRIM, .13)
        for row in range(count):
            floor = first + row
            if not street and floor < 6:
                continue
            seed = (floor*113 + i*71 + side*241 + floor*i*17) % 997
            light = (seed*seed + 37*seed) % 101
            paint = (warm("7795a0") if light < 14 else window("839daa")
                     if light < 21 else glass(("43596a", "546877", "394e60")[seed % 3]))
            z = bottom + row*step
            sill = z + (.22 if floor == 0 else .65)
            h = step - (.65 if floor == 0 else 1.26)
            if base and floor == 0 and side == 1 and i == 0:
                wall.box(s, z, width+.62, .65, step, STONE, .16)
                wall.panel(s, sill, width*.76, h, FRAME, .53)
                for j in (-1, 1):
                    wall.panel(s+j*width*.16, sill, width*.29, h*.84, glass("345262"), .61)
                wall.box(s, z+step-.4, width+.8, 1.45, .22, metal("81664a"), .63)
                continue
            wall.panel(s, sill, width-.18, h, paint, .125)
            if m.detail:
                wall.panel(s, sill, .2 if floor >= 2 else .1, h, FRAME, .21)
                wall.panel(s, sill+h*.61, width-.18, .095, FRAME, .21)
                if street:
                    wall.panel(s, sill-.12, width, .13, TRIM, .2)
                    if floor in (2, 11, 12, 13) or (floor > 14 and row == count-1):
                        for j in (-1, 0, 1):
                            wall.panel(s+j*.46, sill-.57, .26, .4-abs(j)*.14, STONE, .16)
    if street:
        wall.panel(wall.length/2, top-.29, wall.length, .29, TRIM, .18)


def build(m):
    # The middle three bays step back one stage later than the flanks.
    bottom = 0
    for floor, top, east, south, middle in (
        (0, 13.5, 23.3, -8.15, -8.15),
        (3, 51.7, 23.3, -8.15, -8.15),
        (14, 58.5, 21.3, -6.4, -8.15),
        (16, 65.3, 19.6, -4.75, -6.4),
        (18, 71.8, 18, -3.1, -4.75),
        (20, 78.5, 16.1, -1.45, -3.1),
        (22, 85.5, 14.3, .65, -.95),
        (24, 92.3, 12.5, 2.4, -.35),
    ):
        n = 3 if floor == 0 else 11 if floor == 3 else 2
        front = [(-22.85, south)]
        if middle != south:
            front.extend([(-8.4, south), (-8.4, middle), (7.5, middle), (7.5, south)])
        ring = front + [(east, south), (east, 7.2), (-7.75, 7.2),
                        (-7.75, 18.8), (-22.85, 18.8)]
        m.prism(ring, bottom, top, STONE if floor == 0 else BUFF, cap=ROOF)
        for side, wall in enumerate(m.walls(ring)):
            index = side - len(front)
            if index < 0 and side % 2:
                continue
            if index < 0:
                bays = 9 if len(front) == 1 else max(1, round(wall.length/5))
            elif index == 0:
                bays = max(1, round(wall.length/5))
            else:
                bays = max(1, round(wall.length/3.5))
            facade(m, wall, index+1 if index >= 0 else -side, floor, n,
                   bottom, top, bays, index <= 0)
        bottom = top

    # Brick service tower and a shallow hipped metal cap.
    tower = rectangle(-.25, 3.7, 19.8, 7)
    m.prism(tower, 92.3, 103.8, BUFF, cap=False)
    for side, wall in enumerate(m.walls(tower)):
        bays = 5 if side % 2 == 0 else 2
        for i in range(bays):
            s = (i+.5)*wall.length/bays
            wall.arch(s, 93.2, 2.35, 9.5, SPANDREL, .08, 5)
            for j in range(3):
                wall.panel(s, 94+j*2.75, 1.52, 1.66, glass("354653"), .16)
        wall.box(wall.length/2, 103.35, wall.length, .48, .45, STONE)
    m.prism(tower, 103.8, 108.5, metal("526560"), roof=rectangle(-.25, 3.7, 13, .45))
    m.box(-20.8, 7, 92.3, 3.6, 11, 2.8, BUFF, top=ROOF, bottom=False)
