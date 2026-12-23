"""Stubb’s Waller Creek Amphitheater · Austin, Texas."""
from art import along, ashlar, brass, ceramic, lit, lit_stone, metal, setts, standing_seam, warm
from details import cafe, hip
from lofts import canvas

PLACE = {'name': 'Stubb’s Waller Creek Amphitheater',
 'at': [-97.73618263, 30.26869126],
 'angle': -18.24,
 'group': 'attraction',
 'order': 33,
 'view': [11.6, -9.5, 2.36, 19.163, 44, -122.76],
 'detail': 67,
 'replace': [[-1.11, -1.33, 3, 3], [6.21, -21.82, 3, 3], [31.14, -0.11, 3, 3]],
 'anchor': [17, -17, 9.4],
 'clear': [[12, -2.6, 34.5, 30], [16, -21, 17, 18]]}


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


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True,end=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    # End shared runs with a single post at the junction.
    for j in range(max(n,1)+int(end)):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    plaster=ashlar("ead5ac")
    stucco=lit_stone("f2dfbc")
    timber="7b482c"
    tile=ceramic("b7593a")
    iron=metal("353639")
    pane=warm("5c4134")
    # The street and yard are a full level apart.
    m.box(1.97,-21.74,-5.79,21.49,19.91,10.43,plaster,top="968a73")
    m.box(2.6,-20.09,4.64,4.68,17.71,1.97,"b9936a")
    hip(m,2.6,-20.09,6.61,5.35,18.15,.9,tile)
    street=m.wall((-8.78,-11.79),(-8.78,-31.69))
    for i in range(5):
        u=(i+.5)*3.98
        street.arch(u,.86,3.25,3.88,stucco,.08)
        street.arch(u,1.01,2.7,3.29,pane,.13)
        if m.detail:
            street.panel(u,1.09,.129,2.84,timber,.17)
        street.box(i*3.98+.08,.18,.19,.19,3.49,timber,2.33)
    awning(m,street,10,4.19,20.62,2.54,.73,tile)
    street.box(10,3.26,20.66,.23,.39,timber,2.37)
    m.box(-3.35,0,-3.18,5.17,15.65,7.47,plaster,top=tile)
    m.box(2.48,-4.43,-3.73,6.92,6.87,7.18,timber,top=standing_seam("8a7562"))
    m.box(31.17,-.45,-4.81,5.15,16.53,6.25,timber,top="655244")
    storefront(m,m.wall((28.58,7.41),(28.58,-8.5)),7.98,-2.02,14.7,2.76,5,iron,pane)
    # Standing room slopes gently down to the proscenium.
    with m.drape():
        m.cap([(4,-9),(11,-14),(27,-15),(28,11),(4,11)],.25,setts("b8996e"))
    m.box(6.31,-8.74,-3.42,13.32,6.72,5.06,timber,top="d19b67")
    pickets(m,m.wall((12.97,-5.34),(-.28,-5.34)),1.64,1.17,iron)
    pickets(m,m.wall((12.97,-12.07),(12.97,-5.34)),1.64,1.17,iron,end=False)
    for j in range(11):
        m.box(8.97,-1.29-.37*j,-1.95,2,.41,1.12+.24*j,timber,top="ba8256")
    # The canopy swings diagonally into the corner at the south end.
    stage=m.wall((26.43,-19.62),(13.78,-12.63))
    w=stage.length
    stage.box(w/2,-5.6,w,11.36,5.03,"4e4039",-4.72,top="6e5745")
    stage.box(w/2,-.62,w,1.45,6.94,iron,-9.72)
    stage.box(w/2,5.21,w+1.22,12.31,.67,"3e4649",-4.81,top=standing_seam("686866"))
    for s in (.64,w-.64):
        stage.box(s,-.54,1.33,8.61,5.82,iron,-5.1)
        stage.box(s,1.78,1.21,1.41,3.04,"222835",.32)
        if m.detail:
            for i in range(6):
                stage.panel(s,1.83+i*.49,1.16,.07,"747275",1.08)
        stage.box(s,-.58,.19,.15,5.8,iron,.31)
    if m.detail:
        for j in range(10):
            x,y=stage.xy(1.6+j*1.24,.42)
            m.column(x,y,4.62,.17,.46,iron,7)
            m.light(x,y,4.48,4.52,("ff9559","90bfff","f99979")[j%3],True)
        for x in (2.3,6.2,10.37):
            cafe(m,x,-9.14,1.65,"b85637")
        for y in (1,7):
            for x in (2,27):
                m.column(x,y,-3.5,.083,8.1,timber,6)
            festoon(m,(2,y,4.58),(27,y,4.58),1.12,21)
        for u in (2.1,6.3,10.2,14.1,18.1):
            m.light(*street.pt(u,3.12,1.64),4.63,"ffbe73",True)
    m.light(18,-17,2.37,10.37,"e9aa66")
    m.light(7,-6,4,8.3,"ffb769")
