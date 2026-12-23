"""Pan American Union with red tile roofs and an arcaded patio."""
from art import rectangle, circle, warm, ashlar, ceramic, washed, water, glass
from architecture import bays, pillar, steps
from details import hip, jet, shrub, roundel

PLACE = dict(
    name='Pan American Union Building',
    at=[-77.04038256, 38.89288073],
    angle=0,
    group='civic',
    order=74,
    detail=62,
    replace=[[-0.15, -1.48, 4, 4]],
    view=[2.63, -0.52, 9.47, 18.595, 47, -68],
)


cream = ashlar("e2d1b2")
trim = washed("faecd4")
tile = ceramic("b35a41")
windows = [warm("475251"),"44484b",warm("4d5551")]


def build(m):
    # Flanking stairs and the Hall of the Americas around the inner garden.
    blocks = [(-19.08,-.42,16.81,50.87,16.83),(1.38,16.41,24.61,11.96,13.04),
              (1.38,-18.61,24.61,14.87,13.01),(19.73,-1.33,14.37,47.19,14.27)]
    for x,y,w,d,h in blocks:
        bays(m,(x,y,w,d),2.53,h,cream,trim,windows,base=-3.13,bay=4.77,
             arch=True,width=.56,cap=tile,cornice=.66,sides=[0,2,3] if x>15 else None)
        hip(m,x,y,h,w+.61,d+.62,min(w,d)*.33,tile)
        if m.detail:
            m.box(x,y,h+min(w,d)*.33-.13,max(w-d,.54),max(d-w,.54),.29,"c67255")
    front = m.walls(rectangle(19.73,-1.33,14.37,47.19))[1]
    c = front.length/2
    for j in range(-3,4):
        u = c+6.16*j
        if abs(j)<2:
            for k,tint in enumerate([trim,"a9977c",windows[0]]):
                front.arch(u,2.46,5.91-k*.54,9.05-k*.33,tint,.22+.11*k)
            m.light(*front.xy(u,2.53),4.39,8.87,"edc585")
        else:
            front.arch(u,3.71,3.55,6.67,windows[1],.14)
            front.panel(u,3.71,.18,5.07,trim,.27)
    for j in range(4):
        pillar(m,*front.xy(c+6.16*(j-1.5),.61),2.45,6.14,.38,cream,trim)
    for j in (-1,1):
        roundel(front,c+3.09*j,11.78,.84,"ad9270",trim,.22,.21)
    steps(front,c,2.49,20.51,6.28,3.68,"d9c5a5",count=16,rails=.83)
    m.box(1.07,-.49,-3.21,23.71,22.04,5.69,"d6c9af")
    m.column(1.07,-.49,2.48,2.74,.31,trim,20,cap=water("76adae"))
    jet(m,1.07,-.49,2.79,2.73,width=.13)
    for x,y in circle(1.07,-.49,7.45,8):
        m.tree(x,y,2.48,7.31,"Quercus")
        if m.detail:
            shrub(m,x,y,2.46,1.64)
    for sign in (-1,1):
        m.box(-18.45,sign*12.13,21.13,6.72,14.17,1.16,"ceac8e",top=glass("95adb4"))
