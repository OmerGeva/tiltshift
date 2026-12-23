"""Classical Revival temple on a clipped corner."""
from art import warm, ashlar, metal, washed, glass
from architecture import bays, pillar, mechanical
from details import pediment, flag

PLACE = dict(
    name='National Museum of Women in the Arts',
    at=[-77.02916217, 38.900041],
    angle=0,
    group='museum',
    order=34,
    detail=62,
    replace=[[-0.46, 3.95, 4, 4]],
    view=[-0.41, 5.73, 16.3, 18.828, 43, 121],
)


stone = ashlar("dfd2bc")
trim = washed("f1e1c7")
panes = [warm("4e5555"),"404e55","344853",warm("5a605d"),"3a474c"]


def build(m):
    plan = [(-27,-10),(-23,-15),(-12,-15),(-11,-10),(21,-10),
            (21,8),(26.8,11),(20,26),(15.11,24),(14,26),(-23,10),(-27,5)]
    bays(m,plan,.84,28.67,stone,trim,panes,bay=4.09,floors=6,cornice=.87,
         sides=[0,1,3,4,6,9,10,11],cap="9d9a8f")
    for i in (9,10,11):
        w = m.walls(plan)[i]
        s = w.length/2
        w.box(s,6.43,w.length+.12,1.27,.58,trim,.25)
        w.box(s,21.62,w.length+.96,1.49,1.12,trim,.33)
        n = max(2,round(w.length/4.81))
        for j in range(n):
            p = .82+(w.length-1.64)*j/(n-1)
            pillar(m,*w.xy(p,.61),7.01,14.61,.6,trim,"f8f0da")
        if i==9:
            w.box(s,0,11.33,1.04,6.42,"d0bea1",.36)
            w.arch(s,.24,5.81,5.98,warm("343f43"),.95)
            w.box(s,6.04,10.97,2.71,.48,trim,1.35)
            pediment(w,s,22.64,15.67,3.64,"e5d4bc",trim,1.05)
            for dx in (-5.2,5.2):
                flag(m,*w.xy(s+dx,1.97),6.52,6.83,.72)
                m.light(*w.xy(s+dx,2.64),2.3,8.72,"ffcea2")
    upper = [(-23,-9),(19,-9),(19,10),(14,23),(-22,7)]
    m.prism(upper,28.67,32.62,stone,"b7ada2")
    m.box(-.42,3.15,32.62,24,12,3.09,"b1a895",top=metal("928f86"))
    mechanical(m,-3.6,3,35.71,11.2,6.4,2.73,"898e86")
    if m.detail:
        for x in (-16,15):
            m.box(x,-1.48,32.62,4.31,9.13,.52,trim,top=glass("7c9b9c"))
