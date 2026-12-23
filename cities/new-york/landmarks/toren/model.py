"""A glass wedge with staggered runs of pale metal along Flatbush Avenue."""
from art import curtain, metal, warm
from architecture import arcade, facade

PLACE = dict(name="Toren", at=[-73.98278301, 40.6931213], angle=-0.965,
             group="tower", order=185, detail=84, view=[1, 19, 69.6, 17.73, 46.0, 124],
             anchor=[1, 19, 128.9], replace=[[6.66, 11.22, 9, 9]])

SITE = [(19.9, 40.8), (-19.9, 41.0), (-4.0, 7.4), (15.3, -40.6), (19.9, -41.0), (19.9, -4.0)]


def build(m):
    alloy = metal("d2d6cf")
    arcade(m, SITE, 5.9, "74868b", warm("4e656e"), bay=5.1)
    facade(m, SITE, 5.9, 15.5, curtain("536d80"), alloy, floors=3, belt=.78)
    plinth = [(20,37),(-16,37),(11,-30),(19.6,-26)]
    facade(m, plinth, 15.5, 19.4, curtain("6991a4"), alloy, bay=3, pier=1.3, crown=alloy)
    plan = [(-13.7,34.5),(-.2,0),(12.4,4.9),(12.4,34.5)]
    facade(m, plan, 19.4, 122.8, curtain("415f77"), metal("8698a4"), bay=1.73,
           pier=.14, floors=33, belt=.17, crown=alloy)
    # Offset each strip independently, keeping the same cadence at both scales.
    for k,w in enumerate(m.walls(plan)):
        n = round(w.length/1.72)
        for j in range(n):
            start = (5*j+3*k)%8-4
            for a in range(start,33,8):
                lo, hi = max(a,0), min(33,a+3+(j+2*k)%4)
                if hi <= lo: continue
                if not m.detail and j%2: continue
                finish = (alloy,metal("899ca6"),metal("b6c5cb"))[(a+j+2*k)%3]
                w.panel((j+.5)*w.length/n, 19.4+lo*103.4/33, w.length/n-.09,
                        (hi-lo)*103.4/33-.13, finish, .24)
    m.prism([(-4,24.6),(5.3,2.3),(12.3,5),(12.3,24.6)], 122.8, 128.9, metal("8b9ba2"), "abb7b9")
