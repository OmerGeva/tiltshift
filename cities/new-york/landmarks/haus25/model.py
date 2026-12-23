"""Haus25 on the skewed corner of Warren and Columbus. Dimensions in metres."""
from art import glass, metal, window, warm, water, leaf, brick, pavers

PLACE = dict(name="Haus25", at=[-74.03858282, 40.71761207], angle=0,
             group="building", view=[6, -7, 91, 17.27, 58, 157], detail=115,
             replace=[[17, 3, 50, 32], [18, -30, 30, 14]])

pearl = metal("e1e4df")
slate = metal("748592")
blue = glass("39566e")
deck = pavers("c4b299")


def facade(m, a, b, bottom, top, pale, seed):
    wall = m.wall(a, b)
    length = wall.length
    bays = max(1, round(length / 3.12))
    step = length / bays
    frame = pearl if pale else slate
    tint = blue if pale else glass("48687c")
    wall.panel(length/2, bottom, length, top-bottom, tint, 0)
    for i in range(bays):
        s = (i+.5)*step
        if m.detail:
            wall.panel(s, bottom, .09, top-bottom, metal("273947"), .07)
        for floor in range(56):
            z = 6 + floor*3.17
            if z < bottom or z+2.7 > top:
                continue
            key = ((seed*101 + i*307 + floor*71)**3 // 157) % 103
            if key < 15:
                wall.panel(s, z+.23, step-.89, 2.31,
                           (window if key < 10 else warm)("527487"), .12)
        if i:
            wall.panel(step*i, bottom, .84 if pale else .42, top-bottom, frame, .23)
    for floor in range(56):
        z = 6 + floor*3.17
        if bottom <= z < top-.5:
            if floor % 3 == 0:
                wall.panel(length/2, z, length, .34 if floor else .75, frame, .17)
            elif m.detail:
                wall.panel(length/2, z, length, .38, metal("344857"), .05)
    wall.panel(length/2, top-.84, length, .84, frame, .2)
    if bottom == 0:
        for i in range(0, bays, 2):
            wall.box(i*step+.22, 0, .56, .56, 6, frame, .19)


def build(m):
    # The two street grids converge. Each wing ends on a shared party wall.
    a, b, c, d = (-23,-21), (0,-24), (2,-9), (22,-5)
    e, f, g, h = (31,-3), (43,-1), (46,21), (34,19)
    i, j, k = (21,17), (3,15), (-18,12)
    podium = [(-30,-55), (21,-62), (25,-23), (40,-25), f, e, d, c, b, a,
              (-24,-29)]
    # Southern garage and terrace connect to the tower along its inner corner.
    m.prism(podium, 0, 30.5, brick("928b81"), deck)
    for w in m.walls(podium):
        n = max(1,round(w.length/4))
        for level in range(8):
            w.row(n, .85+level*3.67, 2.65, w.length/n*.79, glass("415261"), out=.12)
        w.panel(w.length/2,29.8,w.length,1.1,pearl,.2)
        if m.detail:
            for t in range(1,n):
                w.panel(t*w.length/n,0,.52,30,metal("c9c5bb"),.18)

    # Exposed elevations, with a white frame wrapping around the west corner.
    for seed, (u,v,low,high,white) in enumerate([
        (a,b,30.5,183.5,False),(b,c,30.5,183.5,False),(c,d,30.5,183.5,False),
        (d,e,30.5,163.5,False),(e,f,30.5,96.5,True),(f,g,0,96.5,True),
        (g,h,0,96.5,True),(h,i,0,96.5,True),(h,i,96.5,163.5,False),
        (i,j,0,96.5,True),(i,j,96.5,183.5,False),(j,k,0,183.5,True),
        (k,(-19.7,1),0,183.5,True),((-19.7,1),a,0,183.5,False),
        (d,i,163.5,183.5,False),(e,h,96.5,163.5,False)]):
        facade(m,u,v,low,high,white,seed)
    for ring,z in [([a,b,c,d,i,j,k],183.5),([d,e,h,i],163.5),([e,f,g,h],96.5)]:
        m.cap(ring,z,metal("87969e"))
        for w in m.walls(ring):
            w.box(w.length/2,z,w.length,.36,.64,pearl)
    for x,y,z,width,depth,height in [(-4,1,183.5,13,12,7.5),(6,3,183.5,8,11,4),
                                      (27,8,163.5,8,6,3.4),(38,11,96.5,6,7,2.7)]:
        m.box(x,y,z,width,depth,height,slate,.14,top=metal("b0b8b9"),bottom=False)
        if m.detail:
            for t in range(1,int(height*2)):
                m.box(x,y,z+t*.5,width+.16,depth+.16,.15,metal("415664"),.14,bottom=False)
    m.box(6,16.1,5.1,17,4,.55,metal("ad8863"),.14)
    # Pool rim, raised garden beds and sun loungers.
    m.box(-8,-44,30.5,10,18,.27,pearl,-.14)
    m.box(-8,-44,30.77,9,17,.12,water("42b7c5"),-.14)
    for x,y,w,l in [(-22,-43,3,19),(16,-46,4,23),(31,-13,13,6),(5,-54,13,3)]:
        m.box(x,y,30.5,w,l,.64,metal("94775c"),-.14)
        m.box(x,y,31.14,w-.3,l-.3,.68,leaf("709657"),-.14)
    if m.detail:
        for t in range(7):
            m.box(1+t*.24,-49+t*1.75,30.5,2.4,.85,.48,pearl,-.14)
            m.box(12,-53+t*2.4,30.5,2.4,.85,.48,pearl,-.14)
