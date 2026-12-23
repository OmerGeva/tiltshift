"""Steel diamonds and alternating folded corners above a stone base."""
from art import ashlar, curtain, masonry, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical, outline, ribbon

PLACE = dict(name="Hearst Tower", at=[-73.9836232, 40.7665689], angle=-29.090,
             group="tower", order=86, detail=84, view=[-2, -0.4, 98.3, 17.09, 59, -42],
             anchor=[-2, -0.4, 182], replace=[[-0.28, 0.28, 9, 9]])

SITE = [(29.6, 25.9), (26.1, 30.3), (-29.6, 30.3), (-29.6, -30.3), (26.1, -28.9), (29.6, -25.6)]


def build(m):
    ivory, steel = ashlar("dfd1b8"), metal("d7dee0")
    arcade(m, SITE, 10.5, ivory, warm("665441"), arch=True, bay=5.65)
    facade(m, SITE, 10.5, 28.9, masonry("dbc6a7"), ivory, bay=4.8,
           pier=1.12, floors=5, crown=washed("f7cf92"))
    for w in m.walls(SITE):
        if w.length>28:
            for i in (2,w.length-2):
                w.box(i, 27, 3.2, 3.3, 4.4, ivory, -.6)
    m.prism(rectangle(-2,-.4,38,29), 28.9, 37, curtain("456477"))
    wide = rectangle(-2,-.4,48,36)
    glasswork = curtain("407191")
    for k in range(10):
        z,top = 37+k*14.5, 37+(k+1)*14.5
        a = outline(wide, .15 if k%2 else 6)
        b = outline(wide, 6 if k%2 else .15)
        m.sides(a,z,b,top,glasswork)
        m.edge(a,z,.39,steel,4)
        for i,(low,high) in enumerate(zip(m.walls(a),m.walls(b))):
            if i%2==0:
                for x,y in ((low.a,high.a),(low.b,high.b)):
                    m.beam((*x,z),(*y,top),.58,steel,4)
                continue
            count = 4 if i in (1,5) else 3
            # Alternate the direction of the trusses at each node.
            for j in range(count):
                u,v = j/count,(j+1)/count
                if (j+k)%2:
                    u,v = v,u
                m.beam(low.pt(low.length*u,z,.31), high.pt(high.length*v,top,.31),
                       .65,steel,4)
        if m.detail:
            ribbon(m,a,b,z,top,4,"779aac",.25,.08)
    m.cap(b,182,"9baeb6")
    m.edge(b,181.7,.37,washed("c4dfeb"),4)
    for x in (-15,-4,7):
        mechanical(m,x,-1,182,8,11,.8,"94a4aa",vents=1)
