"""Moody Amphitheater at Waterloo Park · Austin, Texas."""
from math import sin
from art import ashlar, brass, lit, lit_stone, metal, pavers, silvered, warm
from details import planter
from bridges import girder

PLACE = {'name': 'Moody Amphitheater at Waterloo Park',
 'at': [-97.73628566, 30.27451689],
 'angle': 74.4,
 'group': 'attraction',
 'order': 46,
 'view': [0, -6.1, 5.2, 19.288, 55, -42.4],
 'detail': 67,
 'anchor': [0, -4, 14.9],
 'clear': [[0, 0, 60, 39], [0, -26, 43, 19]]}


def storefront(m, wall, s, z, w, h, count, trim, pane, *, entry=(), out=.075):
    """Transomed front with recessed double doors in selected bays."""
    bay=w/count
    for i in range(count):
        x=s-w/2+bay*(i+.5)
        sill=.08 if i in entry else .39
        wall.panel(x,z+sill,bay-.16,h-sill,pane,out)
        if i in entry or m.detail:
            wall.panel(x,z+sill,.099,h-sill,trim,out+.067)
            wall.panel(x,z+h*.77,bay-.093,.113,trim,out+.074)
        if i in entry and m.detail:
            for sign in (-1,1):
                wall.box(x+sign*.129,z+.95,.05,.09,.52,brass("cfb974"),out+.158)
    for j in range(count+1):
        wall.box(s-w/2+j*bay,z,.161,.19,h+.12,trim,out+.089)
    wall.box(s,z+h,w+.19,.32,.13,trim,out+.057)


def build(m):
    white=lit_stone("f5f4e8")
    edge=metal("e2e8e8")
    silver=metal("b5c8cb")
    wall=ashlar("d5c8ae")
    slate="43464a"
    m.prism([(-28,-14),(-24,-17.2),(20,-17.2),(27,-11),(27,10.2),
             (17.1,17.4),(-26.3,17.4),(-28.3,10.3)],-3.52,2.13,wall,cap=pavers("c3bdb3"))
    m.box(.06,-6.7,2.13,32.83,17.14,.64,"6f737b",top="6f747b")
    m.box(.11,5.1,2.12,30.44,6.31,5.57,slate,top="a0aba3")
    # Covered backstage rooms sit along Trinity Street.
    m.box(-1.55,12.39,2.12,40.92,8.66,4.28,wall,top="97aa63")
    m.box(-1.55,12.39,6.36,41.17,8.81,.12,edge,top="97b170")
    rear=m.wall((18.91,16.76),(-22,16.76))
    storefront(m,rear,20.5,2.26,39.44,3.47,16,"80735d",warm("4f6962"),entry=[3,4,13])
    for sign in (-1,1):
        for i in range(10):
            m.box(sign*(18.23+i*.58),-15.13,-2.45,.59,4.14,4.58-.24*i,wall,top="ede2ce")
        for x in (17.5,23.96):
            m.box(sign*x,-3.46,2.11,.37,.49,8.11,silver)
        for y in (2.15,7.31,13.6):
            m.box(sign*15.6,y,2.1,.38,.54,8.63,white)
        m.box(sign*11.98,14.41,6.47,.39,.51,4.77,silver)
        for j in range(5):
            m.box(17.08*sign,-11.51,6.39+j*.65,1.32,1.06,.58,slate)
        if m.detail:
            for j in range(9):
                m.box(sign*16.7,-12.42,4.1+j*.51,.44,.39,.447,"2e363f")
    # Trusses and glazed central rain cover on a 20-foot-square grid.
    for j in range(9):
        x=(j-4)*6.096
        m.box(x,0,10.34,.23,30.48,.29,white)
        m.box(x,0,12.11,.27,30.48,.22,silver)
        if m.detail:
            for k in range(10):
                y=(k-5)*3.048
                a,b=(10.57,12.14) if k%2 else (12.14,10.57)
                girder(m,(x,y,a),(x,y+3.048,b),.115,.123,edge)
    for i in range(6):
        m.box(0,(i-2.5)*6.096,10.65,48.87,.23,.58,silver)
    m.box(.36,-3.02,12.32,31.84,24.01,.13,silvered("accaca"))
    # Projecting white blades alternate direction with every layer.
    for tier in range(15 if m.detail else 5):
        z=9.86+tier*(.227 if m.detail else .77)
        count=(29 if tier%2 else 19) if m.detail else (16 if tier%2 else 11)
        for i in range(count):
            f=i/(count-1)-.5
            k=sin(73.4*i+5.77*tier)
            paint=white if (i+tier)%5 else edge
            if tier%2:
                x=f*54.89+.53*sin(3.449*tier)
                depth=32.9-8.35*(2*f)**4+2.7*k
                m.box(x,.87*k,z,.163,depth,.182,paint)
            else:
                y=f*33.5+.76*sin(tier*4.2)
                length=56.55-7.1*(2*f)**4+2.16*k
                m.box(.88*k,y,z,length,.175,.182,paint)
    # Open central playing area and a string of recessed footlights.
    for i in range(11):
        x=-13.43+2.69*i
        m.light(x,-13,9.22,5.41,"ffdcab" if i%2 else "d3edff",True)
        if m.detail:
            m.box(x,-13,9.38,.49,.51,.58,slate,top="41444b")
            m.box(x,-15.21,2.78,.98,.47,.19,"44474d",top=lit("fbd697"))
    for i in range(-3,4):
        x=4.27*i
        m.light(x,-.58,6.83,6.54,"ffae79" if i%3 else "90beff")
        if m.detail:
            m.box(x,1.87,2.79,3.98,.24,4.47,"333e49")
            m.box(x,1.64,2.79,.18,.1,4.46,lit("ffb36e"))
    for x in (-21,-11,0,11,21):
        m.light(x,10.3,10,7.1,"ffddaf")
    with m.drape():
        for x,y in [(-31,-9),(-30,-18),(28,-11),(33,-17),(-26,-29),(24,-27),(-24,-35)]:
            m.tree(x,y,.21,6.1+abs(y)%4,"elm")
        for s in (-1,1):
            for i in range(5):
                planter(m,21.3*s,-20-2.87*i,.22,1.22,"b2a28d","6d903d")
