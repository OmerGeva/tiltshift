"""Harborside Plaza 5. Blue curtain wall and a glass lantern over brick."""
from art import glass, metal, warm, washed, rectangle, brick, pavers

PLACE = dict(name="Harborside Plaza 5", at=[-74.03477951,40.71880445], angle=-8.43,
             group="tower", order=16, anchor=[5,0,153],
             view=[4,-14,76,17.12,59,-60], detail=101,
             replace=[[-2,-23,72.5,115]],clear=[[-1,-23,69,111]])

BLUE = glass("366786")
REFLECT = glass("537f97")
STEEL = metal("87a7b0")
RAIL = metal("b3c4c4")
PANE = warm("4c758e")
SHADE = glass("2d4659")
RED = brick("b16d59")
TRUSS = washed("a1c7cb")


def windows(m, ring, z, top, floors):
    m.prism(ring,z,top,BLUE,cap=pavers("b6bcb8"))
    for side,w in enumerate(m.walls(ring)):
        n = max(1,round(w.length/2.24))
        dx = w.length/n
        h = (top-z)/floors
        for i in range(n):
            s = dx*(i+.5)
            if (i+3*side)%7 in (0,6):
                w.panel(s,z,dx-.055,top-z,REFLECT,.054)
            if m.detail:
                w.panel(dx*i,z,.091,top-z,STEEL,.194)
                w.panel(s,z,.052,top-z,STEEL,.191)
            elif i%3==1:
                w.panel(i*dx,z,.13,top-z,STEEL,.163)
            for k in range(floors):
                if (k*11+side*53+(i//2)*31+k*(i//2)*17)%59<11:
                    w.panel(s,z+h*k+.92,dx-.085,h-1.07,PANE,.134)
        for i in range(floors):
            w.panel(w.length/2,z+h*i,w.length,.82,SHADE,.12)
            w.panel(w.length/2,z+h*i+.72,w.length,.12,STEEL,.173)
        w.box(0,z,.255,.31,top-z,RAIL,.077)


def podium(m):
    # A low return to the north, then red brick on the garage levels and
    # a deep glass band around the trading floors on the Pearl Street side.
    p = [(-36.31,-77.42),(33.24,-77.42),(33.24,-28.93),
         (-20.2,-28.93),(-20.2,21.28),(-36.31,21.28)]
    annexe = [(-36.31,21.28),(-20.2,21.28),(-20.2,29.13),
              (12.13,29.13),(12.13,32.76),(-36.31,32.76)]
    m.prism(annexe,-1,28.83,RED,cap="adaaa0")
    m.prism(p,-1.04,6.32,SHADE,cap=False)
    m.prism(p,6.32,29.21,RED,cap=False)
    for w in m.walls(p):
        n = max(1,round(w.length/4.17))
        dx = w.length/n
        for j in range(n):
            s = (j+.5)*dx
            w.box(s-dx/2,-.6,.57,.8,7.32,"b7ada1",.13)
            w.panel(s,.78,dx-.58,4.3,PANE,.17)
            for i in range(6):
                w.panel(s,8.28+3.41*i,dx-.77,.7,SHADE,.097)
        w.box(w.length/2,28.71,w.length+.27,.7,.58,"c5c0b0",.081)
    windows(m,p,29.21,45.12,3)
    m.edge(p,45.2,.24,RAIL,4)
    # Mechanical court with low fences and cooling equipment.
    m.box(-.89,-52.06,45.12,48.37,27.4,5.72,STEEL,top="919594",bottom=False)
    for j in range(3):
        for k in range(4):
            x,y = -18.51+11.68*k,-60.91+8.94*j
            m.box(x,y,50.84,9.62,7.14,.46,"bebfbb",top="c8c7bd",bottom=False)
            if m.detail:
                for shift in (-2.21,2.21):
                    m.column(x+shift,y,51.3,1.77,.22,RAIL,10,cap="63727a")


def build(m):
    podium(m)
    plan = rectangle(5.82,-.15,51.04,56.6)
    windows(m,plan,-1.1,131.19,30)
    for i,w in enumerate(m.walls(plan)):
        if i%2:
            # Shallow projecting blades divide the tall east and west faces.
            for s in (w.length*.22,w.length*.79):
                w.box(s,5.04,.48,.91,122.81,STEEL,.47)
        w.box(w.length*.5,126.47,w.length,.56,.89,SHADE,.31)
    # A pale braced roof screen shows above the upper mechanical floor.
    m.prism(plan,131.19,143.59,REFLECT,cap="c9cdcb")
    for w in m.walls(plan):
        dx = w.length/8
        for i in range(8):
            s = i*dx
            w.panel(s,131.19,.24,12.4,RAIL,.186)
            if m.detail:
                w.panel(s+dx*.5,131.19,.12,12.4,STEEL,.118)
            a,b = (131.69,142.89) if i%2==0 else (142.89,131.69)
            m.beam(w.pt(s,a,.19),w.pt(s+dx,b,.19),.163,TRUSS,4)
        w.box(w.length/2,143.26,w.length+.37,.71,.69,RAIL,.22)
    m.box(1.6,-.56,143.59,35.2,40.61,1.21,STEEL,top="a3adad",bottom=False)
    for sign in (-1,1):
        m.box(-7,sign*13.61,144.8,17,6.61,1.52,RAIL,top="c9cdca",bottom=False)
        m.column(-15,sign*16.13,146.32,.16,.58,washed("f87d63"),7)
    if m.detail:
        for i in range(5):
            m.box(10.84,-12.1+i*6,144.8,9.38,4.19,.62,RAIL,top="748488")
        w = m.wall((31.34,-28.45),(31.34,28.15))
        w.box(31.04,6.43,18.78,3.82,.3,RAIL,1.88)
        for i in range(4):
            w.box(23.05+i*5.16,-.44,.29,.33,7.06,STEEL,3.44)
    for x,y in ((34,-56),(34,-6),(34,12),(12,-78),(-36,-21)):
        m.light(x,y,4.27,11.26,"ffd59a")
