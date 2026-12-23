"""Seven panels of lawn and the Mall’s elm walks."""
from math import pi
from art import rectangle, lit
from details import bench

PLACE = dict(
    name='National Mall · Elm Walks',
    at=[-77.0248133, 38.88961086],
    angle=0.94,
    group='park',
    order=11,
    detail=160,
    clear=[[0, 0, 1220, 166]],
    area=[[-604, -82], [607, -82], [607, 82], [-604, 82]],
    view=[-54, 0, 6, 16.08, 69, 79.06],
)


panels = [(-600,-460,9),(-442,-303,9),(-258,-110,10),(-91,55,10),
          (100,214,8),(274,422,10),(435,606,12)]


def build(m):
    with m.drape():
        for panel,(a,b,bays) in enumerate(panels):
            # Individually draped mowing stripes leave the cross paths unbroken.
            count = 2*bays if m.detail else bays
            for j in range(count):
                x = a+(j+.5)*(b-a)/count
                grass = ("abcb80","b0ce84")[j%2] if m.detail else "adcc82"
                for y in (-20.1,-6.7,6.7,20.1):
                    m.cap(rectangle(x,y,(b-a)/count,13.4),.19,grass)
            for sign in (-1,1):
                for j in range(bays):
                    x = a+(j+.5)*(b-a)/bays
                    for row in range(4):
                        # Room for the station and carousel along the south walk.
                        if sign<0 and ((-170<x<215 and row>0) or -8<x<49 or 430<x<453):
                            continue
                        if sign>0 and 144<x<185:
                            continue
                        h = 13.8+((11*j+7*row+3*panel+sign)%7)*.79
                        m.tree(x,sign*(44+11.47*row),.06,h,"Ulmus americana")
                    if not j%2:
                        y = sign*39.42
                        m.light(x,y,4.63,11,"ffd094",True)
                        if m.detail:
                            m.column(x,y,.09,.127,4.58,"344d49",5,.078)
                            m.column(x,y,4.67,.36,.54,lit("ffe9a9"),6,.21)
                            bench(m,x+2.52,y,.2,2.5,pi if sign<0 else 0)
