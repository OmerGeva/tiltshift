"""Former Pension Building with long red arcades and a glazed central ridge."""
from art import rectangle, glass, warm, brick, metal, washed, ashlar
from architecture import pillar
from details import hip

PLACE = dict(
    name='National Building Museum',
    at=[-77.0175417, 38.89778319],
    angle=0,
    group='museum',
    order=31,
    detail=62,
    replace=[[-1.04, -2.3, 4, 4]],
    view=[-0.82, -2.4, 16.14, 18.128, 56, -24],
)


terra = brick("b05539")
orange = "cf7956"
trim = washed("e1c49e")
slate = metal("79817c")
panes = [warm("425056"),"3c4147",warm("58615d"),"394a51","4d5355"]


def build(m):
    # The roof volume is much higher than the street wall.
    ring = rectangle(-.82,-2.4,124.24,62)
    m.prism(ring,-3,2.84,ashlar("b3987b"),False)
    m.prism(ring,2.84,21.74,terra,"8b7465")
    for i,w in enumerate(m.walls(ring)):
        n = 29 if i%2==0 else 15
        k = w.length/n
        for z,h,size in ((3.33,5.51,2.29),(11.3,6.16,2.71)):
            for j in range(n):
                p = (j+.5)*k
                w.arch(p,z,size,h,panes[(i+j)%5],.09,8 if m.detail else 3)
                if m.detail:
                    w.panel(p,z,.11,h,orange,.13)
                    w.box(p,z-.25,size+.55,.44,.24,orange,.04)
                    w.panel(p,z+h-1.27,size,.17,orange,.156)
                    w.panel(j*k,z-.14,.33,h+.29,"c36b45",.11)
        w.box(w.length/2,9.33,w.length+.54,.61,1.46,trim)
        w.box(w.length/2,18.13,w.length+.43,.57,.34,orange)
        w.box(w.length/2,20.78,w.length+.88,.89,.92,orange)
        if m.detail:
            w.row(n*2,18.79,1.32,.81,"4f3a31")
        mid = w.length/2
        w.box(mid,.04,10.41,1.43,8.79,terra,.53)
        w.arch(mid,.24,6.11,7.72,warm("383537"),1.42)
        for q in (-4.21,4.21):
            pillar(m,*w.xy(mid+q,1.52),.16,8.31,.41,trim,orange)
        m.light(*w.xy(mid,3.14),4.03,8,"ffca78")
    hip(m,-.82,-2.4,21.74,125.3,63.2,8.31,slate,ridge=109)
    m.box(-.82,-2.4,23.5,104.37,33.75,7.52,terra,top="8e857d")
    hip(m,-.82,-2.4,31.02,104.89,34.3,6.3,slate,ridge=95)
    m.box(-.82,-2.4,36.63,94,5.66,1.64,glass("82a7a8"))
    if m.detail:
        for j in range(32):
            m.box(-46.2+j*2.94,-2.4,38.27,.16,5.71,.15,metal("4e605e"))
    for y in (-12.7,7.9):
        for x in (-46,44):
            m.box(x,y,31.6,2.24,2.22,6.22,terra)
            m.box(x,y,37.82,2.53,2.51,.44,orange)
