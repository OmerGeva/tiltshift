"""Paired parallelogram towers, glazed fins and a curved Columbus Circle frontage."""
from art import curtain, glass, metal, rectangle, scale, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="Deutsche Bank Center", at=[-73.98286362, 40.76842055], angle=-29.032,
             group="tower", order=166, detail=58, view=[-17.0, -14.0, 129.0, 16.75, 51.0, -110],
             anchor=[-10, -24, 229], replace=[[-20.33, -4.2, 9, 9]])

SITE = [(30.0, 33.6), (12.5, 63.8), (-74.4, 63.8), (-74.5, -63.8), (74.5, -63.8), (74.5, -60.3),
        (65.2, -59.1), (66.5, -55.4), (52.4, -48.0), (41.8, -38.8), (31.4, -24.1), (25.4, -7.2),
        (20.9, -7.1), (21.3, 19.6), (25.4, 19.5)]


def build(m):
    gray, white = metal("899da9"), metal("c3d2da")
    arcade(m, SITE, 11.6, "c7b8a8", warm("657684"), bay=6.2, margin=.2)
    facade(m, SITE, 11.6, 36, curtain("627b8e"), "b2a899", bay=5, pier=.94, floors=5, belt=.96)
    lobby = rectangle(19,5.9,5.6,26)
    facade(m,lobby,1,46.8,glass("628c9e"),white,bay=2.6,pier=.24,floors=9,belt=.27)
    shoulder = [(-70,-56),(45,-56),(16,-12),(13,21),(7,59),(-70,59)]
    facade(m,shoulder,36,58,curtain("547184"),gray,bay=3.1,floors=5,belt=.85)
    for j,(x,y) in enumerate(((-9.6,-23.7),(-43.6,34.4))):
        block = rectangle(-20 if j==0 else -34,y,94 if j==0 else 70,42 if j==0 else 39)
        facade(m,block,58,105 if j==0 else 99,curtain("608191"),gray,bay=2.6,
               floors=11,belt=.46,crown=white)
        plan = [(x-5.8,y-15.7),(x+21.9,y-15.7),(x+2.3,y+15.7),(x-21.9,y+15.7)]
        outer = scale(plan,1.18,x,y)
        facade(m,outer,105 if j==0 else 99,194.8,curtain("426984"),gray,bay=2.25,
               floors=24,belt=.38,cap="8196a5")
        facade(m,plan,194.8,221.5,curtain("5f89a2"),white,bay=2.25,floors=7,belt=.36)
        for k,w in enumerate(m.walls(plan)):
            count = 6 if k%2 else 5
            for n in range(count):
                u = n*w.length/count
                a,b = w.pt(u,221.5,.22), w.pt(u+w.length/count,221.5,1.14 if k%2 else .24)
                h = 229-.37*(n%2)
                m.quad(a,b,(*b[:2],h),(*a[:2],h),washed("91bdcf"))
                m.beam((*a[:2],h),(*b[:2],h),.16,white)
                m.beam(b,(*b[:2],h),.15,white)
                if m.detail and k%2:
                    m.beam(w.pt(u,195),(*b[:2],h),.12,white)
        mechanical(m,x,y,221.5,11,12,3.8,"8c9da5")
