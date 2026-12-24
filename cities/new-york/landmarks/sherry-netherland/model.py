"""Fifth Avenue and East 59th Street."""
from math import pi
from art import ashlar, brick, glass, metal, rectangle, warm, washed

PLACE = dict(name="The Sherry-Netherland", at=[-73.97253146, 40.76431839],
             angle=-27.7, group="building", replace=[[0, 0, 26, 22]],
             view=[-3, 0, 79, 17.61, 58, 142], detail=85, anchor=[-4, 0, 162])

CLAY = brick("96715a")
PIER = brick("ac8568")
STONE = ashlar("dac3a2")
TRIM = washed("ebc998")
SHADE = "654939"
COPPER = metal("538e80")
DARK = glass("384754")
ROOM = warm("ffc887")
X = -4


def build(m):
    def slab(x, w, d, z, h, paint, roof=None):
        m.box(x, 0, z, w, d, h, paint, bottom=False, top=roof)

    def belt(x, w, d, z):
        slab(x, w+.5, d+.5, z, .46, SHADE)
        slab(x, w+1, d+1, z+.46, .54, TRIM, "917968")

    def tier(x, w, d, z, end, count, bays, level, paint, singles=False):
        slab(x, w, d, z, end-z-1, paint, False)
        belt(x, w, d, end-1)
        step = (end-z-1)/count
        for side, f in enumerate(m.walls(rectangle(x, 0, w, d))):
            n = bays[side % 2]
            pitch = (f.length-1.4)/n
            for j in range(n):
                s = .7+(j+.5)*pitch
                if m.detail and j:
                    f.box(s-pitch/2, z, .52, .24, end-z-1, PIER)
                for k in range(count):
                    floor = level+k
                    lit = (floor*37+j*17+side*29+floor*j*3+side*floor) % 23 < 5
                    tint = ROOM if lit else DARK
                    a = z+k*step+.7
                    h = step*.59
                    if m.detail:
                        for u in (s-.76, s+.76):
                            f.panel(u, a-.1, 1.42, h+.26, SHADE, .055)
                            f.panel(u, a, 1.15, h, tint, .11)
                            f.panel(u, a+h*.69, 1.17, .095, "b2997e", .17)
                        f.panel(s, a-.17, 3, .15, "d1b28f", .13)
                    else:
                        f.panel(s, a, 2.45, h, tint, .09)
                    if singles and j:
                        f.panel(s-pitch/2, a, .94, h, DARK, .19)
                if m.detail and level >= 24:
                    for i in range(5):
                        f.box(s+(i-2)*pitch/5, end-1.62, .44, .65, .65, STONE, .15)

    slab(0, 36.7, 29.4, 0, 14, STONE, False)
    belt(0, 36.7, 29.4, 14)
    for side, f in enumerate(m.walls(rectangle(0, 0, 36.7, 29.4))):
        n = 8 if side % 2 == 0 else 7
        for i in range(n):
            s = (i+.5)*f.length/n
            entrance = side == 3 and i == 3
            if m.detail:
                f.arch(s, .15, 3.64, 7.7, SHADE, .06)
                f.arch(s, .2, 3.1, 7.3, DARK, .13)
                f.panel(s, 4.7, 3.1, .23, "b89770", .2)
                f.panel(s, .2, .18, 4.5, "b89770", .2)
            else:
                f.panel(s, .2, 3, 6.7, DARK)
            f.panel(s, 9.4, 2.4, 3.1, DARK)
            if entrance:
                f.panel(s, .2, 2.8, 3.7, ROOM, .27)
                f.box(s, 4, 5, 4, .6, metal("283f39"), 1.9)
                f.box(s, 4.6, 5.1, 4.1, .16, TRIM, 1.9)

    tier(0, 36.7, 29.4, 15, 63, 13, (6, 5), 4, CLAY, True)
    tier(-1, 31, 25, 63, 77, 4, (5, 4), 17, PIER)
    tier(-3, 24, 21, 77, 88, 3, (4, 4), 21, CLAY)
    tier(X, 16, 16, 88, 126, 10, (3, 3), 24, PIER)

    # Twin lancets at the corners of the terraces and around the belfry.
    for x, w, d, z, h in [(0, 36.7, 29.4, 63, 7), (-1, 31, 25, 77, 8)]:
        for dx in (-1, 1):
            for dy in (-1, 1):
                ring = rectangle(x+dx*(w/2-3), dy*(d/2-3), 5.8, 5.8)
                m.prism(ring, z, z+h, PIER)
                m.prism(ring, z+h, z+h+.5, TRIM)
                for side in (0 if dy < 0 else 2, 1 if dx > 0 else 3):
                    f = m.walls(ring)[side]
                    for s in (2, 3.8):
                        f.arch(s, z+.7, 1.32, h-1.5, DARK, n=6 if m.detail else 3)

    slab(X, 15.6, 15.6, 126, 10, PIER, False)
    belt(X, 15.6, 15.6, 136)
    for f in m.walls(rectangle(X, 0, 15.6, 15.6)):
        for s in (3, 7.8, 12.6):
            for u in (s-.83, s+.83):
                f.arch(u, 127, 1.34, 5.6, DARK, n=7 if m.detail else 3)
            f.panel(s, 133.4, 2.7, 2, DARK)
            if m.detail:
                f.box(s, 126.5, 3.5, .65, .38, TRIM, .15)
        f.box(7.8, 137, 5.5, 3, 6, STONE, -1.4)
        m.tri(f.pt(5.05, 143, .1), f.pt(10.55, 143, .1), f.pt(7.8, 148, .1), STONE)
        for u, v in ((5.05, 7.8), (7.8, 10.55)):
            a, b = (143, 148) if u < 7 else (148, 143)
            m.quad(f.pt(u, a, .1), f.pt(v, b, .1),
                   f.pt(v, b, -5), f.pt(u, a, -5), COPPER)
        for u in (7, 8.6):
            f.arch(u, 137.3, 1.24, 5.8, DARK, .23, 6)
        if m.detail:
            for u in (5.05, 10.55):
                m.beam(f.pt(u, 143, .14), f.pt(7.8, 148, .14), .23, TRIM)
                f.box(u, 137, .55, .65, 7, TRIM, .15)
            f.panel(7.8, 144, .85, .85, SHADE, .24)
        x, y = f.xy(.85, -.85)
        m.column(x, y, 137, .96, 4, STONE, 4, phase=pi/4)
        m.column(x, y, 141, .8, 3.1, COPPER, 4, upper=.08, phase=pi/4)

    m.prism(rectangle(X, 0, 14.9, 14.9), 137, 152, COPPER,
            roof=rectangle(X, 0, 3.3, 3.3))
    if m.detail:
        for a, b in zip(rectangle(X, 0, 14.9, 14.9), rectangle(X, 0, 3.3, 3.3)):
            m.beam((*a, 137), (*b, 152), .16, metal("89b6a0"))
    m.column(X, 0, 152, 2.25, .6, COPPER, 8)
    m.column(X, 0, 152.6, 1.32, 3.1, DARK, 8)
    if m.detail:
        for x, y in rectangle(X, 0, 2, 2):
            m.column(x, y, 152.6, .22, 3.1, COPPER, 5)
    m.column(X, 0, 155.7, 1.7, 6.12, COPPER, 8, upper=.08)
