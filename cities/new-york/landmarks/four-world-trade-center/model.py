"""The lower parallelogram gives way to a slimmer trapezoidal shaft."""
from art import curtain,glass,glow,metal,warm
PLACE=dict(name="4 World Trade Center",at=[-74.01199366,40.71031616],angle=-29.4,group="tower",order=32,
           replace=[[0,0,49,42]],view=[0,0,157,16.28,59,71],detail=39)
C=metal("d6edee")
def build(m):
    lower=[(-31.5,-30.55),(39,-30.55),(36.42,29.66),(-31.58,29.66),(-31.59,25.26),(-45.1,25.26)]
    main=[(-31.5,-30.38),(38.7,-30.38),(36.31,29.57),(-31.49,29.57)]
    upper=[(-31.59,-30.37),(38.77,-30.37),(36.3,29.56),(-11.7,29.56)]
    for p,lo,hi,color in [(lower,0,38,"90b8c2"),(main,38,186.6,"8db4c6"),(upper,186.6,297.72,"84aec7")]:
        m.prism(p,lo,hi,curtain(color),cap="b9c5c9")
        m.edge(p,hi,.36,C)
        for x,y in p: m.column(x,y,lo,.34,hi-lo,C,5)
    if m.detail:
        for w in m.walls(lower):
            w.row(max(1,round(w.length/2.79)),.42,9,2.39,warm("648592"))
        m.box(8,-.97,297.73,30.53,32.14,1.23,"899ca6")
        for z in (290.4,293.67,296.8):m.edge(upper,z,.31,glow("93bed9"))
