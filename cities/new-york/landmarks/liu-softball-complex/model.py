"""A rooftop diamond and sideline seating above the LIU podium."""
from math import cos, pi, sin
from art import circle, glass, metal, rectangle, turf, washed
from architecture import arcade

PLACE = dict(name="LIU Softball Complex", at=[-73.97953817, 40.69134678], angle=6.445,
             group="park", order=187, detail=84, view=[8.0, -1.0, 5.4, 18.24, 30.0, -102],
             anchor=[7, 17, 5.4], replace=[[7.14, -2.31, 9, 9]])

SITE = [(-19.5, 55.2), (-43.0, 59.0), (-43.6, 40.5), (-30.2, 40.0), (-25.0, 23.8), (-20.7, 23.7),
        (-20.1, -17.4), (-22.7, -19.3), (-22.7, -26.2), (-39.1, -26.4), (-39.0, -36.2), (-22.7,
        -36.0), (-22.5, -58.8), (43.6, -59.0), (43.6, 44.8), (23.2, 46.9), (23.4, 48.1), (-9.8,
        53.6), (-10.2, 51.6), (-19.8, 53.2)]


def build(m):
    z = 5.4
    metalwork, chalk = metal("657785"), "f7efe2"
    arcade(m, SITE, z, "a69989", glass("435968"), bay=5, sides=(12,13,14))
    pitch = [(-19,-55),(41,-55),(41,42),(-19,51)]
    m.prism(pitch, z, z+.19, "557767", turf("509866"))
    for j in range(5):
        m.cap(rectangle(11,-50+j*19,59.8,9.5), z+.24, turf("559f71"))
    # Infield and paths remain legible at the neighborhood scale.
    x, y = -10, 37
    dirt = [(x-4,y+4),(x-4,y-23)]
    dirt += [(x+9+17*cos(a*pi/24),y-9+17*sin(a*pi/24)) for a in range(-17,7)]
    dirt += [(x+22,y+4)]
    m.cap(dirt, z+.31, "995d4c")
    for a,b in (((x,y),(40,y)),((x,y),(x,-54))):
        m.beam((*a,z+.38),(*b,z+.38),.11,chalk,5)
    m.edge(circle(-.85,27.85,2.45,20), z+.39, .1, chalk)
    for u in (x,x+18.3):
        for v in (y,y-18.3):
            m.box(u,v,z+.33,.72,.72,.09,chalk)
    backs = [(-18,20),(-18,41),(-14,45),(7,45)]
    for p,q in zip(backs,backs[1:]):
        w = m.wall(p,q)
        w.panel(w.length/2, z+.26, w.length, 1.25, "355449")
        for a in (p,q):
            m.beam((*a,z+.19), (*a,z+6), .13, metalwork)
        m.beam((*p,z+6), (*q,z+6), .09, metalwork)
    for j in range(4):
        m.box(22,39.2+j*.86,z+.2,23,.86,.66+j*.48,"557284",top="afb9bb")
    for u,v in ((41,-42),(41,14),(-19,-44),(-19,11)):
        m.column(u,v,z,.23,16,metalwork,7,upper=.14)
        m.box(u,v,z+15.4,.43,3,1.45,metalwork)
        if m.detail:
            for i in range(-2,3):
                m.box(u+(.25 if u<0 else -.25),v+i*.57,z+15.53,.12,.4,1.14,washed("dae8e6"))
    for u in (15,23):
        m.column(u,-56,z,.15,6,metalwork,6)
    m.box(19,-56,z+2.3,10,.4,4.5,"314451")
