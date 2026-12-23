"""Mohawk Austin · Austin, Texas."""
from art import along, ashlar, brass, lit, metal, pavers, standing_seam, warm, washed, window
from details import bench
from lofts import canvas

PLACE = {'name': 'Mohawk Austin',
 'at': [-97.73607641, 30.27007827],
 'angle': -17.17,
 'group': 'attraction',
 'order': 35,
 'view': [-1.5, -6.2, 4.2, 19.9, 53, -99.83],
 'detail': 67,
 'replace': [[0.53, -0.65, 3, 3], [2.2, -22.11, 3, 3]],
 'anchor': [-1, 4, 10.7],
 'clear': [[-1, -8, 21, 35]]}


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


def awning(m, face, s, z, w, depth, fall, canvas, stripe=None, count=12):
    """Sloped fabric roof with a short valance."""
    n=count if stripe and m.detail else 1
    for j in range(n):
        a,b=s+w*(j/n-.5),s+w*((j+1)/n-.5)
        paint=canvas if j%2==0 else stripe
        u,v=face.pt(a,z-fall,depth),face.pt(b,z-fall,depth)
        m.quad(u,v,face.pt(b,z),face.pt(a,z),paint)
        m.quad(face.pt(a,z-fall-.28,depth),face.pt(b,z-fall-.28,depth),v,u,paint)
    for x in (s-w*.5,s+w*.5):
        m.tri(face.pt(x,z),face.pt(x,z-fall,depth),face.pt(x,z-fall),canvas)


def festoon(m,a,b,sag=.47,n=12,tint="ffe0a3"):
    """A slight catenary with individual bulbs on the near mesh."""
    def point(i):
        x,y,z=along(a,b,i/n)
        return x,y,z-sag*4*(i/n)*(1-i/n)
    if m.detail:
        for i in range(n):
            x,y,z=point(i)
            m.wire((x,y,z),point(i+1),.025,"584337")
            m.box(x,y,z-.164,.118,.118,.15,lit(tint))
            if i%5==2:
                m.light(x,y,z-.15,3.1,tint,True)


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    rock=ashlar("897760")
    brown=metal("513932")
    timber="a57754"
    iron=metal("343435")
    lampbox=washed("eec17d")
    stage="2c2c31"
    # Enclosed tall room at the corner and the open rooftop bar.
    m.box(1.56,7.25,-3,13.55,10.14,10.89,rock,top="927359")
    m.box(-6.5,5.81,-2.2,2.75,12.1,7.84,brown,top=timber)
    street=m.wall((8.33,12.35),(-5.16,12.35))
    street.box(6.75,7.63,13.9,.46,.33,brown,.08)
    street.panel(4.11,-.51,1.81,3.12,iron)
    street.row(3,4.84,.97,2.07,warm("594b3e"))
    for s in [1.2,6.74,12.3]:
        street.box(s,.53,.23,.24,6.82,brown,.17)
    edge=m.wall((8.33,2.14),(8.33,12.28))
    storefront(m,edge,5,-.41,8.92,3.19,4,brown,warm("614c36"),entry=[1])
    edge.row(4,4.6,1.95,1.13,window("544639"))
    awning(m,edge,5.1,3.47,10.12,1.57,.67,"433b39")
    for x in (-3.69,4.27):
        for y in (7.48,11.45):
            m.column(x,y,7.84,.1,2.48,iron,6)
    m.box(.3,9.5,10.21,9.26,5.02,.21,iron,top=standing_seam("776f69"))
    m.box(.3,8.48,7.83,7.34,.68,1.12,brown,top=timber)
    pickets(m,m.wall((-5.16,12.27),(8.24,12.27)),7.79,1.26,iron,1.64)
    # Three terraces overlooking the stage and a steep edge behind the yard.
    for i,(y,x,w,d,z) in enumerate([(-2.23,.14,16.28,8.94,3.43),(.46,.21,16.12,5.49,5.59),
                                     (3.23,.28,15.74,3.61,7.96)]):
        m.box(x,y,z-.39,w,d,.42,brown,top=timber)
        front=y-d/2
        pickets(m,m.wall((x-w/2,front),(x+w/2,front)),z,1.16,iron,1.22)
        for j in range(5):
            m.column(x-7.26+j*3.6,front+.23,-1.9,.108,z+1.94,iron,6)
        festoon(m,(x-7.12,front-.05,z-.05),(x+7.16,front-.05,z-.05),.31,14)
    m.box(8,-6.41,-3.22,.62,17.48,6.51,rock)
    m.box(8,-18.13,-3.31,.7,6.27,5.98,rock)
    m.box(8.35,-1.21,2.97,.46,4.1,1.37,lampbox)
    for j in range(8):
        m.box(8.42,-12.1+j*.62,.07,.29,.27,2.35,brown)
    m.box(-7.65,-12.19,-2.34,3.22,15.32,8.02,rock,top=timber)
    pickets(m,m.wall((-6.13,-19.48),(-6.13,-4.61)),5.69,1.17,iron)
    for j in range(10):
        m.box(-5.06,-16.01+j*.34,1.66,1.65,.36,.22+j*.363,timber)
    with m.drape():
        m.cap([(-6,-19),(7.8,-19),(7.8,-2),(-6,-2)],.16,pavers("a3917a"))
    # Stage faces the north terraces.
    m.box(2.19,-22.06,-1.89,10.54,7.12,3.6,stage,top="786550")
    m.box(2.19,-25,1.71,10.4,1.17,4.34,stage)
    m.box(2.19,-21.83,5.83,10.93,8.1,.33,brown,top=standing_seam("5b5955"))
    for x in (-2.61,6.99):
        m.box(x,-22.53,1.67,.93,5.17,4.24,brown)
        m.box(x,-18.77,3.11,.79,.91,2.81,iron)
        m.column(x,-17.96,1.33,.103,4.66,iron,6)
    for x in (-1,.6,2.2,3.8,5.4):
        m.column(x,-18.35,5.44,.137,.41,iron,6)
        m.light(x,-18.21,5.35,4.38,"ffa767" if x<2 else "88b4ff",True)
    m.light(.3,8,9.62,5.1,"ffaf67",True)
    m.light(8.3,-1.24,3.51,4.1,"ffe0b2")
    if m.detail:
        for x in (-3,.1,3.9):
            bench(m,x,4.1,8.03,2.08)
        m.tree(-9.13,-4.1,2.17,7.93,"oak")
