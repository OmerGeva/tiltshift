"""Newport Tower on Washington Boulevard."""
from math import pi, sin, cos
from art import glass, metal, window, warm, lit

PLACE = dict(name="Newport Tower", at=[-74.03554019, 40.72689628], angle=-6.5,
             group="tower", anchor=[0, 1, 159], detail=95,
             view=[0, 0, 76, 17.12, 61, -55],
             replace=[[-4, 1, 60, 57], [34, 29, 9, 16]])

STONE = "d5c7ba"
FRAME = metal("827975")
ROOF = "898583"
GLAZING = glass("39636b")
ROOM = warm("557b7d")
SILVER = metal("c8cfcd")


def offices(m, ring, base, top, floors, start):
    m.prism(ring, base, top, STONE, ROOF)
    step = (top-base)/floors
    for side, w in enumerate(m.walls(ring)):
        length = w.length
        bays = round(length/2.15)
        pitch = length/bays
        front = w.sn > .99 and w.a[0] > 24
        for i in range(floors):
            z = base + i*step + .67
            width = length - (1.4 if front else 0)
            w.panel(length/2, z, width, step*.52, GLAZING, .07)
            if m.detail:
                w.panel(length/2, z-.13, width, .13, FRAME, .07)
            for j in range(bays):
                code = ((start+i)*197 + j*67 + side*131 + i*j*11) % 103
                if code < 16 and not (front and abs((j+.5)*pitch-length*.34) < 1.7):
                    w.panel((j+.5)*pitch, z+.06, pitch-.18, step*.52-.12,
                            ROOM if code < 12 else window("62949b"), .15)
        if m.detail:
            for j in range(1, bays):
                w.panel(j*pitch, base, .11, top-base, metal("a79e92"), .19)
            w.box(length/2, top, length, .35, .42, STONE, -.17)
        if front:
            w.panel(length*.34, base, 1.8, top-base, "bba898", .23)
            for s in (.45, length-.45):
                w.panel(s, base, .9, top-base, STONE, .22)


def build(m):
    podium = [(-34,-42),(-2,-42),(-2,-48),(26,-48),(30,-36),(30,51),
              (23,51),(23,39),(-9,39),(-9,51),(-34,51)]
    m.prism(podium, -.6, 20, STONE, ROOF)
    for w in m.walls(podium):
        n = max(1, round(w.length/6))
        d = w.length/n
        for j in range(n):
            s = d*(j+.5)
            w.panel(s, .25, d-.72, 4.6, GLAZING, .08)
            w.panel(s, 5.35, d-.72, 8.8, ROOM if j%6 == 2 else GLAZING, .08)
            w.panel(s, 15.65, d-1.3, 2.7, GLAZING, .08)
            if m.detail:
                for k in (-1,0,1):
                    w.panel(s+k*d/4, .25, .14, 13.9, SILVER, .18)
                w.panel(s, 10, d-.72, .16, SILVER, .17)

    # Projecting glass drum at the north end of the boulevard frontage.
    arc = [(30+8.8*cos(pi*j/16),29+8.8*sin(pi*j/16)) for j in range(-8,9)]
    m.prism(arc, 0, 15, glass("8099b4"), SILVER)
    for j,w in enumerate(m.walls(arc)[:-1]):
        w.panel(0, 0, .14, 15, SILVER, .08)
        w.panel(w.length/2, 4.9, w.length, .58, FRAME, .08)
        if 5 <= j < 11:
            w.panel(w.length/2, .1, w.length-.17, 4.4, window("728f9a"), .12)
        if m.detail:
            for h in (8,11,14.6):
                w.panel(w.length/2, h, w.length, .13, SILVER, .09)
    m.light(39,29,5,12,"baafff",False)

    offices(m, [(-34,-27),(7,-27),(7,-18),(16,-18),(16,-9),(25,-9),
                (25,30),(-34,30)], 20,58.5,10,5)
    offices(m, [(-34,-18),(16,-18),(16,-9),(25,-9),(25,11.5),
                (16,11.5),(16,20.5),(-34,20.5)], 58.5,97,10,15)
    offices(m, [(-34,-9),(-25,-9),(-25,-18),(16,-18),(16,-9),(25,-9),
                (25,11.5),(16,11.5),(16,20.5),(-25,20.5),(-25,11.5),
                (-34,11.5)], 97,144.5,12,25)

    # Offset mechanical screen and raised central service block.
    m.box(2.5,1.25,144.5,45,20.5,5.2,"b8a796",top=ROOF,bottom=False)
    m.box(-7,1.25,149.7,26,20.5,5.7,"a69589",top=FRAME,bottom=False)
    m.box(1,1.25,155.4,10,20.5,2.5,"b09e92",bottom=False)
    m.box(23.35,-1.5,149.7,3.3,14,7.1,"baa999",bottom=False)
    if m.detail:
        for y in (-35,45):
            for x in (-26,-18):
                m.box(x,y,20,6,8,2.1,SILVER)
                for dy in (-1.8,1.8):
                    m.column(x,y+dy,22.1,1.5,.32,FRAME,10)
        for y in (-5,1,7):
            m.box(-11,y,155.4,9,5,1.2,SILVER)
            m.column(-11,y,156.6,2,.4,FRAME,12)
        for i in range(7):
            m.column(2, i*2.7-7,157.9,.11,4 if i == 3 else 2+i%3,SILVER,5)
        m.column(2,1.1,161.9,.22,.32,lit("ff5746"),6)
