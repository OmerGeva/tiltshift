"""330 Madison. Madison faces +X, East 43rd faces +Y."""
from art import glass, metal, window, warm

PLACE = dict(name="Sperry & Hutchinson Building", at=[-73.97940885, 40.75333016],
             angle=-28.93, group="tower", replace=[[0, 0, 48, 59]],
             view=[-3, 0, 84, 17.48, 42, -110], detail=45)

BASE = [(-24.2,-30.4),(25.8,-30.4),(25.8,30),(-24.2,30)]
STEP = [(-24.2,-30.4),(25.8,-30.4),(25.8,4.5),(18.9,4.5),
        (18.9,23.7),(-24.2,23.7)]
MID = [(-24.2,-23.6),(18.9,-23.6),(18.9,23.7),(-24.2,23.7)]
HIGH = [(-24.2,-23.6),(18.9,-23.6),(18.9,4.5),(4.6,4.5),
        (4.6,17.3),(-12.2,17.3),(-12.2,11),(-20.6,11),(-20.6,4.5),(-24.2,4.5)]
SHAFT = [(-12.2,-17.5),(4.6,-17.5),(4.6,17.3),(-12.2,17.3),
         (-12.2,11),(-20.6,11),(-20.6,-11.3),(-12.2,-11.3)]
INNER = [(-11.5,-16.8),(3.8,-16.8),(3.8,16.5),(-11.5,16.5),
         (-11.5,10.2),(-19.8,10.2),(-19.8,-10.5),(-11.5,-10.5)]
STEEL = metal("b0c7ca")
FRAME = metal("354958")
VENT = metal("273b49")
DECK = "909d9f"


def offices(m, ring, low, top, floors, seed):
    upper = low >= 56.8
    pane = glass("7099b1" if upper else "366477")
    m.prism(ring, low, top, pane, DECK)
    pitch = (top-low)/floors
    for side, w in enumerate(m.walls(ring)):
        length = w.length
        count = max(2, round(length/1.55))
        bay = length/count
        for i in range(floors):
            z = low+i*pitch
            w.panel(length/2, z+.05, length, .65 if upper else .87,
                    glass("60849e" if upper else "274e60"), .045)
            if m.detail:
                w.panel(length/2, z+.02, length, .105, FRAME, .09)
            for j in range(count):
                key = (seed+side*127+i*47+j*31+i*j*17+j*j*3) % 101
                if key < 15:
                    tint = warm("99adac") if key < 5 else window("86a6b5")
                elif m.detail and key < 39:
                    tint = glass("81a9bd" if upper else "477689")
                else:
                    continue
                w.panel((j+.5)*bay, z+1.02, bay-.16, pitch-1.2, tint, .065)
        if m.detail:
            for j in range(1,count):
                w.panel(j*bay, low, .075 if upper else .135, top-low,
                        FRAME if upper else STEEL, .13)
            for j in range(0,count,4):
                w.panel(j*bay+.09, low, .16, top-low, STEEL, .16)
        w.panel(length/2, top-.22, length, .21, STEEL, .095)


def storefront(m):
    m.prism(BASE, -1, 7.6, glass("233d4c"), False)
    for side,w in enumerate(m.walls(BASE)):
        width = w.length
        w.panel(width/2, 7, width, .57, VENT, .09)
        spacing = width/round(width/3)
        for j in range(round(width/3)):
            w.panel((j+.5)*spacing, .38, 2.72, 6.35, glass("547786"), .055)
            if m.detail:
                w.panel((j+.5)*spacing, 3.6, 2.72, .13, FRAME, .12)
        if side == 1:
            for j in (-1,0,1):
                w.panel(30.4+j*5, .1, 5, 6.73, warm("e0d6bf"), .2)
                if m.detail:
                    w.panel(30.4+j*5, .12, 3.8, 3.2, glass("799296"), .26)
                    w.panel(30.4+j*5, .12, .12, 6.65, STEEL, .32)
            for s in (-7.5,-2.5,2.5,7.5):
                w.box(30.4+s, 0, .96, .54, 7, metal("20292f"), .22)
            w.box(30.4, 3.43, 15.6, 2.8, .22, STEEL, 1.42)


def crown(m):
    m.sides(SHAFT, 151.4, SHAFT, 162.2, glass("86abbe"))
    m.sides(INNER[::-1], 151.4, INNER[::-1], 162.2, FRAME)
    m.cap(SHAFT, 162.2, STEEL, [INNER[::-1]])
    for side,w in enumerate(m.walls(SHAFT)):
        mid = w.length/2
        if side in (0,1,2,5):
            w.panel(mid, 151.65, w.length-3, 3.5, VENT, .08)
            if m.detail:
                for j in range(4):
                    w.panel(mid, 151.8+j*.88, w.length-3, .19, STEEL, .13)
        if m.detail:
            w.row(round(w.length/1.55), 155.4, 6.8, .09, STEEL, out=.16)
            for z in (155.4,158.8,161.96):
                w.panel(mid, z, w.length, .14, STEEL, .12)
    m.box(-18.4, -.15, 151.4, 2.7, 20.4, 2.9, STEEL, bottom=False)
    if m.detail:
        for y in (-8,0,8):
            m.box(-4,y,151.4,6,6,2.1,FRAME,top=STEEL,bottom=False)
            m.column(-4,y,153.5,2.2,.25,VENT,12)


def build(m):
    storefront(m)
    offices(m, BASE, 7.6, 47.2, 11, 13)
    offices(m, STEP, 47.2, 56.8, 3, 49)
    offices(m, MID, 56.8, 67.3, 3, 71)
    offices(m, HIGH, 67.3, 78.8, 3, 86)
    offices(m, SHAFT, 78.8, 151.4, 19, 32)
    crown(m)
