"""The Jersey City riverfront tower. Stepped silver glazing and an open crown."""
from art import (rectangle, glass, curtain, metal, washed,
                 glow, lit)

PLACE = dict(name="30 Hudson Street", at=[-74.03381283,40.71301161],
             angle=-5.74, order=8, group="tower", anchor=[0,0,239],
             view=[-7,0,116,16.61,58,-61], detail=91,
             replace=[[-15.83,-.87,102,71]], clear=[[-11,-.67,99,67]])
SILVER = metal("bfd3d5")
ZINC = metal("91acba")
RIM = "d8e4e2"
NICKEL = metal("42718a")
DUSK = glass("3e697c")
REVEAL = "435962"
PEARL = washed("bad6d0")
GLASS = curtain("70adbd")
OPAL = curtain("8ab7bf")


def plate(w,d):
    a,b=w*.5,d*.5
    return [(-.56*a,-b),(.56*a,-b),(.88*a,-.899*b),
            (a,-.59*b),(a,.59*b),(.88*a,.899*b),
            (.56*a,b),(-.56*a,b),(-.88*a,.899*b),
            (-a,.59*b),(-a,-.59*b),(-.88*a,-.899*b)]


def floors(m,w,d,z,end,n):
    ring = plate(w,d)
    step = (end-z)/n
    for i,wall in enumerate(m.walls(ring)):
        half = wall.length*.5
        wall.panel(half,z,wall.length,end-z,GLASS if i%3==0 else OPAL,0)
        # The opposite faces have a broad fluted center bay.
        wall.box(.08,z,.41,.37,end-z,ZINC,.08)
        wall.panel(half,end-.71,wall.length,.71,SILVER,.19)
        if m.detail:
            count = max(2,round(wall.length/1.525))
            for j in range(1,count):
                wall.panel(j*wall.length/count,z,.112,end-z,RIM,.086)
            for j in range(n):
                wall.panel(half,z+step*j+.41,wall.length,.44,SILVER,.107)
        if i%3==0:
            for s in (-1,1):
                wall.box(half+s*(half-1.02),z,.33,.71,end-z,SILVER,.29)
    m.cap(ring,end,"a9b5b6")


def crown(m):
    # Three inset tiers. The last is a ventilated glass screen with an
    # open center around recessed equipment.
    for w,d,z,end,rows in ((59.58,54.8,189.12,210.08,5),
                           (55.7,51.12,210.08,225.77,4)):
        floors(m,w,d,z,end,rows)
    rim = plate(50.38,45.83)
    m.prism(rim,225.77,237.88,PEARL,"879fa2")
    m.cap(plate(31.84,28.63),237.94,REVEAL)
    for i,w in enumerate(m.walls(rim)):
        h = w.length*.5
        w.box(h,237.17,w.length+.12,.52,.72,SILVER,.156)
        w.box(h,225.9,w.length+.04,.48,.35,glow("f2f9de"),.145)
        if m.detail:
            for j in range(10):
                w.box(h,226.6+1.06*j,w.length,.34,.25,NICKEL,.26)
        for j in range(round(w.length/3.3)):
            w.box(j*3.3,226,.19,.69,11.68,ZINC,.165)
        if i%3==0:
            m.light(*w.xy(h,1.36),232,17,"ffe5ad")
    for i in (-1,1):
        m.box(i*11.38,0,237.98,5.31,20,.46,ZINC,top="647786")
        for j in (-1,0,1):
            m.column(i*11.38,6*j,238.44,2.11,.24,REVEAL,14)
        m.column(i*16.19,-16.2,237.88,.19,.59,lit("fc784b"),7)
    if m.detail:
        m.column(4,11,237.98,.13,3.33,ZINC,5)


def build(m):
    # Low trading floors extend to the west.
    m.box(-45.76,2.47,-3.1,36.95,57.95,39.02,GLASS,top="b0bcc1",bottom=False)
    m.box(-47.35,10.46,35.92,21.7,37.76,6.95,metal("8a9ea3"),top="d1d7d6")
    for side in (-1,1):
        for j in range(3):
            m.box(-47.41+side*4.57,-.16+10.2*j,42.87,7.73,8.57,1.25,REVEAL,top=ZINC)
    m.prism(plate(64.14,59.23),-3,10.51,DUSK)
    m.box(0,-32.36,-2.1,36.3,7.92,11.67,glass("5c8994"),top=SILVER)
    floors(m,64.14,59.23,10.51,189.12,40)
    for w in m.walls(plate(64.14,59.23)):
        for z in (52.23,128.36):
            w.panel(w.length*.5,z,w.length,7.04,DUSK,.193)
            for j in range(4):
                w.panel(w.length*.5,z+1.6*j,w.length,.43,ZINC,.275)
        if m.detail:
            count=max(1,round(w.length/4.18))
            for j in range(count):
                w.box(j*w.length/count,0,.47,.67,10.7,RIM,.26)
    for w in m.walls(rectangle(-45.76,2.47,36.95,57.95)):
        for j in range(7):
            w.panel(w.length*.5,4.3+5.14*j,w.length,.78,SILVER,.13)
    crown(m)
    if m.detail:
        m.box(34,1.14,6.39,7.12,24.11,.66,SILVER)
        m.box(37.5,1.14,6.28,.14,23.98,.19,lit("ffda92"))
        for i in range(5):
            m.light(33,12.4*i-24,5.55,12.61,"ffc68a")
        for y in (-25,23):
            m.light(-56,y,5,9,"ffc784")
