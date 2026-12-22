"""Parallelogram plan and reflective stainless-steel podium at 7 WTC."""
from art import curtain,glass,glow,metal,warm
PLACE=dict(name="7 World Trade Center",at=[-74.01207544,40.71341368],angle=-29.4,group="tower",order=33,
           replace=[[0,0,46,50]],view=[0,0,114,16.46,55,155],detail=48)
def build(m):
    ring=[(-16.22,-28.67),(35.91,-29.55),(16.25,28.66),(-35.9,29.55)]
    m.prism(ring,0,24.4,metal("9cb1b8"))
    m.prism(ring,24.4,218.7,curtain("8badbf"))
    m.prism(ring,218.7,226.9,glass("829baa"),cap="a6b5bf")
    m.edge(ring,219.75,.42,glow("dbd3bb"))
    if m.detail:
        for w in m.walls(ring):
            w.row(round(w.length/3.25),.39,6.77,2.86,warm("6e8e98"))
            for z in range(8,24): w.panel(w.length/2,z,w.length,.44,"6a858f")
            w.row(int(w.length/1.56),219.24,7.76,.24,"cbd7e0")
        m.box(0,0,226.9,22,32,1.89,"97a4b2")
