"""Warner Theatre, the 13th Street tower and office range."""
from art import ashlar, brick, metal, lit, warm, glass
from architecture import bays, marquee, mechanical, pillar
from details import roundel, sash

PLACE = dict(
    name='Warner Theatre',
    at=[-77.02883305, 38.89650178],
    angle=0,
    group='theater',
    order=88,
    detail=62,
    replace=[[1.41, -1.79, 4, 4]],
    view=[-2.89, -0.65, 20.29, 17.888, 54, 55],
)


terra = ashlar("d9bc94")
pale = "f3dfb8"
brickwork = brick("b48261")
roof = "99928a"
windows = [glass("494c54"),warm("5f605e"),glass("516477")]
gold = metal("b28850")
red = metal("a23f2d")


def build(m):
    # The office block and the tall street entrance share a single parcel.
    base = [(-52.01,-22.69),(-48.28,-26.56),(52.02,-26.56),
            (52.02,26.63),(24.04,26.63),(24.04,21.84),(-52.01,21.26)]
    bays(m,base,5.02,39.77,brickwork,terra,windows,floors=9,bay=3.53,
         cap=roof,piers=True,width=.6)
    for w in m.walls(base):
        c = w.length/2
        n = max(1,round(w.length/4.64))
        w.box(c,-3.32,w.length,.44,8.24,terra,.18)
        for i in range(n):
            w.arch((i+.5)*w.length/n,-1.21,min(w.length/n*.75,3.44),5.68,windows[1],.48)
        for z in (4.9,31.98,38.98):
            w.box(c,z,w.length+.91,1.17,.62,pale,.28)
        if m.detail:
            for j in range(n):
                u = (j+.5)*w.length/n
                w.box(u,38.44,.55,.98,.54,terra,.46)
    for x,y,d,b in [(-35.45,-1.33,26.36,37.35),(10.03,-13.41,63.96,17.19),
                    (36.23,9.22,21.14,27.97)]:
        bays(m,(x,y,d,b),39.77,44.43,terra,pale,windows,bay=3.15,floors=1,
             width=.63,base=39.77,cap=roof)
        mechanical(m,x,y,44.43,d*.61,b*.51,3.51,"8a8884",vents=3)
    west = m.wall((-52.01,21.26),(-52.01,-22.69))
    c = 18.59
    west.box(c,-3.34,12.62,2.03,45.19,terra,.5)
    for s in (c-5.72,c+5.72):
        west.box(s,-3.21,1.27,2.45,46.49,pale,.65)
        west.box(s,43.28,1.53,2.71,1.06,gold,.65)
    for j in range(-1,2):
        u = c+j*3.17
        west.arch(u,-.44,2.99,6.66,windows[1],1.62)
        sash(west,u,8.44,2.27,6.21,windows[0],pale,1.61)
        for k in range(5):
            west.panel(u,16.34+k*3.67,2.02,2.74,windows[k%3],1.69)
    roundel(west,c,37.42,2.31,gold,pale,1.63,.44)
    for z in (6.34,15.19,34.26,40.78):
        west.box(c,z,13.53,2.58,.75,pale,1.11)
    marquee(west,c,4.12,13.01,5.12,2.14,red,lit("ffcc69"),out=1.54,bulbs=21)
    west.panel(c,4.64,12.67,.96,"f1e6d2",6.71)
    west.box(c,6.26,1.01,1.66,8.57,red,3.45)
    for side in (-1,1):
        west.box(c+side*.54,6.35,.19,1.71,8.47,lit("ffc264"),3.45)
    # Office lobby on E Street.
    south = m.walls(base)[1]
    for j in range(4):
        pillar(m,*south.xy(3.17+4.11*j,1.15),-1.46,10.54,.59,terra,pale)
    south.box(9.34,9.08,15.46,2.46,.99,pale,1.09)
    m.light(*west.xy(c,5.18),9.81,14.44,"ffb361")
