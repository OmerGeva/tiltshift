"""Lorenzo de Zavala State Archives and Library · Austin, Texas."""
from math import pi
from art import ashlar, brass, curtain, lit_stone, metal, rectangle
from details import bench, flag, shrub
from architecture import mechanical

PLACE = {'name': 'Lorenzo de Zavala State Archives and Library',
 'at': [-97.73880212, 30.27273327],
 'angle': -17.85,
 'group': 'attraction',
 'order': 67,
 'view': [-3, 0.31, 7.78, 19.023, 48, 142.85],
 'detail': 67,
 'replace': [[-2.12, 0.74, 3, 3]],
 'anchor': [-2, 1, 23]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def storefront(m, wall, s, z, w, h, count, trim, pane, *, entry=(), out=.075):
    """Transomed front with recessed double doors in selected bays."""
    bay=w/count
    for i in range(count):
        x=s-w/2+bay*(i+.5)
        sill=.08 if i in entry else .39
        wall.panel(x,z+sill,bay-.16,h-sill,pane,out)
        if i in entry or m.detail:
            wall.panel(x,z+sill,.099,h-sill,trim,out+.067)
            wall.panel(x,z+h*.77,bay-.093,.113,trim,out+.074)
        if i in entry and m.detail:
            for sign in (-1,1):
                wall.box(x+sign*.129,z+.95,.05,.09,.52,brass("cfb974"),out+.158)
    for j in range(count+1):
        wall.box(s-w/2+j*bay,z,.161,.19,h+.12,trim,out+.089)
    wall.box(s,z+h,w+.19,.32,.13,trim,out+.057)


def build(m):
    stone=ashlar("cbb49d")
    light=lit_stone("e7d3b8")
    rim="eee1cb"
    bronze=metal("69635a")
    dark=curtain("44616d")
    plan=rectangle(-2.36,0,27.33,81.42)
    m.box(-2.36,0,-3.42,27.33,81.42,5.34,stone,top=light)
    core=rectangle(-1.52,0,25.43,80.16)
    m.prism(core,1.92,12.65,stone)
    face=m.wall((-14.26,39.95),(-14.26,-39.95))
    # The entrance and reading room walls sit in shadow behind full-height fins.
    pitch=77.2/15
    for i in range(15):
        s=1.35+pitch*(i+.5)
        if i in (6,7,8):
            storefront(m,face,s,1.96,pitch-.48,10.48,4,bronze,dark,entry=(1,2))
            face.box(s,6.31,pitch-.39,.47,.46,light,.37)
            m.light(-15.21,39.95-s,4.06,4.92,"ffd39a")
        else:
            face.panel(s,2.33,pitch-.4,9.63,dark,.13)
            for z in (5.71,8.99):
                face.box(s,z,pitch-.34,.36,.56,"897d70",.19)
            if m.detail:
                for k in (-1,0,1):
                    face.box(s+1.09*k,2.33,.094,.16,9.66,bronze,.21)
    for j in range(16):
        u=1.35+j*pitch
        face.box(u,1.91,1.15,2.24,10.76,light,.91)
        face.box(u,1.91,1.46,2.42,.57,rim,1)
    for k,f in enumerate(m.walls(core)):
        if k==3:
            continue
        span=5.1 if k==1 else 6.13
        n=round(f.length/span)
        for j in range(n):
            u=f.length*(j+.5)/n
            if k!=1 and j in (1,2):
                continue
            f.box(u,2.49,span*.48,.24,9.53,"9e907c")
            for z in (2.63,5.95,9.27):
                f.panel(u,z,span*.39,2.63,dark,.18)
            for x in (-1,1):
                f.box(u+x*span*.27,1.92,.41,.62,10.72,light)
    m.box(13.41,25.37,-3,5.45,10.86,15.93,stone)
    m.box(13.41,25.37,12.93,5.47,10.87,2.11,light,top="a1a19c")
    m.prism(plan,12.65,15.06,light,cap="adaba3",bottom=True)
    for z,h,out in [(12.59,.34,.23),(13.07,.14,.18),(14.76,.29,.32),(15.04,.34,.11)]:
        fascia(m,plan,z,h,rim,out)
    mechanical(m,-.6,.1,15.06,10.51,39.02,3.92,"d4c7b8","efdfcc",vents=2)
    m.box(-1.1,-12,18.98,4.64,7.57,1.71,"9e9e92",top="707975")
    for i in range(8):
        m.box(-16.47-.39*i,0,-.91,.49,20.63+i*.47,2.78-i*.19,light,top=rim)
    for y in (-9.03,-3.13,3.13,9.03):
        m.wire((-16.19,y,2.88),(-19.51,y,1.39),.074,bronze)
        for i in range(4):
            m.box(-16.49-i*.91,y,1.81-i*.47,.093,.087,1,bronze)
    for sign in (-1,1):
        x,y=-22.16,sign*17.45
        flag(m,x,y,-.46,14.93,.93,sign<0)
        m.light(-17.69,sign*27,2.16,7.3,"ffd993")
        if m.detail:
            with m.drape():
                for i in range(10):
                    shrub(m,-17.56,sign*(14.17+i*2.38),.24,1.02,"658459")
                bench(m,-19.38,sign*29,.17,3.21,pi/2)
