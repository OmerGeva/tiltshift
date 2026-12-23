"""A pale colonnade, notched office floors and a sloping glass roof."""
from art import ashlar, curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade, fins, ribbon

PLACE = dict(name="60 Wall Street", at=[-74.0084606, 40.70625197], angle=-36.174,
             group="tower", order=126, detail=84, view=[2.3, 0, 122.6, 16.99, 55.0, -45],
             anchor=[2.3, 0, 227.1], replace=[[-4.22, -1.87, 9, 9]])

SITE = [(28.1, 28.1), (-47.5, 29.9), (-44.0, -29.9), (47.4, -29.9), (47.5, -5.1), (30.1, -6.1)]


STONE = ashlar("e0cbb5")
METAL = metal("95a7a4")


def cross(w,cut):
    d = w-cut
    return [(min(28.1,x+2.3),y) for x,y in [(-d,-w),(d,-w),(d,-d),(w,-d),(w,d),(d,d),
                                  (d,w),(-d,w),(-d,d),(-w,d),(-w,-d),(-d,-d)]]


def build(m):
    arcade(m,SITE,13.6,STONE,warm("66564b"),bay=8,margin=.2,depth=.51)
    for w in m.walls(SITE):
        if w.length<65:
            continue
        count = round(w.length/8)
        for j in range(1,count):
            for side in (-1,1):
                x,y = w.xy(j*w.length/count+side*.84,.81)
                m.column(x,y,0,.62,12.5,STONE,8,.48)
                m.column(x,y,12.5,.79,.82,"e7d2bb",8)
    facade(m,SITE,13.6,29,curtain("857c72"),STONE,bay=3.81,floors=4,belt=.79)
    facade(m,rectangle(-4.7,0,65.4,52.2),29,37,curtain("807977"),STONE,bay=3.6,floors=2)
    facade(m,rectangle(-1.6,0,59,53.2),37,45,curtain("807977"),STONE,bay=3.6,floors=2)
    base = cross(27.2,4.55)
    facade(m,base,45,194.4,curtain("817a76"),STONE,bay=3.18,pier=.37,
           floors=37,belt=1.23,rail="c5ad96")
    facade(m,base,194.4,207,glass("6c7978"),STONE,bay=3.18,pier=.86,
           crown=washed("ffe4c0"))
    cap = cross(12.6,4.46)
    m.prism(base,207,218,glass("6b918f"),roof=cap)
    fins(m,base,cap,207,218,METAL,.23,3.4)
    ribbon(m,base,cap,207,218,5,METAL,.21)
    facade(m,cap,218,225.4,metal("768784"),METAL,bay=1.4,pier=.23,crown="b5b19f")
    m.prism(cap,225.4,227.1,METAL,roof=cross(11,4.2))
