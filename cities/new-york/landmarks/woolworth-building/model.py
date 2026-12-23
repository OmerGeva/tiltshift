"""Cream terra cotta over a deep light court, with four pinnacles and a copper fleche."""
from math import cos, pi, sin
from art import ashlar, brass, glass, masonry, metal, rectangle, standing_seam, warm, washed
from architecture import arcade, facade, fins, outline

PLACE = dict(name="Woolworth Building", at=[-74.00833827, 40.71246191], angle=-31.063,
             group="tower", order=106, detail=84, view=[17, -0.6, 146, 17.0, 55.0, -45],
             anchor=[17, -0.6, 241.4], replace=[[2.29, -0.02, 9, 9]])

SITE = [(-29.3, -22.0), (29.4, -22.0), (29.3, 22.0), (-29.4, 22.0), (-29.3, 6.0), (-0.5, 6.0),
        (-0.5, -5.8), (-29.3, -5.8)]


STONE = ashlar("efe2c6")
IVORY = washed("f3dcae")
SKIN = masonry("ddc8a5")
COPPER = standing_seam("548c80")
X,Y = 17.1,-.6


def pinnacle(m,x,y,z,h,r):
    m.prism(outline(rectangle(x,y,2*r,2*r),r*.42),z,z+h*.59,STONE)
    m.column(x,y,z+h*.59,r,h*.41,IVORY,8,.13)
    if m.detail:
        for a,b in rectangle(x,y,1.68*r,1.68*r):
            m.column(a,b,z+h*.37,r*.21,h*.42,STONE,5,.08)


def build(m):
    arcade(m,SITE,13.4,STONE,warm("645042"),bay=5.5,arch=True)
    facade(m,SITE,13.4,123.4,SKIN,STONE,bay=3.05,pier=.5,
           floors=28,belt=.2,crown=IVORY)
    for side in (-1,1):
        m.box(-10.5,side*13.9,123.4,28,8.4,3.4,"bca882",top="bcb9ae",bottom=False)
        for x in (-27.7,1.3,14.2,27.6):
            pinnacle(m,x,side*20.25,120.1,13.9,1.35)
    for ring,z,top in [(rectangle(X,Y,25.1,27.8),123.4,176.6),
                       (rectangle(X,Y,21.9,23.6),176.6,197.7)]:
        facade(m,ring,z,top,SKIN,STONE,bay=2.74,pier=.53,crown=IVORY)
        for w in m.walls(ring):
            w.row(3,top-9,6.1,w.length*.19,glass("665c55"),2.1,.21)
            if m.detail:
                for j in range(3):
                    u = 2.1+(w.length-4.2)*(j+.5)/3
                    w.arch(u,top-9.1,w.length*.19,8.1,glass("685c54"),.27)
                    w.panel(u,top-9.1,.23,8,STONE,.32)
    for x,y in rectangle(X,Y,20.9,22.3):
        pinnacle(m,x,y,172,42.5,1.87)
    skirt = outline(rectangle(X,Y,19.5,19.5),2.4)
    peak = outline(rectangle(X,Y,5.2,5.2),1.15)
    m.prism(skirt,197.7,229.3,COPPER,roof=peak)
    fins(m,skirt,peak,197.7,229.3,metal("83b19a"),.21,3.5)
    for z,r in [(198,9.25),(209,6.96),(217.5,4.77)]:
        for j in range(4):
            a = j*pi/2
            x,y = X+r*cos(a),Y+r*sin(a)
            m.box(x,y,z,2,3.9,4.36,COPPER,a,bottom=False)
            m.box(x+.97*cos(a),y+.97*sin(a),z+.2,.17,2.71,3.4,glass("2c5550"),a)
            m.column(x,y,z+4.36,2.21,3.13,COPPER,4,.09,phase=pi/4)
    m.column(X,Y,229.3,2.69,5.2,IVORY,8,2.2)
    m.column(X,Y,234.5,2.32,5.2,COPPER,8,.32)
    m.column(X,Y,239.7,.26,1.7,brass("d4a056"),6,.1)
    m.light(X,Y,234,7,"ffd28b")
