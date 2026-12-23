"""A slim residential bar and its lower residential wing south of the plaza."""
from art import curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="The Eugene", at=[-73.99874701, 40.75235337], angle=-28.693,
             group="tower", order=98, detail=84, view=[-22, 0, 120.2, 16.92, 57.0, -22],
             anchor=[-22, 0, 222.5], replace=[[-0.05, -0.78, 9, 9]])

SITE = [(35.4, -25.1), (35.9, 25.8), (16.7, 25.8), (14.6, 24.8), (12.2, 20.2), (-13.5, 20.4),
        (-16.9, 25.4), (-35.5, 25.3), (-35.1, -25.8)]


def build(m):
    wall = curtain("6695ac")
    dark = curtain("416377")
    frame = metal("b4c0c6")
    arcade(m,SITE,8.5,frame,warm("516570"),bay=5.3)
    facade(m,SITE,8.5,26.6,dark,frame,bay=2.31,floors=5)
    facade(m,rectangle(12.6,-12,45.6,24),26.6,74.8,wall,frame,
           bay=2.3,pier=.16,floors=14,belt=.34)
    facade(m,rectangle(24,-11,21,22),74.8,79.3,dark,frame,bay=3.5)
    slab = rectangle(-22.6,0,24.8,49.5)
    facade(m,slab,26.6,214,wall,frame,bay=2.44,pier=.14,floors=55,belt=.26)
    for side in (1,3):
        w = m.walls(slab)[side]
        w.panel(18,26.6,6.1,187.4,glass("466d83"),.23)
        w.panel(41,26.6,1.14,187.4,frame,.29)
    short = m.walls(slab)[0]
    short.panel(12.4,189.8,13.7,13.4,glass("2d4655"),.28)
    if m.detail:
        for x in (5.5,19.3):
            short.box(x,189.8,.35,1.5,13.4,frame,.29)
        short.box(12.4,189,14,1.5,.8,frame,.31)
        m.box(5,-13,74.8,12.3,6,.43,glass("5f9ca5"),bottom=False)
    facade(m,rectangle(-22.6,0,23.6,49),214,222.5,metal("7f99aa"),
           frame,bay=3.1,crown=washed("d2dadd"))
