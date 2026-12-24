"""399 Park Avenue. Local west is the Park Avenue frontage."""
from art import glass, metal, rectangle, warm

PLACE = dict(name="399 Park Avenue", at=[-73.97149544, 40.75900545],
             angle=-29.05, group="tower", detail=84, replace=[[0, 0, 8, 8]],
             anchor=[-29, 5, 162], view=[-15, 0, 77, 17.36, 42, 147])

ALUMINUM = metal("e0e5e4")
SILL = metal("99aab5")
BLUE = glass("33546c")
DECK = "c3c7c3"


def offices(m, ring, bottom, top, floors):
    m.prism(ring, bottom, top, BLUE, cap=DECK, bottom=bottom == 6)
    step = (top-bottom)/floors
    for side, wall in enumerate(m.walls(ring)):
        n = max(1, round(wall.length/7.15))
        bay = wall.length/n
        for i in range(floors):
            z = bottom + step*i
            wall.panel(wall.length/2, z, wall.length, step*.34, SILL, .06)
            if m.detail:
                wall.panel(wall.length/2, z, wall.length, .14, ALUMINUM, .11)
            for j in range(n):
                key = (i*71 + j*37 + side*107 + int(bottom*10)) % 257
                key = key*key % 257
                if key < 52:
                    wall.panel((j+.5)*bay, z+step*.35, bay-.94, step*.61,
                               warm("f7cd96" if key < 32 else "c9dbe0"), .08)
                elif m.detail and key > 190:
                    wall.panel((j+.5)*bay, z+step*.35, bay-.94, step*.61,
                               glass("486780"), .08)
        for j in range(n+1):
            s = j*bay
            if j in (0, n):
                s += .22 if j == 0 else -.22
            width = .44 if j in (0, n) else .83
            if m.detail:
                wall.box(s, bottom, width, .42, top-bottom, ALUMINUM, .15)
                if j < n:
                    for k in range(1, 5):
                        wall.panel(j*bay+k*bay/5, bottom, .105, top-bottom, SILL, .16)
            else:
                wall.panel(s, bottom, width, top-bottom, ALUMINUM, .23)


def build(m):
    # Each successive floor plate includes the west shaft up to the setback.
    base = [(-54.4,-30.9),(59,-30.9),(59,28.9),(-54.4,28.9),
            (-54.4,19.6),(-61.5,19.6),(-61.5,-8.4),(-54.4,-8.4)]
    m.box(2,-1,-1,110,57,7,glass("203f50"))
    m.box(-56,5.6,-1,7,25,7,glass("29495a"))
    for wall in m.walls(base):
        n = round(wall.length/7.15)
        for i in range(n):
            x,y = wall.xy((i+.5)*wall.length/n, -.45)
            if m.detail:
                m.column(x,y,-1,.54,7,ALUMINUM,10)
            else:
                m.box(x,y,-1,1,1,7,ALUMINUM,top=False,bottom=False)
    m.box(-62,5.6,4.45,7,17,.48,SILL)
    m.box(-62,5.6,4.93,7.2,17.2,.16,ALUMINUM)
    for j in range(5):
        m.box(-59.6, .4+j*2.6, .2, .25, 2.28, 4, warm("cfb68e"))
    offices(m, base, 6, 26.3, 5)
    mid = [(-48.6,-22),(51.9,-22),(51.9,19.6),(-61.5,19.6),
           (-61.5,-8.4),(-48.6,-8.4)]
    offices(m, mid, 26.3, 49.5, 6)
    offices(m, rectangle(-28.9,5.6,65.2,28), 49.5, 149.6, 26)

    # Fluted metal screen enclosing a sunken service court.
    for wall in m.walls(rectangle(-28.9,5.6,65.2,28)):
        n = round(wall.length/7.15)
        wall.box(wall.length/2,149.6,wall.length,.48,11.6,metal("849baa"),-.24)
        for j in range(n*5):
            if j%5 == 0 or m.detail:
                wall.panel(j*wall.length/(n*5)+.2,149.6,
                           .69 if j%5 == 0 else .15,11.6,ALUMINUM,.1)
    m.box(-30.4,5.6,149.6,23.5,20,9.4,SILL)
    m.box(-30.4,5.6,159,23.5,8.9,2.9,metal("637783"),top=DECK)
    if m.detail:
        for x in (-51,-10):
            for y in (0,6,12):
                m.box(x,y,149.6,6,5,2,SILL)
                m.column(x,y,151.6,2,.3,metal("45535c"),12)

    for y,h in [(-24.6,30.2),(22.5,31.1)]:
        m.box(1.3,y,26.3,87,5,h-26.3,metal("687f8a"))
        if m.detail:
            for j in range(16):
                m.box(-39+j*5.35,y,h,4,3,.28,SILL)
    for y in (-29,27):
        m.box(1,y,26.3,108,1.1,.75,"77954f")
    m.box(24.85,-.9,49.5,34,32.2,5.1,glass("305761"))
    m.box(24.85,-.9,54.6,35,33,.4,ALUMINUM,top="90a957")
    for wall in m.walls(rectangle(24.85,-.9,34,32.2)):
        wall.row(12,49.5,5.1,.2,ALUMINUM)
    for x in (7,46):
        for y in (-18,-11,-4,3,10,17):
            m.box(x,y,49.5,2,4,.7,"789451")
            if m.detail:
                m.column(x,y,50.2,.17,1.8,"796448",6)
                m.column(x,y,51.6,1.2,2.3,"638957",8,.8)
