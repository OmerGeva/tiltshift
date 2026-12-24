"""The Set, West 35th Street and Tenth Avenue."""
from art import glass, metal, rectangle, window

PLACE = dict(name="The Set", at=[-73.99889314, 40.75564257], angle=-29,
             group="tower", detail=84, view=[5, 0, 89, 17.36, 54, -82],
             anchor=[7, 0, 179], replace=[[0, 0, 18, 18]])

BASE = [(-22.8,-18.8), (22.8,-18.8), (22.8,18.8),
        (-7.6,18.8), (-7.6,11.3), (-22.8,11.3)]
SHAFT = rectangle(7.5, 0, 29.8, 37)
CLAY = metal("ab7757")
EDGE = metal("d5a27a")
FRAME = metal("413936")
VENT = metal("36383d")
BLUE = glass("557389")


def elevation(m, ring, counts, levels, floors, screens=()):
    low, high = levels[0], levels[-1]
    m.prism(ring, low, high, BLUE, cap="988e81")
    for face, (wall, n) in enumerate(zip(m.walls(ring), counts)):
        length = wall.length
        bay = length/n
        for a, b in screens:
            wall.panel(length/2, a, length, b-a, VENT, .08)
            if m.detail:
                for j in range(1, int((b-a)*3)):
                    wall.panel(length/2, a+j/3, length, .09, "565255", .13)
        for k, (z, end) in enumerate(zip(levels, levels[1:])):
            step = end-z
            wall.panel(length/2, z, length, .78, CLAY, .16)
            # Folded verticals with the broad highlight changing sides by tier.
            for i in range(1, n):
                s = bay*i
                width = .85 if len(levels) == 2 else .66
                if m.detail:
                    fold = s+(.13 if (k+i//3)%2 else -.13)
                    profile = [(s-width/2,.12), (fold,.44), (s+width/2,.11)]
                    for j, tint in enumerate((EDGE, CLAY)):
                        p,q = profile[j:j+2]
                        def point(t, h):
                            return wall.pt(t[0], h, t[1])
                        m.quad(point(p,z), point(q,z), point(q,z+step),
                                  point(p,z+step), tint)
                else:
                    wall.panel(s, z, width, step, CLAY, .28)
        wall.panel(length/2, high-.95, length, .95, CLAY, .17)
        for f, (z, h) in enumerate(floors):
            wall.panel(length/2, z, length, .38, FRAME, .055)
            for i in range(n):
                s = bay*(i+.5)
                seed = ((f*173+i*47+face*83+f*i*17+face*f*29)**2) % 113
                if seed < 22:
                    wall.panel(s,z+.5,bay-.95,h-.77,window("829199"),.07)
                elif m.detail and seed < 60:
                    wall.panel(s,z+.45,bay-.92,h-.63,glass("69889a"),.065)
        if m.detail:
            for i in range(n):
                wall.panel(bay*(i+.61),low,bay*.024,high-low,FRAME,.10)


def build(m):
    m.prism(BASE, 0, 5.8, glass("344956"), cap=False)
    for side, wall in enumerate(m.walls(BASE)):
        n = round(wall.length/3)
        for j in range(n):
            wall.box((j+.5)*wall.length/n,0,.18,.27,5.8,FRAME)
        wall.box(wall.length/2,5.3,wall.length,.55,.5,FRAME)
        if side in (0,1):
            s = 5 if side == 0 else wall.length-4
            for sign in (-1,1):
                wall.box(s+sign*2.65,0,2,.85,5.75,"dccab0",.34)
                if m.detail:
                    for j in range(-2,3):
                        wall.box(s+sign*2.65+j*.35,0,.12,.2,5.7,"eee1cf",.8)
            wall.box(s,3.9,4.6,3.2,.32,metal("886548"),1.65)
            wall.panel(s,0,3.2,3.8,window("756552"),.19)

    elevation(m, BASE, [12,10,8,2,4,8],[5.8,34],
              [(6.4+3.8*j,3.8) for j in range(7)])
    # Thirty residential rows between the transfer grille and the club.
    floors = [(44+3.55*j,3.55) for j in range(30)]
    floors += [(156+4.3*j,4.3) for j in range(3)]
    elevation(m, SHAFT, [8,10,8,10],[34,43.75,79.25,114.75,155.75,169.8],floors,
              [(36,44),(150.5,156)])
    for y in (-16,9):
        m.box(-15,y,34,12,1.3,.7,"726052",bottom=False)
        m.box(-15,y,34.7,11.7,1.2,1,"61764a",bottom=False)
    m.box(7,4,169.8,23,20,6.7,VENT,top="686563",bottom=False)
    m.box(5,6,176.5,14,12,2.42,CLAY,top="988982",bottom=False)
    m.box(7,-12,169.8,16,5,.37,"ded2c1",bottom=False)
    m.box(7,-12,170.17,15,4,.08,glass("38afbb"),bottom=False)
    if m.detail:
        for wall in m.walls(rectangle(7,4,23,20)):
            for j in range(1,18):
                wall.panel(wall.length/2,169.8+j*.36,wall.length,.1,"595555")
        for wall in m.walls(SHAFT):
            wall.box(wall.length/2,169.8,wall.length,.18,.78,FRAME)
