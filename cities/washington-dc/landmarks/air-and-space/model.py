"""Four gallery blocks alternating with three glass atria."""
from art import rectangle, curtain, glass, metal, ashlar, warm
from architecture import facade, mechanical

PLACE = dict(
    name='National Air and Space Museum',
    at=[-77.01981622, 38.88814791],
    angle=0.9,
    group='museum',
    order=18,
    detail=62,
    replace=[[0.23, -0.57, 4, 4]],
    view=[-0.75, 0.0, 10.96, 17.453, 53, 154.1],
)


shell = ashlar("e8dfcf")
silver = metal("bbc3c3")
shadow = "343f4a"
glazing = curtain("5f8695")


def build(m):
    # Four opaque gallery boxes spanning the long side of the Mall.
    m.box(0,0,-2.73,210,55.94,3.27,"b4ad9e")
    for x,b in [(-93.72,25.37),(-32.56,24.99),(28.47,25.31),(88.64,28.12)]:
        m.box(x,0,.54,b-1.68,64.51,2.86,shadow)
        m.box(x,0,3.4,b,68.91,19.85,shell,top="aaaead")
        m.box(x,0,23.25,b-.27,68.68,.54,"f2eee1",top="d1d1c8")
        mechanical(m,x,-8,23.79,b*.65,20.16,1.92,"a1a5a2")
        if m.detail:
            for w in m.walls(rectangle(x,0,b,68.91)):
                for j in range(1,round(w.length/4.1)):
                    w.panel(j*w.length/round(w.length/4.1),3.42,.061,19.83,"b0a894",.092)
                for z in (7.6,12.2,16.8,21.4):
                    w.panel(w.length/2,z,w.length,.054,"c3bba8",.094)
            for y in (12.7,20.1):
                m.box(x,y,23.79,b*.65,4.79,.67,metal("b2b4b0"),top=glass("8da5ab"))
    for x,b in ((-63,36.07),(-2.14,35.83),(57.79,33.43)):
        plan = rectangle(x,0,b,58.52)
        facade(m,plan,.54,20.75,glazing,silver,bay=3.04,pier=.21,floors=5,belt=.17,cap="657d81")
        for side in (0,2):
            w = m.walls(plan)[side]
            w.box(b/2,20.46,b,.74,.67,"a8b1ac")
            if b>20:
                w.box(b/2,4.7,b*.7,4.9,.48,"d9d8cd",2.3)
                for j in (-1,0,1):
                    w.panel(b/2+j*3.29,.59,2.82,4.08,warm("273e47"),.34)
                    m.light(*w.xy(b/2+j*6.53,3),3.72,7,"ffd9a2")
        for j in range(8):
            m.box(x,-25.2+j*7.2,20.75,b-.55,6.51,.91,silver,top=glass("6b8d98"))
    for x in (-63,-2.1):
        m.box(x,-31.71,-1,21.7,5.3,11.73,shell,top="c6c5bb")
