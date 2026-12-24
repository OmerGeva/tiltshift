"""The Biltmore, looking up Eighth Avenue from West 47th."""
from random import Random
from art import brick, glass, metal, window

PLACE = dict(name="The Biltmore", at=[-73.98698534, 40.76052618], angle=-29,
             group="building", view=[4, 3, 80, 17.63, 58, 45],
             detail=85, replace=[[0, 0, 24, 36]])

STONE = metal("c7b4a1")
FRAME = metal("7d8183")
DARK = glass("405365")
BLUE = glass("688799")
LIGHT = window("92a3ad")
ROOF = "918781"


def build(m):
    base = [(-14.4,-21.8), (15.5,-21.8), (15.5,20.4), (-14.4,20.4)]
    m.prism(base, 0, 13.9, brick("987363"), cap=ROOF)
    for side, w in enumerate(m.walls(base)):
        n = (8,11,8,11)[side]
        pitch = w.length/n
        for i in range(n):
            s = (i+.5)*pitch
            w.panel(s, .3, pitch-.39, 4.6, LIGHT if i%4 == side else DARK, .09)
            for z in (6.1, 9.8):
                w.panel(s, z, pitch-.62, 2.65, BLUE, .09)
            if m.detail:
                w.box(s, .3, .12, .2, 4.6, FRAME, .13)
                w.box(s-pitch/2+.16, 5.5, .27, .32, 7.6, STONE, .1)
        for z in (5, 13.45):
            w.box(w.length/2, z, w.length, .52, .45, STONE)
    m.box(7,-23,4.2,8,3,.45,FRAME)
    m.box(7,-24.48,4.33,8,.13,.12,window("e4bc81"))
    for x in (3.4,10.6):
        m.column(x,-24,0,.13,4.2,STONE,8)

    rooms = Random(1086225)
    # The projecting glass bay crosses the shoulder of the brick wing.
    step = (153.7-13.9)/49
    for first, end in ((0,20), (20,36), (36,49)):
        high = first == 36
        south = -12.3 if high else -14.1
        corner = (-6.5,-11.6) if first else (-5,-12.3)
        ring = [(-1.2,south), (15.5,south), (15.5,20.4), (-3.9,20.4),
                (-3.9,12.9), (-5,12.9), (-5,-2.4), corner,
                (-1.2,-12.7 if first else -12.3)]
        low, top = 13.9+first*step, 13.9+end*step
        m.prism(ring, low, top, brick("aa7661"), cap=False if first==0 else ROOF, bottom=first==20)
        for side, w in enumerate(m.walls(ring)):
            count = (5,8,6,2,0,5,3,2,0)[side]
            if not count:
                continue
            bay = side in (6,7) and first > 0
            pitch = w.length/count
            if bay:
                w.panel(w.length/2, low, w.length, top-low, BLUE, .07)
            for floor in range(first,end):
                z = 13.9+step*floor
                if m.detail:
                    w.panel(w.length/2, z+.08, w.length, .18,
                            FRAME if bay else "c0947c", .15)
                for i in range(count):
                    s = (i+.5)*pitch
                    occupied = rooms.random() < .17
                    width = pitch-.14 if bay else pitch*(.44 if side==0 and i in (1,3) else .74)
                    pane = LIGHT if occupied else (glass("486479") if bay else DARK)
                    w.panel(s, z+.52, width, 2.03 if bay else 1.82, pane, .13)
                    if m.detail:
                        w.panel(s, z+.52, .105, 1.82, FRAME, .21)
                        w.panel(s, z+.38, width+.13, .14, STONE, .19)
            if bay and m.detail:
                for i in range(count):
                    w.box(i*pitch+.08,low,.14,.22,top-low,FRAME,.17)
            if end != 20:
                w.box(w.length/2,top-.42,w.length,.45,.42,STONE,.06)

    m.box(5.1,1.85,153.7,6.8,19.3,6.6,"be9780",top=ROOF,bottom=False)
    for x in (-.3,10.5):
        m.box(x,4,153.7,3,6,3.4,FRAME,bottom=False)
        if m.detail:
            for j in range(5):
                m.box(x,4,154+j*.55,3.15,6.15,.17,metal("51545a"))
    m.column(3,-6,160.3,.4,3.1,FRAME,8)
