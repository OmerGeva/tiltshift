"""A limestone tower rising over an off-center light court at Bryant Park."""
from art import ashlar, masonry, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="500 Fifth Avenue", at=[-73.98119864, 40.75393334], angle=-28.838,
             group="tower", order=99, detail=84, view=[2, 5, 116.2, 17.1, 50.0, 64],
             anchor=[2, 5, 215.1], replace=[[0.02, 0.03, 9, 9]])

SITE = [(-31.4, 15.1), (-31.4, -15.0), (31.4, -15.1), (31.4, 15.1)]


TRIM = ashlar("e1c7a6")


def block(m, x1,y1,x2,y2,z,top):
    plan = rectangle((x1+x2)/2,(y1+y2)/2,x2-x1,y2-y1)
    facade(m,plan,z,top,masonry("cbb393"),TRIM,bay=2.65,pier=.47,
           floors=round((top-z)/3.5),belt=.21,crown=washed("d6b990"))
    if m.detail and top-z>32:
        for x,y in plan:
            m.box(x,y,z,.54,.54,top-z,TRIM,bottom=False)


def build(m):
    arcade(m,SITE,8.1,TRIM,warm("594d46"),bay=4.4)
    block(m,-31,-15,31,15,8.1,20)
    block(m,-24,-15,31,15,20,26.3)
    # The low flanks retreat independently until they meet the tower.
    for z,h,x1,y1,x2,y2 in [
        (26.3,71.2,-24,-15,-6.4,-2.9),(71.2,91.1,-24,-12.8,-6.4,-2.9),
        (91.1,104.7,-24,-9.6,-6.4,-2.9),(104.7,113.2,-24,-8.1,-6.4,-2.9),
        (26.3,113.2,-24,-2.9,-12.4,14.5),(113.2,126.1,-22,-2.9,-12.4,14.5),
        (26.3,53.2,11.3,-15,31,-2.9),(53.2,67,11.3,-12.8,28.8,-2.9),
        (67,77.2,11.3,-10,21.2,-2.9),(26.3,53.2,17.3,-2.9,31,14.5),
        (53.2,67,17.3,-2.9,28.8,14.5),(67,84.5,17.3,-2.9,22.1,14.5),
        (26.3,197.3,-12.4,-2.9,17.3,14.5),(197.3,199.2,-7.7,-2.9,17.3,14.5),
        (199.2,208.7,-7.7,-2.9,11.3,14.5),(208.7,215.1,-3.4,-2.9,7.1,14.5)]:
        block(m,x1,y1,x2,y2,z,h)
    if m.detail:
        for x in (-1.4,1.8,5):
            m.box(x,-2.94,208.7,.63,.42,6.4,"b89468")
