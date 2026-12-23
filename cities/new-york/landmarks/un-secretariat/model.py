"""A slender blue-green wall with marble ends overlooking the East River."""
from art import ashlar, curtain, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="United Nations Secretariat", at=[-73.96810091, 40.74892767], angle=-29.100,
             group="tower", order=93, detail=84, view=[0, 0, 85.4, 17.34, 56.0, 75],
             anchor=[0, 0, 158.1], replace=[[-0.0, 0.0, 9, 9]])


def build(m):
    white = ashlar("f0eee2")
    silver = metal("aab7b6")
    slab = rectangle(0,0,20.9,86)
    arcade(m,slab,8.7,white,warm("456167"),bay=5.7,sides=(1,3))
    facade(m,slab,8.7,148.7,curtain("489290"),silver,
           bay=1.85,pier=.119,floors=36,belt=.29,sides=(1,3))
    for side in (-1,1):
        m.box(0,side*42.9,8.7,21.6,.98,147.6,white,bottom=False)
    for i in (1,3):
        w = m.walls(slab)[i]
        for z in (31.9,82.5,133):
            w.panel(43,z,86,3.75,metal("366369"),.25)
            if m.detail:
                for j in range(8):
                    w.panel(43,z+j*.46,86,.13,"a4bbba",.33)
    facade(m,slab,148.7,156.3,metal("769998"),silver,bay=2.5,crown=washed("d4e9da"))
    mechanical(m,-1.7,7.7,156.3,11.9,34.8,1.8,"8c9496",vents=1)
