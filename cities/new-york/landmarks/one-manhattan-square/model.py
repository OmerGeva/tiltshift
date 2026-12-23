"""One Manhattan Square. Two interlocking glass wings above a bronze garden deck."""
from math import cos, sin, radians
from art import glass, metal, silvered, warm, rectangle, leaf

PLACE = dict(name="One Manhattan Square", at=[-73.99147044, 40.71042879],
             angle=-48.36, group="tower", replace=[[0, 0, 14, 12]],
             detail=76, view=[0, 0, 125, 16.94, 61, 23])

BRONZE = metal("90735f")
FRAME = metal("a7bac1")
VENT = "263640"
FLOOR = 3.22
BASE = 11.4
PLAN = [(-32.69, -1.10), (-6.20, -1.10), (-6.20, -17.18),
        (32.69, -17.18), (32.69, 1.10), (6.20, 1.10),
        (6.20, 17.18), (-32.69, 17.18)]


def facade(m, wall, side, floors):
    length = wall.length
    broad = side % 2 == 0
    bays = round(length / 2.1)
    pitch = length / bays
    height = floors * FLOOR
    wall.panel(length/2, BASE, length, height,
               silvered("779eb4" if broad else "42647b"), 0)
    if m.detail:
        for j in range(bays):
            wall.panel(j*pitch + .06, BASE, .11, height, "425766", .11)
    for i in range(floors):
        z = BASE + FLOOR*i
        if i in (20, 42):
            wall.panel(length/2, z, length, FLOOR, VENT, .14)
            for k in range(4):
                wall.panel(length/2, z+.22+k*.8, length, .14, FRAME, .21)
            continue
        if m.detail or not broad:
            wall.panel(length/2, z, length, .14 if broad else .47,
                       "546f80" if broad else BRONZE, .07)
        for j in range(bays):
            s = pitch*(j+.5)
            key = (i*119 + j*173 + side*223 + 17*i*j + i*i*37 + j*j*7)
            if key % 101 < 13:
                wall.panel(s, z+.6, pitch-.24, 2.28, warm("7794a2"), .15)
            elif broad and m.detail and (j+2*i+side) % 5 == 0:
                # Alternating slant catches the sky on one course and water on the next.
                a, b = (.05, .27) if i % 2 else (.27, .05)
                l, r = s-pitch*.44, s+pitch*.44
                m.quad(wall.pt(l, z+.18, a), wall.pt(r, z+.18, a),
                       wall.pt(r, z+3.16, b), wall.pt(l, z+3.16, b),
                       silvered("9cbfcd" if i % 2 else "537993"))


def crown(m, x, y, z, top):
    m.box(x, y, z, 38.89, 18.28, top-z-4.6, VENT, top="84949a", bottom=False)
    m.box(x, y, top-4.6, 31, 12, 2.65, "596b74", top="92a2a8", bottom=False)
    for w in m.walls(rectangle(x, y, 38.89, 18.28)):
        mid = w.length/2
        for h in (z+.6, top-5.4):
            w.panel(mid, h, w.length, .38, BRONZE, .08)
        w.box(mid, top-.22, w.length, .32, .22, FRAME)
        n = round(w.length / (1.18 if m.detail else 3.8))
        for j in range(n):
            w.box((j+.5)*w.length/n, top-4.65, .21, .53, 4.5, FRAME)


def podium(m):
    a = radians(-33.4)
    def point(u, v):
        return u*cos(a)-v*sin(a), u*sin(a)+v*cos(a)

    m.box(0, 0, 0, 79, 57, 5, glass("364f59"), a, top=False)
    lower = rectangle(0, 0, 81, 59, a)
    upper = rectangle(0, 0, 84, 62, a)
    m.prism(lower, 5, BASE, "634f46", cap="a9a498", roof=upper, bottom=True)
    for w in m.walls(rectangle(0, 0, 79, 57, a)):
        n = round(w.length/4)
        for j in range(n):
            if j % 4 == 1:
                w.panel((j+.5)*w.length/n, .6, 3, 3.8, warm("68818a"))
            if m.detail:
                w.box(j*w.length/n, 0, .32, .48, 5, BRONZE)
        if m.detail:
            for j in range(n*3):
                s = (j+.5)*w.length/(3*n)
                m.beam(w.pt(s, 5, 1.06), w.pt(s, BASE, 2.56), .16, BRONZE)
    for sign in (-1, 1):
        m.box(*point(0, sign*26), BASE, 73, 6, .55, "627454", a, bottom=False)
        for k in range(10 if m.detail else 0):
            x, y = point(7*k-32, sign*26)
            m.column(x, y, BASE+.5, .23, 1.9, "665443", 5)
            m.column(x, y, BASE+1.95, 1.7, 2.2+k%3*.55, leaf("628354"), 6, .86)


def build(m):
    podium(m)
    for i, w in enumerate(m.walls(PLAN)):
        facade(m, w, i, 69 if 1 <= i <= 4 else 66)
    low = BASE + 66*FLOOR
    high = BASE + 69*FLOOR
    crown(m, -13.245, 8.04, low, 243.84-3*FLOOR)
    crown(m, 13.245, -8.04, high, 243.84)
    # Close the exposed return above the shorter wing.
    m.wall((-6.2, 1.1), (-6.2, -1.1)).panel(1.1, low, 2.2, high-low, glass("456879"), 0)
    m.wall((6.2, 1.1), (-6.2, 1.1)).panel(6.2, low, 12.4, high-low, silvered("779eb4"), 0)
