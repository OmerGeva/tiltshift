"""A dark office slab beneath a faceted white crown on Broadway."""
from art import curtain, display, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="One Astor Plaza", at=[-73.9864193, 40.75792649], angle=-28.683,
             group="tower", order=89, detail=84, view=[-17, 0, 120.4, 16.94, 53.0, -45],
             anchor=[-17, 0, 223], replace=[[3.34, -0.13, 9, 9]])

SITE = [(-40.8, 24.8), (-40.8, 26.4), (-45.8, 26.4), (-45.8, 15.4), (-46.9, 15.4), (-41.4, 12.5),
        (-41.4, -10.9), (-45.0, -14.6), (-42.9, -14.6), (-42.9, -22.2), (-44.5, -22.2), (-44.5,
        -27.0), (-33.6, -27.0), (-33.2, -28.3), (-31.2, -24.1), (-5.0, -24.1), (-5.0, -30.5),
        (39.0, -30.5), (40.1, -22.7), (46.9, -24.7), (46.9, 24.8), (40.1, 22.4), (39.1, 30.5),
        (-3.0, 30.5), (-6.1, 23.3), (-29.5, 23.3), (-33.4, 27.0), (-33.4, 24.8)]


def build(m):
    nickel = metal("c7c8bf")
    ivory = washed("f3e8cd")
    arcade(m,SITE,9,"554e47",warm("645646"),bay=6)
    facade(m,SITE,9,35.6,curtain("475368"),nickel,bay=4,floors=6)
    for j,w in enumerate(m.walls(SITE)):
        if w.length>30 and w.a[0]>30:
            for i,paint in enumerate(["4d5a9e","b35e81","ee915c"]):
                w.panel(w.length/2,9.4+8.3*i,w.length-.9,7.8,display(paint),.42)
    shaft = rectangle(-17,0,49,44)
    facade(m, shaft,35.6,199.2,curtain("374958"), nickel,
           bay=3.1,pier=.47,floors=42,belt=.61,rail="4d545b")
    mechanical(m,-17,0,199.2,40,33,10.8,"7a8388")
    for w in m.walls(shaft):
        for j in range(4):
            l,r = w.length*j/4,w.length*(j+1)/4
            a,b = (213.6,223) if j%2 else (223,213.6)
            m.quad(w.pt(l,199.2),w.pt(r,199.2),w.pt(r,b,2.1),w.pt(l,a,2.1),nickel)
            m.beam(w.pt(l,a,2.1), w.pt(r,b,2.1),.47,ivory,4)
            w.box(l+.42,35.6,.94,1.05,163.6,nickel,.37)
