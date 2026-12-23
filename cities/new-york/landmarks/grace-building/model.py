"""Curving white travertine piers rise from the north side of Bryant Park."""
from art import ashlar, curtain, rectangle, warm
from architecture import arcade, mechanical, ribbon

PLACE = dict(name="W. R. Grace Building", at=[-73.98266993, 40.75469338], angle=-28.838,
             group="tower", order=104, detail=84, view=[0, 0, 103.8, 17.07, 57.0, 12],
             anchor=[0, 0, 192.3], replace=[[0.53, -0.25, 9, 9]])


def build(m):
    stone = ashlar("eee9d9")
    glasswall = curtain("445965")
    arcade(m,rectangle(0,0,64.5,54),6.2,stone,warm("46505c"),bay=5.43)
    # Sample the skirt in short storey-height sections, leaving the
    # vertical portion as one surface behind the stone grid.
    depths = [(6.2,28.3),(9.5,26.4),(13.3,24.6),(17,23),(20.8,21.6),
              (24.8,20.4),(28.5,19.5),(32.3,18.9),(36,18.4),(43.6,18.2),
              (51.2,18.1),(192.3,18.1)]
    for (z,d0),(top,d1) in zip(depths,depths[1:]):
        lo,hi = rectangle(0,0,64.5,2*d0),rectangle(0,0,64.5,2*d1)
        m.sides(lo,z,hi,top,glasswall)
        for side in (0,2):
            w,v = m.walls(lo)[side],m.walls(hi)[side]
            for j in range(13):
                u = .69+j*5.26
                width = .78 if j in (0,12) else .45
                m.quad(w.pt(u-width,z,.27),w.pt(u+width,z,.27),
                       v.pt(u+width,top,.27),v.pt(u-width,top,.27),stone)
        if m.detail or top-z<12:
            ribbon(m,lo,hi,z,top,max(1,round((top-z)/3.81)),stone,1.15,.14,far=1)
    for s in (-1,1):
        m.box(s*32.3,0,6.2,.58,36.4,186.1,stone,bottom=False)
        for i in range(4):
            y = (i-1.5)*8.94
            m.box(s*32.7,y,7,.26,7.7,182,glasswall,bottom=False)
        for j in range(1,49 if m.detail else 13):
            z = 6.2+j*(3.78 if m.detail else 15.12)
            m.box(s*32.82,0,z,.25,36.2,1.18,stone,bottom=False)
    rim = rectangle(0,0,65,36.6)
    m.edge(rim,191.6,.72,stone,5)
    m.cap(rim,187.1,"afa79c")
    mechanical(m,-19,0,187.1,17,28,4.7,"9c9a93",vents=2)
    mechanical(m,13,-.9,187.1,14,18,4.3,"adaaa3")
