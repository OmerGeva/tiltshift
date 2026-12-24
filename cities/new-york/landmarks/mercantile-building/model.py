"""Through-block office tower with a copper hip and tall arched loggia."""
from math import cos, sin, pi
from art import ashlar, masonry, glass, warm, metal, rectangle, standing_seam, washed

PLACE = dict(name="Mercantile Building", at=[-73.98121307, 40.75154702],
             angle=-28.9, group="tower", detail=85, replace=[[0, 0, 8, 8]],
             view=[0, -2, 112, 17.55, 48, 174], anchor=[0, -3, 189])

STONE = masonry("ceb99f")
LIGHT = ashlar("e6d2b3")
SHADE = ashlar("a98a70")
IRON = metal("514943")
DARK = glass("405364")
ON = warm("686057")
COPPER = standing_seam("72b5a5")


def arch(m, wall, s, z, r, height):
    spring = z + height - r
    wall.panel(s, z, 2*r, height-r, DARK, .11)
    for sign in (-1, 1):
        wall.panel(s+sign*(r+.18), z, .36, height-r, LIGHT, .14)
    segments = 12 if m.detail else 6
    for i in range(segments):
        def point(j, radius, out):
            a = pi*j/segments
            return wall.pt(s+radius*cos(a), spring+radius*sin(a), out)
        m.tri(wall.pt(s, spring, .11), point(i, r, .11), point(i+1, r, .11), DARK)
        m.quad(point(i, r, .14), point(i, r+.36, .14),
               point(i+1, r+.36, .14), point(i+1, r, .14), LIGHT)
    if m.detail:
        for i in (-1, 1):
            wall.panel(s+i*r/3, z, .14, height-.18, IRON, .2)
        for i in range(1, 5):
            wall.panel(s, z+(height-r)*i/4, r*2, .21, IRON, .21)
        wall.box(s, z-.19, 2*r+.8, .6, .25, LIGHT, .15)


def elevation(m, wall, face, low, high, count, floor):
    end = face % 2 == 0
    c = wall.length/2
    # Narrow flank lights leave the central service wall in masonry.
    if end:
        bays = [-7.3, -5.25, -2, 0, 2, 5.25, 7.3]
    else:
        bays = [sign*(c-d) for sign in (-1, 1) for d in (1.7, 3.9, 8, 10.2)]
        if low < 41:
            bays = [sign*(c-d) for sign in (-1, 1) for d in (2, 4.3, 6.6, 9)]
        if low >= 164:
            bays = [-10, -7.6, -5.2, 5.2, 7.6, 10]
    pitch = (high-low)/count
    if end and 82 <= low < 148:
        wall.panel(c, low, 5.7, high-low-.55, IRON, .06)
        for offset in (-3, -1, 1, 3):
            wall.box(c+offset, low, .32, .42, high-low-.5, LIGHT, .06)
    if end and low == 148:
        arch(m, wall, c, low+1, 2.43, 14)
        bays = [-7, 7]
        for sign in (-1, 1):
            wall.box(c+sign*4, low, .65, .74, high-low, LIGHT, .12)
    for j in range(count):
        z = low+j*pitch
        if floor+j == 0 and end:
            for i in range(-2, 3):
                wall.panel(c+i*4, .2, 3.2, pitch-.65, ON if i == 0 else DARK, .13)
                wall.box(c+i*4+1.85, 0, .45, .5, pitch, LIGHT)
            wall.box(c, 3.4, 6, 2.2, .28, IRON, .95)
            continue
        for i, x in enumerate(bays):
            key = (floor+j)*37 + i*17 + face*43 + j*i*3 + i*i*5
            paint = ON if key % 23 < 5 else DARK
            w = 1.42 if end else 1.25
            h = pitch*.56
            base = z+pitch*.22
            if m.detail:
                wall.panel(c+x, base-.1, w+.22, h+.22, SHADE, .09)
                wall.panel(c+x, base-.14, w+.31, .15, LIGHT, .19)
                wall.panel(c+x, base+h*.58, w, .09, IRON, .2)
            wall.panel(c+x, base, w, h, paint, .14)
    if m.detail and low >= 59:
        for side in (-1, 1):
            wall.box(c+side*(c-.48), low, .56, .32, high-low-.46, LIGHT)


def build(m):
    # South and north terraces step back independently.
    floor = 0
    for low, high, width, south, north, count in [
        (0, 41, 22.1, -30.4, 30.4, 11),
        (41, 49.8, 21.7, -29.5, 27.1, 2),
        (49.8, 59.8, 20.3, -27.3, 24.5, 3),
        (59.8, 82.2, 20.3, -20, 19.1, 6),
        (82.2, 96.9, 20.3, -19.1, 16.5, 4),
        (96.9, 148, 20.3, -19.1, 12.75, 14),
        (148, 164.2, 20.3, -19.1, 12.75, 4),
        (164.2, 167.8, 17.45, -18, 10.75, 1),
    ]:
        y, d = (south+north)/2, north-south
        ring = rectangle(-.2, y, width, d)
        m.prism(ring, low, high-.46, STONE if low < 148 else LIGHT, cap=False)
        m.box(-.2, y, high-.46, width+.74, d+.74, .46,
              washed("efd6ac") if high >= 148 else LIGHT)
        for face, wall in enumerate(m.walls(ring)):
            elevation(m, wall, face, low, high, count, floor)
            if m.detail:
                wall.panel(wall.length/2, high-.8, wall.length, .25, SHADE, .08)
                if high in (148, 164.2):
                    for i in range(int(wall.length)):
                        wall.box(i+.5, high-1, .48, .56, .52, LIGHT, .11)
        floor += count

    # Penthouse and oxidized copper ridge.
    ring = rectangle(-.2, -3.6, 13.4, 24.5)
    m.prism(ring, 167.8, 179.6, STONE, cap=False)
    for face, wall in enumerate(m.walls(ring)):
        c = wall.length/2
        for i in range(-2, 3) if face % 2 else range(-1, 2):
            s = c+i*3.05
            arch(m, wall, s, 173, .98, 5.1)
            wall.panel(s, 168.6, 1.76, 2.6, DARK, .1)
        wall.box(c, 172, wall.length+.4, .6, .38, LIGHT)
    m.box(-.2, -3.6, 179.6, 14.1, 25.2, .65, washed("eacba3"))
    m.prism(rectangle(-.2, -3.6, 14, 25), 180.25, 188.55, COPPER,
            roof=rectangle(-.2, -3.6, .48, 11.5))
    m.box(-.2, -3.6, 188.55, .63, 11.8, .25, metal("9bcbbc"))
    if m.detail:
        for sign in (-1, 1):
            for i in range(-6, 7):
                m.beam((-.2+sign*7, -3.6+i*1.65, 180.25),
                       (-.2+sign*.24, -3.6+i*.86, 188.55), .073, metal("abdbcb"), 4)
