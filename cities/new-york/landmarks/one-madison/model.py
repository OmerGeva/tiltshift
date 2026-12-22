"""One Madison's stacked clear glass boxes projecting off a bronze shaft."""
from art import rectangle,curtain,metal,glass,warm
PLACE=dict(name="One Madison",group="detail",order=56,
           at=[-73.9881079,40.7405184],angle=-29.15,view=[-2,6,100,17.04,57,-151],
           replace=[[0,0,19,30]],detail=24)


def build(m):
    m.box(6.27,-19.48,0,10.31,32,17.65,curtain("9c917e"),top="c9b4a6")
    m.box(-2.6,8.84,0,23.06,31.11,14.56,"aa8875",top="c4b8ad")
    m.box(-2.85,11.84,14.56,17.72,20.7,170.94,curtain("967c6a"))
    m.box(-2.85,11.84,185.48,17.72,20.7,5.81,"42484e")
    m.box(-3.16,11.84,191.28,9.42,11.26,1.34,"646262")
    for i in range(7):
        lo=16+i*22.12
        m.box(-3.01,23.09,lo,14.22,3.96,20.84,curtain("7ea9ba"),top="a6b3b5")
        if m.detail:
            for j in range(6):
                m.box(-3.01,23.08,lo+3.49*j,14.47,4.06,.26,metal("c3d2d4"))
