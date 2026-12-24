"""The Guggenheim on Museum Mile. Local north runs along Fifth Avenue."""
from math import cos, sin, tau
from art import glass, metal, window

PLACE = dict(name="Solomon R. Guggenheim Museum", at=[-73.959, 40.783],
             angle=-29, group="attraction", view=[6, 5, 17, 18.86, 64, 103],
             detail=110, replace=[[7.8, 4.7, 9, 9]])

WHITE = "fff9ee"
CREAM = "eee9dd"
SHADE = "928b81"
PANE = glass("364e59")
FRAME = metal("544f49")
LIT = window("879396")


def rotunda(m):
    n = 40 if m.detail else 24
    x, y = 7, -5.9

    # Begin and end behind the service core. The same helical edge
    # closes each turn and starts the next, including the recessed soffit.
    def section(t):
        a = tau*(t+.14)
        def vertex(r, z):
            return x+r*cos(a), y+r*sin(a), z
        points = [vertex(14, 0)]
        for i in range(4):
            h = 3.8 + (i+t)*4.15
            r = 14.5 + (i+t)*1.03
            points.extend([vertex(r, h), vertex(r-.38, h+.51),
                           vertex(r+.87, h+.67)])
        return points + [vertex(19.1, 23.7)]

    colors = [WHITE, PANE, SHADE]*4 + [WHITE]
    a = section(0)
    for i in range(n):
        b = section((i+1)/n)
        for j, paint in enumerate(colors):
            m.quad(a[j], b[j], b[j+1], a[j+1], paint)
        a = b
    # The cut is buried inside the junction with the lift tower.
    m.column(x, y, 23.7, 19.1, .24, CREAM, n, cap="cec9bb", phase=.14*tau)
    m.lathe(x, y, [(11.6, 23.94), (10.9, 25.4), (10.4, 25.4)], CREAM, n)
    m.column(x, y, 25.4, 10.4, .72, FRAME, n, cap=False)
    profile = [(10.4, 26.12), (8, 27.95), (4.5, 29.55), (.65, 30.15)]
    m.lathe(x, y, profile, glass("75949f"), 24)
    m.column(x, y, 30.1, .74, .48, FRAME)
    for i in range(12):
        a = tau*i/12
        path = [(x+r*cos(a), y+r*sin(a), z+.05) for r,z in profile]
        m.rail(path, .135, CREAM, 4)
    if m.detail:
        for r,z in profile[:-1]:
            m.column(x, y, z, r+.04, .1, FRAME, 24, cap=False)


def annex(m):
    m.box(17.1, 21, 0, 10.6, 30, 41.6, "d4c6b4", top="b4aea3")
    for face, (a,b) in enumerate([((11.8,36),(11.8,6)), ((22.4,6),(22.4,36)),
                                  ((22.4,36),(11.8,36)), ((11.8,6),(22.4,6))]):
        wall = m.wall(a,b)
        w = wall.length
        if m.detail:
            for i in range(1,round(w/2)):
                wall.panel(i*w/round(w/2), 0, .06, 41.55, "a69787")
            for i in range(1,21):
                wall.panel(w/2, i*2.04, w, .054, "ad9e8d")
        for row in range(4):
            z = 25.2 + row*3.32
            if face == 3:
                continue
            count = 8 if face < 2 else 4
            s = [17, 12, 5.3][face]
            wall.panel(s, z, count*1.03, .92, FRAME, .09)
            for j in range(count):
                lit = (row*3+j*5+face*2)%11 < 3
                if lit or m.detail:
                    wall.panel(s+(j-(count-1)/2)*1.03, z+.07, .93, .76,
                               LIT if lit else PANE, .15)
    if m.detail:
        for x in (12,22.2):
            m.box(x,21,41.6,.4,30,.34,CREAM)
        for y in (6.2,35.8):
            m.box(17.1,y,41.6,9.8,.4,.34,CREAM)
        for y in (12,16,20):
            m.box(17,y,41.6,5,3,.52,SHADE,top=FRAME)
            for j in range(6):
                m.box(15+j*.8,y,42.12,.24,3,.08,"afa99e")


def monitor(m):
    # Curved bridge fascia over recessed bronze shopfronts.
    n = 20
    def arc(x, y, r, start, end):
        return [(x+r*cos(tau*(start+(end-start)*i/(n//4))),
                 y+r*sin(tau*(start+(end-start)*i/(n//4)))) for i in range(n//4+1)]
    bridge = arc(-3,-14,8.3,.5,.75) + [(14,-22.3),(14,36)] + arc(-1,25.7,10.3,.25,.5)
    m.prism(bridge, 3.65, 8.85, WHITE, "d8d2c6", bottom=True)
    m.box(3.2, 18, 0, 20, 35.6, 3.65, CREAM, top=False)
    west = m.wall((-6.8,25),(-6.8,-5))
    for j in range(15):
        west.panel(1+j*2, .16, 1.88, 3.31, LIT if j in (2,7,8,11) else PANE,.09)
    for y in (3,10,17):
        m.column(-9, y, 0, .23, 3.65, CREAM, 8, cap=False)
        m.light(-8, y, 3.32, 6, "ffc582")
    m.box(6,15,8.85,11.7,19,6.1,CREAM)
    m.box(4,31,8.85,15,9,2.2,CREAM)
    for z,r,h in [(8.85,8.5,2.1),(12.25,7.5,2.04)]:
        for i in range(n):
            a,b = tau*i/n,tau*(i+1)/n
            def pt(t, height):
                return .4+r*cos(t), 26+r*sin(t), height
            paint = LIT if int(20*i/n + z*3)%7 == 2 else PANE
            m.quad(pt(a,z),pt(b,z),pt(b,z+h),pt(a,z+h),paint)
            if m.detail:
                m.beam(pt(a,z),pt(a,z+h),.075,CREAM,4)

    m.box(.4,25.7,10.95,19.6,19.6,1.3,CREAM)
    m.column(.4,26,14.29,8,.63,FRAME,n,8.35,cap="cdc6b6")
    m.column(.4,26,14.92,4.6,.94,glass("859ca2"),n,2.7,cap=CREAM)


def build(m):
    annex(m)
    m.box(22.9,2.3,0,8.6,7.2,29.3,CREAM)
    m.box(23,-7.45,0,8.4,12.1,19.1,CREAM)
    m.box(16,-19,0,15.2,11.6,12.2,CREAM)
    m.box(10.5,3,0,16,5.8,25.6,CREAM)
    m.box(5.3,8,0,5.5,5.4,29.3,WHITE)
    for x,y in [(-11, -11), (-11, -1), (4, -24)]:
        m.light(x,y,10,16,"ffe1bd")
    rotunda(m)
    monitor(m)
