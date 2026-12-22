"""Two platforms straddle the Red Line over Charles Circle.
Roof eaves from Boston's L56F5, WX4EC and QIQ1U meshes and the trackway
from the city ground plan. The two glass ends bridge the road on slender columns.
"""
from math import hypot,pi
from art import convex_parts,metal,glass,warm,curved_glass,lit,along,edges
from transit import guideway
from bridges import girder
from architecture import section,outline,fins
from lettering import sign

PLACE=dict(name="Charles/MGH",group="station",order=36,
           at=[-71.07065252,42.36114488],angle=-5.9,offset=-3.491,
           view=[-4,-2.3,6.33,19.11,62,-17],anchor=[15,-13,17.2],frame=645,
           replace=[[-32,0,154,37]],clear=[[-33,0,156,18],[21,-3,31,31],
           [(36,-10),(110,-45),(136,-56),(124,-35),(53,-1),(35,2)]],
           railCut=[[-60,.40,101,9],*convex_parts([(-11,4),(8,3),(38,-1),(67,-9),(95,-21),
                     (134,-46),(129,-54),(92,-29),(64,-17),(35,-9),(8,-6),(-11,-5)])],
           detail=228)
VERDE="72af9d"
TRIM=metal("4e7c82")
MULL="226070"
ROOF=metal("70878d")
SIGN="c53137"
IVORY="e3e1d5"
GLAZE=curved_glass("44829b")
CHROME=metal("bec7c4")
TOP=9.32
# Distance along the rail line from the Charles Circle crossing.
LINE=[(-110,.42,9.17),(-90,.39,9.22),(-70,.29,9.25),(-50,.38,9.29),
      (-30,.41,9.31),(-10,.26,9.32),(0,-.26,9.33),(10,-1.18,9.34),
      (20,-2.30,9.35),(30,-4.07,9.31),(40,-6.15,9.20),(50,-8.81,9.11),
      (60,-11.86,9.04),(70,-15.38,8.86),(80,-19.36,8.49),(90,-23.91,7.92),
      (100,-29.11,7.28),(110,-34.86,6.77),(120,-41.13,6.10),(130,-48.34,5.40)]


def enclosure(m,ring,z,top,tilt=0):
    roof=[(x*1.02-.41,y*(1+tilt)) for x,y in ring]
    m.prism(ring,z,top,GLAZE,cap=ROOF,roof=roof,bottom=True)
    if m.detail:fins(m,ring,roof,z,top,MULL,.096,1.61)
    for h in (z+.37,top-2.5,top-.41,top):
        path=section(ring,roof,(h-z)/(top-z))
        m.edge(path,h,.141 if h<top else .186,TRIM if h<top else CHROME,4)
    if m.detail:
        for h in (5.33,7.94,10.34,12.68,14.47):
            if z<h<top:
                path=section(ring,roof,(h-z)/(top-z))
                m.edge(path,h,.071,MULL,4)


def platform(m,s):
    y=5.53*s+.4
    m.box(-58.1,y,8.68,103.98,4.14,1.5,"a5a297",top="c6bfb2")
    m.box(-58.1,y+s*2.07,8.71,103.96,.27,1.48,VERDE)
    m.box(-58.1,y-s*1.69,10.17,103.96,.54,.058,"ffd654")
    m.box(-66.65,y+1.94*s,10.18,86.72,.17,2.71,TRIM)
    m.box(-66.65,y+1.93*s,11.81,86.72,.22,.31,SIGN)
    m.box(-66.65,y,13.23,86.9,4.35,.34,TRIM,top=ROOF)
    m.box(-66.68,y,13.54,84.31,3.73,.21,ROOF)
    for x in (-50,-26):
        m.column(x,y+s*.96,.3,.47,8.46,"b3b9b0",8)
        m.column(x,y+s*.96,8.21,.61,.52,VERDE,8,.72)
    if m.detail:
        for i in range(22):
            x=-109.47+i*4.04
            m.box(x,y+s*2.12,8.72,.17,.29,4.76,VERDE)
            m.box(x,y+s*1.31,10.18,.21,.21,3.25,VERDE)
            m.box(x,y,13.18,.18,4.31,.23,TRIM)
            m.box(x+1.92,y,13.14,3.15,.21,.102,lit("ffdd99"))
            if i%2==0:m.light(x,y,12.86,5.93,"ffc281")
        m.box(-65.73,y+s*2.18,9.52,85.27,.24,.27,VERDE)
        for i in range(12):
            x=-106.23+i*7.27
            m.box(x,y+1.2*s,10.48,3.28,.47,.27,"b6986e")
        for x in (-94.59,-68.7,-39.84):
            w=m.wall((x+3.1*s,y+s*2.26),(x-3.1*s,y+s*2.26))
            w.box(3.1,11.35,6.3,.16,1.01,"292e3b")
            sign(w,"CHARLES",3.1,11.56,.59,IVORY,.13,width=4.86)


def build(m):
    guideway(m,LINE,metalwork=VERDE,guard=.21)
    # Support the platforms on transverse beams. Their columns sit in the
    # median, clear of the traffic lanes beneath the outboard walkways.
    for x in (-100,-81,-63,-48,-23.5,-5.57):
        m.column(x,.18,-.9,.88,8.45,IVORY,10)
        m.box(x,.21,7.26,1.73,14.54,.87,VERDE)
        for side in (-1,1):
            girder(m,(x,.18,5.78),(x,4.8*side,7.62),1.31,.67,VERDE)
    for i in (8,10,12,14,16,17,18):
        x,y,z=LINE[i]
        m.column(x,y,-.47,.81,z-.6,IVORY,9)
        m.box(x,y,z-1.78,1.57,8.08,.81,VERDE,-.146-(x-20)*.005)
    for s in (-1,1):platform(m,s)
    # Elevated concourses on the two sides of the through tracks.
    north=[(-23.2,3.47),(-5,3.4),(15.14,1.72),(15.54,13.96),(4.02,13.54),(-7.14,10.02),(-23.2,8.39)]
    south=[(-23.12,-8.98),(-17.41,-9.37),(-10.94,-11.17),(-1.46,-15.8),(9.1,-18.8),
           (12.31,-7.62),(-6.21,-5.89),(-6.43,-3.41),(-23.12,-3.62)]
    for ring in (north,south):
        enclosure(m,ring,9.28,14.56)
    # The pair of bowed glass pavilions land on the traffic island.
    for shape in ([(12.9,2.16),(41.44,-2.12),(39,1.68),(36.14,4.73),(32.77,7.64),
                   (29.15,10.12),(25.81,11.79),(21.06,13.71),(14.03,14.54)],
                  [(7.19,-18.43),(12.38,-19.56),(17.14,-19.51),(21.24,-19.24),
                   (25.43,-18.64),(30.5,-17.21),(35.06,-14.87),(38.9,-12.6),(12.61,-7.64)]):
        floor=[(x,y*.942)for x,y in shape]
        enclosure(m,floor,2.83,16.58,.158)
        if m.detail:
            for a,b in edges(floor):
                if abs(a[1])<7 or abs(b[1])<7:continue
                w=m.wall(a,b)
                w.box(w.length/2,4.13,w.length,.23,3.66,warm("719292"),.49)
                w.box(w.length/2,7.78,w.length,.44,.27,IVORY,.5)
                w.box(w.length/2,7.41,w.length,.29,.34,SIGN,.51)
                n=max(1,round(w.length/1.2))
                for i in range(n):w.box(i*w.length/n,4.14,.087,.21,3.35,MULL,.67)
            a,b=shape[2],shape[3]
            w=m.wall(a,b)
            w.box(w.length/2,4.17,3.81,1.38,3.11,"253d51",.13)
            w.box(w.length/2,7.26,4.69,1.86,.18,CHROME,.61)
            w.box(w.length/2,7.17,4.64,.17,.11,lit("fff8cf"),1.47)
            w.box(w.length/2,4.22,.117,.21,3.02,IVORY,.91)
            m.light(*w.pt(w.length/2,6.59,1.55),4.67,"ffe1a4",True)
        for a,b in edges(floor):
            if a[0]<6 or abs(a[1])<11 or not m.detail:continue
            m.light(*along(a,b,.63),5.84,8.12,"ffc679")
    # Elevator shafts and support bents on the near side of the circle.
    for side in (-1,1):
        y=5.7*side
        m.box(-23.31,y,.16,4.57,4.11,15.22,glass("437280"),top=ROOF)
        m.box(-23.31,y,15.36,4.96,4.45,.32,CHROME)
        m.column(11.51,side*8.11,-.55,.62,10.21,IVORY,9)
        m.column(11.51,side*8.11,8.98,.87,.33,CHROME,9)
        if m.detail:
            m.light(-11.28,y,8.61,9.73,"ffcc8c")
            m.box(-23.31,y+2.04*side,9.93,4.8,.23,.27,SIGN)
            for i in range(5):
                m.box(-23.31,y+side*2.13,4.46+i*2.12,4.66,.31,.12,TRIM)
            for i in range(7):
                m.box(-106.94+i*12.55,y,13.74,8.27,1.74,.083,CHROME)
    m.box(21.1,-2.42,3.37,19.72,13.3,4.5,warm("375665"),-.15)
    m.box(25.3,-2.83,7.84,29.82,11.2,.27,ROOF,-.157)
    m.box(129.08,-47.48,4.49,7.11,10.41,1.64,"b9ac9c",-.618,top=ROOF)
    if m.detail:
        for i in range(5):
            m.box(20.31+2.16*i,-2.34,3.52,.22,13.3,4.46,VERDE,-.17)
        for j in range(7):
            m.light(16.11+j*2.87,-3.21,8.13,6,"ffd59d")
