"""A rounded blue mirror at the bend in State Street facing the Battery."""
from math import cos, pi, sin
from art import curtain, glass, metal, warm, washed
from architecture import arcade, mechanical, ribbon

PLACE = dict(name="17 State Street", at=[-74.01398692, 40.70289999], angle=-2.198,
             group="tower", order=128, detail=84, view=[2, 2, 89.3, 17.38, 56.0, 75],
             anchor=[2, 2, 165.3], replace=[[1.99, 1.93, 9, 9]])


def build(m):
    steel = metal("bfd2da")
    wall = curtain("5289a4")
    n = 24 if m.detail else 9
    # A quarter circle is tangent to both street fronts.
    face = [(14.8-32.2*cos(i*pi/(2*n)),15-32.2*sin(i*pi/(2*n))) for i in range(n+1)]
    plan = face+[(18,-17.2),(18,17.8),(-17.4,17.8)]
    arcade(m,plan,7.8,steel,warm("547082"),bay=4.58,margin=.11)
    m.prism(plan,7.8,155,wall,"96aab2")
    for j,w in enumerate(m.walls(plan)):
        if m.detail:
            w.panel(.09,7.8,.18,147.2,steel,.08)
            if w.length>5:
                w.row(round(w.length/2.31),7.8,147.2,.12,steel,.15)
        if j in (n,n+3):
            w.panel(w.length/2,7.8,w.length,147.2,steel,.21)
        for z in (32.6,77.8,121.6):
            w.panel(w.length/2,z,w.length,.53,metal("78a0ab"),.17)
    if m.detail:
        ribbon(m,plan,plan,7.8,155,40,metal("85a5b7"),.2)
    m.sides(plan,155,plan,159.6,glass("9dbbce"))
    m.edge(plan,159.6,.38,washed("cbe6f7"),5)
    mechanical(m,3.7,1,155,16.7,15,9.9,"8c999f",vents=2)
