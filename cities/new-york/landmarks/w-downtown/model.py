"""Washington and Albany, with a rounded limestone corner below the glass slab."""
from art import curtain, glass, metal, warm, ashlar

PLACE = dict(name="The Residences at W New York Downtown",
             at=[-74.01367719, 40.70921431], angle=-29.4, group="tower",
             view=[0, -2, 102, 17.2, 53, 167], detail=88,
             anchor=[2, -3, 193.1], replace=[[0, 0, 6, 6]])

BASE = [(-16.5,-12), (19,-12), (19,-6.2), (21.5,-6.2), (19.5,10.1),
        (-18.6,10.1), (-19.6,9.9), (-20.5,9.2), (-21.1,8.1), (-21.1,7.3)]
SLAB = [(-11.6,-12), (19,-12), (19,-6.2), (20.5,-6.2), (19.1,5.4), (-15.9,5.5)]
SILVER = metal("bec9cc")
STEEL = metal("758893")
INK = metal("364857")


def podium(m):
    m.prism(BASE, 0, 16, ashlar("c9c2b5"), cap="929698")
    for i, wall in enumerate(m.walls(BASE)):
        length = wall.length
        if 5 <= i <= 8:
            for z, h in [(0,8.2), (9.4,2.5), (13,2.4)]:
                wall.panel(length/2,z,length,h,glass("456273"),.06)
            continue
        bays = max(1,round(length/5.7))
        pitch = length/bays
        for j in range(bays):
            s = (j+.5)*pitch
            for k,(z,h) in enumerate([(0,4.7),(5.5,2.8),(9.4,2.4),(12.9,2.5)]):
                pane = warm("617783") if (i+j*3+k*5)%11 == 3 else glass("456070")
                width = pitch*(.64 if k == 2 else .82)
                wall.panel(s,z,width,h,pane,.07)
                if m.detail:
                    wall.panel(s,z,.12,h,STEEL,.15)
                    wall.panel(s,z+h-.14,width,.14,INK,.15)
        if i in (4,9):
            wall.box(length*.5,4.65,length*.92,2.45,.29,INK,1)
            wall.box(length*.5,4.94,length*.92,2.45,.1,SILVER,1)
            if m.detail:
                wall.box(length*.5,4.38,4.8,3,.27,STEEL,1.3)
                m.light(*wall.xy(length*.5,1.6),3.9,5,"ffce99",True)
        if i in (3,4,9):
            wall.panel(length/2,16,length,1.26,glass("596c75"),.05)
            wall.panel(length/2,17.26,length,.12,SILVER,.08)


def build(m):
    podium(m)
    m.prism(SLAB,16,187.3,curtain("688da2"),cap=False)
    m.prism(SLAB,187.3,188.3,SILVER,cap="939798")
    for wall, groups in zip(m.walls(SLAB), [6,1,0,2,7,4]):
        length = wall.length
        if not groups:
            wall.panel(length/2,16,length,171.3,STEEL,.08)
            continue
        # Paired vision panels between broad aluminum uprights.
        pitch = length/groups
        for j in range(groups+1):
            width = .36 if j in (0,groups) else .61
            s = min(length-width/2,max(width/2,j*pitch))
            wall.panel(s,16,width,171.3,SILVER,.17)
        for z, top, floors in [(16,73,17),(75,187.3,34)]:
            step = (top-z)/floors
            for f in range(floors):
                sill = z+f*step
                wall.panel(length/2,sill,length,.38,STEEL,.07)
                if m.detail:
                    wall.panel(length/2,sill+.38,length,.1,SILVER,.09)
                    wall.panel(length/2,sill+1.24,length,.105,INK,.09)
            if m.detail:
                for j in range(groups):
                    for frac in (.25,.5,.75):
                        wall.panel((j+frac)*pitch,z,.12,top-z,INK,.13)
        wall.panel(length/2,73,length,2,INK,.22)
        for height in (73,74.8):
            wall.panel(length/2,height,length,.2,SILVER,.27)
        if m.detail:
            for j in range(groups*3):
                wall.panel((j+.5)*pitch/3,73.2,.18,1.6,STEEL,.3)
            wall.box(length/2,188.3,length,.13,.78,STEEL,-.13)

    # Service penthouse and taller three-sided screen around the roof well.
    service = [(-5.7,-12),(10,-12),(10,-3.6),(-1,-3.6),(-1,-2.8),
               (-3.7,-2.8),(-3.7,-5.4),(-6.6,-5.4),(-6.6,-6.8),(-5.7,-6.8)]
    m.prism(service,188.3,192.5,STEEL,cap="a7acad")
    for wall in m.walls([(-3.7,-2.8),(-3.7,1),(10,1),(10,-3.6)])[:3]:
        wall.box(wall.length/2,188.3,wall.length,.44,4.8,SILVER)
    if m.detail:
        for i in range(4):
            m.box(-3+i*3.3,-8,192.5,2.6,4,.38,INK,bottom=False)
            for y in (-9,-7):
                m.column(-3+i*3.3,y,192.88,.84,.24,STEEL,10)
