"""Sixth Avenue slab with four silver-framed bays facing the avenue."""
from art import glass, metal, rectangle, window

PLACE = dict(name="Crédit Lyonnais Building", at=[-73.980027, 40.761768],
             angle=-29.12, group="tower", detail=90, anchor=[9, 1, 184],
             view=[6, 1, 100, 17.24, 40, -22], replace=[[-10, 1, 13, 12]])

silver = metal("bac2c5")
frame = metal("949fa7")
smoke = glass("405969")
deck = "838d92"


def elevation(m, wall, base, top, bays, floors, seed, crown=False):
    width = wall.length
    bay = width / bays
    step = (top-base) / floors
    # Individual office groups sit between the projecting piers.
    for floor in range(floors):
        z = base + step*floor
        wall.panel(width/2, z, width, step*.41, frame, .065)
        for i in range(bays):
            key = (seed*119 + floor*73 + i*41 + floor*i*13 + floor**2*17 + i**2*7) % 101
            if key < 19:
                wall.panel((i+.5)*bay, z+step*.44, bay-.98, step*.52,
                           window("526a76"), .09)
    end = 184 if crown else top
    for i in range(bays+1):
        s = i*bay
        if m.detail:
            wall.box(s, base, .86, .48, end-base, silver, .18)
            if i < bays:
                for j in range(1, 5):
                    wall.panel(s+bay*j/5, base, .12, top-base, silver, .17)
        else:
            wall.panel(s, base, .86, end-base, silver, .24)
    if crown:
        wall.panel(width/2, top, width, 184-top, metal("303b45"), .05)
        if m.detail:
            for j in range(14):
                wall.panel(width/2, top+.4+j*.66, width, .16, metal("68747c"), .14)
        wall.panel(width/2, 182.7, width, 1.3, silver, .19)


def build(m):
    tower = rectangle(9.1, 1.2, 73.8, 29.8)
    well = [(21.6,-10.2), (39.4,-10.2), (42.3,-7.3),
            (42.3,10.1), (39.4,12.9), (21.6,12.9)]
    m.prism(tower, 6, 184, smoke, cap=False, bottom=True)
    m.cap(tower, 184, "aeb6b8", [well])
    m.sides(well[::-1], 170.9, well[::-1], 184, "576069")
    m.cap(well, 170.9, deck)
    for i, wall in enumerate(m.walls(tower)):
        wall.box(wall.length/2, 183.92, wall.length, .56, .36, silver, -.32)
        elevation(m, wall, 6, 173, (10, 4, 10, 4)[i], 43, i+1, True)

    # Adjoining roof terraces and stepped service wings. Only exposed
    # edges carry the facade grid.
    wings = [
        (-58.3,-29.1,-28.3,-13.7,41.7, (4,1,0,2)),
        (-28.3,-23,34.4,-13.7,41.7, (8,1,0,0)),
        (-56.5,16.1,34.4,25.5,42.4, (0,1,12,1)),
        (-56.5,25.5,-29.3,31.6,22.5, (0,1,4,1)),
        (-43.7,-13.7,-27.8,16.1,88.1, (2,0,2,4)),
        (-56.5,-13.7,-43.7,16.1,67, (2,0,2,4)),
    ]
    for i, (a,b,c,d,h,counts) in enumerate(wings):
        plan = [(a,b),(c,b),(c,d),(a,d)]
        m.prism(plan, -.6, h, smoke, deck)
        for j, (wall,n) in enumerate(zip(m.walls(plan),counts)):
            if n:
                elevation(m, wall, 5, h, n, round((h-5)/4), 7+i*4+j)
                wall.panel(wall.length/2, h-.8, wall.length, .8, silver, .21)

    # Recessed entrance, freestanding columns and brushed metal marquee.
    m.box(8, 1.2, -.6, 71.6, 26.8, 6.6, glass("294451"), top=False)
    for k in range(5):
        m.box(45.6, -13.7+7.45*k, -.6, 1, .88, 6.6, silver, top=False)
    m.box(46.4, 1.2, 4.75, 5.4, 14, .48, frame, top=silver)
    if m.detail:
        for y in (-4, -.6, 3, 6.4):
            m.column(44, y, 0, 1.35, 3.2, glass("63838b"), 12, cap=silver)
            m.column(44, y, 3.2, 1.42, .23, silver, 12)
            m.light(46, y, 4.4, 6, "ffdbab", True)
        for x in (26, 32, 38):
            for y in (-4, 6):
                m.box(x, y, 170.9, 5, 7, 3, frame)
                m.column(x, y, 173.9, 2, .4, metal("39454a"), 12)
