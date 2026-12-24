"""Lumen LIC. Local Y follows 23rd Street toward Queens Plaza."""
from art import brick, glass, metal, window, lit

BASE = [(-23.85,-58.45), (31.4,-39), (31.4,19.2), (11.34,19.2),
        (11.34,43.87), (9,43.87), (9,52.14), (-24.69,51.77)]
PLACE = dict(name="Lumen LIC", at=[-73.9439833,40.7487598], angle=-33.7,
             group="building", view=[0,0,107,17.02,61,94],
             detail=65, replace=[BASE])

COPPER = metal("a46b50")
FRAME = metal("543e39")
SCREEN = metal("394553")
LOBBY = glass("385163")


def podium(m):
    m.prism(BASE, -.8, 17.6, brick("985e4d"), cap="beb2a0")
    for side, w in enumerate(m.walls(BASE)):
        length = w.length
        w.box(length/2, 17.55, length, .48, .65, brick("844d3e"))
        if length < 4:
            continue
        n = max(1, round(length/8.8))
        pitch = length/n
        for i in range(n):
            s = (i+.5)*pitch
            door = side in (0,1) and i == n//2
            width = pitch-1.05
            w.panel(s, .18, width, 8.9, LOBBY)
            w.panel(s, 11, width, 5.28, FRAME if side != 7 or i > 6 else glass("74939f"))
            w.panel(s, 4.9, width, .64, FRAME, .12)
            if door:
                w.box(s, 5.3, width+1, 3.2, .4, COPPER, 1.3)
                w.panel(s, 1, 3.6, 3.6, window("d6aa78"), .1)
            if m.detail:
                w.box(s-width/2, .1, .33, .55, 9.4, brick("b1745e"), .18)
                for j in range(1,5):
                    w.panel(s+width*(j/5-.5), .2, .12, 8.8, FRAME, .16)
                for j in range(11):
                    w.panel(s+width*((j+.5)/11-.5), 11, .16, 5.28, COPPER, .14)
    # Terrace beds along the street ends of the podium.
    for x,y in [(-15,39),(-5,39),(-15,-39),(0,-37),(14,-35),(25,10)]:
        m.box(x,y,17.6,7,2.6,.7,"877364")
        for i in range(3):
            m.column(x+2*i-2,y,18.3,1.15,1+(i%2)*.75,("647946","788c50","536f48")[i],7)


def facade(m, w, face, top):
    length = w.length
    bays = round(length/3.25)
    pitch = length/bays
    step = (top-17.6)/62
    w.panel(length/2,17.6,length,top-17.6,glass("607f96"),0)
    for i in range(bays):
        s = (i+.5)*pitch
        if m.detail:
            w.panel(s,17.6,pitch-.14,top-17.6,
                    glass(("56798f","608197","50718b","68889d")[i%4]),.055)
            w.panel(s,17.6,.09,top-17.6,SCREEN,.12)
        for floor in range(62):
            seed = (i*73 + floor*41 + face*67 + i*floor*17 + floor**2*7 + i**2*19) % 113
            if seed < 13:
                w.panel(s,18.1+step*floor,pitch-.48,step-1,
                        window(("b2906b","ccac83","82929f")[seed%3]),.16)
    if m.detail:
        for floor in range(62):
            w.panel(length/2,17.6+step*floor,length,.46,glass("374f66"),.125)
    for s in (.32,length-.32):
        w.box(s,17.6,.64,.38,top-17.6,COPPER,.12)


def build(m):
    podium(m)
    # Staggered glass volumes with narrow bronze returns.
    plate = [(-18,-23),(-3,-23),(-3,-29),(12,-29),
             (12,22),(-3,22),(-3,28),(-18,28)]
    for face,w in enumerate(m.walls(plate)):
        facade(m,w,face,218)
        half = w.length/2
        w.panel(half,218,w.length,7.5,SCREEN,0)
        w.panel(half,218,w.length,.23,lit("efb175"),.1)
        w.box(half,225,w.length,.48,.6,COPPER)
        if m.detail:
            for i in range(round(w.length/.65)):
                w.panel(.32+i*.65,218.3,.14,6.7,metal("76818a"),.09)
    m.cap(plate,225.5,"777e81")
    m.box(-3,0,225.5,16,26,3.9,SCREEN,top="949c9e")
    if m.detail:
        for y in range(-11,12,2):
            m.box(-3,y,229.4,14,.4,.1,metal("596168"))
    # Faceted projecting balconies on the eastern glass wall.
    for i in range(12):
        z = 17.6+(43+i)*200.4/62
        lip = [(11.95,-22),(13.25,-22),(14,-21.25),(14,-17.75),
               (13.25,-17),(11.95,-17)]
        m.prism(lip,z,z+.26,FRAME,bottom=True)
        m.prism(lip,z+.26,z+1.24,glass("283f51"),cap=False)
        if m.detail:
            m.prism(lip,z+1.24,z+1.34,metal("a7adae"),cap=False)
