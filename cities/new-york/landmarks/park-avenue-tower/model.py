"""Park Avenue Tower. Local south faces the East 55th Street plaza."""
from art import glass, metal, window, warm, edges

PLACE = dict(name="Park Avenue Tower", at=[-73.9721, 40.76095], angle=-29,
             group="tower", view=[0, 0, 89, 17.32, 53, -9], detail=92,
             replace=[[1, 1.5, 10, 10]])

SHAFT = [(-13.4, -16.6), (13.8, -16.6), (17.6, -13.4), (17.6, 13),
         (13.8, 16.6), (-13.4, 16.6), (-15.7, 13.9), (-15.7, -14.2)]
SOUTH = [(-21.2, -22.1), (22.1, -22.1), (22.1, -13.4), SHAFT[2],
         SHAFT[1], SHAFT[0], SHAFT[7], (-15.7, -6.4), (-21.2, -6.4)]
NORTH = [(-15.7, 13.9), SHAFT[5], (7.2, 16.6), (7.2, 24.5), (-15.7, 24.5)]
EAST = [(17.6, 1.5), (22.7, 1.5), (22.7, 22), (7.2, 22),
        (7.2, 16.6), SHAFT[4], SHAFT[3]]
ROSE = "af8880"
RUBY = "855f60"
TRIM = metal("dfcfc0")
BLUE = glass("425b74")
INK = glass("293c54")


def offices(m):
    # Finer glass centre bays run uninterrupted between the striped corner piers.
    m.prism(SHAFT, 0, 151, ROSE, cap=False)
    for side, wall in enumerate(m.walls(SHAFT)):
        length = wall.length
        flat = side % 2 == 0
        bays = 12 if flat else 2
        if flat:
            wall.panel(length/2, 8.4, 17, 140, INK, .05)
            for j in range(9):
                wall.panel(length/2 + (j-4)*2.125, 8.4, .19, 140, TRIM, .28)
        for i in range(35):
            z = 8.5 + i*4
            # Two broad granite belt courses and a narrow upper frieze.
            h = 1.65 if i in (12, 24, 34) else 2.65
            wall.panel(length/2, z+.68, length, h, BLUE, .11)
            if m.detail:
                for y in (z+.44, z+.77+h):
                    wall.panel(length/2, y, length, .16, TRIM, .19)
                if flat:
                    wall.panel(length/2, z+1.45, 17, .095, TRIM, .21)
            for j in range(bays):
                if (i*37 + j*11 + i*j*3 + side*13 + i*i) % 31 < 5:
                    wall.panel((j+.5)*length/bays, z+.76, length/bays-.33,
                               h-.16, window("526781"), .17)
        if m.detail and flat:
            for j in range(16):
                wall.panel(length/2+(j-7.5)*1.0625, 8.5, .075, 140, TRIM, .25)
        wall.panel(length/2, 149, length, 1.4, INK, .08)


def podium(m):
    for ring, top, exposed in [(SOUTH, 8.3, [0, 1, 2, 7, 8]),
                               (NORTH, 8, [3, 4]), (EAST, 28.4, [0, 1, 2, 3]),
                               ([(7.2, 22), (22.7, 22), (22.7, 24.5),
                                 (7.2, 24.5)], 24.6, [1, 2])]:
        m.prism(ring, 0, top, RUBY, cap="887e79")
        for j in exposed:
            w = m.walls(ring)[j]
            for i in range(int(top/4)):
                w.panel(w.length/2, i*4+.6, w.length, 2.45, BLUE, .08)
                if m.detail:
                    w.panel(w.length/2, i*4+3.1, w.length, .25, TRIM, .15)
    # Clipped stone portal and upper octagonal window.
    for w, centre in [(m.walls(SOUTH)[0], 21.6), (m.walls(NORTH)[3], 7.1)]:
        w.panel(centre, 0, 11, 8, ROSE, .22)
        w.panel(centre, 0, 6, 5.3, INK, .31)
        if m.detail:
            for j in range(-2, 3):
                w.panel(centre+j*1.2, .1, 1.07, 4.95, warm("655c50") if j == 0 else BLUE, .38)
            w.panel(centre, 3.3, 6, .12, TRIM, .44)
            w.box(centre, 5.3, 8, 1.25, .24, TRIM, .7)
    w = m.walls(SHAFT)[0]
    w.panel(13.6, 8.3, 10, 8.1, ROSE, .4)
    points = [(-2, 9), (2, 9), (3.5, 10.5), (3.5, 13.5),
              (2, 15), (-2, 15), (-3.5, 13.5), (-3.5, 10.5)]
    for a, b in edges(points):
        p, q = [w.pt(13.6+x, z, .48) for x, z in (a, b)]
        m.tri(w.pt(13.6, 12, .48), p, q, BLUE)
        if m.detail:
            m.beam(p, q, .14, TRIM, 4)


def crown(m):
    rim = [(x*.91, y*.91) for x, y in SHAFT]
    deck = [(-9.2, -10.5), (9.5, -10.5), (10.7, -9.2), (10.7, 9.3),
            (9.5, 10.4), (-9.2, 10.4), (-10, 9.3), (-10, -9.1)]
    m.prism(SHAFT, 151, 154.6, ROSE, roof=rim, cap=False)
    m.prism(rim, 154.6, 163, BLUE, roof=deck, cap="747782")
    for t in (.12, .56, .94):
        line = [(x+(u-x)*t, y+(v-y)*t) for (x, y), (u, v) in zip(rim, deck)]
        for a, b in edges(line):
            m.beam((*a, 154.6+8.4*t), (*b, 154.6+8.4*t), .32, TRIM, 4)
    peak = (.3, 0, 171)
    for a, b in edges(deck):
        m.tri((*a, 163), (*b, 163), peak, INK)
        m.beam((*a, 163), peak, .32, TRIM, 5)
        if m.detail:
            for k in range(1, 5):
                foot = tuple(x+(y-x)*k/5 for x, y in zip(a, b))
                m.beam((*foot, 163), peak, .085, metal("98a5ae"), 4)


def build(m):
    offices(m)
    podium(m)
    crown(m)
