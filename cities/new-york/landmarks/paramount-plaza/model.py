"""A dark rectangular slab with an open rooftop frame above Broadway."""
from art import curtain, masonry, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="Paramount Plaza", at=[-73.98471395, 40.76211976], angle=-28.918,
             group="tower", order=177, detail=84, view=[5, 0, 109.5, 16.94, 51.0, -100],
             anchor=[5, 0, 202.8], replace=[[-7.21, 0.03, 9, 9]])

SITE = [(-66.5, -30.5), (-33.1, -30.5), (-33.1, -24.5), (-30.5, -24.5), (-30.5, -25.8), (64.9,
        -25.9), (64.6, -13.0), (43.5, -12.8), (43.5, 10.6), (66.5, 10.7), (66.1, 25.7), (-30.5,
        25.5), (-30.5, 24.0), (-33.1, 24.0), (-33.1, 30.5), (-66.5, 30.5)]


def build(m):
    bronze, zinc = metal("75675e"), metal("6e7983")
    arcade(m,SITE,8.4,"92887b",warm("554f4b"),bay=6.1)
    facade(m,SITE,8.4,20,curtain("515e67"),bronze,bay=3.7,floors=3,belt=.95)
    auditorium = rectangle(-50,0,32.3,58)
    facade(m,auditorium,20,35,masonry("8e8072"),bronze,bay=4.3,crown=bronze)
    mechanical(m,-51,0,35,14,33,4,"837c72")
    plan = rectangle(5,0,76,48.5)
    facade(m,plan,20,194,curtain("3b4859"),bronze,bay=1.58,pier=.22,
           floors=43,belt=.36,rail=zinc,cap="727b81")
    mechanical(m,3,0,194,50,20,4.2,"5d6970",vents=5)
    for w in m.walls(plan):
        count = round(w.length/12.3)
        for j in range(count+1):
            u = min(w.length-.34,.34+j*(w.length-.68)/count)
            w.panel(u,20,.71,174,zinc,.26)
            w.box(u,194,.71,.71,8.8,zinc,-.31)
        w.box(w.length/2,201.7,w.length,.77,1.1,zinc,-.34)
