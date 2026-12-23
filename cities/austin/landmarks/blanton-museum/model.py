"""Blanton Museum of Art · Austin, Texas."""
from math import pi
from art import ashlar, ceramic, glass, lit_stone, metal, pavers, rectangle, scale, turf, window
from details import bench
from architecture import arcade, facade, mechanical

PLACE = {'name': 'Blanton Museum of Art',
 'at': [-97.7378663, 30.28111729],
 'angle': -5,
 'group': 'building',
 'order': 15,
 'view': [11, -4, 8.5, 18.123, 54, -37],
 'detail': 67,
 'replace': [[38.01, -5.75, 3, 3], [-29.91, 0.13, 3, 3]],
 'anchor': [20, -5, 23]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def build(m):
    terra=ceramic("b65b43")
    sandstone=ashlar("dec7a6")
    base=ashlar("b37e6e")
    gold=lit_stone("f6dfbc")
    glasswall=glass("3a5966")
    plans=[[(3,-39.5),(63.1,-50.04),(78.52,29.4),(3,29.4)],
           [(-48.6,-28.8),(-17.84,-34.3),(-6.28,28.68),(-48.6,28.68)]]
    with m.drape():
        m.cap([(-55,-33),(68,-55),(85,38),(-54,38)],.122,pavers("d4c6b2"))
        for side in (-1,1):
            for j in range(6):
                y=-27.8+10.2*j
                x=(-5.83+.091*y)+side*4.06
                m.cap(rectangle(x,y,2.7,6.2,-.11),.21,turf("769c5a"))
                if side>0 or j<3:
                    m.tree(x,y,.22,4.04+j*.26,"oak")
                if m.detail:
                    bench(m,x-side*1.8,y,.21,2.48,pi/2-.112)
    for j,plan in enumerate(plans):
        centre=(36,-7) if not j else (-30,-2)
        inner=scale(plan,.89,*centre)
        arcade(m,plan,6.85,sandstone,glasswall,bay=5.14,arch=True,base=-4,margin=.24,sill=.64)
        fascia(m,plan,.43,.78,base,.14)
        m.prism(plan,6.85,14.68,sandstone,"bdaa8f")
        for i,w in enumerate(m.walls(plan)):
            n=max(4,round(w.length/4.15))
            if i%2!=j or i==0:
                w.row(n,8.07,4.27,1.78,window("41596a"),1.08,.09)
            w.box(w.length/2,13.82,w.length+.77,.87,.79,gold,.27)
            if m.detail:
                for k in range(1,n):
                    w.box(w.length*k/n,6.91,.42,.37,6.84,sandstone,.18)
        m.prism(scale(plan,1.027,*centre),14.68,17.05,terra,cap="c3b3a1",roof=inner)
        upper=scale(plan,.696 if not j else .63,*centre)
        m.prism(upper,17.05,18.75,sandstone,cap=False)
        m.prism(scale(upper,1.065,*centre),18.75,22.26 if not j else 21.57,
                terra,cap="b9a48d",roof=scale(upper,.59,*centre))
        fascia(m,upper,17.28,.72,glasswall)
        for y in range(-20,26,13):
            m.light(2.64 if j==0 else -13.1+y*.18,y,4.4,9.3,"ffce8b")
    lantern=rectangle(35,-6.52,25.6,22.15)
    facade(m,lantern,22.26,23.69,glass("7a969d"),gold,bay=2.7,cap=glass("7295a0"))
    for i in range(-4,5):
        m.box(35+i*2.86,-6.52,23.7,.16,22.45,.22,"cfdbd5")
    mechanical(m,-30,-3.16,21.57,9,11.76,.87,metal("9a8e83"))
