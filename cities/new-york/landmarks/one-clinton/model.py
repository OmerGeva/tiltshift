"""A pale triangular prow over the Brooklyn Heights library."""
from art import ashlar, curtain, masonry, metal, pavers, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="One Clinton", at=[-73.99154394, 40.69573931], angle=12.987,
             group="tower", order=148, detail=84, view=[12, 5, 67.5, 17.47, 58, -128],
             anchor=[12, 5, 125], replace=[[7.2, -7.65, 9, 9]])

SITE = [(-25.8, -28.1), (-13.0, -36.0), (25.8, -36.4), (25.8, 34.0), (15.2, 36.4)]


def build(m):
    limestone = ashlar("e7daca")
    arcade(m, SITE, 7.2, limestone, warm("74614f"), bay=5.8, margin=.24)
    facade(m, SITE, 7.2, 16.5, masonry("c8ab8c"), limestone, bay=4, pier=.78,
           floors=3, belt=.54, cap=pavers("ccc4aa"))
    prow = [(-9,-5), (7,-14), (24,-14), (24,32), (16,34)]
    facade(m, prow, 16.5, 119, curtain("5c737e"), limestone, bay=2.85, pier=1.25,
           floors=33, belt=1.03, crown=washed("fce5ca"), cap="d6cabf")
    for x,y in [(-12,-18), (-5,-22), (4,-23), (19,-23)]:
        m.tree(x,y,16.5,4.6,"oak")
    mechanical(m, 13.6, 2.6, 119, 14, 23, 6, metal("988e81"))
