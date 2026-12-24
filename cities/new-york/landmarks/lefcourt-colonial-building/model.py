"""Lefcourt Colonial Building. Madison is west, East 41st is north."""
from art import ashlar, brick, glass, metal, rectangle, window, warm

PLACE = dict(name="Lefcourt Colonial Building", group="tower",
             at=[-73.97943721, 40.75179860], angle=-29.05,
             replace=[[0, 0, 5, 5]], anchor=[12, -5, 176.7],
             view=[6, -3, 98, 17.67, 47, 136], detail=100)

BUFF = brick("bd9879")
STONE = ashlar("dfc5a3")
TRIM = "ead4af"
SHADE = "977459"
ROOF = "837971"
BLUE = "305499"
DARK = glass("35414a")
FRAME = metal("63564b")


def stories(m, ring, low, high, rows, bays, paint=BUFF):
    m.prism(ring, low, high, paint, cap=ROOF)
    step = (high-low)/rows
    for side, (wall, count) in enumerate(zip(m.walls(ring), bays)):
        if not count:
            continue
        pitch = (wall.length-1.3)/count
        width = min(1.48, pitch*.69)
        for i in range(count):
            s = .65+(i+.5)*pitch
            if m.detail:
                wall.panel(s, low+.25, width+.32, high-low-.55, SHADE, .06)
                if i and i % 2 == 0:
                    wall.box(s-pitch/2, low, .46, .36, high-low, paint)
            for j in range(rows):
                seed = (37*i+53*j+13*i*j+19*i*i+71*side+int(low)*7) % 101
                pane = warm("67584b") if seed < 7 else window("55616b") if seed < 18 else DARK
                z = low+step*(j+.22)
                wall.panel(s, z, width, step*.57, pane, .13)
                if m.detail:
                    wall.panel(s, z+step*.31, width, .09, FRAME, .19)
                    wall.panel(s, z-.15, width+.21, .15, STONE, .19)
        if m.detail:
            wall.box(wall.length/2, high-.36, wall.length, .48, .37, STONE)


def arcade(m, ring, low, high, counts, balconies=False):
    m.prism(ring, low, high, STONE if not balconies else BUFF, cap=ROOF)
    for wall, n in zip(m.walls(ring), counts):
        if not n:
            continue
        pitch = (wall.length-1)/n
        w = min(1.85, pitch*.63)
        for i in range(n):
            s = .5+pitch*(i+.5)
            h = high-low-2.85
            if m.detail:
                wall.arch(s, low+.38, w+.46, h+.36, SHADE, .07, 6)
                for j in range(1, 3):
                    wall.panel(s, low+.45+j*h/3, w, .18, FRAME, .21)
            wall.arch(s, low+.45, w, h, DARK, .14, 6 if m.detail else 3)
        for i in range(0, n+1, 2):
            s = .5+i*pitch
            if m.detail:
                wall.box(s, low, .93, .58, high-low+.36, STONE)
            else:
                wall.panel(s, low, .93, high-low, STONE, .14)
            wall.panel(s, high-1.68, .94, 1.32, BLUE, .37)
            if m.detail:
                wall.box(s, high-.36, 1.08, .79, .25, TRIM)
                wall.panel(s, high-1.35, .27, .68, "6a96c0", .43)
        if balconies:
            for s in (.5+pitch, wall.length-.5-pitch) if n > 2 else (wall.length/2,):
                wall.box(s, low-.45, 2*pitch, 1.1, .63, STONE, .34)
                if m.detail:
                    for dx in (-.7, 0, .7):
                        wall.box(s+dx*pitch, low-1.26, .43, .78, .81, SHADE, .21)


def build(m):
    # The narrow Madison wing steps twice before the taller east block.
    rear = [(-5.6,-15.1), (22.8,-15.1), (22.8,-17.2), (24.5,-17.2)]
    base = rear+[(24.5,10.2), (-31.1,10.2), (-31.1,-4.1), (-5.6,-4.1)]
    m.prism(base, 0, 6, STONE)
    for side, n in ((4, 15), (5, 4)):
        wall = m.walls(base)[side]
        pitch = wall.length/n
        for i in range(n):
            s = pitch*(i+.5)
            wall.panel(s, .24, pitch-.53, 4.96, glass("435159"), .09)
            if m.detail:
                wall.panel(s, .24, .12, 4.96, FRAME, .18)
                wall.panel(s, 3.5, pitch-.53, .17, FRAME, .18)
        wall.box(wall.length/2, 5.48, wall.length, .65, .45, TRIM)
    entry = m.walls(base)[5]
    entry.box(7.15, 3.75, 7.5, 2.5, .46, STONE, 1)
    entry.panel(7.15, .2, 3.35, 3.3, warm("73604e"), .23)
    stories(m, base, 6, 25.8, 5, [0,0,0,9,22,6,0,0], STONE)
    middle = rear+[(24.5,8.6), (-31.1,8.6), (-31.1,3.3), (-5.6,3.3)]
    stories(m, middle, 25.8, 55, 8, [10,0,0,10,22,2,10,6])
    block = rear+[(24.5,7), (-5.6,7)]
    stories(m, block, 55, 65.2, 3, [10,0,0,8,12,8])
    stories(m, rectangle(9.45,-6.55,30.1,17.1), 65.2, 74.2, 2, [10,6,12,6])
    for x in (-2.8, 21.2):
        m.box(x, 4.5, 65.2, 5.6, 5, 9, BUFF, top=ROOF, bottom=False)
        m.wall((x+2.8,7),(x-2.8,7)).row(2, 67, 5.8, 1.37, DARK, .65, .1)

    for x in (-2.8,21.2):
        m.box(x,-14.05,74.2,5.6,2.1,3,BUFF,top=ROOF,bottom=False)

    shaft = [(-.4,-13), (6.7,-13), (6.7,-10.4), (17.9,-10.4),
             (17.9,-13), (24.5,-13), (24.5,2), (17.9,2),
             (17.9,-.6), (6.7,-.6), (6.7,2), (-.4,2)]
    bays = [2,0,4,0,2,6,2,0,4,0,2,6]
    stories(m, shaft, 74.2, 141, 19, bays)
    arcade(m, shaft, 141, 150.6, bays, True)
    neck = [(3,-10.6),(4.3,-11.9),(20.3,-11.9),(21.4,-10.6),
            (21.4,-.7),(20.3,.5),(4.3,.5),(3,-.7)]
    stories(m, neck, 150.6, 153.7, 1, [0,6,0,4,0,6,0,4])
    arcade(m, rectangle(12.25,-5.5,16.1,10.4), 153.7, 165.3, [4,2,4,2])
    # Screened parapets between six tapering stone pinnacles.
    for y in (-8.9, -2.1):
        for x in (9, 15.5):
            m.box(x, y, 165.3, 4.2, .41, 4.3, FRAME, bottom=False)
        for x in (5.75, 12.25, 18.75):
            m.box(x, y, 165.3, 2.4, 2.55, 4.3, STONE, bottom=False)
            m.box(x, y, 169.6, 2.76, 2.86, .6, SHADE, bottom=False)
            m.prism(rectangle(x,y,2.35,2.45), 170.2, 176.7, STONE,
                    roof=rectangle(x,y,.24,.24))
            if m.detail:
                for z, w in ((170.7,2.49),(172.2,1.96),(174.6,1.12)):
                    m.box(x,y,z,w,w,.2,TRIM)
        if m.detail:
            for x in (9,15.5):
                for face in m.walls(rectangle(x,y,4.2,.41))[::2]:
                    for k in range(1,8):
                        face.panel(.525*k,165.3,.105,4.3,TRIM,.08)
    for x in (5.15,19.35):
        m.box(x,-5.5,165.3,.4,4.25,4.3,FRAME,bottom=False)
