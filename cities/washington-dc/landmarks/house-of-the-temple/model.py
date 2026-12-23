"""The House of the Temple and its stepped crown."""
from art import rectangle, ashlar, warm, washed, metal, glass
from architecture import bays, steps, pillar

PLACE = dict(
    name='House of the Temple',
    at=[-77.03582995, 38.91370125],
    angle=0,
    group='landmark',
    order=76,
    detail=62,
    replace=[[-0.64, -0.12, 4, 4]],
    view=[-4.21, 0.0, 17.3, 18.626, 55, 56],
)


lime = ashlar("dbcfb6")
trim = washed("f0e4c9")
copper = metal("7a8b82")
pane = warm("3d4246")


def build(m):
    bays(m,(-1.58,0,39.77,45.36),2.34,14.05,lime,trim,pane,floors=2,bay=5.72,
         width=.34,cornice=1.08)
    m.column(15.66,0,-2.65,11.87,16.54,lime,18)
    m.column(15.66,0,13.89,12.07,.68,trim,18)
    for sign in (-1,1):
        m.box(-23.92,16.85*sign,-2.71,6.68,11.77,17.57,lime,top=trim)
        m.box(-25.71,11.14*sign,-2.72,5.07,4.29,10.63,lime,top=trim)
    west = m.walls(rectangle(-1.58,0,39.77,45.36))[3]
    c = west.length/2
    steps(west,c,6.62,19.83,14.69,7.04,"d5c8b2",count=33,base=-4,rails=1.23)
    west.box(c,6.62,10.91,.83,8.03,trim,.43)
    west.panel(c,6.62,7.73,7.81,"887456",.91)
    west.panel(c,6.62,5.54,7.35,pane,.99)
    for j in range(-2,3):
        west.panel(c+j*1.04,6.62,.16,7.35,"af9462",1.08)
    m.light(*west.xy(c,3.23),9.53,9.4,"ffc774")
    # Thirty-three Ionic shafts around the square upper chamber.
    m.box(-1.97,0,14.05,39.06,39.06,2.09,lime,top=trim)
    m.box(-1.97,0,16.14,27.11,27.11,10.1,"b4a489")
    for i,w in enumerate(m.walls(rectangle(-1.97,0,35.12,35.12))):
        n = 9 if i==3 else 8
        for j in range(n):
            x,y = w.xy(j*w.length/n)
            pillar(m,x,y,16.14,10.06,.81,lime,trim,n=10)
            if m.detail:
                for q in (-1,1):
                    m.column(*w.xy(j*w.length/n+.77*q),25.46,.27,.51,"e6d8bd",6)
    m.box(-1.97,0,26.2,38.45,38.45,2.06,lime)
    m.box(-1.97,0,28.26,39.56,39.56,.86,trim)
    for j in range(13):
        length = 36.51-j*2.39
        m.box(-1.97,0,29.12+j*.89,length,length,.89,"bfb79f",top=copper)
    m.box(-1.97,0,40.69,6.13,6.13,.51,trim,top=glass("7e9491"))
