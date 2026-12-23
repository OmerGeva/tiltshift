"""Cantilevered glass rooms and concrete plates stepping outward above Tribeca."""
from art import curtain, glass, metal, rectangle, warm
from architecture import arcade, facade

PLACE = dict(name="56 Leonard Street", at=[-74.00630121, 40.71765161], angle=-30.602,
             group="tower", order=116, detail=77, view=[0, 0, 145.0, 17.11, 51.0, -28],
             anchor=[0, 0, 250.2], replace=[[-0.22, 0.56, 9, 9]])

SITE = [(6.9, -12.2), (22.6, -12.2), (22.6, 17.1), (-15.8, 17.1), (-15.8, 12.7), (-22.1, 12.8),
        (-22.6, -16.6), (6.9, -17.1)]


FRAME = metal("a3b2b6")
SLAB = "dedcd3"
GLASS = curtain("618393")


def room(m,x,y,w,d,z,top):
    footprint = rectangle(x,y,w,d)
    rim = rectangle(x,y,w+.63,d+.63)
    m.prism(rim,z,z+.51,SLAB,"c9c3b8",bottom=True)
    m.prism(footprint,z+.51,top,GLASS,"b8c1c0")
    if not m.detail:
        return
    for side in m.walls(footprint):
        n = max(1,round(side.length/2.58))
        for j in range(n):
            side.panel(j*side.length/n,z+.51,.13,top-z-.51,FRAME,.07)


def build(m):
    arcade(m,SITE,7.1,FRAME,warm("465b65"),bay=4.3)
    # Independent low blocks above the street wall.
    room(m,-1,0,35.4,23.3,7.1,12.9)
    room(m,1.6,1.9,37.4,26.2,12.9,18.5)
    room(m,-3.2,.7,33.2,24.8,18.5,22)
    plate = rectangle(0,0,27.4,21.4)
    facade(m,plate,22,197,GLASS,FRAME,bay=2.65,pier=.13,floors=43,belt=.38,rail=SLAB)
    # Narrow, staggered balconies on two faces of every floor.
    for i in range(43):
        z = 22+175*i/43
        for j in (0,1):
            side = (i+2*j+(i//3)%2)%4
            wall = m.walls(plate)[side]
            width = (10.4,14.6,12.8,9.6)[(i*3+j)%4]
            depth = (4.7,3.5,5.2,3.9,4.3)[(i+j*2)%5]
            u = (width*.48,wall.length-width*.46,wall.length*.53)[(i+2*j)%3]
            # The southeast neighbor rises to 43 m beside the notch in the lot.
            if side==0 and z<44 and u+width/2>20:
                depth = 1.23
            wall.box(u,z,width,depth+.2,.45,SLAB,depth/2-.1)
            if m.detail:
                wall.box(u,z+.45,width,.13,1.07,glass("7695a0"),depth-.08)
                for s in (-1,1):
                    wall.box(u+s*(width/2-.07),z+.45,.13,depth,1.07,
                             glass("88a4ae"),depth*.5)
                if i%4==j:
                    wall.box(u,z+.45,width*.67,depth*.72,3.62,GLASS,depth*.35)
    penthouses = [
        (-2,1,32,23,201.6), (3,-2,29,26,206.4), (0,3,26,24,211.3),
        (-4,-3,29,20,216.6), (1.5,1.5,35,22,222), (3,-3,23,27,227.3),
        (-3.8,.4,26,20,232.8), (-1,3.6,30,20,238.8), (3.8,0,24,23,244.4),
        (-3.6,-2.4,24,19.6,249.6)]
    z = 197
    for x,y,w,d,h in penthouses:
        room(m,x,y,w,d,z,h)
        z = h
    m.box(-3.6,-2.4,249.6,24.6,20.2,.6,SLAB,top="a9b1ae",bottom=False)
