"""Texas State Capitol · Austin, Texas."""
from math import cos, pi, radians, sin, tau
from art import (
    ashlar, brass, circle, floodlit, lit_stone, masonry, metal, rectangle, standing_seam,
    washed, window,
)
from details import archway, doric, flag, hip, pediment, roundel

PLACE = {'name': 'Texas State Capitol',
 'at': [-97.74034552, 30.27467006],
 'angle': -18,
 'group': 'attraction',
 'order': 1,
 'view': [0, 0, 32, 17.981, 55, -1],
 'detail': 67,
 'replace': [[0.17, 3.05, 3, 3]],
 'anchor': [0, 0, 92]}


def build(m):
    granite = ashlar("d59178")
    trim = lit_stone("f1bc9b")
    base = masonry("ba7764")
    roof = standing_seam("616e76")
    shade = window("395064")
    drum = floodlit("edc0a2")

    def wing(x, y, w, d, h, walls, ridge):
        m.box(x,y,-5,w+.6,d+.6,8.1,base,top=False,bottom=False)
        m.box(x,y,3.1,w,d,h-3.1,granite,bottom=False,top=False)
        m.box(x,y,h,w+1.25,d+1.25,1.1,trim,bottom=False,top=roof)
        hip(m,x,y,h+1.08,w-.7,d-.7,ridge,roof)
        for j in walls:
            wall=m.walls(rectangle(x,y,w,d))[j]
            n=round((wall.length-1)/4.1)
            span=(wall.length-1)/n
            for level in [3.2,9.6,16.1,h-.7] if m.detail else [3.2,h-.7]:
                wall.panel(wall.length/2,level,wall.length,.46,trim,.39)
            for i in range(n):
                u=.5+span*(i+.5)
                wall.panel(u,4.4,1.96,3.85,shade,.13)
                if m.detail:
                    wall.arch(u,10.9,2.14,4.02,shade,.14,5)
                    wall.panel(u,17.1,1.87,3.3,shade,.13)
                    wall.panel(u,1,1.64,1.46,shade,.34)
                    wall.panel(u,8.35,2.54,.39,trim,.23)
                    wall.panel(u,4.4,.1,3.8,trim,.21)
                    if i and i%3==0:
                        wall.box(.5+i*span,3.8,.67,.48,h-4.45,granite,.12)
                else:
                    wall.panel(u,10.9,2.14,4,shade,.13)
    for side in [-1,1]:
        wing(side*37.6,.8,38.8,32.5,22.2,[0,2],4.2)
        wing(side*68,.8,23.7,53.5,23,[0,2,1 if side<0 else 3],5.8)
        wing(side*81.9,.9,5.5,28.1,22,[1 if side>0 else 3],2.2)
        m.box(side*68,-8,27,8.2,10,3.6,granite,bottom=False)
        hip(m,side*68,-8,30.6,9.2,11,3.3,roof)
        for dx in [-3.5,3.5]:
            m.box(side*68+dx,-7,30.2,1.3,1.5,4.9,base,bottom=False)
        m.box(side*38,2,25.65,24,4.6,1.7,metal("85949a"),bottom=False)
        for y in (-26.2,27.8):
            face=m.wall((side*68-11,y),(side*68+11,y)) if y<0 else m.wall((side*68+11,y),(side*68-11,y))
            pediment(face,11,23.6,23.9,4.1,granite,trim,.8)
    # The portico projects south. The north wing is deeper and slightly broader.
    wing(0,33.9,42,30.6,29.2,[1,2,3],6.4)
    wing(0,-23.65,36,25.7,29,[1,3],6.7)
    m.box(0,0,-4,36.5,40,34,granite,top=roof,bottom=False)
    for s in [-1,1]:
        face=m.wall((-18,-36.6),(18,-36.6)) if s<0 else m.wall((18,49.3),(-18,49.3))
        for i in [-1,1]:
            for x in (10.5,14.7):
                for z in (4.1,10.9,17.7,24.2) if m.detail else (4.1,17.7):
                    face.arch(18+i*x,z,2.5,4.3,shade,.15,6 if m.detail else 3)
        face.arch(18,3.1,12,18.2,window("283b4a"),.15,14)
        face.box(18,3.1,16.9,3.2,.88,trim,1.33)
        for x in (-8.15,-6.75,6.75,8.15):
            if m.detail:
                doric(m,*face.xy(18+x,2.19),4,18.55,.83,trim,granite)
            else:
                m.column(*face.xy(18+x,2.19),4,.8,18.55,trim,5,.71)
        if m.detail:
            archway(face,18,15.18,5.74,.97,1.31,trim,drum,1.73)
            for x in (-5.85,5.85):
                face.box(18+x,3.9,.81,1.61,11.33,trim,1.19)
            face.box(18,8.63,11.73,1.05,.64,trim,.62)
            flag(m,*face.xy(18,3.0),35.67,8.56,1.22)
        face.box(18,22.5,19.35,3.3,1.67,trim,1.55)
        face.box(18,24.17,19.1,3,5.7,granite,1.5)
        for j in range(-2,3):
            face.panel(18+j*3.18,24.95,1.9,3.67,shade,3.08)
        pediment(face,18,30,20.8,6.7,granite,trim,3.2)
        if m.detail:
            roundel(face,18,32,1.53,washed("d5a381"),trim,3.31)
            for j in range(-2,3):
                face.panel(18+j*2.1,4.1,.14,11.7,brass("bb9874"),.34)
        for x in (-12,12):
            m.light(*face.xy(18+x,3.6),4,14,"ffcf9f",False)
    for j in range(11):
        m.box(0,-46.6+j*.71,-3,12.4,.74,3.4+j*.319,"d2ae94",bottom=False)
    # Stacked circular galleries and a fluted metal cap.
    n=32 if m.detail else 12
    for z,r,h,c in [(29,15.7,9.65,granite),(38.65,16.45,1.15,trim),(39.8,12.65,11.55,drum),
                    (51.35,15.6,1.42,trim),(52.77,11.9,7.53,granite),(60.3,12.4,1.4,trim)]:
        m.column(0,0,z,r,h,c,n,cap=roof)
    for j in range(16 if m.detail else 12):
        a=tau*j/(16 if m.detail else 12)
        x,y=14*cos(a),14*sin(a)
        m.column(x,y,39.8,.67,11.55,trim,8 if m.detail else 5,upper=.58,cap=False)
        if m.detail:
            m.column(x,y,50.62,.95,.73,drum,8,cap=False)
            m.column(x,y,39.8,.93,.75,granite,8)
        for z,r,h,w in [(31.2,15.77,6.04,2.45),(40.5,12.73,9.98,2.48),(53.65,12,5.24,1.93)]:
            b=a+pi/16
            p,q=cos(b)*r,sin(b)*r
            wall=m.wall((p+2*sin(b),q-2*cos(b)),(p-2*sin(b),q+2*cos(b)))
            if m.detail:
                wall.arch(2,z,w,h,window("514d50"),.085,5)
            elif z>39:
                wall.panel(2,z,w,h,shade,.065)
    profile=[(11.54,61.65),(11.4,64),(10.34,67.4),(8.53,70.3),(5.7,72.8),(3.14,74.35)]
    m.lathe(0,0,profile,washed("daa387"),n)
    for i in range(16):
        a=tau*i/16
        if m.detail:
            for (r,z),(rr,zz) in zip(profile,profile[1:]):
                m.wire((r*cos(a),r*sin(a),z),(rr*cos(a),rr*sin(a),zz),.139,trim)
    m.column(0,0,74.35,3.65,1.09,trim,16)
    m.column(0,0,75.44,2.13,5.4,window("6b554b"),12)
    for x,y in circle(0,0,2.62,8 if m.detail else 4):
        m.column(x,y,75.44,.35,5.4,trim,5,cap=False)
    m.column(0,0,80.84,3.23,1.1,drum,12)
    m.dome(0,0,81.94,2.81,3.28,trim,12 if m.detail else 7,4 if m.detail else 2)
    m.column(0,0,85.21,1.03,6.22,washed("eadac3"),7,.27)
    for a in range(0,360,45):
        m.light(14*cos(radians(a)),14*sin(radians(a)),42,13,"ffd2a0")
