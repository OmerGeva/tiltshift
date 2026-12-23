"""A sweeping colonnade, open central passage and stacked civic lanterns."""
from math import cos, pi, sin
from art import ashlar, brass, circle, glass, masonry, rectangle, washed
from architecture import arcade, facade

PLACE = dict(name="David N. Dinkins Manhattan Municipal Building", at=[-74.00364, 40.71296392], angle=-35.414,
             group="landmark", order=111, detail=84, view=[2.4, 0, 83, 17.16, 55.0, 102],
             anchor=[2.4, 0, 176.8], replace=[[0.19, 0.65, 9, 9]])

SITE = [(27.1, 8.8), (25.9, 29.2), (24.2, 29.2), (0.0, 59.3), (-27.1, 59.3), (-27.1, 32.7), (-16.7,
        32.7), (-10.7, 24.2), (-10.7, -24.1), (-16.7, -32.5), (-27.1, -32.5), (-27.1, -59.3),
        (-0.4, -59.3), (24.1, -24.1), (25.7, -24.1)]


STONE = ashlar("e2ddce")
EDGE = washed("f7e6c0")
BRONZE = brass("d9a44b")


def passage(m):
    # Split the street level around the road and spring an arch across it.
    for s in (-1,1):
        wing = [(-10.7,7),(25.7,7),(25.7,25),(0,59.1),(-26.9,59.1),
                (-26.9,32.8),(-16.7,32.8),(-10.7,24)]
        shape = [(x,y*s) for x,y in wing[::s]]
        arcade(m,shape,20,STONE,glass("716b5e"),bay=5.8,arch=True)
        for x,y in [(-27,35+5.4*j) for j in range(5)]+[(-11.9,10+5.3*j) for j in range(4)]:
            m.column(x,s*y,0,1.41,1.2,STONE)
            m.column(x,s*y,1.2,1.12,16,STONE,10,.86)
            m.column(x,s*y,17.2,1.32,1.45,EDGE,10)
    arc = [(7*cos(j*pi/16),10+7*sin(j*pi/16)) for j in range(17)]
    for (a,b),(c,d) in zip(arc,arc[1:]):
        m.quad((-10.7,a,b),(-10.7,c,d),(25.7,c,d),(25.7,a,b),"a39484")
        for x in (-10.7,25.7):
            m.quad((x,a,b),(x,a,20),(x,c,20),(x,c,d),STONE)
    m.rail([(-10.82,y,z) for y,z in arc],.45,EDGE,6)
    m.edge(SITE,19.6,.78,EDGE,5)


def build(m):
    passage(m)
    facade(m,SITE,20,104,masonry("dad4c3"),STONE,bay=3.16,pier=.63,
           floors=22,belt=.31,crown=EDGE)
    for s in (-1,1):
        m.box(-14,s*46.1,104,23,22,7.6,STONE,top="c7c6bd",bottom=False)
        m.box(-14,s*46.1,111.6,16,18,1.5,"acaa9f",bottom=False)
    for z in (27.4,87,101.6):
        for w in m.walls(SITE):
            w.box(w.length/2,z,w.length+.41,1.18,1.17,STONE,.39)
    for z,h,side in [(104,11,27),(115,13,24.8),(128,3,22.4)]:
        facade(m,rectangle(2.4,0,side,side),z,z+h,masonry("d1c3ab"),STONE,
               bay=3.74,pier=.72,crown=EDGE)
    for x,y in rectangle(2.4,0,18.2,18.2):
        m.column(x,y,131,2.1,8.2,STONE,10,1.74)
        m.dome(x,y,139.2,1.74,2.71,EDGE,10,4)
    for z,top,r,n in [(131,141,8.5,16),(141,146,6.18,14),(146,158,5.21,12),
                      (158,161.4,4.7,10),(161.4,168.6,2.7,8)]:
        m.column(2.4,0,z,r*.84,top-z,glass("716f66"),n)
        for x,y in circle(2.4,0,r,n):
            m.column(x,y,z,r*.091,top-z,STONE,7)
        m.column(2.4,0,top-.89,r*1.13,.91,EDGE,n)
    m.column(2.4,0,168.6,1.62,3.2,BRONZE,10,1.05)
    m.ellipsoid(2.4,0,172.3,1.53,1.53,1.62,BRONZE)
    m.column(2.4,0,173.5,.83,3.3,BRONZE,8,.08)
    m.light(2.4,0,173,7,"ffba58",True)
