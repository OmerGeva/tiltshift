"""Jolie. Pleated glass above a cast-stone school on Greenwich Street."""
from art import glass, metal, window

PLACE = dict(name="77 Greenwich Street", at=[-74.01357, 40.70739], angle=-26.586,
             group="tower", detail=85, view=[0, 0, 78, 17.5, 57, 69],
             anchor=[0, 0, 153.62], replace=[[0, 2, 10, 10]])

SITE = [(-9.55, -18.39), (12.08, -18.85), (12.54, 21.72), (-15.38, 21.72)]
STONE = "dfd6c5"
SILL = metal("b1bfc4")
SHADE = metal("354452")


def school(m):
    m.prism(SITE, 0, 36, STONE, "acaaa2")
    for i, w in enumerate(m.walls(SITE)):
        if i == 2:
            continue
        n = 6 if not i else 12
        bay = w.length/n
        for j in range(n):
            s = (j+.5)*bay
            w.panel(s, .28, bay-.44, 5.1, glass("344d5c"), .08)
            if m.detail:
                w.panel(s, .28, .11, 5.1, SILL, .15)
                w.panel(s, 4, bay-.44, .15, SHADE, .15)
            if i == 0 and j in (2, 3):
                w.panel(s, 5.6, bay-.1, 30.4, glass("4e717e"), .08)
                continue
            for f in range(8):
                z = 6.45 + f*3.64
                width = bay*(.74 if (j+2*f)%5 else .42)
                tint = window("78939d") if (j*5+f*7+i)%19 == 1 else glass("3a5568")
                w.panel(s, z, width, 2.44, tint, .08)
                if m.detail:
                    w.panel(s, z, .12, 2.44, SILL, .15)
                    w.box(s, z-.16, width+.22, .36, .16, "c3b8a6", .07)
        if m.detail:
            w.box(w.length/2, 35.75, w.length, .38, .36, STONE)
        if i == 3:
            w.box(10, 5.45, 7, 2.6, .38, SHADE, 1.18)
            w.box(10, 5.83, 7, 2.6, .1, SILL, 1.18)
    # School terrace flanking the screened plant floors.
    for x in (-8.2, 9):
        for y in (-9, 1, 11):
            m.box(x, y, 36, 1.35, 6, .52, "98836e", top="738456")
    m.box(.5, 1, 36, 13, 38, 9.62, SHADE, bottom=False)
    if m.detail:
        for x in (-6, 7):
            for k in range(16):
                m.box(x, 1, 36.3+k*.58, .43, 38, .15, metal("849195"))
        for k in range(16):
            m.box(.5, -18, 36.3+k*.58, 13, .48, .15, metal("849195"))


def outline(y):
    # Paired folds widen toward Rector. The tip advances independently.
    east = [(6, -13), (5, -7), (7, -5), (6, 2), (8, 4),
            (7, 11), (9, 13), (8, 20)]
    west = [(-10, 20), (-8, 13), (-10, 11), (-7, 4),
            (-9, 2), (-6, -5), (-8, -7), (-5, -13)]
    return [(-3.7, y), (.9, y+.46), (5.6, y)] + east + west


def build(m):
    school(m)
    step = (153.62-45.7)/31
    # The dark soffits are confined to the projecting prow.
    for first, end, y in [(0, 13, -17), (13, 22, -19), (22, 28, -20.8), (28, 31, -22.3)]:
        ring = outline(y)
        z, top = 45.7+first*step, 45.7+end*step
        if first:
            m.cap(ring[:4]+[ring[-1]], z, SHADE)
        else:
            m.cap(ring, z, SHADE)
        for i, w in enumerate(m.walls(ring)):
            length = w.length
            mid = length/2
            if i == 10:
                w.panel(mid, z, length, top-z, "bdbab2", 0)
                for s in (2, 16):
                    w.panel(s, z, 2.6, top-z, glass("526b7b"), .08)
                continue
            fold = i in (3, 5, 7, 11, 13, 15)
            tint = glass("a3c2ce" if fold else "648ca5" if i%2 else "749bb0")
            w.panel(mid, z, length, top-z, tint, 0)
            n = max(1, round(length/1.65))
            bay = length/n
            if m.detail:
                for j in range(n):
                    w.panel(j*bay+.06, z, .12, top-z, SILL, .14)
            for f in range(first, end):
                base = 45.7+f*step
                if first and f == first and i in (0, 1, 2, 18):
                    w.panel(mid, base, length, 1.5 if first == 28 else .7, SHADE, .08)
                    continue
                if m.detail:
                    w.panel(mid, base, length, .61, glass("4d7289"), .06)
                    w.panel(mid, base+.61, length, .1, SILL, .08)
                seed = (f*37+i*23+f*i*3)%101
                if seed < 32:
                    j = (seed+f)%n
                    w.panel((j+.5)*bay, base+.79, bay-.23, 2.49, window("93b1bb"), .09)
    m.cap(ring, top, "a79987")
    m.box(0, 12, top, 9, 11, 2.4, SILL, top="82919a")
    for x in (-3, 4):
        m.box(x, -4, top, 1.2, 17, .8, "a69d8e", top="688555")
    if m.detail:
        for w in m.walls(ring):
            w.box(w.length/2, top, w.length, .17, .66, SILL)
        for y in (9, 12, 15):
            m.box(0, y, top+2.4, 6, 1.6, .28, SHADE)
