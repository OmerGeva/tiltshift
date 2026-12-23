"""Bullock Texas State History Museum · Austin, Texas."""
from math import cos, pi, sin, tau
from art import ashlar, brass, lit_stone, metal, rectangle, standing_seam, window
from architecture import mechanical

PLACE = {'name': 'Bullock Texas State History Museum',
 'at': [-97.73910539, 30.28034126],
 'angle': -11.46,
 'group': 'building',
 'order': 11,
 'view': [2, 0, 14, 18.424, 55, -99.54],
 'detail': 67,
 'replace': [[-0.74, -3.96, 3, 3]],
 'anchor': [24.7, 0, 34]}


def build(m):
    granite=ashlar("c78971")
    stone=lit_stone("e9c6ac")
    dark=brass("75543d")
    windowband=window("324957")
    copper=standing_seam("718e87")
    rim=metal("546860")
    roof="b9b4ac"
    # Long rear walls surround halls of different heights.
    spans=[(-31,1,24,58,17.8,[0,2,3]),(-26,-34,18,20,17.5,[0,3]),
           (-9,4,64,24.8,23.24,[3]),(9.8,27.18,37.1,33.6,23.4,[1,2,3]),
           (11.86,-26.87,58.1,24.26,23.12,[0,1,3]),(0,-13.55,34.4,15.4,23.16,[3])]
    for x,y,w,d,h,sides in spans:
        plan=rectangle(x,y,w,d)
        m.prism(plan,-4,h,granite,roof)
        for i,wall in enumerate(m.walls(plan)):
            if i not in sides:
                continue
            n=max(2,round(wall.length/6.85))
            size=wall.length/n
            for z in (1.98,7.65,13.4,h-1.18):
                wall.box(wall.length/2,z,wall.length+.72,.61,.52,stone,.25)
            if i==1 or i==2:
                for j in range(n):
                    a=(j+.5)*size
                    wall.panel(a,3.2,3.7,9.84,windowband,.11)
                    if m.detail:
                        wall.panel(a,3.2,.26,9.84,dark,.18)
                        wall.box(j*size+.32,1,.85,.8,h-1.7,granite,.45)
                    if h>20:
                        wall.arch(a,14.22,3.41,6.44,windowband,.11,6)
            elif m.detail:
                wall.row(n,h-4.17,2.16,size*.51,windowband,.54,.089)
    m.box(32,-22.2,-3,16.2,13.3,19.76,granite,bottom=False,top=roof)
    m.box(26,21.7,-4,11.6,25.5,21.31,granite,bottom=False,top=roof)
    for x,y in [(-24.7,4.15),(2,31),(-4,-27.7)]:
        mechanical(m,x,y,23.47,12.1,7.2,1.63,rim)
    # Drum surrounds the window wall. The semicircular steps face east.
    x,y=24.6,-.53
    n=36 if m.detail else 18
    for r,z,h,c in [(14.86,-3,5.32,granite),(14.24,2.32,18.02,windowband),
                    (15.5,20.34,.96,stone),(14.94,21.3,1.51,granite),
                    (15.68,22.81,.61,stone),(12.93,23.42,2.44,rim)]:
        m.column(x,y,z,r,h,c,n,cap=roof)
    for j in range(18):
        a=tau*(j+.5)/18
        dx,dy=cos(a),sin(a)
        m.box(x+14.76*dx,y+14.76*dy,1.84,1.1,1.42,18.5,granite,a,bottom=False)
        if m.detail:
            m.box(x+14.76*dx,y+14.76*dy,19.4,1.52,2.2,.88,stone,a)
            m.box(x+14.76*dx,y+14.76*dy,7.2,1.52,1.86,.67,stone,a)
    for z in (8.63,14.89,18.62):
        m.column(x,y,z,14.61,.43,dark,n,cap=False)
    m.dome(x,y,25.86,12.32,7.1,copper,n,7 if m.detail else 4)
    if m.detail:
        for i in range(18):
            a=tau*i/18
            def point(j):
                t=pi*j/14
                return (x+12.41*cos(t)*cos(a),y+12.41*cos(t)*sin(a),25.86+7.22*sin(t))
            for j in range(7):
                m.wire(point(j),point(j+1),.147,rim)
    m.column(x,y,32.95,1.42,.79,brass("aa936a"),10,.48)
    for j in range(6):
        m.box(44-j*.84,y,-3.8,1.09,16+j*.27,4.08+j*.32,"d2b192",bottom=False)
    for k in range(-3,4):
        a=k*pi/7
        m.light(x+16*cos(a),y+16*sin(a),5,10,"ffc586")
