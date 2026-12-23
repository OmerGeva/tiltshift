"""Brooklyn Tower and the Dime Savings Bank on the same triangular parcel."""
from math import pi, sin, cos
from art import (ashlar, brass, circle, curtain, edges, glass, glow, lit, metal,
                 scale, washed, water, warm)
from details import doric, pediment

PLACE = dict(name="The Brooklyn Tower", group="tower", order=6, angle=-3,
             at=[-73.98237970,40.69040873], anchor=[9,19,325],
             view=[8,12,156,16.44,62,31], detail=80, frame=346,
             replace=[[-1,0,14,14]])
BANK = [(-41.8,-25.4),(-34.7,-37.4),(19.9,-37.2),(19.6,-12.4),
        (14.6,4.1),(-23.9,4.1)]
LOT = [(-23.9,4.1),(-4.6,-7.5),(19.6,-12.4),(24.6,-5),(30,-8),
       (40,-6.3),(12.1,55.2),(5.3,55.2)]
# The six sides front two street grids meeting at the point of the block.
SHAFT = [(-13.9,14.9),(-3.6,-3.6),(21.7,-3.6),(32.8,12.6),
         (18.3,41.4),(1.4,41.4)]
INK = metal("272834")
BRONZE = metal("a16842")
GOLD = washed("daa05a")
BASE = ashlar("eee0c7")
LINTEL = washed("f3ddbb")
GLASS = curtain("172132")


def bank(m):
    m.prism(BANK,-3,17.72,BASE,"d5cdbd")
    m.prism(scale(BANK,1.018,-11,-16),16.04,17.21,LINTEL)
    m.prism(LOT,-3,23.38,curtain("454552"),"777775")
    m.edge(LOT,23.37,.27,BRONZE,4)
    # Pale rotunda, support drum, ribs and skylight.
    x,y = -11.8,-15.65
    m.column(x,y,17.72,14,2.23,BASE,6,phase=0)
    m.column(x,y,19.95,11.47,.61,LINTEL,28)
    m.dome(x,y,20.54,10.94,6.2,washed("ede2ce"),28,6)
    m.column(x,y,26.35,2.86,.79,metal("9b8c71"),16,2.7)
    m.dome(x,y,27.13,2.68,.88,glow("94c5d3"),16,4)
    if not m.detail:
        return
    for i in range(16):
        a = i*pi/8
        path = [(x+10.96*cos(t)*cos(a), y+10.96*cos(t)*sin(a),20.61+6.2*sin(t))
                for t in [j*.217 for j in range(7)]]
        m.rail(path,.066,"cbba9f",4)
    for i,wall in enumerate(m.walls(BANK)):
        if i in (3,4):
            continue
        n = max(3,round(wall.length/4.9))
        dx = (wall.length-2)/n
        for j in range(n):
            a = 1+(j+.5)*dx
            wall.arch(a,2,dx*.69,10.52,warm("4c5c6d"),.124,8)
            wall.panel(a,7.34,dx*.69,.18,"c4a884",.19)
        for j in range(n+1):
            doric(m,*wall.xy(1+j*dx,.53),1.38,12.6,.52,BASE,LINTEL)
        wall.box(wall.length*.5,13.87,wall.length+1.12,2,1.03,LINTEL,.26)
        if i==0:
            pediment(wall,wall.length*.5,15.15,wall.length+1.65,2.92,BASE,LINTEL,1.23)
        m.light(*wall.xy(wall.length*.5,2.2),12.25,17,"ffce84")
    for w in m.walls(LOT):
        for k in range(round(w.length/2.7)):
            w.box(k*2.7,0,.27,.37,23.45,BRONZE,.155)
        w.panel(w.length*.5,7.8,w.length,.38,GOLD,.3)
    m.box(-13.1,-32.47,17.73,31.5,4.91,.21,water("4aafbc"),bottom=False)
    m.light(x,y,27,8.9,"ffe0a1")


def tier(m, k, base, top, crown=False):
    ring = scale(SHAFT,k,9,17)
    m.prism(ring,base,top,GLASS,INK)
    for i,w in enumerate(m.walls(ring)):
        n = max(3,round(w.length/2.48))
        step = w.length/n
        for j in range(n):
            x = (j+.5)*step
            end = top
            if crown:
                # Vary the open fins over the mechanical enclosure.
                end += (3.8,7.6,4.2,8.56,2.4,5.6)[(j+2*i)%6]
            if not m.detail and j%2 and not crown:
                continue
            w.box(x,base,.72 if j%2 else .84,.65,end-base,INK,.19)
            if m.detail:
                w.panel(x-.141,base,.24,end-base,BRONZE,.542)
                w.panel(x+.185,base,.153,end-base,GOLD if crown else metal("bc865f"),.552)
            elif j%2==0:
                w.panel(x,base,.48,end-base,BRONZE,.56)
            if crown:
                w.panel(x,end-5.73,.29,5.7,washed("e7b974"),.61)
        w.box(.08,base,.82,.91,top-base,BRONZE,.28)
        if m.detail:
            w.box(w.length*.5,base,w.length,.58,.82,INK,.21)
            w.panel(w.length*.5,base+.82,w.length,.21,GOLD,.58)


def build(m):
    bank(m)
    for k,z,h in ((1,23.38,99.4),(.955,99.4,156.3),(.902,156.3,211.7),
                  (.85,211.7,263.5),(.786,263.5,295.4),(.698,295.4,316.35)):
        tier(m,k,z,h,z>295)
    # Deep reveals mark the open-air amenity floors.
    for z,k in ((208.6,.902),(259.85,.85)):
        for w in m.walls(scale(SHAFT,k,9,17)):
            w.panel(w.length*.5,z,w.length,2.87,glass("0e1723"),.084)
            w.panel(w.length*.5,z,w.length,.19,GOLD,.13)
    m.box(9,17,316.33,11.1,13.5,1.25,"323641",bottom=False)
    for x,y in scale(SHAFT,.697,9,17)[::2]:
        m.light(x,y,311,14,"ffa45f")
    if m.detail:
        for x in (5.7,12.25):
            m.column(x,17,317.56,2.35,.9,metal("768087"),12)
        for x,y in [(4,22),(14,12)]:
            m.column(x,y,317.52,.09,5.44,INK,5)
            m.light(x,y,323,2.45,"ff653b",True)
