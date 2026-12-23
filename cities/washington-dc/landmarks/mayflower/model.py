"""Mayflower Hotel and its recessed Connecticut Avenue entrance."""
from art import circle, brick, metal, ashlar, warm, glass, washed, lit
from architecture import bays, arcade, mechanical, marquee
from details import flag

PLACE = dict(
    name='The Mayflower Hotel',
    at=[-77.03945939, 38.90429626],
    angle=1.23,
    group='hotel',
    order=70,
    detail=62,
    replace=[[-5.29, 11.5, 4, 4]],
    view=[-1.11, -0.5, 18.28, 17.737, 57, 30],
)


buff = brick("c9ac85")
base = ashlar("d9c5a4")
trim = washed("f4dfbc")
pane = [warm("4c4a48"),"4e4542","454448","45434a",warm("544e48")]


def range_of_rooms(m,plan,top,sides):
    arcade(m,plan,8.89,base,pane[0],arch=True,bay=5.21,sides=sides,depth=.51)
    bays(m,plan,8.89,top,buff,trim,pane,base=8.89,floors=8,sides=sides,
         bay=3.75,width=.43,cap="afa799",cornice=.96)
    for i in sides:
        w = m.walls(plan)[i]
        for z in (8.91,top-5.13):
            w.box(w.length/2,z,w.length+.6,.59,.51,trim,.23)


def build(m):
    # Long DeSales Street wing and narrow courtyard between parallel ranges.
    street = [(-69.72,43.81),(-61.04,23.63),(67.39,22.92),(67.39,42.91)]
    range_of_rooms(m,street,36.7,[0,1,2,3])
    rear = [(-50.7,3.21),(67.64,1.03),(67.64,18.86),(-57.61,19.27)]
    range_of_rooms(m,rear,34.04,[0,1,2])
    m.box(60.46,21.01,-2.47,15.21,8.17,36.19,buff,top="bbb3a4")
    m.box(-8.71,21.06,-2.46,123.27,5.28,14.37,base,top=glass("82a7b2"))
    # The Connecticut Avenue block changes direction near the main doors.
    wedge = [(-34.17,-46.61),(.97,-46.61),(.97,-35.44),(-10.2,-8.01),
             (1.92,-7.41),(1.92,3.57),(-50.63,3.57),(-57.5,19.73),(-61.08,19.08)]
    range_of_rooms(m,wedge,31.19,[0,1,2,3,4,8])
    axis = m.wall((-69.91,43.61),(-43.42,-21.91))
    axis.box(25.71,-2.68,46.17,13.71,13.34,base,-6.83)
    for j in (-1,1):
        x,y = axis.xy(25.71+13.07*j,-9.31)
        m.column(x,y,-2.81,10.23,12.37,base,20)
        m.column(x,y,9.56,10.23,27.31,buff,20)
        for z in (8.79,31.99,36.21):
            m.column(x,y,z,10.68,.77,trim,20)
        for i,w in enumerate(m.walls(circle(x,y,10.23,20))):
            w.arch(w.length/2,1.08,2.11,6.72,pane[0],.12,6)
            for k in range(8):
                w.panel(w.length/2,10.19+k*3.24,1.43,2.08,pane[(i+k)%5],.12)
        m.column(x,y,36.98,8.14,2.57,base,20,cap="a29f97")
    axis.box(25.71,10.66,8.66,12.67,23.51,buff,-15.14)
    axis.arch(25.71,.57,8.77,8.97,pane[0],.16)
    marquee(axis,25.71,4.49,11.63,5.42,1.07,metal("493d30"),lit("ffe1a5"),bulbs=12)
    flag(m,*axis.xy(25.71,.52),8.08,9.72)
    for x in (-34.26,7.24,45.37):
        mechanical(m,x,33.51,36.71,21.11,11.37,6.43,"b7aa96",vents=3)
    m.dome(-24.18,-19.67,31.19,9.06,4.63,glass("8badaf"),20,6)
