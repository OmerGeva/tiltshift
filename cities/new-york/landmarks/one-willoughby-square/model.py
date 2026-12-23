"""Blue brick, horizontal glazing and an open terrace below the roofline."""
from art import brick, curtain, glass, metal, rectangle, scale, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="One Willoughby Square", at=[-73.98391997, 40.69114512], angle=-2.384,
             group="tower", order=137, detail=84, view=[14, 0, 90.8, 17.18, 52.0, 165],
             anchor=[14, 0, 168.2], replace=[[8.29, -1.07, 9, 9]])

SITE = [(-31.0, 2.2), (-30.7, -10.9), (0.3, -11.1), (0.1, -21.8), (31.0, -21.8), (30.8, 21.6),
        (0.1, 21.8), (-0.1, 2.2)]


def build(m):
    indigo = brick("344861")
    edge = metal("98a7af")
    arcade(m, SITE, 8.5, indigo, warm("3e616c"), bay=4.5, margin=.25)
    facade(m, SITE, 8.5, 17, curtain("5b8998"), indigo, floors=2, belt=1.65)
    plan = rectangle(15.5, -.1, 29.9, 42.2)
    facade(m, plan, 17, 148.6, curtain("678b9e"), indigo, bay=5, pier=.46,
           floors=28, belt=1.36, crown=edge)
    facade(m, rectangle(-13.5,-4.3,28,12), 17, 163.4, indigo, edge, bay=7, pier=.63)
    m.prism(scale(plan,.82,15.5), 148.6, 155, glass("50768a"))
    for w in m.walls(plan):
        for j in range(6):
            w.box(w.length*j/6, 148.6, .87, .87, 6.4, indigo)
    facade(m, plan, 155, 161, curtain("709db3"), edge, bay=3, crown=washed("ffd8ac"))
    mechanical(m, 14.2, -2.2, 161, 20, 22, 7.2, indigo, vents=2)
