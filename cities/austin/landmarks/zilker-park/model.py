"""Zilker Park Great Lawn · Austin, Texas."""
from math import sin
from art import along
from details import boulder, shrub, visitor

PLACE = {'name': 'Zilker Park Great Lawn',
 'at': [-97.76790986, 30.26776675],
 'angle': 0,
 'group': 'attraction',
 'order': 20,
 'view': [-4, 3.4, 6.91, 19.361, 61, 179],
 'detail': 67,
 'anchor': [-5, 1, 15.4],
 'clear': [[-9, 0, 80, 43]]}


def build(m):
    # Low exposed edge of the formation, stepping down toward the level field.
    bank=[(-43,11,.35),(-37,15,1.05),(-31,17,1.17),(-27,13,1.31),(-23,9,1.79),
          (-19,7,2.21),(-15,6,3.54),(-11,5,3.78),(-7,3,4.03),(-3,2,3.69),
          (1,.5,3.48),(5,-2.9,3.23),(8,-7,1.39),(13,-11,.51),(16,-15,.21)]
    rear=[(-43,9,.38),(-37,2,1.02),(-31,-3,1.48),(-27,-4,1.68),(-23,-5,1.72),
          (-19,-6,1.83),(-15,-6,1.91),(-11,-7,2.01),(-7,-7,2.07),(-3,-9,1.83),
          (1,-10,1.62),(5,-11,1.19),(8,-13,.85),(13,-17,.39),(16,-15.64,-.06)]
    for j in range(len(bank)-1):
        a,b=bank[j],bank[j+1]
        c,d=rear[j],rear[j+1]
        def foot(p):
            x,y,z=p
            return x+1.6,y+2.8,-2.34
        m.quad(a,foot(a),foot(b),b,"aa9378")
        m.quad(a,b,d,c,"a4c879")
        def toe(p):
            return p[0],p[1]-min(12,abs(p[0]+43)*.57,abs(p[0]-16)*.79)-.17,-.78
        m.quad(c,d,toe(d),toe(c),"a1bd6e")
        if j==0 or j==len(bank)-2:
            p,q=(a,c) if j==0 else (b,d)
            m.quad(p,q,(*q[:2],-2),(*p[:2],-2),"9a9965")
        if m.detail and j%3:
            for t in (.26,.58,.76):
                x,y,z=along(a,b,t)
                shrub(m,x+.67,y+.28,z-.62,.68+.14*j%1,"71904b",6)
        if j%2==0 or m.detail:
            x,y,z=a
            boulder(m,x+.32,y+.71,z*.31,4.63 if j<6 else 3.38,2.78,
                    max(.9,z*.83),j,"b69b7c","decaa5")
            if m.detail:
                boulder(m,x+1,y+2.57,-1.08,2.67,1.48,1.15+z*.21,40+j,"c3aa8b","e7ceac")
    for x,y,z,h,s in [(-26,15,.74,16.42,"pecan"),(-15,-2,1.68,8.54,"hackberry"),
                       (-12,-1,1.74,7.24,"hackberry"),(-6,6,-.23,9.33,"pecan"),
                       (-4,.6,2.48,5.87,"hackberry"),(-2,-10,1.49,6.77,"mesquite"),
                       (1,-10,1.27,6.94,"mesquite"),(18,-6,-1.59,9.12,"pecan"),
                       (24,-11,-1.54,6.02,"hackberry"),(22,-13,-1.56,3.73,"persimmon")]:
        m.tree(x,y,z,h,s)
    # A temporary game on the grass. Loose furnishings drape to local ground.
    white="f4edcf"
    with m.drape():
        for u in (-1,1):
            m.box(27+9*u,15,.09,.09,9.06,.055,white)
            m.box(27,15+4.5*u,.09,18.12,.08,.055,white)
            m.column(27,15+u*5,.08,.083,2.67,"c7874c",6)
        m.box(27,15,2.47,.069,10,.092,white)
        m.box(27,15,1.41,.059,10,.071,white)
        if m.detail:
            for i in range(29):
                m.box(27,10.35+i*.331,1.47,.037,.027,1.01,"6f7161")
            for j in range(4):
                m.box(27,15,1.68+j*.19,.04,9.61,.03,"6f7161")
            for j,(x,y) in enumerate([(19,12),(25,15.4),(21,17.5),(33,15),(29,18),(31,11),
                                      (2,13),(-11,17),(-10,17.4),(-36,4),(9,-19),(8,-19)]):
                visitor(m,x,y,.16,j,j*1.37)
            m.ellipsoid(29.57,17.4,3.34,.182,.182,.182,"fbdfa1")
        for k,(x,y,col) in enumerate([(-15,15,"e59565"),(-3,19,"f8dd93"),(1,16,"6eaec3"),
                                       (8,-21,"f3bc82"),(-22,-17,"88b6c4"),(17,1,"f5c375")]):
            m.box(x,y,.12,2.3,1.87,.062,col,.35*k)
    # Two small fabric kites give scale to the sky above the otherwise open field.
    for j,(x,y,z,size,paint) in enumerate([(-24,22,24,1.56,"e95534"),(15,21,20,1.14,"efb634")]):
        line=(x+6.71,y-7.2,-.45)
        apex=(x,y,z)
        m.wire(line,apex,.019,"d1ccac")
        for side in (-1,1):
            l=(x+side*size,y-.09,z+.16)
            m.tri(l,apex,(x,y+.27,z+size),paint)
            m.tri(l,apex,(x,y+.67,z-1.39*size),paint if side==1 else "e8ece2")
        p=(x,y+.67,z-1.39*size)
        for k in range(8):
            q=(x+.48*sin(k*1.35),y+.65+.22*k,z-1.4*size-.34*(k+1))
            m.wire(p,q,.056,"d16337" if k%2 else white)
            p=q
