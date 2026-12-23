"""Hirshhorn’s lifted concrete ring and courtyard fountain."""
from math import pi
from art import circle, washed, warm, curtain, water, ashlar
from details import jet

PLACE = dict(
    name='Hirshhorn Museum',
    at=[-77.02295096, 38.88818174],
    angle=1,
    group='museum',
    order=22,
    detail=62,
    replace=[[0.01, 0.28, 4, 4]],
    clear=[[0, 0, 67, 67]],
    view=[0.0, 0.08, 10.52, 18.666, 36, 147],
)


concrete = "c6bfae"
trim = "e0dbcd"


def build(m):
    n = 72 if m.detail else 36
    # A real opening through the drum, glazed on the courtyard side only.
    outer,inner = circle(0,0,35.1,n),circle(0,0,18.37,n)
    m.sides(outer,4.67,outer,23.8,concrete)
    m.cap(outer,23.8,"bbb9b3",[inner])
    m.cap(outer,4.67,"979084",[inner])
    for b,t,c in [(4.67,5.3,trim),(5.3,22.81,curtain("667e83")),(22.81,23.8,trim)]:
        m.sides(inner[::-1],b,inner[::-1],t,c)
    for x,y in circle(0,0,26.3,4,pi/4):
        m.column(x,y,-3.9,4.7,8.57,washed("cdc6b5"),12,6.71,False)
        m.light(x*.84,y*.84,2.5,9,"ffd9ac")
    for r,z,h in ((35.12,23.45,.55),(18.4,23.8,.52),(28.3,23.8,.39)):
        ring = circle(0,0,r,n)
        inside = circle(0,0,r-.36,n)
        m.sides(ring,z,ring,z+h,trim)
        m.sides(inside[::-1],z,inside[::-1],z+h,concrete)
        m.cap(ring,z+h,trim,[inside])
    for j,w in enumerate(m.walls(outer)):
        if n*.137 < j < n*.354:
            w.panel(w.length/2,16.2,w.length,4.6,warm("46616d"),.14)
            if m.detail:
                w.panel(0,16.2,.147,4.61,"443d38",.24)
        if m.detail:
            w.panel(0,4.78,.054,18.68,"a09781",.073)
            for z in (10.3,16.08,21.62):
                w.panel(w.length/2,z,w.length,.042,"b5ab99",.08)
    for i in range(4):
        for mirror in (-1,1):
            angle = i*pi/2
            x,y = circle(0,0,22,4)[i]
            a,b = circle(0,0,5.3*mirror,4,pi/2)[i]
            m.box(x+a,y+b,23.81,3.1,7.13,1.23,"a7a7a0",angle,top="c3bfb5")
    m.column(0,0,-2.71,15.4,3,ashlar("e0d6c1"),n)
    m.column(0,0,.29,10.07,.52,concrete,n)
    m.column(0,0,.81,9.59,.03,water("52a6b0"),n)
    for j,(x,y) in enumerate(circle(0,0,3.3,16 if m.detail else 6)):
        jet(m,x,y,.85,3.97+(j%2)*.74,width=.17,n=7 if m.detail else 3)
    jet(m,0,0,.86,8.3,width=.34)
    m.light(0,0,1.37,8.1,"93e5fc")
