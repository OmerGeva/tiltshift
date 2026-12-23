"""The Capitol’s two chamber wings and ribbed iron dome."""
from math import cos, sin, tau
from art import circle, rectangle, washed, warm, metal, glass, ashlar
from architecture import bays, portico, steps
from details import flag, hip

PLACE = dict(
    name='United States Capitol',
    at=[-77.00906955, 38.88981588],
    angle=0,
    group='civic',
    order=1,
    detail=62,
    replace=[[1.3, 0.05, 4, 4]],
    clear=[[0, 0, 94, 57], [-1, -89, 88, 48], [-1, 89, 88, 48]],
    view=[1.0, 0.0, 28.0, 17.432, 49, 76],
)


marble = washed("f6f1e3")
cornice = washed("fff8ed")
iron = washed("f5f5eb")
zinc = metal("9ba9ac")
shade = ashlar("c7c0af")
panes = [warm("48576a"), "4a555e", warm("596270"), "34465a", "364a59"]


def rotunda(m):
    n = 36 if m.detail else 20
    for z, r, h, tint in [(24,18.3,3.6,marble), (27.6,19,1.3,cornice),
                          (28.9,15,13.2,marble), (42.1,18.1,2.4,iron),
                          (44.5,18.6,.7,cornice), (45.2,15.7,6.8,marble),
                          (52,16.5,1.1,iron)]:
        m.column(0,0,z,r,h,tint,n)
    # Thirty-six flutes taper from the drum to the open lantern.
    profile = [(15.7,53.1),(15.4,56),(14.4,59.6),(12.7,63),(10.2,66),
               (7,68.3),(3.7,69.5)]
    m.lathe(0,0,profile,iron,n)
    for j in range(36 if m.detail else 18):
        a = tau*j/(36 if m.detail else 18)
        u, v = cos(a), sin(a)
        m.column(16.85*u,16.85*v,28.9,.64,13.2,cornice,7 if m.detail else 4,.52,False)
        if m.detail:
            m.box(16.85*u,16.85*v,41.4,1.7,1.7,.7,iron,a)
            m.column(16.85*u,16.85*v,28.91,.91,.83,cornice,7)
            for (r,z),(r1,z1) in zip(profile,profile[1:]):
                m.wire((r*u,r*v,z),(r1*u,r1*v,z1),.20,washed("c2cbd1"))
    if m.detail:
        for r,z,h in ((15,31,7.6),(15.7,46.4,4.4),(15.61,53.6,2.1)):
            for i,w in enumerate(m.walls(circle(0,0,r,n))):
                w.arch(w.length/2,z,1.32,h,panes[i%5],.11,4)
        m.edge(circle(0,0,17.8,36),45.92,.16,cornice)
    for r,z,h,col in [(3.9,69.5,1.25,cornice),(2.45,70.75,5.2,"53626a"),
                      (3.7,75.95,.95,iron),(2.9,76.9,2.1,iron),(1.83,79.,2.9,marble)]:
        m.column(0,0,z,r,h,col,14)
    for x,y in circle(0,0,3.03,12):
        m.column(x,y,70.7,.34,5.3,iron,5,cap=False)
    patina = metal("415958")
    m.column(0,0,81.9,1.22,3.92,patina,9,.7)
    m.ellipsoid(0,0,86.05,.57,.6,.86,patina,7,4)
    m.column(0,0,86.65,.56,1.15,patina,7,.12)
    if m.detail:
        m.beam((.1,-1.04,82.25),(0,-.92,85.38),.15,patina)
        m.ellipsoid(0,1.03,84.2,.74,.39,1.25,patina,7,4)


def build(m):
    # Deep terrace on the downhill (Mall) side, cut by the monumental stairs.
    m.box(-23,0,-10,43,219,10.6,shade,top="d3cbbe",bottom=False)
    m.box(-13,0,-8,69,109,9.2,shade,top="e0dbc9",bottom=False)
    for sign in (-1,1):
        y = 88.9*sign
        bays(m,(1,y,74,44),1.2,21.2,marble,cornice,panes,base=-8,bay=4.25,
             floors=3,arch=True,cap=zinc,cornice=.88)
        m.box(1,y,21.2,72,42,.82,marble,top=zinc)
        m.box(0,y,22.02,42,29,1.7,marble)
        hip(m,0,y,23.72,42,29,2.6,zinc)
        m.box(0,y,26.3,22,7,.77,glass("7395a2"))
        for side in (1,3):
            face = m.walls(rectangle(1,y,74,44))[side]
            portico(face,22,5,34,5.7 if side==1 else 4.1,13.8,10,marble,cornice,
                    base=-8,run=13 if side==1 else 0,drop=5,roof=zinc)
        end = m.walls(rectangle(1,y,74,44))[2 if sign==1 else 0]
        portico(end,37,5,37,3.5,13.8,10,marble,cornice,base=-8,roof=zinc)
        bays(m,(6.7,60.45*sign,31.4,13.1),1,15.8,marble,cornice,panes,
             floors=2,base=-5,cap=zinc,sides=[1,3])
        bays(m,(5.6,40*sign,48.4,28),1.1,21.45,marble,cornice,panes,base=-4,
             floors=3,bay=4.2,cap=zinc,sides=[1,3])
        hip(m,4,40*sign,21.45,42,27,3.7,zinc)
        if m.detail:
            flag(m,14,y,22.05,10,1.12)
            for j in range(9):
                m.box(-10+j*2.5,y,27.07,.13,7,.12,cornice)
            for dx in (-32,34):
                for dy in (-17,17):
                    m.box(dx,y+dy,22.02,2.6,2.6,2.8,marble,top=cornice)
    bays(m,(-2.9,0,66,52),1.24,23.3,marble,cornice,panes,base=-5,
         floors=3,bay=4.2,cap=zinc,cornice=.9)
    m.box(0,0,23.3,48,46,.85,cornice,top=zinc)
    for side in (1,3):
        west = side==3
        face = m.walls(rectangle(-2.9,0,66,52))[side]
        portico(face,26,6.2,31,8.2 if west else 7.1,14.3,8,marble,cornice,
                rise=0 if west else 5.2,base=-6,run=0 if west else 16,drop=6.2,roof=zinc)
        if west:
            steps(face,26,6.2,28,24,12.4,"ddd9d3",count=34,out=8.2,base=-13,rails=2)
        for s in (9,26,43):
            m.light(*face.xy(s,10),2,9,"ffdfad")
    rotunda(m)

    # Illustrative planting, clear of surveyed paths and road beds.
    with m.drape():
        for x,y,h in [
            (-138, -80, 16), (-84, -45, 10), (-71, 154, 13), (-69, 133, 13), (-117, -121, 10), (-6, -154, 9),
            (151, 86, 10), (-36, -152, 9), (127, 118, 10), (148, -89, 10), (-97, 91, 10), (151, 60, 15),
            (-97, 109, 9), (-94, 53, 8), (150, -70, 13), (-107, 142, 14), (27, -146, 9), (-150, -55, 15),
            (130, -61, 12), (-79, -105, 13), (-84, -134, 9), (129, 92, 15), (-141, 53, 14), (-81, -153, 12),
            (-33, 147, 12), (-98, -132, 8), (117, 73, 9), (46, -134, 12), (-92, -113, 17), (-84, 133, 12),
            (-52, 146, 14), (-74, 105, 13), (-108, -90, 9), (-118, 124, 14), (-127, 73, 9), (-68, -143, 10),
            (120, 59, 11), (16, -138, 12), (113, -106, 14), (-82, 80, 9), (-78, 121, 16), (-107, 74, 10),
            (-77, 55, 9), (14, 147, 17), (-95, 68, 15), (-6, -139, 15), (-153, 67, 11), (-4, 135, 8),
            (-116, -134, 10), (152, -54, 10), (-93, -58, 15), (-53, -141, 17), (114, 106, 14), (-78, -75, 13),
            (-25, 133, 12), (139, 107, 11), (-91, -93, 11), (-153, -85, 10), (-115, 94, 13), (-103, 128, 9),
            (-93, -79, 14), (-139, 80, 16), (-77, -120, 11), (-85, 43, 11), (-153, -69, 8), (129, -122, 10),
            (-34, -134, 14), (-25, -144, 12), (-106, -105, 9), (-102, -68, 8), (110, 88, 17), (-121, -68, 11),
            (-150, 89, 14), (136, 66, 16), (126, -78, 13), (47, -150, 10), (132, -97, 9), (8, -154, 11),
            (-142, 103, 17), (111, -87, 14), (-131, -53, 10), (135, 50, 11), (139, -108, 9), (107, 129, 14),
            (-116, 108, 17), (-61, -127, 11), (-131, 121, 10), (-123, 58, 14), (117, -130, 9), (-70, -94, 16),
            (25, 135, 10), (-142, -109, 11), (91, 152, 17), (109, -73, 8), (-50, -154, 9), (-138, -93, 9),
            (-95, 147, 9), (-122, -107, 8),
        ]:
            m.tree(x,y,.1,h,"Quercus")
