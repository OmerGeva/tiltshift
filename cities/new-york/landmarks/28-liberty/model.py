"""A silver office slab on projecting piers above the Liberty Street plaza."""
from art import curtain, metal, rectangle, warm
from architecture import mechanical

PLACE = dict(name="28 Liberty Street", at=[-74.00898308, 40.70785774], angle=-40.495,
             group="tower", order=122, detail=84, view=[0, 0, 133.8, 16.95, 54.0, -105],
             anchor=[0, 0, 247.8], replace=[[-0.0, 0.0, 9, 9]])


def build(m):
    metalwork = metal("d3d5d0")
    stripe = metal("b1b9b8")
    m.prism(rectangle(0,0,77,24),-3,10.1,warm("48636a"))
    slab = rectangle(0,0,84.9,31.6)
    m.prism(slab,10.1,247.8,curtain("496572"),cap=False,bottom=True)
    m.cap(slab,240,"8b9191")
    for j,w in enumerate(m.walls(slab)):
        n = 3 if j%2 else 9
        for i in range(n+1):
            u = .69+i*(w.length-1.38)/n
            w.box(u,-3,1.26,1.5,250.8,metalwork,.13)
        for i in range(1,60 if m.detail else 16):
            z = 10.1+i*(3.91 if m.detail else 15.64)
            w.panel(w.length/2,z,w.length,1.16,stripe,.12)
        if m.detail:
            for i in range(n*5):
                w.panel((i+.5)*w.length/(n*5),10.1,.13,237.7,metalwork,.19)
        for z,h in [(87.9,5.7),(170.1,5.7),(239.3,8.5)]:
            w.panel(w.length/2,z,w.length,h,"919f9f",.27)
            if m.detail:
                for i in range(1,9):
                    w.panel(w.length/2,z+i*h/9,w.length,.23,metalwork,.34)
    mechanical(m,0,0,240,41,13,6,"a6a9a6",vents=5)
