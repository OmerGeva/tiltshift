"""50 West 66th Street. Folded glass roof above paired bronze loggias."""
from art import ashlar, glass, metal, warm, window, edges

PLACE = dict(name="50 West 66th Street", at=[-73.9803342, 40.7726537],
             angle=-29.4, group="tower", detail=90, anchor=[-1, 11, 236.2],
             view=[-1, 10, 120, 17.02, 56, 165], replace=[[0, 1, 12, 12]])

BASE = [(-28.35,-28.73), (-.1,-26.24), (0,-23.84), (5.3,-23.73),
        (6.15,-27.08), (30.59,-27.87), (30.56,-20.13), (21.78,-17),
        (21.61,1.16), (18.2,29.68), (24.09,29.69), (24.09,31.9),
        (-28.96,31.9), (-28.96,1.85), (-28.35,-3.16)]
HOUSE = [(-27,-23), (-8,-23), (-8,-15), (17,-15), (17,28),
         (-4,28), (-4,26), (-27,26)]
# Half-turn symmetry around the shaft centre pairs the SE and NW terraces.
HALF = [(-20.5,-2), (11,-2), (18.5,5.5)]
STONE = ashlar("e3d5bc")
BRONZE = metal("bd8856")
FRAME = metal("765339")
SKY = glass("7097af")
DARK = glass("39566a")
ROOF = 219.2
PITCH = (ROOF-61)/34


def opposite(points):
    return [(-2-x, 22-y) for x,y in points]


def occupied(i, j, side):
    key = (i+31)*107 + (j+5)*37 + side*233
    key = (key ^ (key >> 7)) * 2654435761
    return (key >> 24) % 100 < 15


def podium(m):
    m.prism(BASE, -1, 8, STONE, "aa9f90")
    for k in (0, 5, 11):
        wall = m.walls(BASE)[k]
        n = round(wall.length/3)
        wall.row(n, .4, 6.5, wall.length/n-.55, DARK)
        for j in range(n):
            wall.panel((j+.5)*wall.length/n, 6, wall.length/n-.5, .2, BRONZE, .12)
        if k != 5:
            s = wall.length*(.38 if k == 11 else .52)
            wall.box(s, 4.8, 9, 2.4, .42, FRAME, 1)
            wall.panel(s, .3, 5, 4.4, warm("957451"), .14)
            for dx in (-3, -1, 1, 3):
                wall.box(s+dx, 0, .24, .36, 4.8, BRONZE, .28)
    m.prism(HOUSE, 8, 59, STONE, "baac95")
    for k,w in enumerate(m.walls(HOUSE)):
        n = max(1, round(w.length/2.65))
        step = w.length/n
        for j in range(n):
            s = (j+.5)*step
            w.panel(s, 8.4, step*.67, 50, DARK, .08)
            for i in range(14):
                z = 8.4+i*3.57
                if occupied(i,j,k+7):
                    w.panel(s, z+.24, step*.61, 2.94, window("799097"), .15)
                if m.detail:
                    w.panel(s, z, step*.71, .36 if i%2 == 0 else .16,
                            STONE if i%2 == 0 else FRAME, .22)
        if m.detail:
            for j in range(n):
                w.box(j*step+.16, 8, .32, .34, 51, STONE, .18)
        for i in range(1,7):
            w.panel(w.length/2, 8.4+i*7.14, w.length, .38, STONE, .26)
        w.panel(w.length/2, 59, w.length, 1.1, glass("91aab1"))
    m.box(4,-10,59,20,4,.16,"58adba")
    for x,y,d in [(-24,0,42),(15,-10,6),(-10,-11,5)]:
        m.box(x,y,59,2,d,.65,"62784e")
        if m.detail:
            for j in range(round(d/3)):
                m.column(x,y-d/2+1.5+j*3, 59.6, 1, 1.3+j%3*.35, "789053", 7)


def loggias(m, points):
    a,b,c,d = points
    w = m.wall(a,d)
    w.panel(w.length/2,61,w.length,5*PITCH,BRONZE,.18)
    for i in range(5,34):
        z = 61+i*PITCH
        if m.detail:
            m.cap(points,z+.55,"b8a086")
            m.cap(points,z,FRAME)
        for p,q in edges(points):
            if p == d:
                continue
            w = m.wall(p,q)
            w.panel(w.length/2,z,w.length,.55,BRONZE,0)
            if m.detail:
                w.panel(w.length/2,z+.55,w.length,.91,glass("567282"),0)
                w.panel(w.length/2,z+1.46,w.length,.09,BRONZE,0)


def build(m):
    podium(m)
    shaft = HALF + opposite(HALF)
    m.prism(shaft,59,ROOF,SKY,cap=False)
    for k,w in enumerate(m.walls(shaft)):
        if k%3 == 1:
            w.panel(w.length/2,61,w.length,ROOF-61,DARK,.08)
            continue
        n = round(w.length/2.05)
        step = w.length/n
        for j in range(n):
            w.panel(j*step+.08,59,.16,ROOF-59,BRONZE,.19)
            for i in range(34):
                if occupied(i,j,k):
                    w.panel((j+.54)*step,61+i*PITCH+.52,step-.21,
                            PITCH-.68,window("86a4b1"),.09)
        for i in range(34):
            z = 61+i*PITCH
            w.panel(w.length/2,z,w.length,.43,FRAME,.24)
            if m.detail:
                w.panel(w.length/2,z+.28,w.length,.14,BRONZE,.29)
                w.panel(w.length/2,z+.66,w.length,.11,metal("475560"),.16)
    deck = [(11,-2),(15,-1.55),(18.05,1.5),(18.5,5.5)]
    loggias(m,deck)
    loggias(m,opposite(deck))

    # Two ridges descend to the valley between the chamfers.
    centre = (-1,11,222)
    for k,w in enumerate(m.walls(shaft)):
        h = [236.2,222,222,236.2,222,222]
        a,b = h[k],h[(k+1)%6]
        p,q = (*w.a,a),(*w.b,b)
        m.quad((*w.a,ROOF),(*w.b,ROOF),q,p,glass("93b4c6"))
        m.tri(p,q,centre,metal("758d99"))
        m.beam(p,q,.28,BRONZE)
        n = round(w.length/2.05)
        for j in range(n):
            s = w.length*j/n
            w.panel(s,ROOF,.17,a+(b-a)*j/n-ROOF,BRONZE,.14)
        for i in range(4):
            z = ROOF+i*PITCH
            if z >= max(a,b):
                break
            span = w.length if z < min(a,b) else w.length*(max(a,b)-z-.3)/abs(a-b)
            w.panel(span/2 if a>b else w.length-span/2,z,span,.28,FRAME,.22)
