"""The Independent · Austin, Texas."""
from art import curtain, glass, lit_stone, metal, rectangle, washed, water
from architecture import arcade, facade, mechanical

PLACE = {'name': 'The Independent',
 'at': [-97.75094196, 30.26774395],
 'angle': -17.7,
 'group': 'building',
 'order': 7,
 'view': [-3, 0, 95, 17.184, 58, -11.3],
 'detail': 67,
 'replace': [[-2.0, 1.82, 3, 3]],
 'anchor': [-7, 4, 211]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def build(m):
    concrete=lit_stone("d8dad6")
    silver=metal("a5b0b2")
    windowwall=curtain("538090")
    graphite=metal("3e515f")
    base=[(-41,-23),(-17,-26),(-3,-24),(20,-24),(20,-32),(41,-32),(41,-11),
          (32,-11),(32,26),(25,26),(25,32),(-32,32),(-32,27.9),(-41,27.9)]
    arcade(m,base,5.72,"b1aba1",glass("4e626b"),bay=6.95)
    facade(m,base,5.72,26.49,metal("748085"),silver,bay=2.05,pier=.44,floors=7,
           belt=.79,rail="9fa6a5",cap="ccc8bc",crown=concrete)
    for i,w in enumerate(m.walls(base)):
        if w.length<11:
            continue
        if m.detail:
            for j in range(round(w.length/4.13)):
                u=1.41+j*4.13
                w.panel(u,5.92,.82,20.12,metal("b7bfbd") if j%3 else "d6d7cd",.23)
    terrace=rectangle(-6,4,54,42)
    facade(m,terrace,26.49,32.86,glass("305560"),concrete,bay=5.33,pier=.64)
    m.box(24,5,26.5,8.7,29,.3,concrete,top=water("49afbd"),bottom=False)
    for j in range(6):
        m.tree(-36.5,-17+j*7.14,26.49,4.6,"oak")
        if m.detail:
            m.box(29.85,-7+j*4.5,26.49,2.38,1.16,.52,"fcf7e6",.25,bottom=False)
    # Four groups shift both ways. The corners share a continuous central core.
    blocks=[(-8.35,5.38,32.86,73.14,12),(.68,-2.46,73.14,113.81,12),
            (-8.35,-2.46,119.67,159.4,12),(.68,5.38,159.4,199.67,12)]
    for index,(x,y,z,top,n) in enumerate(blocks):
        w,d=48.16,33.7
        plan=rectangle(x,y,w,d)
        m.cap(plan,z,"d3cdc4")
        facade(m,plan,z,top,windowwall if index%2 else curtain("62889c"),silver,
               bay=2.79,pier=.176,floors=n,belt=.41,rail=concrete,crown=concrete)
        for j,face in enumerate(m.walls(plan)):
            length=face.length
            at_start=(j+index)%2
            u=(.21 if at_start else .79)*length
            face.panel(u,z+.47,5.36,top-z-.94,glass("345f73"),.24)
            face.panel(length*.51,z,.56,top-z,concrete,.23)
            for i in range(n):
                h=z+(top-z)*i/n
                x0=(.74 if at_start else .26)*length
                band=.445*length
                if m.detail:
                    face.box(x0,h,band,1.58,.29,concrete,.77)
                    face.panel(x0,h+.29,band,1.02,glass("78a2b2"),1.47)
                    face.panel(x0,h+1.26,band,.1,graphite,1.55)
                elif i%2==0:
                    face.panel(x0,h,band,.5,concrete,.17)
    # Cantilevered lounge between the middle tiers.
    mid=rectangle(-6.9,-4.71,60.53,41.1)
    facade(m,mid,113.81,119.67,glass("355a6e"),concrete,bay=4.11,pier=.33,crown=concrete)
    m.cap(mid,113.81,washed("c0c6c5"))
    fascia(m,mid,113.81,.87,concrete)
    # Perforated steel screen above the penthouses.
    roof=rectangle(.68,5.38,46.7,32.81)
    facade(m,roof,199.67,210.91,metal("9aabb3"),"c4d0d2",bay=1.15,pier=.45,
           floors=4,belt=.52,cap=False,crown=concrete)
    mechanical(m,2.2,5.74,199.67,29,15.68,8.22,graphite,vents=3)
    for x,y in roof:
        m.light(x,y,210.87,1.81,"ff6550",True)
