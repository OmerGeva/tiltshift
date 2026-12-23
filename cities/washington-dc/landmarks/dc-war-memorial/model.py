"""The open marble bandstand among the trees."""
from math import pi
from art import circle, washed, ashlar, metal
from architecture import pillar

PLACE = dict(
    name='District of Columbia War Memorial',
    at=[-77.04349908, 38.88760222],
    angle=1,
    group='monument',
    order=14,
    detail=62,
    replace=[[-0.0, -0.0, 4, 4]],
    clear=[[0, 0, 17, 17]],
    view=[0.0, 0.0, 5.95, 20.69, 55, -43],
)


marble = washed("f6f1e3")
trim = "e2ddd1"


def build(m):
    n = 48 if m.detail else 24
    m.column(0,0,-1.7,7.29,1.92,ashlar("bcbaaf"),n)
    for j in range(5):
        m.column(0,0,.22+.19*j,7.2-.155*j,.19,trim,n)
    for x,y in circle(0,0,5.55,12,pi/12):
        pillar(m,x,y,1.17,6.71,.38,marble,trim,n=12)
        if m.detail:
            m.column(x,y,1.176,.55,.15,marble,12)
            m.column(x,y,7.24,.36,.12,trim,12)
    m.column(0,0,7.88,6.27,.36,trim,n)
    m.column(0,0,8.24,6.12,1.34,marble,n)
    m.column(0,0,9.58,6.56,.42,trim,n)
    m.column(0,0,10,5.85,.59,marble,n)
    m.dome(0,0,10.59,5.83,3.57,"d8d8d1",n,10 if m.detail else 5)
    if m.detail:
        for r,z in [(6.16,8.61),(6.16,9.26),(6.61,9.91),(5.95,10.5)]:
            m.edge(circle(0,0,r,n),z,.057,trim,5)
        for x,y in circle(0,0,7.04,4,pi/4):
            m.column(x,y,.25,.25,.69,metal("747a77"),8)
            m.light(x,y,.94,3.1,"ffce8f",True)
    m.light(0,0,3.25,7,"ffe2af")
