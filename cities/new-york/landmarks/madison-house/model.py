"""A pleated silver shaft whose vertical ribbons separate at the roof."""
from art import curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="Madison House", at=[-73.98494954, 40.74573956], angle=-28.596,
             group="tower", order=156, detail=84, view=[-14, -7, 132.5, 16.91, 52.0, -100],
             anchor=[-14, -7, 245.4], replace=[[-5.55, 2.46, 9, 9]])

SITE = [(-2.8, -27.8), (-2.9, -2.0), (26.1, -2.2), (26.1, 3.7), (-2.9, 4.0), (-3.1, 19.2), (26.1,
        18.7), (25.7, 28.0), (-17.7, 27.9), (-17.7, -0.2), (-26.0, -0.2), (-26.1, -26.2), (-13.4,
        -25.9), (-13.4, -28.0)]


def build(m):
    silver = metal("dfdfd8")
    arcade(m, SITE, 8.8, "c6c8c6", warm("526474"), bay=4.8)
    facade(m, SITE, 8.8, 19.1, curtain("6f8394"),silver,bay=4.8,floors=2)
    plan = rectangle(-14,-7.2,22,36.4)
    facade(m, plan, 19.1, 227, curtain("4b7592"), metal("a0bbc8"), bay=1.6, pier=.14,
           floors=50, belt=.28)
    mechanical(m,-14,-7.2,227,12,23,6.4,"7e929a")
    for j,w in enumerate(m.walls(plan)):
        n = 4 if j%2==0 else 6
        for i in range(n):
            step = w.length/n
            a,b = i*step,(i+1)*step
            peak = 245.4-3*((i+3*j)%4)
            h0,h1 = (peak-1.6,peak) if j<2 else (peak,peak-1.6)
            m.quad(w.pt(a,227),w.pt(b,227),w.pt(b,h1),w.pt(a,h0),glass("698799"))
            m.beam(w.pt(a,h0),w.pt(b,h1),.16,washed("d6edf5"),5)
            w.box(a+.26,19.1,.64,.53,h0-19.1,silver,.21)
            if m.detail:
                w.panel(a+.97,19.1,.19,h0-19.1,silver,.16)
                w.panel(b-.2,19.1,.28,h1-19.1,silver,.19)
