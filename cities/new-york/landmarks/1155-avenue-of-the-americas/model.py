"""1155 Sixth Avenue. Local north runs up the avenue."""
from math import hypot
from art import glass, metal, window, warm

PLACE = dict(name="1155 Avenue of the Americas", at=[-73.9833601, 40.7566716],
             angle=-28.93, group="building", view=[5, -3, 82, 17.35, 54, -32],
             detail=100, replace=[[0, 4, 14, 14]])

TOWER = [(-6, -23.8), (16.2, -23.8), (19.8, -20.2), (19.8, 13.7),
         (15.6, 18), (-6, 18), (-9.6, 14.2), (-9.6, -20.2)]
WING = [(24.6, -13.9), (24.6, 21.3), (21.2, 21.3), (21.2, 24),
        (-36.8, 24), (-36.8, -3.4)]
BASE = TOWER[:3] + [(19.8, -13.9)] + WING + [(-9.6, -3.4), TOWER[-1]]
STONE = metal("343e51")
EDGE = metal("657589")
DECK = "878e97"


def edges(ring):
    return zip(ring, ring[1:] + ring[:1])


def facade(m, a, b, side, bays, start, count, corner=False):
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = hypot(dx, dy)
    dx, dy = dx/length, dy/length

    def panel(x, z, w, h, depth, paint):
        def pt(t, height):
            return a[0]+dx*t+dy*depth, a[1]+dy*t-dx*depth, height
        m.quad(pt(x, z), pt(x+w, z), pt(x+w, z+h), pt(x, z+h), paint)

    pitch = length/bays
    if m.detail:
        for i in range(1, bays):
            panel(i*pitch-.05, start, .1, count*3.82, .06, "222d40")
    for row in range(count):
        z = start + row*3.82
        if m.detail:
            panel(0, z, length, .09, .11, "202b3a")
        if corner:
            pane = window("a1c6dc") if (row+side)%4 else glass("7196b7")
            panel(.19, z+.48, length-.38, 2.88, .15, pane)
            if m.detail:
                for i in range(1, 4):
                    panel(length*i/4-.045, z+.48, .09, 2.88, .24, STONE)
            continue
        for i in range(bays):
            seed = (side*1024 + row*23 + i + 1) * 2654435761
            key = ((seed >> 13) ^ (seed >> 6) ^ seed) % 101
            tint = ("557897", "466381", "6387a2")[key%3]
            pane = window(tint) if key < 17 else glass(tint)
            x = (i+.5)*pitch
            if m.detail:
                panel(x-.87, z+.62, 1.74, 2.52, .13, EDGE)
            panel(x-.75, z+.74, 1.5, 2.28, .23, pane)


def crown(m):
    outer = [(-8, -14.2), (9, -14.2), (11.4, -12.2), (11.4, 6),
             (9.4, 8.2), (-7.9, 8.2), (-9.6, 6.6), (-9.6, -12)]
    core = [(-9.6, -3.4), (5, -3.4), (5, 8.2), *outer[5:7]]
    m.prism(core, 156.7, 165.2, STONE, DECK)
    # Thin screen encloses the open portion of the plant deck.
    path = [core[0], outer[-1], *outer[:5], core[2]]
    inner = [(1+(x-1)*.965, -3+(y+3)*.965) for x, y in path]
    m.prism(path + inner[::-1], 156.7, 165.4, metal("435064"), EDGE)
    if m.detail:
        for i in range(3):
            x = -5.6 + i*5.1
            m.box(x, -8.8, 156.7, 4.5, 6, 3.5, EDGE)
            m.column(x, -8.8, 160.2, 1.9, .5, STONE, 12)
            m.column(x, -8.8, 160.7, 1.5, .12, "202d37", 12)
        for j in range(12):
            m.box(.6, -14.3, 157.6+j*.56, 15.8, .24, .19, EDGE)


def build(m):
    # Two-storey storefront with a recessed entrance on 44th.
    shop = [(-6, -21.6), (16.2, -21.6), (19.8, -20.2), (19.8, -13.9),
            (21, -13.9), (22.8, -13.4), (24.1, -12.1), (24.6, -10.3), *BASE[5:]]
    m.prism(shop, 0, 11.62, glass("7296a4"), False)
    m.prism(BASE, 11.62, 26.9, STONE, False, bottom=True)
    m.cap([(19.8, -13.9), *WING, (-9.6, -3.4), *TOWER[6:2:-1]], 26.9, DECK)
    for x in (-6, 1.4, 8.8, 16.2):
        m.box(x, -23, 0, 1.45, 1.55, 11.62, STONE, top=False)
    if m.detail:
        for i in range(12):
            x = -5.075+i*1.85
            m.box(x, -21.69, 3.4, 1.74, .12, 7.9, warm("bcd2cd") if i%4==2 else glass("90aaba"))
        for x in (-2.3, 3.35, 6.85, 12.5):
            m.column(x, -21.8, 0, 1.36, 3.1, glass("526c7d"), 12)
            m.column(x, -21.8, 3.1, 1.42, .25, EDGE, 12)
        for i in range(14):
            m.box(24.65, -10+i*2.37, 0, .17, .15, 11.6, EDGE)
        m.box(24.65, 5.5, 5.4, .2, 31.6, .32, STONE)
        for x in (-31, -22, -13):
            m.box(x, 19, 26.9, 7, 1.9, .65, EDGE)
            m.box(x, 19, 27.55, 6.8, 1.7, .8, "537561")
    for i, (a, b) in enumerate(edges(BASE)):
        if i not in (2, 5, 6, 7):
            facade(m, a, b, i, round(hypot(b[0]-a[0], b[1]-a[1])/3), 11.62, 4, i in (1, 11))
    m.prism(TOWER, 26.9, 156.7, STONE, DECK)
    for i, (a, b) in enumerate(edges(TOWER)):
        facade(m, a, b, i, (8, 1, 12, 1)[i%4], 26.9, 34, i%2)
    crown(m)
