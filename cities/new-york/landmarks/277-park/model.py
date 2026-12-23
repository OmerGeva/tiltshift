"""A dark, tightly striped tower stepping down toward Lexington Avenue."""
from art import curtain, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="277 Park Avenue", at=[-73.97422033, 40.75524051], angle=-28.736,
             group="tower", order=169, detail=84, view=[-31, 0, 115.7, 16.97, 52.0, 68],
             anchor=[-31, 0, 214.3], replace=[[0.04, 0.02, 9, 9]])

SITE = [(56.9, 29.8), (-56.9, 29.8), (-56.9, -29.5), (56.9, -29.8)]


def build(m):
    trim, steel = metal("8b8c87"), metal("53606c")
    arcade(m, SITE, 10.2, "dcd6c9", warm("766857"), bay=7.4, margin=.14)
    for plan,z,up,n in ((SITE,10.2,35,6),(rectangle(43,0,27,59),35,43.7,2),
                          (rectangle(-2.8,-.5,106.8,45.8),35,57.9,5),
                          (rectangle(18.5,-.3,50.2,36.8),57.9,72.4,4),
                          (rectangle(-31.5,-.3,49.2,36.8),57.9,214.3,36)):
        facade(m,plan,z,up,curtain("4b5966"),trim,bay=1.77,pier=.31,floors=n,
               belt=.52,rail=steel,crown=steel)
        if up>200:
            for w in m.walls(plan):
                for h in (98,158,205):
                    w.panel(w.length/2,h,w.length,2.16,steel,.11)
                for u in (1,w.length-1):
                    w.panel(u,z,2,up-z,steel,.2)
    mechanical(m,8,-3,72.4,16.8,18.8,9.3,"888e91")
