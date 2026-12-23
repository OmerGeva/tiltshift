"""A ceramic veil extends past the roof to frame a slender central mast."""
from art import ceramic, curtain, metal, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="The New York Times Building", at=[-73.98971132, 40.75592859], angle=-28.797,
             group="tower", order=85, detail=84, view=[-36.5, 0, 153.0, 16.64, 55.0, -33],
             anchor=[-36.5, 0, 319], replace=[[1.88, 0.24, 9, 9]])

SITE = [(60.6, 27.5), (59.7, 28.6), (-13.0, 28.6), (-13.0, 23.9), (-28.5, 23.9), (-28.5, 29.7),
        (-46.7, 29.7), (-46.7, 24.3), (-60.6, 24.3), (-60.6, -21.1), (-46.1, -21.1), (-46.1,
        -28.9), (-27.7, -28.9), (-27.7, -20.0), (-11.7, -20.0), (-11.7, -29.7), (40.7, -29.7),
        (40.7, -27.1), (46.7, -27.1), (46.7, -28.4), (60.6, -28.4)]


def build(m):
    white = ceramic("e6e5df")
    silver = metal("b4c3ca")
    arcade(m, SITE, 8, silver, warm("4c6575"), bay=6.4, margin=.11)
    facade(m, SITE, 8, 28, curtain("6b8ca0"), white, bay=2.5, floors=4)
    # Cross-shaped shaft with the north and south screens at its tips.
    plan = [(-59.6,-20.9),(-46,-20.9),(-46,-28.5),(-28.4,-28.5),(-28.4,-19.9),
            (-13,-19.9),(-13,22.9),(-28.8,22.9),(-28.8,28.5),(-46.2,28.5),
            (-46.2,23.4),(-59.6,23.4)]
    m.prism(plan,28,228,curtain("688397"),"b4b8b5")
    for i,w in enumerate(m.walls(plan)):
        if i not in (2,5,8,11):
            w.panel(w.length/2,28,.43,200,silver,.16)
            continue
        count = 100 if m.detail else 50
        for j in range(count):
            z = 28+j*200/count
            w.panel(w.length*.5, z, w.length-3, .59 if m.detail else .95, white,.72)
        bays = round(w.length/3.6)
        for j in range(1,bays):
            u = j*w.length/bays
            w.box(u,28,.19,.32,232,silver,.51)
        # Open slatted veil above the occupied floors.
        for j in range(16 if m.detail else 8):
            w.panel(w.length*.5,228+j*(2 if m.detail else 4),w.length-3,.62,white,.73)
        w.panel(w.length/2,259.6,w.length-3,.4,washed("cbe6f1"),.75)
        if i%2:
            for j in range(10):
                a,b = 2.1,w.length-2.1
                m.beam(w.pt(a,28+20*j,1),w.pt(b,48+20*j,1),.25,silver,4)
                m.beam(w.pt(b,28+20*j,1),w.pt(a,48+20*j,1),.25,silver,4)
    mechanical(m,-36.5,0,228,16,22,10,"75838b",vents=0)
    m.column(-36.5,0,238,1.18,81,silver,10,.25)
    for j in range(4):
        m.column(-36.5,0,282+j*10,1.04-.14*j,.51,washed("ffc798"),8)
    m.light(-36.5,0,319,4,"ff7357",True)
    mechanical(m,37,0,28,26,15,4.3,"8e9c9d",vents=3)
