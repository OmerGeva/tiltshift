"""UT Tower and Main Building · Austin, Texas."""
from math import cos, radians, sin
from art import ashlar, brass, ceramic, floodlit, lit, lit_stone, metal, rectangle, washed, window
from details import hip, roundel, sash

PLACE = {'name': 'UT Tower and Main Building',
 'at': [-97.73938415, 30.28601134],
 'angle': -5.2,
 'group': 'building',
 'order': 2,
 'view': [0, 11, 40, 17.76, 57, -15.8],
 'detail': 67,
 'replace': [[0.42, 3.0, 3, 3]],
 'anchor': [0, 27, 99]}


def build(m):
    stone = ashlar("e9d6af")
    ivory = lit_stone("f9e7c9")
    roof = ceramic("b4543b")
    sash = window("405565")
    gilt = brass("d7a64c")
    # The library's long tiled roofs flank the tower.
    for sign in (-1,1):
        x=sign*27.3
        m.box(x,19.4,-5,17.1,43.3,25.4,stone,bottom=False,top=False)
        hip(m,x,19.4,20.4,17.8,44,4.32,roof)
        m.box(x,-21.38,-5,17.1,39.1,21.14,stone,bottom=False,top="c6bcab")
        m.box(x,-12.7,16,13.9,21.6,4.25,stone,bottom=False,top="b5a992")
        for j,w in enumerate(m.walls(rectangle(x,0,17.12,81.88))):
            if j==(1 if sign<0 else 3):
                continue
            count=5 if j%2==0 else 19
            for z in (3.5,8.0,12.2):
                if m.detail or z!=8:
                    w.row(count,z,2.85,1.49,sash,1,.075)
            if m.detail:
                w.panel(w.length/2,2.8,w.length,.39,ivory,.21)
                w.panel(w.length/2,15.4,w.length,.5,ivory,.21)
    m.box(0,8.7,-5,38,19.3,24.38,stone,bottom=False,top="bfbbad")
    m.box(0,-13.5,-5,38.4,27.1,29.44,stone,bottom=False,top=False)
    hip(m,0,-13.5,24.44,40,28,4.48,roof)
    face=m.wall((-19.2,-27.12),(19.2,-27.12))
    for j in range(7):
        x=4.75*(j-3)
        face.arch(19.2+x,5.75,3.5,11.8,sash,.12,7)
        if m.detail:
            face.panel(19.2+x,5.75,.15,10.8,gilt,.28)
            face.panel(19.2+x,10,3.46,.2,ivory,.29)
            face.panel(19.2+x,14.65,3.46,.2,gilt,.29)
    for i in range(8):
        x=(i-3.5)*4.75
        m.box(x,-27.86,4.74,.95,1.59,14.3,ivory,bottom=False)
        m.box(x,-27.86,18.63,1.43,1.91,.62,gilt,bottom=False)
    for z,h in ((4.1,.78),(19.22,.8),(23.45,.84)):
        m.box(0,-27.6,z,39.4,2.5,h,ivory,bottom=False)
    face.row(9,20.8,1.92,1.26,sash,1,.16)
    for i in range(13):
        m.box(0,-38.35+i*.75,-2.8,32,.77,3.16+i*.326,"d4c8b3",bottom=False)
    # Slender library stacks, a projecting observation deck and a four-sided clock.
    y=27.15
    m.box(0,y,-4,21.6,24.6,76.3,stone,top="c2ac8a",bottom=False)
    for w in m.walls(rectangle(0,y,21.6,24.6)):
        c=w.length/2
        for i in range(-3,4):
            s=c+i*2.19
            w.panel(s,23.6,1.02,44.7,sash,.08)
            if m.detail:
                w.box(s-.88,23,.27,.28,46.3,ivory,.1)
                for k in range(1,16):
                    w.panel(s,23.6+2.78*k,1.17,.91,stone,.19)
        for z in (22.65,68.8,71.15):
            w.box(c,z,w.length+.86,.72,.63,ivory,.24)
    m.box(0,y,72.3,18.2,18.2,7.56,floodlit("e9cda6"),top=False,bottom=False)
    m.box(0,y,79.86,19.8,19.8,1.09,ivory,top="baa782",bottom=False)
    for w in m.walls(rectangle(0,y,18.2,18.2)):
        w.panel(9.1,74.07,5.06,4.56,"ad8556",.078)
        if m.detail:
            w.clock(9.1,76.36,1.97,.19,washed("ffeac0"),"724121",10,8)
        else:
            roundel(w,9.1,76.36,2.02,lit("ffda9c"),gilt,.2,.24,10)
        for i in (-1,1):
            w.panel(9.1+i*6.28,73.25,1.13,5.67,"82694a",.14)
    m.box(0,y,80.95,10.9,10.9,10.25,window("53362c"),top=False,bottom=False)
    for w in m.walls(rectangle(0,y,14.17,14.17)):
        for i in range(5):
            w.box(i*2.835,80.95,.85,1.04,10.3,washed("ffac5e"),.16)
    m.box(0,y,91.24,15.83,15.83,1.34,ivory,bottom=False)
    hip(m,0,y,92.58,15.93,15.93,3.16,roof)
    m.column(0,y,95.72,.32,6.45,metal("b7b7a8"),7,.09)
    for a in range(0,360,90):
        m.light(7.5*cos(radians(a)),y+7.5*sin(radians(a)),83,11,"ff801f")
