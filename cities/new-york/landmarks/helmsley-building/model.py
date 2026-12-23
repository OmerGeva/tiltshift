"""Two Park Avenue portals beneath the copper roof of the old New York Central Building."""
from math import cos, pi, sin
from art import ashlar, brass, circle, masonry, metal, rectangle, washed
from architecture import facade, fins

PLACE = dict(name="Helmsley Building", at=[-73.97610393, 40.75439942], angle=-29.326,
             group="tower", order=105, detail=84, view=[6, 1, 95.0, 17.34, 48.0, 85],
             anchor=[6, 1, 162.8], replace=[[-0.0, 0.0, 9, 9]])


def build(m):
    stone, cap = "dbc9ae", washed("efcd8b")
    copper = metal("609484")
    for x,w in [(-33,38), (0,9), (33,38)]:
        facade(m,rectangle(x,0,w,60),-3,18,masonry("cbb59b"),stone,bay=4.3, floors=4)
    for y in (-30.1,30.1):
        for x in (-9.25,9.25):
            path = [(x+4.75*cos(j*pi/16),y,13.27+4.75*sin(j*pi/16)) for j in range(17)]
            for a,b in zip(path,path[1:]):
                m.quad(a,b,(b[0],y,18.1),(a[0],y,18.1),stone)
            m.rail(path,.53,cap,5)
    m.box(0,0,18,104,60,.4,stone,top=False)
    for p,z,h,n in [(rectangle(0,0,104,60),18.4,55,10), (rectangle(0,0,93,54),55,63,2),
                    (rectangle(6,0,46,49),63,76,3),(rectangle(7,1,36,41),76,130,14)]:
        facade(m,p,z,h,masonry("cdb696"),stone,bay=4.4,pier=.83,floors=n,crown=cap)
    m.walls(rectangle(0,0,104,60))[2].clock(52,30,3.6,.51)
    roof = rectangle(7,1,36,41)
    m.prism(roof,130,144.3,copper,"8c978b",rectangle(7,1,15,19))
    fins(m,roof,rectangle(7,1,15,19),130,144.3,cap,.22,4)
    m.column(7,1,144.3,5.9,8.3,cap,12)
    for u,v in circle(7,1,5.75,12):
        m.column(u,v,144.3,.48,8.3,ashlar("fff2d8"),6)
    m.dome(7,1,152.6,6,6.8,copper,16,6)
    m.column(7,1,159.4,.68,3.4,brass("ffd478"),8,.12)
