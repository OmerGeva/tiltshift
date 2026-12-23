"""Downtown arena with a rounded roof and street-level entertainment frontage."""
from math import cos, sin
from art import rectangle, metal, curtain, warm, brick, display
from architecture import facade, mechanical, outline, marquee

PLACE = dict(
    name='Capital One Arena',
    at=[-77.0209447, 38.89809569],
    angle=0,
    group='stadium',
    order=43,
    detail=62,
    replace=[[-1.16, -1.39, 4, 4]],
    view=[0.0, -1.74, 14.7, 17.311, 48, 32],
)


tan = "d0b699"
silver = metal("b9bfc1")
red = brick("b0755e")
sign = display("366297")


def build(m):
    # Original F Street elevation below a long, shallow barrel roof.
    base = outline(rectangle(0,-1.8,142,133),9)
    facade(m,base,-3.8,19.61,curtain("627382"),tan,floors=4,bay=4.27,
           pier=.54,belt=.68,cap="a5a49c")
    for i,w in enumerate(m.walls(base)):
        if w.length<24:
            continue
        for u in (w.length*.18,w.length*.82):
            w.box(u,-3,30,3.71,23.94,red,1.06)
            for j in range(3):
                w.panel(u,3.4+j*4.91,26.63,2.68,warm("455665"),3)
            if m.detail:
                for j in range(8):
                    w.box(u+3.63*(j-3.5),.27,.65,1.15,20.22,tan,3.16)
    for x in (-57,57):
        m.box(x,-59.64,-3,34.05,22,26.41,red,top="aea89d")
        m.box(x,-69.73,4.91,22,4.6,15.3,curtain("648896"))
        m.box(x,-72.27,9.33,17.65,.93,8.21,sign)
        m.box(x,-72.27,20.15,28.6,.73,.63,silver)
    facade(m,rectangle(0,-59.68,69,21.3),-.5,22.46,curtain("61879c"),silver,
           bay=3.92,pier=.42,floors=4,cap=silver)
    face = m.walls(rectangle(0,-59.68,69,21.3))[0]
    marquee(face,34.5,5.7,51.11,5.21,2.7,"394355",sign,bulbs=14)
    face.box(34.5,13.1,42.4,2.1,6.24,display("2a5477"),1.22)
    for signum in (-1,1):
        m.box(59.6*signum,2.3,19.61,16.5,107.3,4.71,red,top="adafa8")
        for y in (-28,0,28):
            mechanical(m,signum*59,y,24.32,9,18,2.72,"889293")
    m.box(0,1,19.61,105.5,122,7.84,"b7afa3")
    n = 24 if m.detail else 12
    def at(i,y):
        a = (i/n-.5)*1.23
        return 91*sin(a),y,35-42*(1-cos(a))
    for i in range(n):
        a,b,c,d = at(i,-60),at(i+1,-60),at(i+1,62),at(i,62)
        m.quad(a,b,c,d,silver)
        for u,v in [(a,b),(c,d)]:
            m.quad((*u[:2],25.9),(*v[:2],25.9),v,u,"9fa29d")
        if m.detail:
            m.wire(a,d,.161,"818d91")
            for y in (-44,-20,4,28,52):
                m.wire(at(i,y),at(i+1,y),.096,"99a3a7")
    m.box(-7,64.1,-3.1,58,16.1,30.65,"b7a48e",top="a7a59f")
    for x in (-52,-16,16,52):
        m.light(x,-71.5,5,10,"ffe1bc")
