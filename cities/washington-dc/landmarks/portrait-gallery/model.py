"""The Patent Office around the undulating Kogod Courtyard roof."""
from math import pi, cos, sin
from art import rectangle, warm, glass, ashlar, washed, metal
from architecture import bays, portico
from details import hip

PLACE = dict(
    name='National Portrait Gallery and Smithsonian American Art Museum',
    at=[-77.02295124, 38.89784893],
    angle=0,
    group='museum',
    order=28,
    detail=62,
    replace=[[-1.46, 1.78, 4, 4]],
    clear=[[-1.6, -44, 36, 22], [-1.6, 44, 36, 11], [-66, 2, 19, 28], [64, 2, 20, 28]],
    view=[-0.37, -3.98, 12.39, 17.724, 44, -26],
)


rim = "f1e8cf"
pane = [warm("455663"),"304659","566474","405663",warm("5a6873")]
roof = metal("9ea8a5")


def canopy(m):
    # A low glazed double wave landing on a slender rectangular rim.
    def pt(u,v):
        a = sin(pi*u)*sin(pi*v)
        return -44+84*u,-18+39.72*v,20.6+5.4*a+3.5*a*cos(4*pi*u)
    nx,ny = (28,14) if m.detail else (12,6)
    for i in range(nx):
        for j in range(ny):
            a,b,c,d = (pt(x/nx,y/ny) for x,y in ((i,j),(i+1,j),(i+1,j+1),(i,j+1)))
            m.quad(a,b,c,d,glass("a1c0c2"))
            if m.detail:
                for p in (b,d):
                    m.wire(a,p,.105,rim)


def build(m):
    for y,c in [(-28.5,"e0ccad"),(32.3,"c1c2b6")]:
        bays(m,(-1.6,y,125.3,21.2),3.18,21.86,ashlar(c),rim,pane,floors=3,
             bay=4.26,arch=False,piers=True,cornice=.84,cap=roof)
        hip(m,-1.6,y,21.86,125.3,21.2,2.15,roof,ridge=108)
    for x in (-54.17,50.67):
        bays(m,(x,1.83,21.19,40.1),2.62,22.06,ashlar("d4c5b2"),rim,pane,
             floors=3,bay=4.02,sides=[1,3],cap="adada0")
        hip(m,x,1.83,22.06,21.28,39.5,1.88,roof)
    for i,w in enumerate(m.walls(rectangle(-1.61,1.94,125.45,82.1))):
        long = i%2==0
        width = 32.61 if long else 25.68
        depth = [7.67,8.2,4.3,5.71][i]
        height = 6.08 if i!=1 else 6.42
        portico(w,w.length/2,height,width,depth,13.8,8 if long else 6,washed("efddc1"),rim,
                base=-3.71,rise=4.94 if long else 4.05,radius=.81,roof=roof,
                run=8.93 if i!=2 else 0,drop=[5.4,4,6,6.37][i])
        if m.detail:
            for j in range(-2,3):
                w.panel(w.length/2+j*3.47,height+.23,2.14,5.72,warm("3f4b4f"),.33)
        m.light(*w.xy(w.length/2,depth),height+1.1,9,"ffdfac")
    canopy(m)
