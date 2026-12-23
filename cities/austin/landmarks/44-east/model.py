"""44 East Avenue · Austin, Texas."""
from math import cos, sin
from art import ashlar, curtain, glass, lit_stone, metal, mirror, pavers, rectangle, turf, water
from architecture import arcade, facade

PLACE = {'name': '44 East Avenue',
 'at': [-97.73905433, 30.25593206],
 'angle': -17.16,
 'group': 'building',
 'order': 87,
 'view': [0, 0.8, 74.03, 17.484, 52, -10.84],
 'detail': 67,
 'replace': [[-0.66, 0.4, 3, 3]],
 'anchor': [-1, 3, 174.7]}


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


def balconies(m,wall,s,z,top,width,n,deck,rail,deep=1.82):
    """A repeated stack of projected residential slab edges and glazed rails."""
    rise=(top-z)/n
    for j in range(n):
        low=z+j*rise
        if m.detail:
            wall.box(s,low,width,deep,.24,deck,deep/2-.02)
            wall.panel(s,low+.24,width-.14,1.08,rail,deep-.12)
            wall.panel(s,low+1.24,width,.13,deck,deep-.045)
        elif not j%2:
            wall.panel(s,low,width,.42,deck,deep-.17)


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


def build(m):
    dark=metal("383e4b")
    cool=metal("9eaeb3")
    pale=lit_stone("ede7d7")
    stone=ashlar("c4bba1")
    tinted=curtain("50788b")
    rail=glass("6893a4")
    base=[(-17.21,-32.76),(13.23,-32.76),(13.23,-16.66),(16.71,-15.87),
          (17.19,28.04),(13.58,28.04),(13.58,32.83),(-17.21,32.83)]
    with m.drape():
        m.cap(rectangle(16.55,-24.41,10.28,19.36),.13,pavers("d3c9b6"))
        m.cap(rectangle(19.66,-21.25,2.46,6.37),.19,water("538c8c"))
        m.tree(17.9,-30.49,.22,9.14,"oak")
    arcade(m,base,6.04,stone,curtain("3f525d"),bay=6.37,margin=.15)
    canopy(m,m.walls(base)[1],7.55,4.32,12.4,3.19,dark,"88745d",posts=False)
    facade(m,base,6.04,34.81,glass("455c69"),cool,bay=2.26,pier=.38,floors=9,
           belt=.68,rail=dark,crown=pale,cap=pavers("cdbfa5"))
    for j,f in enumerate(m.walls(base)):
        if j not in (0,3,7):
            continue
        count=round(f.length/4.76)
        for k in range(count):
            f.box((k+.5)*f.length/count,6.26,.53,.91,28.68,dark,.46)
    # Southern pool terrace and small gravel garden at the other end.
    m.column(-4.83,-22.37,34.81,7.57,.41,stone,36,cap="faf4dd")
    m.column(-4.83,-22.37,35.22,6.858,.073,water("51bec2"),36 if m.detail else 20)
    terrace(m,10.63,-23.15,34.81,3.94,14.61,3)
    terrace(m,-15.34,-21.1,34.81,2.62,17.82,4)
    terrace(m,.51,29.63,34.81,21.41,4.67,4)
    if m.detail:
        for j in range(7):
            a=-1.66+j*.43
            x,y=-4.83+9.09*cos(a),-22.37+9.09*sin(a)
            m.box(x,y,34.85,2.22,1.13,.38,"f6e6ca",a)
        m.light(-4.83,-22.37,37.67,9.12,"69ebed")
    first=[(-13.51,-10.37),(-8.87,-10.37),(-8.87,-12.41),(7.58,-12.41),
           (7.58,-10.37),(12.04,-10.37),(12.04,21.9),(5.41,21.9),
           (5.41,23.91),(-7.44,23.91),(-7.44,21.9),(-13.51,21.9)]
    # Dark uprights continue past an inset double-height lounge on 37.
    for z,top,floors in ((34.81,121.18,26),(127.82,167.68,12)):
        facade(m,first,z,top,tinted,cool,bay=2.76,pier=.15,floors=floors,belt=.43,
               rail=dark,crown=pale,cap="a6afb1")
        for k,w in enumerate(m.walls(first)):
            if k in (5,11):
                for q in (.154,.81):
                    balconies(m,w,q*w.length,z,top,8.46,floors,pale,rail,2.08)
                w.panel(.49*w.length,z,w.length*.31,top-z,mirror("456f88"),.12)
                for q in (.315,.385,.578,.648):
                    w.box(q*w.length,z,.39,.71,top-z,dark,.32)
            if k in (2,8):
                for side in (-1,1):
                    width=w.length*.41
                    balconies(m,w,w.length*(.5+.283*side),z,top,width,floors,pale,rail,1.65)
                w.box(w.length*.5,z,1.13,.69,top-z,dark,.27)
    facade(m,rectangle(-.69,6.42,22.84,29.26),121.18,127.82,glass("384c5a"),cool,bay=3.8,pier=.21,cap=False)
    terrace(m,-.77,-10.41,121.18,13.61,2.47,3)
    for x in (-13.11,11.63):
        for y in (-9.94,4.26,21.4):
            m.column(x,y,121.18,.31,6.64,pale,7)
    m.light(-.69,-10.45,124.46,12.33,"ffcc8d")
    head=rectangle(-.48,5.37,20.87,26.39)
    facade(m,head,167.68,174.7,glass("445f6e"),dark,bay=2.4,pier=.24,
           floors=2,belt=.28,crown=pale,cap="939b9c")
    if m.detail:
        for x in (-5.67,4.67):
            for y in (1.73,10.39):
                m.column(x,y,174.7,2.41,.16,dark,11)
