"""Arena Stage’s three theaters under one projecting roof."""
from art import rectangle, circle, clear_glass, brick, metal, warm, lit

PLACE = dict(
    name='Arena Stage · Mead Center',
    at=[-77.02067042, 38.87731133],
    angle=0,
    group='theater',
    order=81,
    detail=62,
    replace=[[13.0, 9.9, 4, 4]],
    view=[-1.53, 0.54, 8.82, 17.952, 62, 26],
)


timber = "a56b43"
glass = clear_glass("8cb9c9")
roof = metal("c5ccc6")
iron = metal("445861")
drum = brick("9c604c")


def build(m):
    # The angular northwest tip gives way to the curved southwest curtain wall.
    ring = [(-55,56),(-24,8),(-6,-8),(-2,-32),(7,-45),(17,-51),(28,-55),
            (39,-54),(47,-48),(54,-37),(54,-23),(50,-2),(54,11),
            (47,20),(48,55)]
    eaves = [(x*1.066-1,y*1.071) for x,y in ring]
    m.prism(ring,-3.61,1.37,"9c968c","cec5b0")
    # Distinct theater volumes visible through the glass lobby.
    m.column(26,-25.55,1.37,21.02,14.72,drum,20)
    m.box(-7.2,33.07,1.37,41.1,39.3,13.86,brick("b37d62"))
    m.column(26.8,19.14,1.37,18.07,15.38,"99754b",12,20.24)
    m.sides(ring,1.37,ring,17.23,glass)
    for i,w in enumerate(m.walls(ring)):
        n = max(1,round(w.length/5.79))
        w.panel(w.length/2,1.36,w.length,.37,iron,.09)
        for j in range(n):
            s = w.length*j/n
            for sign in (-1,1):
                m.beam(w.pt(s,1.36,.32),w.pt(s+sign*2.52,17.63,.54),.28,timber,6,.48)
            if m.detail:
                w.panel(s+w.length/n*.5,1.46,.14,15.76,iron,.24)
        if m.detail:
            for z in (5.36,9.27,13.18):
                w.panel(w.length/2,z,w.length,.16,iron,.18)
        if i in (0,1,2,3,5,7):
            m.light(*w.xy(w.length/2,-1.21),3.41,12.79,"fac478")
    m.prism(eaves,17.23,18.63,iron,roof,bottom=True)
    # Two shallow roof lights and a long clerestory.
    for x,y,r in [(26,-25.54,13.16),(27.14,18.69,11.25)]:
        m.column(x,y,18.63,r,1.28,iron,20,cap=clear_glass("76a5b2"))
        if m.detail:
            for u,v in circle(x,y,r,14):
                m.beam((x,y,19.92),(u,v,19.92),.127,roof,4)
    m.box(-7.31,38.56,18.63,38.51,10.91,2.36,iron,top=roof)
    if m.detail:
        w = m.walls(rectangle(-7.31,38.56,38.51,10.91))[0]
        w.row(13,18.91,1.61,2.23,warm("547689"))
    entry = m.walls(ring)[1]
    entry.box(10.71,.32,14.81,2.34,5.57,warm("6c8791"),.53)
    entry.box(10.71,5.89,17.54,7.37,.41,iron,3.44,top=roof)
    entry.panel(10.71,5.83,17.45,.13,lit("ffe7ac"),7.14)
