"""Dark glass over a limestone entry between Penn Station and 34th Street."""
from art import curtain, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="Penn 1", at=[-73.992295, 40.751237], angle=-28.777,
             group="tower", order=165, detail=84, view=[-18, 0, 120.3, 16.94, 51.0, 28],
             anchor=[-18, 0, 222.7], replace=[[10.7, 0.12, 9, 9]])

SITE = [(-69.0, 11.6), (-69.0, -10.8), (-59.7, -10.8), (-59.7, -15.6), (-22.3, -15.6), (-23.4,
        -16.5), (-23.4, -21.5), (14.1, -21.5), (13.1, -29.8), (69.0, -29.8), (69.0, 29.8), (13.2,
        29.8), (13.2, 21.9), (-23.3, 21.9), (-23.3, 16.2), (-59.9, 16.2), (-59.9, 11.6)]


def build(m):
    dark = metal("435361")
    arcade(m,SITE,10.1,"d3cfc4",warm("4a606d"),bay=5.1,margin=.16)
    facade(m,SITE,10.1,25,curtain("546877"),dark,bay=2.9,floors=3)
    podium = rectangle(14,0,73,42.7)
    facade(m,podium,25,46,curtain("4d6574"),dark,bay=2.9,floors=5,crown=dark)
    mechanical(m,37,-1,46,14,30,7.8,"79848b",vents=3)
    plan = rectangle(-17.8,0,82.9,31.3)
    facade(m,plan,25,210,curtain("577184"),metal("a2adb1"),bay=1.61,pier=.22,
           floors=46,belt=.29,rail=dark,cap="838c90")
    for j,w in enumerate(m.walls(plan)):
        width = 6.4 if j%2 else 4.4
        for u in (width/2,w.length-width/2):
            w.panel(u,25,width,185,dark,.27)
    # The western edge of the core projects beyond the wide office plate.
    m.box(-64,-.1,25,9.3,22.3,185,dark,top="7b838d",bottom=False)
    lid = rectangle(-22.5,0,92,22.1)
    facade(m,lid,210,222.7,dark,metal("60717c"),bay=3.1,floors=6,belt=.37,
           cap="808991",crown=washed("afd4e2"))
    m.column(-10,-2,222.7,.42,19.6,"596470",7,upper=.16)
    m.light(-10,-2,242.3,5,"ee746b",True)
