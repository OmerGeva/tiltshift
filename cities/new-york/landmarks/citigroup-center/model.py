"""An inclined silver roof over a raised shaft on four mid-face supports."""
from art import ashlar, curtain, metal, pavers, rectangle, scale, washed
from architecture import facade, mechanical

PLACE = dict(name="Citigroup Center", at=[-73.96996803, 40.75835756], angle=-29.243,
             group="tower", order=81, detail=84, view=[-20, -5, 150.7, 16.77, 56.0, -45],
             anchor=[-20, -5, 279], replace=[[0.96, 3.43, 9, 9]])

SITE = [(-41.4, 27.4), (-44.4, 30.6), (-59.6, 30.5), (-62.0, 28.3), (-62.0, 17.9), (-56.2, 13.3),
        (-44.3, 13.4), (-43.9, -28.7), (2.4, -28.3), (2.4, -30.6), (33.7, -30.3), (33.4, -0.5),
        (62.0, -0.3), (61.8, 30.6), (-16.9, 29.9), (-16.8, 27.7)]


SILVER = metal("d9e0e2")
ICE = washed("d7f2ff")
TINT = curtain("54718a")


def build(m):
    # The main slab bridges a plaza. Its columns land at the middle of
    # each side, leaving the four corners open.
    m.prism(SITE,-3.7,.2,pavers("d6ccbf"))
    annex = [(3,-29),(33,-29),(33,0),(61,0),(61,29),(3,29)]
    facade(m,annex,.2,30.5,TINT,SILVER,floors=7,belt=1.71)
    mechanical(m,22,9,30.5,28,17,8.4,"a7b0b4",vents=4)
    church = rectangle(-52.8,21.1,16.5,14.9)
    m.prism(church,.2,13,ashlar("b7ac9d"),"cbcbca")
    m.prism(church,13,20,metal("c6c5bf"),roof=scale(church,.11,-52.8,21.1))
    m.box(-20,-5.1,.2,18,16,34.8,"bfc3c5",top=False,bottom=False)
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        x,y = -20+dx*20.5,-5.1+dy*20.5
        m.box(x,y,.2,6,6,34.8,SILVER,top=False,bottom=False)
        m.box(x,y,31.6,8,8,3.4,ICE,top=False,bottom=False)
    plan = rectangle(-20,-5.1,47.3,47)
    m.prism(plan,35,36.4,SILVER,cap=False,bottom=True)
    m.prism(plan,36.4,241.8,TINT,cap=False)
    for w in m.walls(plan):
        for j in range(52):
            w.panel(w.length/2,36.4+j*3.95,w.length,1.71,SILVER,.13)
        if m.detail:
            for j in range(1,23):
                w.panel(w.length*j/23,36.4,.13,205.4,"bacbd6",.08)
    xmin,xmax = -43.65,3.65
    ys = [-28.6,-23.5,13.7,18.4]
    zs = [241.8,241.8,279,279]
    for i in range(3):
        a,b = ys[i:i+2]
        c,d = zs[i:i+2]
        m.quad((xmin,a,c),(xmax,a,c),(xmax,b,d),(xmin,b,d),SILVER)
    for x in (xmin,xmax):
        m.tri((x,-23.5,241.8),(x,13.7,241.8),(x,13.7,279),SILVER)
        m.quad((x,13.7,241.8),(x,18.4,241.8),(x,18.4,279),(x,13.7,279),SILVER)
        m.beam((x,-23.5,241.8),(x,13.7,279),.32,ICE,4)
    m.quad((xmin,18.4,241.8),(xmax,18.4,241.8),(xmax,18.4,279),(xmin,18.4,279),SILVER)
    if m.detail:
        for i in range(1,23):
            x = xmin+i*2.05
            m.beam((x,-23.5,241.93),(x,13.7,279.13),.088,"a8b7bd",4)
    m.beam((xmin,13.7,279),(xmax,13.7,279),.31,ICE,4)
