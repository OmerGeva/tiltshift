"""Austin City Hall · Austin, Texas."""
from math import cos, sin
from art import along, ashlar, curtain, edges, glass, lit_stone, metal, turf, washed
from architecture import arcade, facade, mechanical

PLACE = {'name': 'Austin City Hall',
 'at': [-97.74722964, 30.26476918],
 'angle': -16.36,
 'group': 'building',
 'order': 19,
 'view': [0, -1.5, 9.9, 18.492, 50, 70.36],
 'detail': 67,
 'replace': [[-2.9, 6.88, 3, 3]],
 'anchor': [0, 4, 23]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def build(m):
    buff=ashlar("ddcbad")
    ivory=lit_stone("f1e5ce")
    gold=washed("dc945e")
    bronze=metal("a66042")
    copper=metal("b06c4a")
    glasswall=glass("457073")
    steel=metal("445d64")
    plan=[(-39,-9),(-28,-15),(-9,-14),(-8,-4),(3,-4),(4,-12),(31,-12),(39,28),
          (15,31),(7,28),(-5,33),(-37,32)]
    arcade(m,plan,5.4,buff,glasswall,bay=5.43)
    m.prism(plan,5.4,8.74,buff,cap="dad2ba")
    for z in (5.6,7.82):
        fascia(m,plan,z,.27,ivory,.15)
    # Glass cut between two copper volumes. The north roof projects beyond its columns.
    spine=[(-10,-11),(-1.2,-10),(15,31.3),(5.7,30.2)]
    facade(m,spine,3.1,19.61,glasswall,steel,bay=2.78,pier=.19,floors=4,belt=.28,cap="608d90")
    for i in range(5):
        a,b=along(spine[0],spine[1],i/5),along(spine[3],spine[2],i/5)
        m.wire((*a,19.71),(*b,19.71),.156,ivory)
    west=[(-39.74,-5.08),(-11.6,-9.74),(5,32),(-41.31,34)]
    east=[(.18,-7.47),(17.24,-3.2),(34.79,-5.16),(41.33,29),(22.37,33.6),(15.12,31)]
    for i,(shape,h) in enumerate([(west,20.44),(east,18.92)]):
        facade(m,shape,8.74,h,curtain("416574"),bronze,bay=3.01,pier=.31,floors=2,belt=.83,cap="abb0a5")
        for j,wall in enumerate(m.walls(shape)):
            u=wall.length/2
            wall.box(u,h-2.01,wall.length+1.26,1.61,2.21,copper,.72)
            wall.box(u,9.05,wall.length+1.18,1.39,.91,bronze,.54)
            if (j==3 and i==0) or (j==1 and i==1):
                wall.box(u,9.91,wall.length+.44,1.83,h-12.1,bronze,.88)
            if m.detail:
                n=max(2,round(wall.length/1.51))
                for k in range(n):
                    wall.panel((k+.5)*wall.length/n,h-2,.072,2.14,gold,1.58)
    # Narrow, rising roof over Second Street.
    blade=[(-12,24),(-2.7,23),(8.1,47.32),(4.9,47)]
    top=[(-12,24,20.71),(-2.7,23,20.71),(8.1,47.32,24.03),(4.9,47,24.22)]
    for (a,b),(p,q) in zip(edges(blade),edges(top)):
        m.quad((*a,16.08),(*b,16.08),q,p,bronze)
        m.wire(p,q,.19,gold)
    m.quad(*top,copper)
    m.cap(blade,16.08,washed("c77c4c"))
    mechanical(m,-22.34,12.5,20.44,18.1,11.12,2.68,steel)
    # Low polygonal shelves facing the lake.
    for j in range(5):
        plan=[(-35+j*1.31,-26+j*2.6),(-21+j*2.1,-29+j*2.12),(-12,-16+j),
              (-14,-8),(-36,-5)]
        m.prism(plan,-2.5+j*1.18,2.77+j*1.86,buff,turf("78904c"))
    m.prism([(2,-32),(10,-34),(13,-9),(5,-5)],-3.15,5.91,buff,"bbb7a3")
    for j in range(9):
        r=22.1-1.22*j
        for k in range(10):
            a,b=(k-5)*.109,(k-4)*.109
            def pt(t,d):
                return (24+d*sin(t),-4.8-d*cos(t))
            m.prism([pt(a,r+1.24),pt(b,r+1.24),pt(b,r),pt(a,r)],-1.4,.58+j*.45,buff,ivory)
    for j in range(6):
        x=14.14+3.68*j
        m.box(x,-12.3,9.85,3.56,11.5,.39,steel,top=glass("41596e"))
        if m.detail:
            for k in range(4):
                m.box(x,-15.8+k*2.28,10.25,3.56,.07,.08,ivory)
        if j%2:
            m.column(x,-9.6,2,.24,7.85,steel,6)
        m.light(x,-15.55,8.92,8.5,"ffce95")
    for i in range(14):
        m.box(-5.12,-26+i*.84,-3.5,12,.87,3.8+i*.267,"d6c6ac",bottom=False)
    for x,y,z in [(-30,-19,7.8),(-22,-16,9.19),(-17,-11,10.29),(9,-24,5.91)]:
        m.tree(x,y,z,5.26,"oak")
