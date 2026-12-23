"""A sheer blue glass face with broken runs of light frit along Fulton Street."""
from art import curtain, glass, metal, warm, washed
from architecture import arcade, facade

PLACE = dict(name="19 Dutch", at=[-74.00737892, 40.70982336], angle=-35.050,
             group="tower", order=182, detail=84, view=[0, 0, 124.7, 16.78, 53.0, 130],
             anchor=[0, 0, 231], replace=[[0.17, -0.21, 9, 9]])

SITE = [(15.3, -13.1), (16.0, 13.1), (-14.9, 12.4), (-16.0, -13.1)]


def build(m):
    mullion = metal("819cae")
    arcade(m, SITE, 6.5, "677a85", warm("485b6b"), bay=4.9)
    plan = [(-15.7,-13),(15,-13),(15.8,12.9),(-14.8,12.25)]
    facade(m, plan, 6.5, 221.6, curtain("517da0"), mullion, bay=1.84,
           pier=.12, floors=62, belt=.21, rail=metal("92b0be"), crown=mullion)
    for k,w in enumerate(m.walls(plan)):
        for j in range(3):
            u = w.length*(.2+.3*j)
            for i in range(6):
                if (i+k+j)%3 == 0: continue
                w.panel(u, 9+35*i, .92, 33, curtain("83a8bc"), .25)
                if m.detail:
                    for s in (-1,1):
                        w.panel(u+s*.87, 11+35*i, .16, 28, "aac2cb", .27)
    screen = [(-12,-9.8),(14,-9.8),(14,10.4),(-12,10.4)]
    facade(m, screen, 221.6, 231, glass("7596a8"), mullion, bay=2.3, floors=9,
           belt=.22, cap="aabecc", crown=washed("c6dce4"))
