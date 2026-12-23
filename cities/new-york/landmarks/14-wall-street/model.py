"""14 Wall Street. Local south follows the Wall Street frontage."""
from art import ashlar, glass, metal, rectangle, warm, washed, window

PLACE = dict(name="Bankers Trust Company Building", at=[-74.0107629, 40.7076263],
             angle=-40.8, group="building", detail=100, replace=[[-1, .4, 6, 6]],
             anchor=[8.7, -14.8, 165], view=[4, -7, 89, 17.57, 44, -27])

STONE = ashlar("d4c2a9")
PALE = ashlar("dfd6c5")
LIP = "f1e4cd"
SHADE = "968573"
SASH = metal("514b47")
PANE = glass("405567")
ROOF = "827f78"
TOWER = [(-6, -29.9), (25.61, -29.9), (22.96, 1.35), (-8.5, .4)]


def bays(m, w, face, count, low, high, rows, deco=False):
    pitch = (w.length - 2) / count
    step = (high - low) / rows
    for i in range(count):
        s = 1 + (i + .5) * pitch
        width = pitch * (.62 if deco else .57)
        if deco:
            w.panel(s, low, width + .25, high-low, metal("736960"), .065)
        if m.detail and i:
            w.box(s-pitch/2, low, .28 if deco else .84, .32, high-low,
                  PALE if deco else STONE)
        for j in range(rows):
            z = low + (j + .19)*step
            h = step * .62
            occupied = (i*31 + j*47 + face*13 + j*i*7 + j*j) % 37 < 7
            tint = (warm if (j+face)%3 else window)("827463") if occupied else PANE
            if m.detail:
                if not deco:
                    w.panel(s, z-.11, width+.22, h+.25, SASH, .075)
                    w.panel(s, z-.21, width+.48, .17, LIP, .13)
                for side in (-1, 1):
                    x = s + side * width * .265
                    w.panel(x, z, width*.43, h, tint, .16)
                w.panel(s, z+h*.54, width, .105, SASH, .21)
            elif occupied or not deco:
                w.panel(s, z, width*.91, h, tint, .14)


def bank(m, w, count, height):
    p = (w.length-2)/count
    for i in range(count):
        s = 1 + (i+.5)*p
        w.panel(s, .35 if i == count//2 else 1.8, p*.55, 4.7 if i == count//2 else 3.25, PANE, .12)
        w.panel(s, 7, p*.7, height-8, SASH, .09)
        for j in range(3):
            w.panel(s, 7.3+j*(height-8)/3, p*.61, (height-8)/3-.6,
                    warm("967c55") if j == 0 and i%2 else PANE, .16)
        if m.detail:
            w.panel(s, 7, .14, height-8, SASH, .21)
    for i in range(count+1):
        s = 1+i*p
        if m.detail:
            m.column(*w.xy(s, .05), 6.6, .8, height-7.6, PALE, 10, upper=.65)
            w.box(s, height-1, 1.8, 1.8, .65, LIP)
        else:
            w.panel(s, 6.6, 1.5, height-7, PALE, .32)
    for z in (5.9, height-.35):
        w.box(w.length/2, z, w.length+.45, 1.1, .66, LIP)


def annex(m):
    # The two street wings share a low spine across the Pine Street court.
    a, b = (-25.11, -29.9), TOWER[0]
    c, d = TOWER[3], TOWER[2]
    e, f = (26.36, 1.64), (23.49, 31.16)
    g, h = (3, 30.27), (-10, 29.71)
    k = (-30.08, 28.84)
    court = [(3.6, 19), (-9.3, 18.3)]
    base = [a, b, c, d, e, f, g, h, k]
    m.prism(base, 0, 55.8, PALE, ROOF)
    for z, top, y in [(55.8, 71, -29.9), (71, 98.8, -25), (98.8, 103.5, -22)]:
        r = [(a[0]-.085*(y+29.9), y), (b[0]-.0825*(y+29.9), y),
             c, d, e, f, g, *court, h, k]
        m.prism(r, z, top, PALE, ROOF)
        if z > 70:
            bays(m, m.wall(*r[:2]), int(z), 3, z+.3, top-.2, 6 if z == 71 else 1, True)
    walls = m.walls(base)
    bank(m, walls[0], 3, 21)
    bays(m, walls[0], 4, 3, 22, 70, 11, True)
    for i, n in [(4, 5), (5, 4), (7, 4), (8, 11)]:
        w = walls[i]
        bays(m, w, i, n, 14, 102, 21, True)
        for j in range(n):
            s = 1+(j+.5)*(w.length-2)/n
            w.panel(s, .25, 3, 9.2, SASH, .1)
            w.panel(s, 10, 3, 2.5, PANE, .1)
            if m.detail:
                w.panel(s, .4, 2.6, 8.5, PANE, .18)
                w.panel(s, .4, .15, 8.5, SASH, .26)
                w.box(s, 4, 2.9, .5, .27, SASH)
    bays(m, walls[6], 9, 3, 3, 55, 12, True)
    for i, w in enumerate(m.walls([g, *court, h])[:3]):
        bays(m, w, i+10, 2, 56, 102, 11, True)
    pent = [(-25.8, -21.6), (-7, -20.7), c, (20, 1.3), (21.9, 6),
            (20, 28), (5, 27.3), (5.5, 18), (-10.5, 17), (-11.3, 28), (-29, 27)]
    m.prism(pent, 103.5, 112.4, PALE, ROOF)
    for i, w in enumerate(m.walls(pent)):
        if i not in (1, 2, 3):
            bays(m, w, i, max(1, round(w.length/5)), 104, 112, 2, True)
    m.prism([(-25,-17), (-11,-16), (-14,24), (-28,23)], 112.4, 115.5, STONE, ROOF)
    m.box(-22, 4, 115.5, 9, 12, 7.5, PALE, .08, top=ROOF, bottom=False)
    if m.detail:
        for w in m.walls(pent):
            w.box(w.length/2, 112.15, w.length, .38, .65, STONE)
        for x in (3, 9, 15):
            m.box(x, 11, 112.4, 4.6, 6, 1.4, metal("a39e93"), .06, bottom=False)
            for y in (9.6, 12.4):
                m.column(x, y, 113.8, 1.2, .24, SASH, 12)
                m.column(x, y, 114.04, .46, .17, ROOF, 8)
        for y in (-10, -5, 16, 21):
            m.box(-19, y, 115.5, 6, 3, 1.5, metal("696862"), .08, bottom=False)


def crown(m):
    x, y, angle = 8.7, -14.8, .06

    def slab(z, top, size, paint):
        m.box(x, y, z, size, size+.7, top-z, paint, angle, bottom=False)

    slab(109, 110.3, 32.8, washed("eddaba"))
    slab(110.3, 122, 27, SASH)
    for face, w in enumerate(m.walls(rectangle(x, y, 29, 29.7, angle))):
        p = (w.length-4)/5
        for i in range(5):
            s = 2+(i+.5)*p
            for j in range(3):
                w.panel(s, 110.8+j*3.73, 3.3, 2.8,
                        warm("907457") if (face+i+j*3)%5 == 1 else PANE, -.86)
        for i in range(6):
            s = 2+i*p
            if m.detail:
                m.column(*w.xy(s), 111, 1, 9.9, washed("efdab4"), 12, upper=.82)
                for z in [110.4, 120.9]:
                    w.box(s, z, 2.35, 2.35, .8, LIP)
            else:
                w.box(s, 110.3, 2, 2, 11.7, washed("efdab4"))
        for s in (.55, w.length-.55):
            w.box(s, 110.3, 1.22, 2, 11.7, PALE)
    for z, top, size, paint in [
        (122,123,31.6,LIP), (123,127.6,29.7,STONE), (127.6,128.1,31.3,SHADE),
        (128.1,129,31.9,LIP), (129,131.3,28,STONE), (131.3,135.7,25,PALE),
        (135.7,136.7,26,washed("efdabe")), (136.7,138,22.5,SHADE)]:
        slab(z, top, size, paint)
    for size, z, height in [(29.7,123.8,2.8), (28,129.2,1.7), (25,132,3)]:
        for w in m.walls(rectangle(x, y, size, size+.7, angle)):
            w.row(10, z, height, 1.36, PANE, 1.6, .12)
    for a,b in rectangle(x, y, 26, 26.7, angle):
        m.column(a, b, 131.3, .92, 2, PALE, 8)
        m.column(a, b, 133.3, 1, 1.4, washed("eed7ac"), 8, upper=.13)
    # Narrow treads catch sunlight across the granite pyramid.
    for i in range(24):
        z = 138 + 26.8*i/24
        slab(z, 138+26.8*(i+1)/24, 20.1-17.8*i/23, washed("cbbba3"))


def build(m):
    annex(m)
    m.prism(TOWER, 0, 109, STONE, False)
    for i, w in enumerate(m.walls(TOWER)):
        if i < 2:
            bank(m, w, 5, 21)
            w.row(10, 22, 2.5, 1.5, PANE, 2, .12)
            w.box(w.length/2, 25, w.length+.3, 1.45, 1, LIP)
            bays(m, w, i, 5, 26, 108.6, 21)
        else:
            bays(m, w, i, 5, 104.5, 108.6, 1)
    crown(m)
