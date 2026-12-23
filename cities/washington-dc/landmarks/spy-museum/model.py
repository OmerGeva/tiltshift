"""Dark exhibition box behind a suspended glass veil."""
from art import rectangle, curtain, warm, metal, clear_glass, glass, lit
from architecture import facade, mechanical

PLACE = dict(
    name='International Spy Museum',
    at=[-77.02554975, 38.88388631],
    angle=0,
    group='museum',
    order=30,
    detail=62,
    replace=[[-0.27, 0.65, 4, 4]],
    view=[-1.29, 0.0, 17.77, 18.713, 54, 62],
)


steel = metal("343b40")
red = "c7422f"
veil = glass("6f949e")


def build(m):
    facade(m,rectangle(1,0,27.9,62.1),-2.6,8.47,curtain("485d69"),steel,
           floors=2,bay=2.44,pier=.16,cap="252832")
    m.box(4.66,.28,8.47,24.47,63.13,21.8,"292d32",top="45494d")
    west = m.walls(rectangle(4.66,.28,24.47,63.13))[3]
    for i in range(3):
        west.panel(31.52,9.51+i*6.21,58.14,4.53,warm("2f3d46"),.14)
    # The veil slopes away from the exhibition box, hung from red outriggers.
    bottom = [(-13,-31.5),(-7.29,-31.5),(-7.29,31.51),(-13,31.51)]
    top = [(-18,-31.5),(-7.29,-31.5),(-7.29,31.5),(-18,31.5)]
    m.prism(bottom,6.72,30.27,clear_glass("8eafba"),steel,top,bottom=True)
    for j in range(6):
        y = -30+12*j
        m.box(-12.72,y,29.85,12.66,.71,.64,red)
        m.beam((-13.19,y,6.53),(-18.14,y,30.45),.36,red,5)
        if m.detail:
            for d in (-3.95,0,3.95):
                m.wire((-13.21,y+d*.46,6.59),(-18.23,y+d*.46,30.45),.086,steel)
    for j in range(5):
        z = 6.81+j*5.71
        m.box(-10.12-j*.61,0,z,6.11+j*1.23,63,.47,steel)
    for sign in (-1,1):
        m.box(4.7,sign*31.99,9,24.51,1.03,20.37,steel)
        m.box(-9,sign*31.84,8.2,2.82,.87,22.41,red)
    facade(m,rectangle(1,1.51,29.1,55),30.27,36.42,curtain("526e77"),steel,
           floors=1,bay=2.1,pier=.17)
    m.box(.15,1,36.42,35.17,60.12,.81,"b3b9b2",top="858e90")
    mechanical(m,4,12,37.23,15,27,4.69,"878c8a")
    m.box(-14.9,-4.23,6.03,10.81,24.4,.65,red)
    m.box(-11.66,-4.23,-.6,5.3,17,6.63,veil)
    for y in (-11,-5,1):
        m.light(-16,y,4.26,8.41,"ff9a59")
        if m.detail:
            m.box(-19.1,y,5.89,.17,5.41,.11,lit("ff7043"))
