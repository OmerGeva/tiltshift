"""A folded metal skin beside broad terraces at the tip of Flatbush Avenue."""
from art import curtain, metal, pavers, scale, washed
from architecture import facade, mechanical

PLACE = dict(name="300 Ashland Place", at=[-73.97847744, 40.68594791], angle=6.991,
             group="tower", order=151, detail=84, view=[9, 8, 59.9, 17.6, 52.0, 135],
             anchor=[9, 8, 111], replace=[[7.63, 9.69, 9, 9]])

SITE = [(-21.2, 35.3), (19.0, -65.3), (20.7, -65.8), (21.2, 54.6), (17.7, 54.6), (17.7, 60.4),
        (10.2, 60.4), (10.2, 65.9), (0.6, 65.9), (0.7, 35.4)]


def build(m):
    pearl = metal("dad8cc")
    for j in range(5):
        plan = scale(SITE, 1-j*.041, 10, 15)
        m.prism(plan, -3 if not j else 1.65*j, 1.65*(j+1), "b6a399", pavers("d7cebf"))
    blocks = [[(-12,25),(9,-26),(9,26),(-12,33)],
              [(9,-26),(18,-46),(18,47),(9,29)],
              [(-1,29),(9,26),(9,29),(17.5,47),(-1,47)]]
    for i,plan in enumerate(blocks):
        high = (94,105,100)[i]
        facade(m, plan, 8.25, high, curtain("718895"), pearl, bay=2.8,
               pier=.33, floors=round((high-8)/3.3), belt=.96, crown=washed("ede4c7"))
        for w in m.walls(plan):
            if w.length<17 or not m.detail:
                continue
            n = round(w.length/3.4)
            for j in range(n):
                x = w.length*(j+.5)/n
                for s in [-1,1]:
                    m.quad(w.pt(x,8.25,.51), w.pt(x+s*.62,8.25,.16),
                           w.pt(x+s*.62,high,.16), w.pt(x,high,.51), pearl)
    mechanical(m, 13.5, 3, 105, 7.8, 39, 6, "929e9f", vents=1)
    for x,y in [(-13,31),(-6,19),(5,-9),(13,-31)]:
        m.tree(x,y,8.25,4.5,"oak")
