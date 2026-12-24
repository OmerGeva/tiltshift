"""Through-block clubhouse with tall court bays and a narrower hotel shaft."""
from art import brick, glass, metal, rectangle, window

PLACE = dict(name="Downtown Athletic Club", at=[-74.0156117, 40.706200],
             angle=-17.5, group="tower", detail=105, replace=[[0, 0, 6, 6]],
             view=[-4, 0, 85, 17.85, 59, 99], anchor=[-5, 6, 163])

CLAY = brick("b35f42")
PIER = brick("c2714d")
SHADE = brick("884431")
STONE = "e2c5a0"
ZINC = metal("534743")
PANE = glass("344552")


def bays(m, wall, seed, low, high, rows, count, width, strip=True):
    pitch = (high-low)/rows
    step = wall.length/count
    for i in range(count):
        s = (i+.5)*step
        if strip:
            wall.panel(s, low, width+.18, high-low, ZINC, .06)
            if m.detail:
                wall.box(s-width/2-.23, low-.3, .22, .25, high-low+.6, PIER, .09)
        for j in range(rows):
            z = low+j*pitch+.12
            occupied = (i*11+j*7+seed*13+i*j*3+j*j) % 31 < 6
            h = min(2.9, pitch*.66)
            wall.panel(s, z, width, h, window("536574") if occupied else PANE, .15)
            if m.detail:
                wall.panel(s, z-.12, width+.12, .14, STONE, .21)
                wall.panel(s, z+h*.62, width, .10, ZINC, .22)
                if width > 1.55:
                    wall.panel(s, z, .09, h, ZINC, .23)
        if m.detail and strip:
            for side in (-1, 1):
                a = wall.pt(s+side*width/2, high-.45, .16)
                b = wall.pt(s, high-.04, .16)
                m.quad(a, b, wall.pt(s, high+.18, .16),
                       wall.pt(s+side*width/2, high-.23, .16), STONE)


def lobby(m, wall, west):
    center = wall.length/2
    top = 11 if west else 7
    wall.panel(center, 0, 6, top, ZINC, .10)
    for i in (-1, 0, 1):
        s = center+1.8*i
        wall.panel(s, .12, 1.6, 3.3, window("605647"), .17)
        wall.panel(s, 4, 1.6, top-4, PANE, .17)
    wall.box(center, 3.5, 7, 2.5, .45, metal("494947"), 1.18)
    wall.box(center, top, 6.4, .4, .6, STONE, .14)
    for sign in (-1, 1):
        for i in range(3):
            wall.box(center+sign*(3.3+i*.48), 0, .38, .8-i*.19, top+2-i, PIER, .15)
        for i in (6.5, 8.6):
            for z in (5, 9):
                wall.panel(center+sign*i, z, 1.32, 2.1, PANE, .1)
    if m.detail:
        for i in range(1, 4):
            wall.panel(center, 4+(top-4)*i/4, 5.4, .14, ZINC, .24)


def build(m):
    # Rectify the roof survey to the more recent footprint. Keep the
    # Washington Street dogleg and the unequal north and south shoulders.
    base = [(-21.1,-11.4),(13.6,-11.4),(13.6,-12.7),(21.1,-12.7),
            (21.1,11.4),(-21.1,11.4)]
    court = [(-21.1,-11.4),(13.6,-11.4),(13.6,11.4),(-21.1,11.4)]
    west = [(-16.9,-11.4),(13.6,-11.4),(13.6,11.4),(-21.1,11.4),
            (-21.1,3.2),(-16.9,3.2)]
    shoulder = [(-16.9,-11.4),(13.6,-11.4),(13.6,11.4),(-14.4,11.4),
                (-14.4,7.4),(-16.9,7.4)]
    gallery = shoulder[:1] + [(-9.7,-11.4),(-9.7,-7.7),(8.2,-7.7),
                              (8.2,3.5),(13.6,3.5)] + shoulder[2:]
    hotel = [(-16.9,-9.2),(-9.7,-9.2),(-9.7,-7.7),(8.2,-7.7),
             (8.2,3.5),(13.6,3.5),(13.6,11.4),(-14.4,11.4),
             (-14.4,7.4),(-16.9,7.4)]
    lower = [(-16.9,-9.2),(-9.7,-9.2),(-9.7,-7.7),(8.2,-7.7),
             (8.2,8),(2.9,8),(2.9,11.4),(-12.7,11.4),
             (-12.7,5.9),(-14.4,5.9),(-14.4,7.4),(-16.9,7.4)]
    upper = [(-14.4,-7.7),(8.2,-7.7),(8.2,8),(2.9,8),(2.9,11.4),
             (-12.7,11.4),(-12.7,5.9),(-14.4,5.9)]
    shaft = [(-14.4,-7.7),(2.9,-7.7),(2.9,11.4),(-12.7,11.4),
             (-12.7,5.9),(-14.4,5.9)]
    crown = rectangle(-5.7, 7.25, 8.8, 8.3)
    z = -.55
    for ring, top in [(base,15.6),(court,72.7),(west,78.4),(shoulder,82.2),
                      (gallery,93.9),(hotel,100.7),(lower,118),(upper,128.2),(shaft,149.5),
                      (rectangle(-4.9,8.65,15.6,5.5),153.5),(crown,162.5)]:
        m.prism(ring, z, top, CLAY, cap="998d80")
        for w in m.walls(ring):
            if top < 149 and not (abs(w.a[0]-w.b[0]) < .01 and
                                  (w.a[0],top) in [(21.1,15.6),(-21.1,72.7),
                                                   (-16.9,118),(8.2,128.2)]):
                continue
            w.panel(w.length/2, top-.28, w.length, .28, STONE, .07)
            if m.detail and top >= 118:
                w.panel(w.length/2, top-.88, w.length, .36, SHADE, .06)
        z = top

    lobby(m, m.walls(base)[-1], True)
    lobby(m, m.walls(base)[3], False)
    for side, x in enumerate((-21.1,13.6)):
        def front(a, b):
            return m.wall((x,a),(x,b)) if side else m.wall((x,b),(x,a))
        sports = front(-10.6, 3)
        bays(m, sports, side, 28, 68, 9, 5, 1.52)
        bays(m, front(5.2,10), side+2, 19, 69, 11, 1 if side else 2, 1.18, False)
        for i in range(5):
            s = (i+.5)*sports.length/5
            sports.panel(s, 19, 1.6, 2, ZINC, .12)
            if m.detail:
                for j in range(5):
                    sports.panel(s, 19+j*.4, 1.6, .1, "987968", .19)
        bays(m, front(-9,2), side+4, 68.5,72,1,4,1.35,False)
    bays(m, m.wall((-16.9,6),(-16.9,-8.7)), 6, 79,116,10,4,1.69)
    bays(m, m.wall((8.2,-7.7),(8.2,6.7)), 7, 83,126,12,4,1.69)
    bays(m, m.wall((-14.4,5.9),(-14.4,-7.7)), 8, 119,147,8,4,1.52)
    bays(m, m.wall((2.9,-7.7),(2.9,6)), 9, 129,147,5,4,1.52)
    bays(m, m.wall((-9.7,-7.7),(2.9,-7.7)), 10, 84,147,18,4,1.46)
    bays(m, m.wall((2.9,-7.7),(8.2,-7.7)), 11, 84,126,12,2,1.25)
    bays(m, m.wall((-14.4,-7.7),(-9.7,-7.7)), 12, 119,147,8,1,1.6)
    bays(m, m.wall((2.9,11.4),(-12.7,11.4)), 13, 102,147,13,5,1.3,False)
    bays(m, m.wall((-15,-11.4),(11,-11.4)), 14, 32,80,11,8,1.48)
    bays(m, m.wall((-16.9,-9.2),(-9.7,-9.2)), 15, 95,116,6,2,1.46)
    bays(m, m.wall((13.6,3.5),(13.6,11.4)), 16, 74,99,7,2,1.28,False)
    bays(m, m.wall((13.6,-10),(13.6,3.5)), 17, 74,81,2,4,1.5,False)
    for w in m.walls(crown):
        w.row(3,154,6.9,1.58,SHADE,.45,.10)
        if m.detail:
            for i in range(3):
                s = .45+(i+.5)*(w.length-.9)/3
                w.panel(s,154.6,.92,5.8,CLAY,.16)
                w.box(s,161.2,1.3,.25,.45,PIER,.09)
    m.box(-5.7,7.25,162.5,6.9,6.6,.22,metal("706a64"),bottom=False)
