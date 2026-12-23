"""Brick warehouse block topped by the glass galley."""
from math import sin, pi
from art import warm, curtain, metal, glass, brick, brass
from architecture import bays, facade, mechanical
from details import shrub

PLACE = dict(
    name='Museum of the Bible',
    at=[-77.01629961, 38.88478808],
    angle=0,
    group='museum',
    order=35,
    detail=62,
    replace=[[7.57, -12.46, 4, 4]],
    view=[-46, -3, 17, 18.22, 55, 49],
)


red = brick("a05037")
stone = "d1b69a"
black = metal("454444")
pane = [warm("516068"),"435460","34484e",warm("515d65"),"3e4a53"]


def build(m):
    # The darker, connected office section shares a continuous surveyed roof.
    east = [(-12,-34.3),(77,-66.71),(77,-52.6),(80.4,-52.6),(80.4,2.84),
            (76.5,2.84),(76.5,18),(-12,18)]
    facade(m,east,-3,31.77,curtain("69686d"),"b0967d",floors=8,bay=2.93,
           pier=.44,belt=.9,cap="aba69c")
    for x,y in [(12,-9),(52,-26)]:
        mechanical(m,x,y,31.77,30,17,3.14,"9e988a",vents=3)
    west = [(-92,-7.4),(-12,-34.3),(-12,18),(-92,18)]
    bays(m,west,1.33,25.82,red,stone,pane,floors=6,bay=4.1,width=.65,
         arch=True,piers=True,cornice=.51,sides=[0,2,3],cap="a29381")
    crown = [(-88,-5),(-15,-30),(-15,14),(-88,14)]
    facade(m,crown,25.82,34.36,curtain("5b717a"),black,bay=2.91,pier=.16,
           floors=2,belt=.24,cap="a89d8b")
    # A ship-like glass roof spanning the long central hall.
    n = 32 if m.detail else 12
    def pt(i,j):
        u = i/n
        return -96.6+76.2*u,5.1+j*3.51,35.15+7.83*sin(pi*u)+2.37*(1-u)**9+.84*(1-abs(j))
    for i in range(n):
        for j in (-1,0):
            m.quad(pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),glass("94b8c1"))
            if m.detail:
                m.wire(pt(i,j),pt(i,j+1),.13,stone)
        for j in (-1,1):
            a,b = pt(i,j),pt(i+1,j)
            m.quad((*a[:2],34.25),(*b[:2],34.25),b,a,glass("72949d"))
            m.wire(a,b,.19,black)
    for i in (0,n):
        a,c = pt(i,-1),pt(i,1)
        m.quad((*a[:2],34.25),(*c[:2],34.25),c,a,glass("638695"))
        m.tri(a,c,pt(i,0),glass("7f9daa"))
    # Bronze-colored entry frames without inscriptions or surface art.
    m.box(-93.47,5.15,-1,3.2,17.14,35.25,glass("4c6874"))
    for y in (-.63,10.94):
        m.box(-95.33,y,.43,1.25,4.82,12.69,brass("a76a38"))
        m.light(-97.18,y,5.68,9,"ffc586")
    for j in range(7):
        x = -72+j*7.42
        y = -4.9-1.51*j
        m.box(x,y,34.36,6.62,6.48,.74,"baac93",top="6b934e")
        if m.detail:
            shrub(m,x,y,35.1,1.52)
