"""Home Insurance Plaza, with a fluted office shaft and a solid service wing."""
from art import glass, metal, rectangle, window

PLACE = dict(name="59 Maiden Lane", at=[-74.00793599, 40.70877531], angle=-37.8,
             group="tower", view=[-4,-12,88,17.35,46,-13], detail=85,
             anchor=[-2,-14,174], replace=[[0,0,8,8]])

pearl = metal("d4d1c6")
shadow = metal("49474b")
bronze = metal("393437")
stone = "90887e"
roof = "77767a"
panes = [glass(c) for c in ("354456", "455769", "2a3746", "3d4c5b")]


def flutes(m, wall, count, side, first=0):
    step = wall.length/count
    z0 = 10 + first*3.8
    # Continuous deep reveals between the projecting silver fins.
    for j in range(count+1):
        width = step*.43
        s = step*j
        if j in (0, count):
            width *= .5
            s += width*.5 if j == 0 else -width*.5
        wall.box(s, z0, width, .54, 173.5-z0, pearl, .19)
        if m.detail:
            wall.panel(s, z0, .055, 173.5-z0, "b6b2a8", .485)
    for j in range(count):
        s = (j+.5)*step
        for floor in range(first,42):
            z = 10.22+floor*3.8
            key = (floor*73+j*41+side*103+floor*j*7+j*j*23+floor*floor*11) % 157
            occupied = key < 27 and floor not in (22,23,41)
            if occupied or m.detail:
                tint = window("59606a") if occupied else panes[key%4]
                wall.panel(s, z, step*.57, 2.04, tint, .06)
        if m.detail:
            wall.panel(s, 169.7, step*.57, 3.03, bronze, .06)
    if m.detail:
        for floor in range(first,42):
            wall.panel(wall.length/2, 12.3+floor*3.8, wall.length, .105, metal("888481"), .09)


def build(m):
    shaft = rectangle(-1.85,-14.4,37.3,28.4)
    # Lobby behind a freestanding colonnade and a dark projecting canopy.
    m.box(-1.85,-14.4,0,34,25,9,glass("26323a"),top=False)
    for wall in m.walls(rectangle(-1.85,-14.4,36.4,27.6))[:2]:
        n = round(wall.length/9)
        for j in range(n):
            wall.box(j*wall.length/n,0,1.45,1.45,9,bronze)
        if m.detail:
            for j in range(n*4):
                wall.panel((j+.5)*wall.length/(4*n),3.8,2,.42,window("94745a"),-1.22)
    m.box(-1.85,-14.4,9,40.2,31,1,bronze)
    m.prism(shaft,10,173.5,shadow,cap=roof)
    front,east,north,west = m.walls(shaft)
    flutes(m,front,12,0)
    flutes(m,east,9,1)
    flutes(m,m.wall(north.a,(-8.4,-.2)),8,2,15)
    flutes(m,m.wall((-20.5,-23.1),west.b),2,3)
    for wall in m.walls(shaft):
        wall.box(wall.length/2,172.82,wall.length,.61,.68,pearl,.21)

    # Solid return with a high bank of punched ventilation slots.
    core = [(-40.8,-23.1),(-20.5,-23.1),(-20.5,-4.7),
            (-34.9,-4.7),(-34.9,-2.4),(-40.8,-2.4)]
    m.prism(core,0,173.5,stone,cap=roof)
    spine = [(-23.5,-4.7),(-20.5,-4.7),(-20.5,-.2),(-8.4,-.2),
             (-8.4,5),(-23.2,5.3)]
    m.prism(spine,0,178.2,"a29b91",cap="898785")
    for wall in (m.walls(core)[0],m.walls(core)[-1]):
        for row in range(10):
            for col in range(4):
                wall.panel(wall.length-2-col*2.25,136+row*2.32,1.04,.89,bronze,.08)
        if m.detail:
            for j in range(1,45):
                wall.panel(wall.length/2,j*3.8,wall.length,.064,"766f68")

    wing = [(-23.2,5.3),(-8.4,5),(-8.4,-.2),(16.8,-.2),(16.8,-6),
            (38.9,-6),(38.9,5),(39.4,5),(39.4,9),(37.4,9),(37.4,14),
            (39.5,14),(39.5,21.2),(13.1,23.8),(13,20.9),(-22.7,23.9)]
    m.prism(wing,0,65.9,"837b72",cap=roof)
    m.prism([(-22.7,23.9),(13,20.9),(13.1,23.8),(-22.5,27.2)],0,5.3,bronze)
    for y,d,h in [(2.9,4.6,56.6),(11.3,12.2,49.6),(19.2,3.6,56.2)]:
        m.box(40.3,y,0,3,d,h,"a2998d",bottom=False)
    for i in (12,14,15):
        wall = m.walls(wing)[i]
        n = round(wall.length/3)
        for j in range(n):
            s = (j+.5)*wall.length/n
            for k in range(14):
                on = (j*13+k*17+i+j*k)%31 < 4
                if m.detail or on:
                    wall.panel(s,7+k*4,1.65,2.15,window("556675") if on else panes[2],.08)
            if not m.detail:
                wall.panel(s,7,1.65,54,shadow)
    m.box(27.15,-1.2,65.9,6.3,2.6,3,stone,bottom=False)
    if m.detail:
        for wall in m.walls(wing):
            wall.box(wall.length/2,65.91,wall.length,.34,.55,stone,-.18)
        for x,y,z in [(1,-14,173.5),(-9,14,65.9),(24,13,65.9)]:
            m.box(x,y,z,14,6,1.55,shadow,top=metal("aaa9a1"),bottom=False)
            for offset in (-4.5,0,4.5):
                m.column(x+offset,y,z+1.55,1.82,.32,metal("bdbbb3"),12)
                m.column(x+offset,y,z+1.87,1.52,.08,bronze,12)
                m.column(x+offset,y,z+1.95,.38,.18,metal("959593"),8)
