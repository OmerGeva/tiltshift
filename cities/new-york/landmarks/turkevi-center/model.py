"""Türkevi Center at the corner of First Avenue and East 46th."""
from art import glass, metal, window, ashlar, along, floodlit

PLACE = dict(name="Türkevi Center", at=[-73.9685419, 40.7513958], angle=-29,
             group="tower", view=[2, 3, 84, 17.39, 61, -96], detail=84,
             anchor=[3, 3, 171], replace=[[0, 1, 14, 10]])

FRAME = metal("365263")
SILVER = metal("bccad0")
STONE = ashlar("f1e5d0")
DECK = "919795"
BASE = [(-22,-17.6), (-3.9,-17.6), (-3.9,-5.9), (26.8,-5.7),
        (26.8,10.7), (26.3,12), (25,12.55), (-21.55,12.55)]


def skin(m, ring, bottom, top, floors):
    step = (top-bottom)/floors
    for i, w in enumerate(m.walls(ring)):
        width = w.length
        bays = max(1, round(width/1.85))
        pitch = width/bays
        tint = glass(("467287", "55859c", "6397b2", "729fb6", "6493ae",
                      "51839f", "47748c", "466a7c")[i % 8])
        w.panel(width/2, bottom, width, top-bottom, tint, 0)
        for j in range(floors):
            z = bottom+j*step
            w.panel(width/2, z, width, .24, FRAME, .07)
            if m.detail:
                w.panel(width/2, z+.27, width, .45, glass("456c80"), .06)
            for k in range(bays):
                room = (k//2*17 + j*31 + i*13 + j*j*3 + i*j*5) % 43
                if room < 7 and width > 2:
                    w.panel((k+.5)*pitch, z+.85, pitch-.2, step-1.16,
                            window("7195a2"), .09)
        if m.detail:
            for k in range(bays):
                w.panel(k*pitch+.055, bottom, .11, top-bottom, FRAME, .14)
    m.cap(ring, top, DECK)


def podium(m):
    skin(m, BASE, 0, 24, 5)
    # Deep limestone portal and recessed glazed entrance on First Avenue.
    for y in (-4, 8):
        m.box(27.25,y,0,1.5,2.3,21.5,STONE)
    m.box(27.25,2,21.5,1.5,14.3,2.55,STONE)
    m.box(27.7,2,4.2,3.1,9,.38,SILVER)
    for y in (-1,2,5):
        m.box(27.05,y,0,.32,2.8,4.2,glass("284757"))
    # A separate screen spanning alternating broad and narrow openings.
    w = m.wall((25,12.55),(-21.55,12.55))
    for j in range(5):
        z = j*4.8
        w.box(23.25,z+.05,46.5,.39,1.06,SILVER,.48)
        if m.detail:
            for k in range(62):
                x = k*.75
                for sign in (-1,1):
                    a = w.pt(x,z+.13 if sign>0 else z+1,.75)
                    b = w.pt(x+.75,z+1 if sign>0 else z+.13,.75)
                    m.beam(a,b,.052,FRAME,3)
    for x in (1,9,15,24,30,39,45.5):
        w.box(x,0,1.45,.42,24,SILVER,.49)
        if m.detail:
            for k in range(4):
                w.panel(x-.54+.36*k,0,.12,24,FRAME,.76)
    m.box(5,14,4.8,11,3,.45,FRAME)
    m.box(-13,-11,24,14,9,5,glass("527280"),top=DECK)
    for x in (-17,-13,-9):
        m.box(x,-11,29,3,5,1.5,SILVER,top=FRAME)


def crown(m, ring):
    # The two glass sails part above the southeast corner.
    rim = [(-6,-5,171), (2,-5,169), (9,-5,165), (15,-5,158),
           (19,-5,151), (20,-5,145), (21,-2,150), (22,2,154),
           (22,6,158), (21,9,161), (19,11,163), (16,12,165), (-6,12,171)]
    trim = floodlit("e8e6dc")
    for a,b in zip(rim,rim[1:]+rim[:1]):
        m.quad((*a[:2],144), (*b[:2],144), b, a, glass("59849a"))
        m.beam(a,b,.41,trim,6)
        if m.detail:
            w = m.wall(a[:2],b[:2])
            n = max(1,round(w.length/1.8))
            for k in range(n):
                p = along(a,b,k/n)
                w.panel(w.length*k/n+.08,144,.15,p[2]-144,FRAME,.11)
    m.box(1,3,144,11,11,18,metal("768892"),top=DECK)
    m.box(-1,3,162,6,7,6.55,SILVER,top=FRAME)
    for p,q in [(rim[1],rim[10]),(rim[2],rim[9]),(rim[3],rim[8]),
                (rim[3],rim[10]),(rim[2],rim[8]),(rim[4],rim[7])]:
        m.beam(p,q,.32,SILVER,5)


def build(m):
    podium(m)
    lower = [(-20,-5.4),(24,-5.4),(25,4),(25,9),(24,11),(22,12.25),(-20,12.25)]
    skin(m, lower, 24, 76, 12)
    shaft = [(-6,-5),(20,-5),(21,-2),(22,2),(22,6),(21,9),(19,11),(16,12),(-6,12)]
    skin(m, shaft, 76, 144, 18)
    for z in (76, 76+12*68/18, 76+16*68/18):
        m.box(10,12.1,z,11,.42,3.6,glass("203746"))
        m.box(10,12.55,z,11.3,1,.28,SILVER)
        m.box(10,12.94,z+.28,11.3,.13,.88,glass("527587"))
    for y in (-2,3,8):
        m.box(-14,y,76,8,3,1.35,SILVER,top=FRAME)
    crown(m, shaft)
