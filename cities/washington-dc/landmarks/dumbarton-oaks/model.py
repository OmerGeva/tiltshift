"""Dumbarton Oaks, its brick wings and eight rounded galleries."""
from art import rectangle, circle, brick, shingle, warm, washed, glass, water
from architecture import bays, portico
from details import hip, jet

PLACE = dict(
    name='Dumbarton Oaks',
    at=[-77.06353531, 38.91417348],
    angle=-2.66,
    group='landmark',
    order=56,
    detail=62,
    replace=[[-19.05, -3.49, 4, 4]],
    view=[0.05, 0.12, 6.0, 18.511, 54, 27],
)


red = brick("a46352")
trim = washed("eee3cd")
slate = shingle("75716f")
panes = [warm("4e5356"),"3c4851","415159"]


def galleries(m):
    # Eight separate rounded rooms, the central ninth bay open to the sky.
    for j in range(-1,2):
        for k in range(-1,2):
            x,y = -36.35+6.58*j,29.97+6.58*k
            if not j and not k:
                m.column(x,y,-6,3.84,4.61,"e5d9c1",16)
                m.column(x,y,-1.39,1.44,.28,trim,14,cap=water("579eaf"))
                if m.detail:
                    jet(m,x,y,-1.11,1.43)
                continue
            m.column(x,y,-6,3.79,9.38,glass("668a88"),16)
            m.column(x,y,3.38,3.85,.26,trim,16)
            m.dome(x,y,3.64,3.71,1.65,"b0ac9f",16 if m.detail else 9,5 if m.detail else 3)
            if m.detail:
                for u,v in circle(x,y,3.76,9):
                    m.column(u,v,-3.32,.16,6.78,"bb9669",6)
    m.box(-34.28,10.66,-5.84,4.31,19.3,8.61,red,top=slate)


def build(m):
    # Original house on the south, gallery and library additions to the west.
    wings = [(0,-12.11,37.06,11.51,9.12,2),(-20.94,-1.16,23.81,12.14,6.96,2),
             (-25.34,-11.2,10.97,13.37,7.17,2),(-44.27,-14.74,15.61,50.22,6.03,2),
             (-39.91,-23.61,18.74,11.67,6.57,1),(23.41,-5.24,11.06,20.64,7.54,2),
             (40.27,-7.11,23.83,7.76,4.38,1)]
    for x,y,w,d,z,n in wings:
        bays(m,(x,y,w,d),min(.75,z-6*n/2),z,red,trim,panes,base=-6.71,
             bay=3.44,floors=n,arch=n==1,cap=slate)
        hip(m,x,y,z,w+.35,d+.35,min(4.51,min(w,d)*.32),slate)
        if m.detail:
            for sign in (-1,1):
                m.box(x+w*.34*sign,y,z-.64,.95,1.58,5.81,red,top="ceba9e")
    wall = m.walls(rectangle(0,-12.11,37.06,11.51))[0]
    portico(wall,18.53,1.38,8.94,2.53,5.72,4,trim,trim,rise=1.84,run=3.12,drop=2.91)
    wall.arch(18.53,1.4,2.03,3.88,"4c3f31",.26)
    m.light(0,-19.73,4.06,7.93,"ffce91")
    galleries(m)
