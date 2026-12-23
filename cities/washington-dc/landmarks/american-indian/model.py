"""Five flowing limestone strata around a tall rotunda."""
from math import cos, sin, pi
from art import ashlar, washed, warm, metal, glass, circle, scale, curtain
from architecture import mechanical

PLACE = dict(
    name='National Museum of the American Indian',
    at=[-77.01666136, 38.88832222],
    angle=19.56,
    group='museum',
    order=23,
    detail=62,
    replace=[[-3.11, -6.66, 4, 4]],
    view=[0.5, -1.75, 15.09, 18.075, 56, -141.56],
)


colors = ["d5aa6d","e5c58e","dcad6c","eacb94","d6ac72"]


def contour(z,detail):
    # Cubic interpolation of a hand-drawn undulating stone perimeter.
    anchors = [(-54,-28),(-37,-28),(-19,-26),(-3,-29),(14,-26),(31,-29),
               (48,-28),(57,-25),(58,-14),(49,-1),(30,8),(15,11),
               (0,19),(-10,19),(-24,25),(-35,27),(-42,22),(-47,8),(-50,-5),(-57,-19)]
    points = []
    n = len(anchors)
    steps = 3 if detail else 1
    for i in range(n):
        for j in range(steps):
            t = j/steps
            u = []
            for a,b,c,d in zip(*(anchors[k%n] for k in (i-1,i,i+1,i+2))):
                u.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t*t*t))
            x,y = u
            r = .919+.00275*z+.023*cos((i+t)*1.54+z*.31)
            points.append((x*r,y*r+.94*sin(.6*i+z*.29)))
    return points


def build(m):
    m.prism(contour(0,m.detail),-3.3,4.86,curtain("587679"),"9c825d")
    for i,c in enumerate(colors):
        z = 4.86+i*4.87
        a,b = contour(z,m.detail),contour(z+4.22,m.detail)
        m.prism(a,z,z+4.22,ashlar(c),"d4b482",b,bottom=True)
        m.prism(scale(b,.971),z+4.22,z+4.87,glass("446474"),"b59666",
                roof=scale(contour(z+4.87,m.detail),.97))
        if m.detail:
            for j,w in enumerate(m.walls(b)):
                if (j+i*4)%13<4:
                    w.panel(w.length/2,z+3.19,w.length*.93,.58,warm("475558"),.22)
    m.prism(contour(29.21,m.detail),29.21,29.94,"efcc8d","bea88c")
    for x,y in [(-32,-11),(-5,-8),(12,-16)]:
        mechanical(m,x,y,29.94,13,9,2.22,"b9a181")
    # East gallery projects into a curved wall of glass below the skylight.
    m.column(38,-12,-2.9,17.3,30.78,curtain("5d8188"),32,18.4)
    m.column(37,-12,27.88,18.7,2.56,washed("edcb91"),32)
    m.dome(37,-12,30.44,14.92,5.5,glass("87a6a7"),32,7 if m.detail else 4)
    if m.detail:
        for x,y in circle(37,-12,14.93,24):
            prev = (x,y,30.52)
            for j in range(1,8):
                a = j*pi/14
                p = (37+(x-37)*cos(a),-12+(y+12)*cos(a),30.52+5.54*sin(a))
                m.wire(prev,p,.12,metal("a88658"))
                prev = p
    for x in (31,44,55):
        m.light(x,-5,3.12,13,"ffc06d")
