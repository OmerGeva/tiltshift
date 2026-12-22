"""The Pru. Ribbed curtain wall, three observation levels and radio mast."""
from art import rectangle, curtain, glass, lit, washed, metal, warm
from details import aerial
from lettering import sign

PLACE = dict(name="Prudential Tower", group="tower", order=3,
             at=[-71.0825274,42.3471586],angle=20.22,view=[0,0,133,16.78,61,-166],
             replace=[[0,0,55,61]],detail=38)
ALUMINIUM="cad3d2"
GLASS=curtain("668495")
EDGE="465766"
LANTERN=lit("e1f9ff")


def build(m):
    m.box(0,0,0,44,52,19.3,glass("53636e"))
    body=rectangle(0,0,45.32,54.12)
    m.prism(body,16,211,GLASS,cap=EDGE)
    for w in m.walls(body):
        count=24 if w.length<48 else 28
        if m.detail:
            for j in range(count+1):
                x=w.length*j/count
                w.box(x,16,.215 if j%4 else .32,.36,195,
                      ALUMINIUM if j%4 else "f1f1de",.032)
            for j in range(1,47):
                w.panel(w.length/2,16+4.119*j,w.length,.32,"9daeb6",.068)
            for j in (1,12,24,36,45):
                w.panel(w.length/2,16+j*4.119,w.length,1.14,"4a6475",.128)
        else:
            for j in range(5):
                w.panel(w.length*(j+.5)/5,16,.51,195,ALUMINIUM)
        w.box(w.length*.5,205.7,w.length,.4,.64,ALUMINIUM,.072)
        w.panel(w.length*.5,206.36,w.length,4.1,warm("6994a8"))
    # The outer walk is one level below the glazed viewing room.
    m.box(0,0,210.82,45.68,54.47,1.29,ALUMINIUM,top="bca993")
    m.box(0,0,212,34.9,43.5,5.56,glass("324d61"))
    deck=rectangle(0,0,45.32,54.12)
    m.sides(deck,212.1,deck,213.63,glass("90bdce"))
    m.edge(deck,213.63,.176,metal("d3f5fe"))
    if m.detail:
        for w in m.walls(deck):
            for j in range(14):
                w.box((j+.5)*w.length/14,212,.115,.14,1.76,EDGE)
                if j%2:m.light(*w.xy((j+.5)*w.length/14,-2.2),213,6.5,"81baff")
    room=rectangle(0,0,41.91,50.26)
    m.box(0,0,216.89,42.49,50.75,.81,LANTERN)
    m.prism(room,217.68,225.85,washed("7198b6"))
    m.box(0,0,225.76,42.53,50.98,.78,LANTERN,top=EDGE)
    for i,w in enumerate(m.walls(room)):
        if m.detail:
            n=19 if i%2==0 else 23
            for j in range(n+1):
                w.box(w.length*j/n,217.46,.21,.28,8.54,"e0eeeb",.041)
        if i%2==0:
            w.panel(w.length*.5,219.31,37.6,5.36,"30485c",.25)
            sign(w,"PRUDENTIAL",w.length*.5,220.04,3.93,LANTERN,.51,34.35,.087)
        else:
            w.panel(w.length*.5,218,w.length,7,warm("99bccd"),.11)
    m.box(0,-.47,226.49,22.54,34.14,4.16,"879399",top="556a7c")
    for s in (-1,1):
        m.box(14*s,0,226.55,4.1,22,2.8,"72889c")
        m.column(10*s,-17.5,226.5,.29,13,ALUMINIUM,5)
    if m.detail:
        for j in range(8):
            m.box(0,11-j*3.3,230.63,18.5,2.43,.6,"384450")
            m.box(0,11-j*3.3,231.2,16.5,.33,.3,"bac4cf")
        for x in (-17,17):
            for y in (-21,21):
                m.column(x,y,226.5,.46,4.4,EDGE,6)
                m.light(x,y,231,5.2,"ff5752",True)
    aerial(m,0.68,-.46,230.36,46.14,2.38)
