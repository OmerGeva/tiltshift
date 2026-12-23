"""Slim glazed tower with paired terracotta fins and a recessed lantern."""
from art import ceramic, curtain, metal, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="The Centrale", at=[-73.97185165, 40.7560338], angle=-29.164,
             group="tower", order=157, detail=84, view=[-2, 0, 132.0, 16.85, 52.0, 80],
             anchor=[-2, 0, 244.4], replace=[[-1.26, -0.56, 9, 9]])

SITE = [(15.5, 11.2), (4.9, 10.9), (-1.6, 12.2), (-1.5, 14.6), (-15.5, 15.3), (-15.4, -15.3), (9.7,
        -15.3), (9.7, -7.4), (15.5, -7.3)]


def build(m):
    ivory, clay = ceramic("dbcbb0"), ceramic("8c7364")
    arcade(m, SITE, 9, ivory, warm("495f68"), bay=4.9, margin=.28)
    facade(m, SITE, 9, 22, curtain("667e8b"), clay, bay=2.9, pier=.61, floors=4)
    for z,top,w,d,n in ((22,164,24,26,42),(164,216,21.6,24.3,16),(216,244.4,19.2,21.6,8)):
        plan = rectangle(-2,.2,w,d)
        facade(m, plan, z, top, curtain("597f98" if z<216 else "72a1b8"), metal("90aab3"),
               bay=1.6, pier=.13, floors=n, belt=.22, crown=washed("deded5"))
        for wall in m.walls(plan):
            step = wall.length/6
            for j in range(6):
                u = (j+.5)*step
                for a,b,c,hue in ((u-.74,u,0,ivory),(u,u+.74,.51,clay)):
                    p,q = wall.pt(a,z,c),wall.pt(b,z,.51-c)
                    m.quad(p,q,(*q[:2],top),(*p[:2],top),hue)
                if m.detail and (j in (1,4)):
                    wall.panel(u+1.02,z,.24,top-z,ivory,.21)
