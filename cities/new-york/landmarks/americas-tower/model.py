"""Warm stone bands and tight successive shoulders above Sixth Avenue."""
from art import ashlar, curtain, rectangle, warm
from architecture import arcade, facade, mechanical, outline

PLACE = dict(name="Americas Tower", at=[-73.98294443, 40.75728291], angle=-28.232,
             group="tower", order=179, detail=84, view=[8, -1, 113.9, 17.06, 51.0, -100],
             anchor=[8, -1, 210.9], replace=[[5.78, 3.42, 9, 9]])

SITE = [(-6.0, -27.4), (29.6, -27.4), (29.6, 27.4), (-29.6, 27.4), (-29.6, 6.4), (-6.0, 6.4)]


def build(m):
    stone, pale = ashlar("b89886"), ashlar("d3b8a2")
    arcade(m,SITE,10.1,stone,warm("5d514a"),bay=5.2,margin=.33)
    facade(m,SITE,10.1,29.8,curtain("514f50"),stone,bay=4,pier=1.74,floors=4,belt=.87,crown=pale)
    low = [(-5.4,-25),(21.8,-25),(21.8,-20.9),(25.2,-20.9),(25.2,18.6),(22.4,18.6),
           (22.4,23.9),(-27.8,23.9),(-27.8,6.5),(-5.4,6.5)]
    facade(m,low,29.8,124.2,curtain("59636c"),stone,bay=3.4,pier=1.34,
           floors=23,belt=.78,crown=stone)
    mechanical(m,-16,14,124.2,15.4,10,5.1,"97897d",vents=2)
    z = 124.2
    for w,d,h,n in ((27,42,167,10),(25,36,183,4),(24,29,195,3),
                    (23.8,18,201,2),(22.8,12,205,1),(18.4,9.7,210.9,1)):
        plan = outline(rectangle(8,-1,w,d),2.7)
        facade(m,plan,z,h,curtain("536477"),stone,bay=3.4,pier=1.32,
               floors=n,belt=.77,crown=pale,cap="aa9b90")
        for k in (0,2,4,6):
            wall = m.walls(plan)[k]
            wall.panel(wall.length/2,z,1.54,h-z,pale,.24)
        z = h
