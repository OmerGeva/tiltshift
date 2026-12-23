"""Deep black steel spandrels and long, slender piers at Liberty Street."""
from art import curtain, metal, rectangle, warm
from architecture import mechanical

PLACE = dict(name="One Liberty Plaza", at=[-74.0108607, 40.70974005], angle=-30.835,
             group="tower", order=123, detail=84, view=[0, 0, 122.3, 17.03, 54.0, -105],
             anchor=[0, 0, 226.5], replace=[[0.0, 0.0, 9, 9]])


def build(m):
    black = metal("302f32")
    iron = metal("4e4e4d")
    m.prism(rectangle(0,0,63,41.3),-3,10,warm("544e45"))
    ring = rectangle(0,0,71.6,49.1)
    m.prism(ring,10,219.1,curtain("3d4750"),"8c8e8b",bottom=True)
    for j,w in enumerate(m.walls(ring)):
        n = 4 if j%2 else 6
        for i in range(n+1):
            u = .71+i*(w.length-1.42)/n
            w.box(u,-3,1.19,1.46,222.1,black,.22)
            if m.detail:
                w.panel(u,.1,.53,218.7,iron,1.01)
        for i in range(52):
            z = 10+i*4.02
            w.panel(w.length*.5,z,w.length,1.86,black,.26)
            if m.detail:
                w.panel(w.length*.5,z+1.78,w.length,.14,iron,.33)
        if m.detail:
            for i in range(n*6):
                w.panel((i+.5)*w.length/(n*6),10,.13,208.7,iron,.08)
    mechanical(m,0,-10,219.1,47,17.1,7.1,"706f6e",vents=4)
    mechanical(m,-7,10,219.1,22,14,5.6,"999795",vents=3)
    m.edge(ring,218.6,.51,black,4)
