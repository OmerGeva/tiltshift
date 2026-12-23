"""Bristol Plaza, Third Avenue between 64th and 65th."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, window, rectangle

PLACE = dict(name="Bristol Plaza", at=[-73.9635575, 40.764775], angle=-29.04,
             group="building", view=[-6, 9, 82, 17.52, 59, 66],
             detail=95, replace=[[-3, -1, 12, 10]])

buff = brick("c5a37f")
stone = ashlar("e4d4bb")
bronze = metal("57483f")
pane = glass("46565d")
roof = metal("908981")


def build(m):
    # Third Avenue storefronts and the concave return to the south court.
    shops = [(-35.2,-27.3),(-33.4,-27.3),(-33.4,-25.6),(-30,-24.3),
             (-27,-24),(-24,-24.5),(-21,-25.8),(-20,-25.8),(-20,-3.3),
             (-18.2,-3.3),(-18.2,26.5),(-20,26.5),(-20,30.3),(-35.2,30.3)]
    m.prism(shops, 0, 9.25, stone, cap=roof)
    tower = rectangle(-8,11.6,20.4,30)
    wing = rectangle(19.25,-12,32.1,34.8)
    m.prism(tower,0,9.3,stone)
    m.prism(wing,0,7.3,stone,cap=roof)
    for ring in (shops,tower,wing):
        for wall in m.walls(ring):
            if wall.length < 5:
                continue
            n = round(wall.length/3.7)
            wall.row(n,.45,4,wall.length/n-.8,pane,out=.09)
            wall.panel(wall.length/2,5,wall.length,.25,bronze,.12)
            if m.detail:
                wall.row(n,5.7,1.4,1.45,pane,out=.09)
                for j in range(n):
                    wall.panel((j+.5)*wall.length/n,.45,.11,4,bronze,.16)
    m.box(-8,28.6,4.1,6.2,4.4,.52,bronze)
    for x in (-10.8,-5.2):
        m.column(x,30.5,0,.105,4.1,bronze,8)
    m.box(-8,26.7,.1,4,.24,3.95,window("765c46"))

    # Each corner wraps around a diagonal pane. The short elevations
    # have another projecting bay set between two broad brick piers.
    section = [(-10.2,-11.4),(-10.9,-12.1),(-10.9,-14.2),(-9.4,-15.7),
               (-7.1,-15.7),(-6.4,-15),(-3.1,-15),(-2.3,-15.9),
               (2.3,-15.9),(3.1,-15),(6.4,-15),(7.1,-15.7),
               (9.4,-15.7),(10.9,-14.2),(10.9,-12.1),(10.2,-11.4),
               (10.2,-3.4),(10.9,-2.8),(10.9,2.8),(10.2,3.4)]
    plan = [(x-8,y+11.6) for x,y in section+[(-x,-y) for x,y in section]]
    m.prism(plan,9.3,159.7,buff,cap=roof)
    for index, wall in enumerate(m.walls(plan)):
        side = index % 20
        if side in (5,9):
            continue
        flat = side in (15,19)
        count = 3 if flat else 2 if side in (7,17) else 1
        width = wall.length/count
        if not flat:
            wall.panel(wall.length/2,9.5,wall.length,149.7,bronze,.055)
        for j in range(count):
            s = width*(j+.5)
            w = width*(.69 if flat else .94)
            if not m.detail:
                wall.panel(s,10,w,149,pane,.11)
            for k in range(48):
                z = 9.8+k*3.12
                occupied = (k*73+index*37+j*61+k*k*7+index*k*13)%101 < 19
                if occupied or m.detail:
                    wall.panel(s,z,w,2.19,window("667078") if occupied else pane,.18)
                if m.detail and width > 1.9:
                    wall.panel(s,z,.085,2.19,bronze,.25)
                if m.detail and not flat and width > 1.7:
                    wall.panel(s,z-.25,width,.19,stone,.14)

    # Roof service penthouses and open perimeter frame.
    m.box(-.45,11.6,159.7,5.3,16.4,5.5,buff)
    m.box(-8,11.6,159.7,8,13.1,8.3,bronze)
    for x in (-12.3,-3.7):
        for y in (4.8,11.6,18.4):
            m.box(x,y,159.7,.6,.6,13.1,stone)
        m.box(x,11.6,172.8,.6,14.2,1.1,stone)
    for y in (4.8,18.4):
        m.box(-8,y,172.8,8,.6,1.1,stone)
    if m.detail:
        for y in (7,13,16):
            m.beam((-12.5,y,169.6),(-13,y,169.9),.35,roof,10,1.05)

    # Midblock wing with paired shoulders and shallow vaulted enclosure.
    block = rectangle(19.25,-4.15,32.1,19.1)
    m.prism(block,7.3,65.9,buff,cap=roof)
    for i,wall in enumerate(m.walls(block)):
        n = 9 if i%2==0 else 5
        for k in range(18):
            z = 7.95+k*3.2
            if m.detail:
                wall.panel(wall.length/2,z-.22,wall.length,.13,stone,.09)
            for j in range(n):
                s = (j+.5)*wall.length/n
                on = (j*31+i*13+k*53+j*k*7)%97 < 17
                wall.panel(s,z,2.65,2,window("546165") if on else pane,.13)
                if m.detail:
                    wall.panel(s,z,.12,2,bronze,.22)
    for sign in (-1,1):
        m.box(19.25+sign*12.2,-.35,65.9,7.7,11.5,7,buff)
        m.box(19.25+sign*14,1.4,72.9,3.9,8,2.8,stone)
    arc = [(19.25+8.35*cos(i*pi/12),65.9+5.6*sin(i*pi/12)) for i in range(13)]
    for (x,z),(u,v) in zip(arc,arc[1:]):
        m.quad((x,-7,z),(x,5.35,z),(u,5.35,v),(u,-7,v),glass("6a8688"))
        if m.detail:
            m.beam((x,-7,z),(x,5.35,z),.09,stone)
        for y in (-7,5.35):
            m.quad((x,y,65.8),(x,y,z),(u,y,v),(u,y,65.8),pane)
