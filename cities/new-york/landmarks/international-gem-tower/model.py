"""International Gem Tower. Folded spandrels alternate phase at each floor."""
from art import glass, metal, window

PLACE = dict(name="International Gem Tower", at=[-73.98084, 40.75719], angle=-29,
             group="tower", view=[0, 0, 79, 17.72, 43, -176], detail=82,
             anchor=[2, 1, 152], replace=[[.4, .4, 6, 6]])

SITE = [(-20.75, -28.7), (18.75, -28.7), (18.75, 32.6),
        (-14.8, 31.45), (-14.8, 1.8), (-20.75, 1.8)]
SHAFT = [(-18.3, -20.5), (18.75, -20.5), (18.75, 25),
         (-14.8, 25), (-14.8, 1.8), (-18.3, 1.8)]
WELL = [(-17.3, -19.7), (17.55, -19.7), (17.55, 24.3),
        (-14.2, 24.3), (-14.2, 1.2), (-17.3, 1.2)]
STEEL = metal("c4d3db")
DECK = metal("697886")
BLUE = glass("537892")


def facets(m, wall, face):
    # Every other joint carries a polished shield. Its ridge projects
    # beyond the glazing and tapers back to the slab above and below.
    bays = 2 * round(wall.length / 5.8)
    pitch = wall.length / bays
    h = (141.8 - 27.2) / 30
    for row in range(32):
        z = 27.2 + row*h
        phase = (row + face) % 2
        for i in range(bays):
            x = (i+.5)*pitch
            occupied = row < 30 and (row*19 + i*13 + face*7 + row*i*3 + i*i*7) % 37 < 6
            if occupied or m.detail:
                pane = window("92adbc") if occupied else glass("638ba4" if i%2 == phase else "486b87")
                wall.panel(x, z+.47, pitch-.11, h-.94, pane, .075)
            if m.detail:
                wall.panel(i*pitch, z+.43, .085, h-.86, metal("354b60"), .12)
                # Opposing slopes on the blue glass between floors.
                a, b = i*pitch, (i+1)*pitch
                d, e = (.31, .09) if i%2 == phase else (.09, .31)
                m.quad(wall.pt(a, z-.43, d), wall.pt(b, z-.43, e),
                       wall.pt(b, z+.43, d), wall.pt(a, z+.43, e),
                       glass("87a9bb" if d > e else "36526b"))
            if i%2 != phase:
                continue
            left, right = x-.48, x+.48
            low, high = wall.pt(x, z, .34), wall.pt(x, z+h, .34)
            if not m.detail:
                m.quad(low, wall.pt(right, z+h/2, .14), high,
                       wall.pt(left, z+h/2, .14), STEEL)
                continue
            p = wall.pt(left, z+.55, .32)
            q = wall.pt(right, z+.55, .32)
            r = wall.pt(right, z+h-.55, .32)
            s = wall.pt(left, z+h-.55, .32)
            m.tri(low, q, p, metal("8193a1"))
            foot = wall.pt(x, z+.55, .48)
            head = wall.pt(x, z+h-.55, .48)
            m.quad(p, foot, head, s, STEEL)
            m.quad(foot, q, r, head, metal("96adba"))
            m.tri(p, q, foot, DECK)
            m.tri(s, head, r, STEEL)
            m.tri(s, r, high, metal("edf5f8"))


def build(m):
    m.prism(SITE, 0, 27.2, metal("828e98"), DECK)
    for face in (0, 2):
        w = m.walls(SITE)[face]
        mid = w.length/2
        w.panel(mid, .2, w.length-.4, 12.2, glass("294757"))
        for i in range(3):
            w.panel(mid, 13+i*4.5, w.length-.4, 3.95, glass("839bab"))
        for i in range(5):
            w.panel(mid+(i-2)*1.65, .15, 1.48, 4.8, window("b4bbbb"), .15)
        w.box(mid, 5.1, 11, 2.5, .36, STEEL, 1.15)
        if m.detail:
            for i in range(1, 24):
                w.panel(i*w.length/24, 5.5, .14, 21.5, STEEL, .13)
            for i in (-1, 1):
                w.box(mid+i*4.8, 0, .55, .55, 12.6, STEEL, .24)
            w.box(mid, 12.45, w.length, .6, .43, STEEL)
    m.prism(SHAFT, 27.2, 141.8, BLUE, DECK)
    m.sides(SHAFT, 141.8, SHAFT, 150.4, BLUE)
    m.sides(WELL[::-1], 141.8, WELL[::-1], 150.4, DECK)
    m.cap(SHAFT, 150.4, STEEL, [WELL])
    for face, wall in enumerate(m.walls(SHAFT)):
        facets(m, wall, face)
        wall.panel(wall.length/2, 149.6, wall.length, .8, STEEL, .12)
    m.box(.7, -1.2, 141.8, 29.8, 20, 4.2, DECK)
    m.box(.75, -1.2, 146, 13.8, 20, 4.4, metal("8999a5"))
    m.box(3, -8.1, 150.4, 9.2, 6.2, 3.3, DECK, top=STEEL)
    if m.detail:
        for x in (-10, 11.6):
            for y in (-7, -1, 5):
                m.box(x, y, 146, 5, 4, 1.3, STEEL)
                m.column(x, y, 147.3, 1.55, .28, metal("3d505d"), 12)
