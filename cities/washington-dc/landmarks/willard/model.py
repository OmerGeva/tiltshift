"""The Willard’s mansard and rounded corner on Pennsylvania Avenue."""
from art import rectangle, circle, ashlar, warm, metal, washed, lit, shingle, brick, glass
from architecture import arcade, bays, mansard, marquee, pillar
from details import flag

PLACE = dict(
    name='Willard InterContinental',
    at=[-77.03266053, 38.89678949],
    angle=0,
    group='hotel',
    order=69,
    detail=62,
    replace=[[9.05, 7.28, 4, 4]],
    view=[0.24, -0.12, 23.05, 17.859, 54, -28],
)


lime = ashlar("d3c1a5")
brickwork = brick("dec9a5")
trim = washed("f3ddba")
slate = shingle("5a5957")
panes = [warm("534739"),"4d4c4a","484b4e",warm("514641"),"434342"]


def building(m,plan,top,sides=None):
    arcade(m,plan,9.84,lime,panes[0],bay=5.27,arch=True,base=-6.1,sill=.04,sides=sides)
    bays(m,plan,9.84,top,brickwork,trim,panes,floors=8,base=9.84,cap="a49f96",
         cornice=.97,bay=3.69,sides=sides,width=.48)
    for i,wall in enumerate(m.walls(plan)):
        if sides is None or i in sides:
            for z in (9.94,top-5.02):
                wall.box(wall.length/2,z,wall.length+.42,.78,.48,trim,.21)


def build(m):
    # Pennsylvania Avenue and 14th Street meet at the rounded eastern pavilion.
    front = [(2.72,-32.21),(40.4,-45.51),(45.88,-40.94),(45.88,5.27),
             (15.97,5.27),(2.72,-4.31)]
    building(m,front,40.39)
    building(m,rectangle(31.54,26.86,28.69,44.01),40.43,[1,2,3])
    north = rectangle(-5.69,32.54,45.94,32.73)
    building(m,north,39.16,[0,2,3])
    building(m,[(-45.41,-13.71),(-25,-17.94),(-24,-8.87),(-15.16,-8.87),(-15,2.41),
                (-5.91,2.41),(-5.91,31.72),(-28.31,31.72),(-37.41,9.65)],37.59,[0,3,4,7,8])
    # Glazed passage across the inner court.
    m.box(-3.19,-14.31,-4.06,12.37,21.19,13.54,lime,top=glass("80a2ac"))
    m.box(-15.54,-19.81,-4.07,24.41,2.45,12.97,lime,top=glass("80a2ac"))
    mansard(m,31.54,12.07,40.45,29.49,73.61,9.13,slate,trim,panes[0])
    mansard(m,24.47,-21.03,40.39,41.41,29.21,8.03,slate,trim,panes[0])
    mansard(m,-5.69,32.54,39.16,46.43,33.03,7.92,slate,trim,panes[0])
    m.box(-24,2,37.59,22.61,17.41,3.37,lime,top=slate)
    x,y = 39.87,-39.98
    m.column(x,y,-6.1,6.32,46.91,lime,20)
    for z in (9.93,35.67,40.21):
        m.column(x,y,z,6.76,.81,trim,20)
    for w in m.walls(circle(x,y,6.32,20))[::2]:
        w.arch(w.length/2,-1.96,1.66,8.76,panes[0],.14,6)
        for j in range(8):
            w.panel(w.length/2,10.73+j*3.58,1.44,2.17,panes[j%5],.1)
    m.column(x,y,41.02,6.46,7.83,slate,20,4.06)
    m.dome(x,y,48.85,4.1,3.59,slate,20,6)
    m.column(x,y,52.44,.18,2.44,metal("cc9454"),6)
    street = m.walls(front)[0]
    for j in range(6):
        pillar(m,*street.xy(10.26+j*4.06,1.41),-3.47,13.31,.71,lime,trim)
    marquee(street,20.41,3.61,13.56,8.96,1.29,metal("615841"),lit("ffdb85"),bulbs=13)
    for s in (14.36,25.57):
        flag(m,*street.xy(s,1.18),9.57,7.74,.8)
