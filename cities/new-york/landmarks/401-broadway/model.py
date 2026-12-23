"""401 Broadway, Broadway and Walker Street."""
from art import ashlar, brick, glass, metal, rectangle, warm, window

PLACE = dict(name="401 Broadway", at=[-74.002795, 40.71892], angle=-31,
             group="building", view=[0, 0, 54, 18.18, 52, -119],
             anchor=[0, 4, 106], detail=66,
             replace=[[-1, 0, 40, 13], [-15, 12, 13, 11]])

STONE = ashlar("dfcdb0")
BUFF = brick("d6bf9d")
TRIM = "efdab1"
ROOF = "817974"
SPANDREL = brick("947e6d")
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
            if m.detail and street and floor >= 2:
                wall.panel(s, sill-.03, .46, h+.06, BUFF, .22)
            if m.detail:
                if not street or floor < 2:
                    wall.panel(s, sill, .15, h, FRAME, .21)
                if street and floor > 2 and seed % 7 == 0:
                    wall.box(s+.79, sill, .81, .52, .39, metal("b2ada3"), .32)
                wall.panel(s, sill+h*.61, width-.18, .095, FRAME, .21)
                if street:
                    wall.panel(s, sill-.12, width, .13, TRIM, .2)
                    if floor in (2, 11, 12, 13) or (floor > 14 and row == count-1):
                        for j in (-1, 0, 1):
                            wall.panel(s+j*.46, sill-.57, .26, .4-abs(j)*.14, STONE, .16)
    if street:
        wall.panel(wall.length/2, top-.29, wall.length, .29, TRIM, .18)


def north_wall(m, wall, first, count, bottom, top):
    # The upper east setback carries the address. The central shafts are blind.
    east = wall.a[0]
    for i in range(9):
        x = -6.55 + i*2.23
        wall.panel(east-x, bottom, 1.33, top-bottom, brick("998477"), .055)
    for i in range(6):
        x = 10.8 + i*2.18
        if x > east - .8:
            break
        wall.panel(east-x, bottom, 1.46, top-bottom, SPANDREL, .06)
        for j in range(count):
            if first+j < 6 or (i < 2 and first+j >= 18):
                continue
            z = bottom + j*(top-bottom)/count
            pane = warm("677788") if (i*13+j*7+first*3) % 11 < 2 else glass("405065")
            wall.panel(east-x, z+.73, 1.36, 1.95, pane, .13)
            if m.detail:
                wall.panel(east-x, z+1.85, 1.38, .13, FRAME, .2)


def address(m):
    # Original block numerals and condensed address line in local wall metres.
    wall = m.wall((14.3, 7.2), (7.3, 7.2))
    white = "fffaf1"
    wall.panel(3.5, 68, 7, 10.4, brick("bbab99"), .21)
    wall.panel(3.5, 78.4, 7, 7.1, white, .25)
    wall.panel(3.5, 78.61, 6.6, 6.68, "20212a", .33)

    def stroke(x, y, u, v, width):
        dx, dy = u-x, v-y
        r = width / (2*(dx*dx+dy*dy)**.5)
        a, b = -dy*r, dx*r
        m.quad(*(wall.pt(s, 78.4+z, .42) for s, z in
                 [(x-a, y-b), (u-a, v-b), (u+a, v+b), (x+a, y+b)]), white)

    stroke(.55, 4.1, 1.93, 6.25, .51)
    stroke(.36, 4.05, 2.55, 4.05, .5)
    stroke(2, 3.18, 2, 6.42, .56)
    for x in (3.03, 4.58):
        stroke(x, 3.7, x, 5.9, .56)
    for y in (3.46, 6.14):
        stroke(3.24, y, 4.37, y, .5)
        for x, d in ((3.03, .24), (4.58, -.24)):
            stroke(x, 3.7 if y < 4 else 5.9, x+d, y, .54)
    stroke(5.3, 5.78, 6.05, 6.2, .52)
    stroke(6.08, 3.18, 6.08, 6.42, .59)
    if m.detail:
        letters = [
            '00 04 24 20 00', '00 03 23', '00 03 23 20 00', '03 23 20 00 02 22',
            '24 20 00 03 23', '03 00 12 20 23', '03 23 20 00 02 22', '03 01 21 23',
        ]
        for i, path in enumerate(letters):
            pts = [(.66+i*.75+int(x)*.24, 1.04+int(y)*.41) for x, y in path.split()]
            for a, b in zip(pts, pts[1:]):
                stroke(*a, *b, .14)
        stroke(.66, 1.86, 1.14, 1.86, .14)
        stroke(6.39, 1.45, 6.39, .69, .14)
        stroke(6.39, .69, 5.91, .69, .14)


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
        (24, 89.4, 12.5, 2.4, -.35),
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
            if index == 1:
                north_wall(m, wall, floor, n, bottom, top)
                continue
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

    address(m)

    # The west return encloses a low roof with an L-shaped stair enclosure.
    for wall in m.walls(ring):
        wall.box(wall.length/2, 89.4, wall.length, .35, 1.25, BUFF, top=STONE)
    m.prism([(-22.85, -.35), (-14.2, -.35), (-14.2, 3.4),
             (-19.2, 3.4), (-19.2, 13.1), (-22.85, 13.1)],
            89.4, 92.7, BUFF, cap="978f82")
    m.box(-21.3, 3.15, 92.7, 3.1, 3.2, 3.2, BUFF, top=STONE, bottom=False)
    m.box(.3, .87, 89.4, 3.15, 2.32, 4.65, BUFF, top=STONE, bottom=False)

    # Survey cross sections put the eaves near 101 m and ridge at 105.7.
    tower = rectangle(0, 4.1, 16.65, 6.2)
    m.prism(tower, 89.4, 101, BUFF, cap=False)
    for side, wall in enumerate(m.walls(tower)):
        bays = 6 if side % 2 == 0 else 2
        pitch = wall.length/bays
        for i in range(bays):
            s = (i+.5)*pitch
            wall.panel(s, 91.2, 1.94, 8.7, brick("897366"), .08)
            if side != 2:
                for j in range(3):
                    wall.panel(s, 91.7+j*2.82, 1.42, 1.72, glass("354653"), .16)
            if m.detail:
                for dx in (-.65, 0, .65):
                    wall.arch(s+dx, 99.42, .61, .92, "725d50", .18, 4)
                wall.box(s-pitch/2+.25, 99.25, .5, .45, 1.37, STONE, .1)
        wall.box(wall.length/2, 100.62, wall.length, .42, .38, TRIM)
    copper = metal("90746a")
    seam = metal("594a46")
    m.prism(rectangle(0, 4.1, 17.1, 6.62), 101, 105.55, copper,
            roof=rectangle(0, 4.1, 10.6, .46))
    m.box(0, 4.1, 105.55, 10.84, .59, .21, seam, bottom=False)
    if m.detail:
        for sign in (-1, 1):
            for i in range(-11, 12):
                x = i*.72
                t = min(1, (8.55-abs(x))/3.25)
                m.beam((x, 4.1+sign*3.31, 101),
                       (x, 4.1+sign*(3.31-3.08*t), 101+4.55*t), .052, seam, 4)
            for end in (-1, 1):
                m.beam((end*8.55, 4.1+sign*3.31, 101),
                       (end*5.3, 4.1+sign*.23, 105.55), .11, seam, 5)
