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
    view=[67.0, 0.0, 1.87, 16.63, 68, -91],
)


edge = "d5cdbd"
pool = water("426e7c")
margin = water("396374")
waterline = water("2a4e5a")
iron = "2c3939"


def promenade(m,x,y,side):
    # Lanterns are small at the length of the pool. Keep the lights at
    # distance and reserve the cast bases, finials and seating for close views.
    m.light(x,y,4.04,10.5,"ffcf94",True)
    if not m.detail:
        return
    m.box(x,y,.04,.84,.84,.33,"bcb6a9",top=edge)
    m.column(x,y,.37,.26,.22,iron,8,.22)
    m.column(x,y,.59,.189,.74,iron,8,.13)
    m.column(x,y,1.33,.109,2.29,iron,6,.079)
    m.column(x,y,3.62,.14,.19,iron,8,.32)
    m.column(x,y,3.81,.26,.56,lit("ffe7b6"),8,.32)
    m.column(x,y,4.37,.39,.24,iron,8,.085)
    m.column(x,y,4.61,.075,.17,iron,6,.023)
    for dx in (-.2,.2):
        for dy in (-.2,.2):
            m.column(x+dx,y+dy,3.8,.021,.59,iron,4)
    m.box(x+3.35,y,.04,3.19,1.54,.19,"aaa293",top=edge)
    bench(m,x+3.35,y,.23,2.42,pi if side<0 else 0)


def build(m):
    # The east end widens across the last fifty metres.
    with m.drape():
        for a,b,width,count in ((-310,259,25.6,57),(259,310,27.8,6)):
            dx = (b-a)/count
            for j in range(count):
                x = a+dx*(j+.5)
                half = width-.73
                # Keep the reflective surface continuous. Narrower, darker
                # water against the stone suggests the shaded basin wall.
                for side in (-1,1):
                    for start,end,tint in ((0,half*.45,pool),(half*.45,half-2.2,pool),
                                           (half-2.2,half-.52,margin),(half-.52,half,waterline)):
                        m.cap(rectangle(x,side*(start+end)/2,dx,end-start),.246,tint)
                    m.box(x,side*(width-.365),.07,dx,.73,.342,"887f73",top=edge,bottom=False)
                    m.cap(rectangle(x,side*(width+1.62),dx,3.24),.201,pavers("d4cab9"))
                    m.box(x,side*(width+3.38),.06,dx,.28,.22,"a9a295",top=edge,bottom=False)
                    if m.detail:
                        for k in range(4):
                            u = x + dx*((k+.5)/4-.5)
                            m.cap(rectangle(u,side*(width-.365),.046,.73),.43,"938c82")
                        m.cap(rectangle(x,side*(width+.31),dx,.18),.226,"aaa397")
        for x,y,d in [(-310.35,0,51.2),(310.35,0,55.6),(259,26.3,3.17),(259,-26.3,3.17)]:
            m.box(x,y,.06,.72,d,.36,"9d9486",top=edge,bottom=False)
        for side in (-1,1):
            for j in range(21):
                x = (j-10)*29
                y = side*(30.42 if x<259 else 32.62)
                promenade(m,x,y,side)
