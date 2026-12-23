"""Equitable Building — paired sash and a terracotta crown above two deep courts."""
from art import ashlar, glass, window, metal, edges

PLACE = dict(name="Equitable Building", at=[-74.0105213, 40.7082192],
             angle=-39, group="tower", detail=85, view=[0, 0, 90, 17.25, 51, 83],
             anchor=[0, 0, 169], replace=[[0, 0, 22, 16]])

BASE = [(-42.94,-23.32), (48.52,-21.81), (44.79,22.70), (-48.47,25.76)]
H = BASE[:2] + [(47.1,-5.15), (24.7,-5.1), (18.35,-2.03),
                (18.26,3.53), (24.77,6.32), (46.21,5.95)] + BASE[2:] + [
                (-46.83,6.53), (-24,6.9), (-17.8,4.53), (-17.69,-1.93),
                (-24,-4.53), (-44.91,-4.48)]
STONE = "d9cfbd"
TRIM = "f4e7cd"
SHADE = "998d7e"
PANE = glass("465767")
LAMP = window("526473")
GREEN = metal("49645f")


def ledge(m, ring, z, depth, height):
    # Project a continuous lip around both the outside and the court returns.
    outer = []
    for i, w in enumerate(m.walls(ring)):
        u = m.wall(ring[i-1], ring[i])
        k = depth / (1 + w.cs*u.cs + w.sn*u.sn)
        outer.append((w.a[0]+k*(w.sn+u.sn), w.a[1]-k*(w.cs+u.cs)))
    m.sides(outer, z, outer, z+height, TRIM)
    for (a,b), (c,d) in zip(edges(ring), edges(outer)):
        m.quad((*a,z), (*b,z), (*d,z), (*c,z), SHADE)
        t = z+height
        m.quad((*c,t), (*d,t), (*b,t), (*a,t), STONE)


def podium(m):
    m.prism(BASE, -2, 31, ashlar("c3b6a4"), "908879")
    for z in (16, 30):
        ledge(m, BASE, z, .7, .85)
    for face, w in enumerate(m.walls(BASE)):
        n = 7 if face%2 else 18
        step = (w.length-2)/n
        for i in range(n):
            x = 1 + step*(i+.5)
            if n == 7 and i == 3:
                w.arch(x, 0, 8.6, 14.8, TRIM, .13)
                w.arch(x, 0, 7.4, 14, GREEN, .23)
                for j in (-1,0,1):
                    w.panel(x+2.28*j, .1, 2, 4.7, LAMP, .35)
                w.panel(x, 5, 7.6, .45, SHADE, .38)
            else:
                w.panel(x, 0, step*.71, 15, GREEN, .11)
                w.panel(x, .4, step*.64, 5.2, LAMP if i%4==1 else PANE, .22)
                if m.detail:
                    for z in (6.8,11.3):
                        for sign in (-1,1):
                            w.panel(x+sign*step*.17, z, step*.29, 3.1, PANE, .23)
            if not m.detail:
                w.panel(x, 17.6, step*.56, 11.2, glass("858789"), .09)
            for j in range(3):
                if not m.detail and (i+face+3*j)%9:
                    continue
                w.panel(x, 17.6+4.2*j, step*.66, 2.8,
                        LAMP if (i+face+3*j)%9==0 else PANE, .21)
            if m.detail and n==7 and i:
                w.box(x-step/2, 0, 1, .8, 15, STONE)
                w.box(x-step/2, 15, 1.6, 1.1, .85, TRIM)


def offices(m):
    m.prism(H, 31, 160, STONE, "908b81")
    for z,d,h in [(127.5,.55,.65), (131.7,.6,.65), (144.7,1.25,1.15),
                  (150,.45,.55), (159,.85,1)]:
        if m.detail or d>.7:
            ledge(m, H, z, d, h)
    for face,w in enumerate(m.walls(H)):
        street = face in (0,1,7,8,9,15)
        n = 18 if face in (0,8) else 3 if street else round(w.length/5)
        step = (w.length-1.6)/n
        for i in range(n):
            x = .8+step*(i+.5)
            width = min(3.65,step*.72)
            if m.detail and street and i:
                s = x-step/2
                w.box(s, 132.35, .78, .74, 11.6, TRIM)
                w.box(s, 143.95, 1.3, 1, .75, TRIM)
            if not m.detail and not street:
                w.panel(x, 32, width*.8, 126, glass("808489"), .12)
            for j in range(30):
                z = 31.85+4.27*j
                occupied = (j*17+i*7+face*31+j*i*3+j*j)%41 < 5
                tint = LAMP if occupied else PANE
                if m.detail:
                    for sign in (-1,1):
                        w.panel(x+sign*width*.274, z, width*.452, 2.62, tint, .115)
                elif street or occupied:
                    w.panel(x, z, width*.92, 2.62, tint, .24)


def build(m):
    podium(m)
    offices(m)
    for x,y,a,b,h in [(0,.5,34,25,5.8), (0,.5,17,12,9),
                      (-27,15,19,9,5.8), (27,-13,19,9,5.8),
                      (-27,-13,18,8,4), (27,14,18,8,4)]:
        m.box(x,y,160 if h<9 else 165.8,a,b,h-.5 if h<9 else 2.7,
              "c2b69f",top=False,bottom=False)
        m.box(x,y,159.5+h,a+.85,b+.85,.5,TRIM,top="aba699")
        if m.detail:
            for side in (-1,1):
                for i in range(-int(a/6),int(a/6)+1):
                    m.box(x+i*2.68,y+side*b/2,166.4 if h==9 else 160.7,
                          1.85,.26,1.45 if h==9 else h-2,GREEN)
    if m.detail:
        for x in (-40,40):
            for y in (-13,15):
                m.box(x,y,160,4,7,.24,"b89978",bottom=False)
                for j in (-1,1):
                    m.box(x,y+j*2.6,160.24,3,.8,.85,"637451",bottom=False)
