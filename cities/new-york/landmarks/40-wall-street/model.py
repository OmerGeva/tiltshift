"""A slender limestone shaft below a fluted pyramidal copper roof."""
from math import cos, pi, sin
from art import ashlar, glass, masonry, metal, rectangle, standing_seam, warm, washed
from architecture import arcade, facade, fins, outline

PLACE = dict(name="40 Wall Street", at=[-74.00979705, 40.70703107], angle=-38.118,
             group="tower", order=108, detail=84, view=[13, 1, 161, 16.9, 57.0, 135],
             anchor=[13, 1, 282.6], replace=[[4.86, 2.8, 9, 9]])

SITE = [(28.6, 29.7), (-34.7, 29.7), (-34.0, 7.8), (-12.8, 8.7), (-9.6, -29.1), (34.7, -29.7)]


X,Y = 13,1
TRIM = ashlar("e5cdad")
LIGHT = washed("f1dab8")


def build(m):
    arcade(m,SITE,11,TRIM,warm("5c5550"),bay=4.9)
    facade(m,SITE,11,49.7,masonry("c4af98"),TRIM,bay=3.45,pier=.53,
           floors=10,crown=LIGHT)
    bar = [(-33.6,9),(-9,9),(-8,-26),(33.7,-26),(29,26.4),(-33.6,26.4)]
    facade(m,bar,49.7,72.4,masonry("bc9f80"),TRIM,bay=3.3,crown=TRIM)
    for plan,z,top in [
            ([(-33,10),(-7,10),(-6,-23.5),(33,-23.5),(29.4,20),(-33,20)],72.4,97),
            (rectangle(13,-2.3,37.8,34),97,121),
            (rectangle(13,-1,37,32),121,129.3),
            (rectangle(X,Y,28.1,27.4),129.3,205.7),
            (rectangle(X,Y,26.1,24.7),205.7,216.4),
            (rectangle(X,Y,24.1,23),216.4,222.5)]:
        facade(m,plan,z,top,masonry("cbbca5"),TRIM,bay=2.83,pier=.41,
               floors=round((top-z)/3.68),belt=.18,crown=LIGHT)
    lower = outline(rectangle(X,Y,23.3,22),1.8)
    upper = outline(rectangle(X,Y,6.4,6),1)
    copper = standing_seam("579587")
    m.prism(lower,222.5,251.45,copper,roof=upper)
    fins(m,lower,upper,222.5,251.45,metal("89b4a1"),.21,spacing=2.85)
    for j in range(4):
        a = j*pi/2
        x,y = X+10*cos(a),Y+10*sin(a)
        m.box(x,y,222.5,2.3,4,5.1,TRIM,a,bottom=False)
        m.box(x+1.1*cos(a),y+1.1*sin(a),222.7,.18,2.53,3.53,glass("52635d"),a)
        m.column(x,y,227.6,2.35,3.82,copper,4,.13,phase=pi/4)
    for z,h,r,q,paint in [(251.45,6.1,3.33,2.8,TRIM),(257.55,4.5,2.83,1.9,copper),
                           (262.05,4.3,1.9,1.44,LIGHT),(266.35,4.1,1.53,.68,copper),
                           (270.45,12.15,.42,.15,metal("a1a8a1"))]:
        m.column(X,Y,z,r,h,paint,8,q)
    m.light(X,Y,264,6,"ffd8a4",True)
