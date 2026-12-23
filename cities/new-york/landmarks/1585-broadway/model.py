"""Banded blue glass terminating in a luminous truncated pyramid."""
from art import curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade, outline, ribbon
from skyline import tower

PLACE = dict(name="1585 Broadway", at=[-73.98547658, 40.75998604], angle=-28.950,
             group="tower", order=180, detail=84, view=[-18, 0, 112.8, 17.08, 52.0, -104],
             anchor=[-18, 0, 208.8], replace=[[-3.0, -0.9, 9, 9]])

SITE = [(-41.1, -30.3), (33.2, -30.3), (34.1, -26.7), (36.7, -28.1), (39.6, -27.2), (41.1, -24.2),
        (39.7, -21.1), (40.8, -21.1), (30.5, 21.1), (29.1, 21.1), (30.1, 23.3), (29.4, 26.1),
        (26.9, 27.5), (22.8, 27.4), (22.8, 30.3), (-41.1, 30.3)]


def build(m):
    steel, ice = metal("82949f"), washed("80cfdb")
    arcade(m,SITE,9,"8998a0",warm("505867"),bay=5.7)
    facade(m,SITE,9,19.3,glass("52677e"),steel,bay=3.5,floors=2)
    lower = [(-40.5,-26.8),(33.5,-26.8),(35,-22),(23.5,25.1),(-40.5,25.1)]
    facade(m,lower,19.3,38.4,curtain("4d647c"),steel,bay=3.3,floors=4)
    east = [(5,-22),(14,-22),(19,-1),(14,20.6),(5,20.6)]
    facade(m,east,38.4,54.7,glass("4b647b"),steel,bay=3.2,floors=4)
    shaft = rectangle(-17.9,-.8,45.6,51.7)
    facade(m,shaft,38.4,141,curtain("4a657f"),steel,bay=2.25,pier=.19,
           floors=24,belt=1.04,crown=steel)
    top = outline(shaft,5.1)
    facade(m,top,141,180,curtain("506f89"),steel,bay=2.13,pier=.19,floors=9,belt=1.04)
    facade(m,top,180,192,glass("435d71"),steel,bay=3.8,floors=6,crown=steel)
    for w in m.walls(shaft):
        w.panel(w.length/2,119,w.length,5.7,metal("a0b6c2"),.24)
        w.panel(w.length/2,135,w.length,4.9,metal("374655"),.24)
    rim,head = rectangle(-18,-.8,36.6,43),rectangle(-18,-.8,18.2,24.4)
    tower(m,rim,head,192,208.8,ice,cap="738893",trim=steel,depth=.39)
    ribbon(m,rim,head,192,208.5,12,steel,.19)
