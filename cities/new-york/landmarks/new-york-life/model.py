"""The gold-tiled pyramidal lantern and limestone setbacks on Madison Avenue."""
from art import brass, masonry, rectangle, circle, glass, window, warm, washed, metal, glow, along
from math import pi

PLACE=dict(name="New York Life Building",at=[-73.9855837,40.7427544],angle=-29.15,
           group="tower",view=[0,0,95,16.96,55,-115],order=35,replace=[[0,0,81,38]],detail=85)
STONE="e0cbb0"
TRIM="f1e0c4"
SHADOW="b39e85"
W=glass("566570")
GOLD=brass("ffc456")


def block(m,x,y,w,d,z,h,levels):
    p=rectangle(x,y,w,d)
    m.prism(p,z,h,STONE if m.detail else masonry(STONE),cap="c9b7a0")
    m.box(x,y,h-.92,w+.66,d+.66,.97,TRIM,top="cab8a4")
    if not m.detail:return
    for j,wall in enumerate(m.walls(p)):
        n=max(2,round(wall.length/3.08))
        step=(wall.length-1.94)/n
        dy=(h-z-2)/levels
        for i in range(n):
            u=.97+step*(i+.5)
            for row in range(levels):
                v=z+.97+dy*row
                tint=window("707f89") if (7*i+3*j*row+row*11)%17<5 else W
                if row==levels-1:
                    wall.arch(u,v,step*.64,dy*.79,tint,.07,6)
                else:wall.panel(u,v,step*.61,dy*.63,tint,.07)
            if i%2==0:
                wall.box(u-step*.5,z,.52,.67,h-z-.35,TRIM,.11)
                if z>60:wall.box(u-step*.5,h-1.15,.71,.92,2.01,TRIM,.13)
        wall.panel(wall.length/2,h-1.26,wall.length,.38,SHADOW,.14)
        wall.panel(wall.length/2,h-dy-1.56,wall.length,.32,TRIM,.16)
        if z==0 and j%2:
            for i in (-1,0,1):
                u=wall.length*.5+i*8.5
                wall.arch(u,.2,7.75,16.18,"ecd4ae",.6)
                wall.arch(u,.29,6.04,15,warm("584641"),.71)
                wall.panel(u,.3,6.23,3.87,"77644a",.78)


def build(m):
    block(m,0,0,125.72,59.88,0,22.14,5)
    block(m,0,0,110.8,46.17,22.11,60.26,9)
    block(m,0,0,71.32,21.67,60.27,103.17,10)
    block(m,0,0,31.22,31.36,60.23,140.66,19)
    for x in (-13.7,13.7):
        for y in (-13.7,13.7):
            m.box(x,y,130,4.71,4.72,11.49,TRIM)
            m.column(x,y,141.48,3.34,4.42,GOLD,4,.34,phase=pi/4)
    lower=circle(0,0,13.46,8,pi/8)
    top=circle(0,0,4.37,8,pi/8)
    m.prism(lower,140.39,166.57,GOLD,roof=top)
    for a,b in zip(lower,top):
        m.beam((*a,140.42),(*b,166.57),.24,metal("fff0ad"),5)
    m.column(0,0,166,4.32,6.1,warm("917340"),8,phase=pi/8)
    m.column(0,0,171,3.02,3.82,warm("886841"),8,phase=pi/8)
    for x,y in circle(0,0,4.18,8,pi/8):m.column(x,y,166,.49,6.17,GOLD,6,.24)
    m.column(0,0,174.77,2.86,6.09,GOLD,8,.09)
    m.light(0,0,178.9,11.34,"ffce75",True)
    for x,y in circle(0,0,13.6,4):
        m.light(x,y,146.12,22.7,"ffc25f")
