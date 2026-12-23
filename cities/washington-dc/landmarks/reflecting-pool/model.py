"""The Lincoln pool, east end recesses and granite coping."""
from math import pi
from art import rectangle, water, pavers, lit
from details import bench

PLACE = dict(
    name='Lincoln Memorial Reflecting Pool',
    at=[-77.04468297, 38.88935143],
    angle=1,
    group='park',
    order=12,
    detail=100,
    clear=[[0, 0, 622, 58]],
    area=[[-310, -26], [310, -26], [310, 26], [-310, 26]],
    view=[0.0, 0.0, 1.87, 16.343, 65, -69],
)


edge = "d7cebe"
pool = water("5796a1")


def build(m):
    # The east end widens across the last fifty metres.
    with m.drape():
        for a,b,width,count in ((-310,259,25.6,57),(259,310,27.8,6)):
            dx = (b-a)/count
            for j in range(count):
                x = a+dx*(j+.5)
                for k in range(6):
                    half = width-.73
                    m.cap(rectangle(x,(k-2.5)*half/3,dx,half/3),.246,pool)
                for s in (-1,1):
                    m.box(x,s*(width-.365),.07,dx,.73,.342,"aa9f8e",top=edge,bottom=False)
                    m.cap(rectangle(x,s*(width+1.62),dx,3.24),.201,pavers("ded5c6"))
        for x,y,d in [(-310.35,0,51.2),(310.35,0,55.6),(259,26.3,3.17),(259,-26.3,3.17)]:
            m.box(x,y,.06,.72,d,.36,"9d9486",top=edge,bottom=False)
        for side in (-1,1):
            for j in range(21):
                x = (j-10)*29
                y = side*(32.1 if x<259 else 34.3)
                m.light(x,y,3.9,9.2,"ffc681",True)
                if m.detail:
                    m.column(x,y,.08,.101,3.85,"36484a",5,.07)
                    m.column(x,y,3.93,.32,.53,lit("fff7ca"),6,.23)
                    if j%2:
                        bench(m,x+3.17,y,.21,2.4,pi if side<0 else 0)
