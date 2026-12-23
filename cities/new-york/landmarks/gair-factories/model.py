"""The concrete warehouses immediately south of Water Street.
Gair No. 6 and Nos. 41–59. Bay spacing per LPC 2279, figs 22, 26, 34.
"""
from art import glass, ashlar, rectangle
from lofts import works, loading
from details import pediment, roundel
from lettering import sign
from streetscape import street_sign, hydrant, cycle

PLACE=dict(name="Gair factories",group="detail",order=88,
           at=[-73.98960603,40.70312496], angle=-2.26,
           view=[2,-14,15,18.6,52,176],
           replace=[[-25,-28,28,49],[45,-29,47,48]],detail=186,
           clear=[[1.5,-27,18,59]])
BASE="c4b8a3"
EDGE="e3d8c6"
GRIT="ae9e89"
ROOF="b1aba6"


def six(m):
    a,b,c,d=(-46.06,-57.62),(-8.34,-57.81),(-8.03,2.69),(-42.3,2.86)
    left=[(-42.33,-3.57),(-45.56,-3.56),(-45.62,-14.4),(-43.07,-14.41),
          (-43.11,-20.83),(-33.13,-20.89),(-33.18,-32.4),(-45.93,-32.33)]
    m.prism([a,b,c,d,*left],-.67,38.29,BASE,ROOF)
    m.prism([a,b,(-8.18,-26.84),(-33.15,-26.54),left[-2],left[-1]],38.26,41.75,BASE,ROOF)
    washington=m.wall(b,c)
    works(washington,10,9,1.067,38.29,4,EDGE)
    works(m.wall(c,d),6,9,.96,38.29,4,EDGE)
    works(m.wall(a,b),6,10,1.82,41.75,4,EDGE)
    works(m.wall(left[-1],a),5,10,1.82,41.75,4,EDGE,far=True)
    works(m.wall(b,(-8.18,-26.84)),5,1,38.44,41.74,4,EDGE,far=True)
    m.box(-11.73,-24.42,38.26,6.58,6.59,7.77,BASE)
    m.box(-11.73,-24.42,45.97,6.9,6.96,.23,EDGE)
    if m.detail:
        for x,y,z in ((-15,-13,38.27),(-18,-46,41.71),(-35,-41,41.71)):
            m.box(x,y,z,8.2,5.49,1.74,GRIT,top=ROOF)
        washington.box(3.46,1.24,6.92,.81,6.61,EDGE)
        washington.panel(3.46,1.61,4.25,5,glass("3f515e"),.452)
        washington.box(3.46,7.7,7.46,1.47,.37,EDGE)
        sign(washington,"GAIR BUILDING NO 6",3.46,7.03,.396,"776861",.49,4.94,.083)
        for y in (-54,-48,-41,-35,-27,-21,-14,-7):
            with m.drape():m.tree(-4.65,y,.23,6+(y%3)*.29,'elm')


def water(m):
    a,b,c,d,e=(11.22,-57.91),(80.92,-58.28),(81.07,-28.84),(66.03,2.3),(11.53,2.58)
    m.prism([a,b,c,d,e],-.65,36.65,BASE,ROOF)
    works(m.wall(d,e),11,8,.61,36.55,3,ashlar(EDGE))
    works(m.wall(a,b),14,8,2.14,36.55,3,EDGE)
    works(m.wall(b,c),7,8,1.74,36.55,3,EDGE,far=True)
    works(m.wall(c,d),6,8,1.22,36.55,3,EDGE)
    washington=m.wall(e,a)
    works(washington,12,8,.97,36.55,3,EDGE)
    m.box(38.61,-24.01,36.57,45.1,36.3,1.77,GRIT,top=ROOF)
    for x,y,w,d,h in [(56.71,-42.5,6.73,8.17,5.94),(25,-29.5,20.4,7.6,4.83),
                       (52,-29.6,5.41,5.5,3.94),(78.4,-29.2,4.91,6.38,7.86)]:
        m.box(x,y,36.52,w,d,h,GRIT,top=ROOF)
    s=2.5*washington.length/12
    washington.box(s,36.62,5.46,.85,2.89,EDGE)
    pediment(washington,s,39.41,6.11,.81,BASE,EDGE,.53)
    if m.detail:
        roundel(washington,s,37.57,1.47,GRIT,EDGE,.52,.29)
        loading(washington,17.82,4.03,4.71,2.04)
        for j in range(4):
            loading(washington,42.81+j*5.01,4.67,4.85,1.9,"473f48")
        with m.drape():
            hydrant(m,7.21,-7.3)
            street_sign(m,6.91,3.3,.23,"WATER ST","WASHINGTON ST")
            for i in range(4):
                cycle(m,6.77+i*.56,-19,.24,.6,("864934","4d6e77")[i%2])


def build(m):
    six(m)
    water(m)
