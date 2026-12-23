"""Watergate’s curving apartment terraces, hotel and offices."""
from art import curtain, warm, water, washed, circle
from architecture import facade, ribbon, mechanical
from details import shrub

PLACE = dict(
    name='Watergate Complex',
    at=[-77.05528228, 38.89918808],
    angle=0,
    group='landmark',
    order=51,
    detail=62,
    replace=[[-41.52, 4.33, 4, 4], [-8.09, -89.41, 4, 4], [64.28, -27.52, 4, 4], [-10.42, 26.26, 4, 4], [-16.15, 51.14, 4, 4], [45.12, -85.68, 4, 4], [57.27, -98.8, 4, 4], [15.31, -152.39, 4, 4], [101.56, -38.95, 4, 4], [-80.03, 94.11, 4, 4]],
    view=[-5.0, -29.0, 16.0, 16.789, 56, 116],
)


white = washed("e7e0cf")
stone = "d2c6b2"
shadow = "87776c"
bronze = curtain("564f48")
panel = curtain("6a6f71")

# Surveyed arcs simplified to the tangent changes visible across the park.
east = [(96,-28),(88,-14),(75,1),(35,32),(27,34),(19,31),(10,18),(50,-12),
        (66,-28),(73,-39),(74,-50),(70,-61),(61,-69),(48,-73),(50,-84),
        (57,-90),(66,-93),(75,-91),(85,-84),(92,-74),(97,-63),(99,-51)]
south = [(32,-84),(21,-73),(7,-65),(-7,-61),(-23,-63),(-39,-69),(-54,-81),
         (-59,-93),(-59,-106),(-49,-121),(-31,-99),(-21,-93),(-10,-91),
         (0,-94),(8,-101),(12,-111),(12,-121),(47,-114)]
west = [(-42,85),(-73,107),(-89,116),(-118,128),(-106,90),(-58,62)]
hotel = [(-32,41),(-46,41),(-58,26),(-84,7),(-76,-22),(-59,-7),(-50,-14),
         (-40,-15),(-32,-20),(-25,-31),(-16,-24),(1,-15),(-9,6),(-26,11),
         (-41,2),(-44,6),(-22,20),(-25,28),(-21,33)]
virginia = [(1,23),(16,44),(5,52),(3,57),(-34,79),(-48,58),(-21,33),(-14,34)]
hampshire = [(15,-121),(10,-136),(2,-147),(-8,-154),(-26,-159),(-20,-173),
             (-8,-183),(5,-184),(18,-179),(33,-164),(44,-146),(46,-115)]


def wing(m,plan,h,count,cores,office=False):
    m.prism(plan,-10,4.18,shadow)
    facade(m,plan,4.18,h,bronze if office else panel,stone,bay=3.6,pier=.34,cap="ada698")
    ribbon(m,plan,plan,4.18,h,count,white,.86 if office else 1.12,over=.28,far=2)
    for w in m.walls(plan):
        u = w.length/2
        w.box(u,h-.28,w.length+.47,1.51,.61,white,.45)
        if m.detail:
            n = max(1,round(w.length/6.42))
            w.row(n,.61,3.13,w.length*.71/n,warm("434546"),out=.15)
            if not office:
                for k in range(1,count):
                    z = 4.18+(h-4.18)*k/count
                    w.box(u,z-.56,w.length+.14,1.32,.29,white,.83)
                    w.panel(u,z-.28,w.length,.79,stone,1.48)
    for x,y in cores:
        mechanical(m,x,y,h+.01,10.43,9.12,4.63,stone,vents=1)


def build(m):
    wing(m,east,35.14,11,[(39,14),(85,-39),(67,-80)])
    wing(m,west,36.18,11,[(-73,89),(-97,102)])
    wing(m,south,36.54,11,[(-36,-84),(2,-75),(28,-101)])
    wing(m,hotel,32.75,10,[(-46,21),(-19,-9)])
    wing(m,virginia,36.91,11,[(-19,52)],True)
    wing(m,hampshire,36.09,10,[(22,-150),(1,-169)],True)
    for plan in ([(-25,28),(-22,20),(10,18),(5,28),(1,23),(-17,34)],
                 [(36,-81),(46,-97),(53,-111),(66,-104),(70,-92),(48,-78)],
                 [(99,-52),(105,-52),(106,-42),(103,-29),(98,-25)]):
        m.prism(plan,-8,4.87,stone,white)
    for x,y,r in [(17,-24,9),(-56,46,5),(-14,-121,6)]:
        with m.drape():
            m.column(x,y,-.46,r+.77,1.17,stone,16)
            m.column(x,y,.71,r,.09,water("64aca9"),16)
            for u,v in circle(x,y,r+3,8)[1::2]:
                if m.detail:
                    shrub(m,u,v,.06,1.74)
                m.light(u,v,1.66,7.86,"ffcb90")
