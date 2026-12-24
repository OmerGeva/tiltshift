"""The Maybury, with folded copper-coloured bays opening up towards the sky."""
from art import glass, metal, window, rectangle

PLACE = dict(name="The Maybury", at=[-73.99591, 40.75851], angle=-29,
             group="tower", view=[0, -4, 79, 17.35, 56, 55], detail=95,
             anchor=[-2, 1, 158.5], replace=[[0, 0, 14, 20]])

BASE = [(-12.6,-27), (17.3,-27), (17.3,-4.4), (8,-4.4), (8,33), (-12.6,33)]
SHAFT = [(-12.6,-22), (13,-22), (13,-4.4), (8,-4.4), (8,12), (-12.6,12)]
RUST = metal("a95640")
EDGE = metal("d28a66")
IRON = metal("493b39")
BLUE = glass("456076")
ROOM = window("536b78")


def tier(m, ring, z, top, floors, first, gather, podium=False):
    m.prism(ring, z, top, BLUE, metal("8b8781"))
    h = (top-z)/floors
    for side, wall in enumerate(m.walls(ring)):
        length = wall.length
        count = round(length/3.75)
        bay = length/count
        west = side == len(ring)-1
        for j in range(count):
            s = (j+.5)*bay
            lobby = podium and west and j in (12, 13)
            corner = j == 0 and not podium and side in (0, 3, 5)
            if lobby or corner:
                wall.panel(s, z, bay, top-z, glass("6992a7"), .075)
            for i in range(floors):
                level = first+i
                occupied = (level*19+j*37+side*11+level*j*7+level**2+5*j*j)%53 < 12
                if occupied and not lobby:
                    wall.panel(s, z+i*h+.32, bay-.85, h-.92, ROOM, .15)
            if m.detail:
                wall.panel(s+.13*bay, z, .09, top-z, IRON, .19)
            if lobby or corner:
                continue
            # Two sloping cheeks form a vertical fold along the window reveal.
            x = j*bay
            if m.detail:
                for a,b,u,v,c in [(0,.22,.03,.45,EDGE),(.22,.64,.45,.04,RUST)]:
                    m.quad(wall.pt(x+a,z,u), wall.pt(x+b,z,v),
                           wall.pt(x+b,top,v), wall.pt(x+a,top,u), c)
            else:
                wall.panel(x+.32,z,.64,top-z,RUST,.23)
        for i in range(1, floors+1):
            major = i%gather == 0 or i == floors
            if not major and not m.detail:
                continue
            width = .52 if major else .27
            for start,end in ([(0,12*bay),(14*bay,length)] if podium and west else [(0,length)]):
                wall.panel((start+end)/2,z+h*i-width,end-start,width,
                           RUST if major else IRON,.48 if major else .12)
                if major and m.detail:
                    wall.panel((start+end)/2,z+h*i-.08,end-start,.08,EDGE,.52)


def build(m):
    m.prism(BASE, 0, 5, glass("324957"), cap=False)
    for wall in m.walls(BASE):
        n = round(wall.length/3.75)
        wall.row(n, .4, 3.9, wall.length/n-.4,
                 lambda j: ROOM if j%4 == 1 else glass("64808a"))
        for j in range(n):
            wall.box(j*wall.length/n+.12, 0, .24, .35, 5, IRON)
    tier(m, BASE, 5, 29, 7, 2, 1, True)
    tier(m, SHAFT, 29, 41.6, 4, 9, 1)
    tier(m, SHAFT, 41.6, 89, 15, 13, 1)
    tier(m, SHAFT, 89, 120.6, 10, 28, 2)
    tier(m, SHAFT, 120.6, 139.6, 6, 38, 3)
    m.box(-2, 1, 139.6, 18, 20, 7, glass("59798b"), top=False)
    # Overhanging cap shelters the lounge terrace.
    m.box(-2.3, 0, 146.6, 20.6, 24, .5, RUST, top=False)
    crown = rectangle(-2.3, 0, 20.6, 24)
    m.prism(crown, 147.1, 158.5, glass("314459"), metal("60636a"))
    for wall in m.walls(crown):
        n = round(wall.length/3.4)
        for j in range(n):
            wall.box(.25+j*wall.length/n,147.1,.5,.52,11.4,RUST)
        wall.panel(wall.length/2,158,wall.length,.5,EDGE,.32)
    m.box(-13.9,-15.75,4.45,3.6,7.5,.55,RUST)
    for wall in m.walls(rectangle(-2,1,18,20)):
        wall.row(6,140,5.8,2.6,lambda j: ROOM if j in (1,4) else BLUE)
    if m.detail:
        for wall in m.walls(SHAFT):
            wall.panel(wall.length/2,139.6,wall.length,1.1,glass("83a4ae"))
        for x in (-7, 3):
            m.box(x,1,158.5,5,12,.32,IRON)
            for y in (-3,1,5):
                m.column(x,y,158.82,1.65,.35,metal("979999"),12)
        for x in (-10,5):
            m.box(x,23,29,1.4,15,.6,IRON)
            for y in range(17,31,3):
                m.column(x,y,29.6,.88,1.1,"618253",7)
        for y in (-19,-12):
            m.box(-15,y,0,.18,.18,4.45,IRON)
            m.light(-14,y,4.25,5,"ffcb90",True)
