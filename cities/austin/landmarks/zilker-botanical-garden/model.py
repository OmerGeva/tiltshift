"""Zilker Botanical Garden · Austin, Texas."""
from math import cos, pi, sin, sqrt, tau
from art import ashlar, brass, leaf, lit_stone, metal, pavers, scale, standing_seam, warm, water
from details import bench, boulder, hip, planter, sedge
from bridges import girder

PLACE = {'name': 'Zilker Botanical Garden',
 'at': [-97.77153879, 30.26878001],
 'angle': 10.31,
 'group': 'attraction',
 'order': 39,
 'view': [6.8, 0.5, 3.6, 19.452, 48, -63.31],
 'detail': 67,
 'replace': [[1.88, -2.25, 3, 3]],
 'anchor': [2, 0, 10.82],
 'clear': [[2, 0, 20, 39], [21, 3, 19, 39], [-8, -5, 12, 19]]}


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


def gable(m,x,y,z,w,d,rise,roof,wall,*,over=.32,across=True):
    """Pair of pitches and end walls on a rectangular plan."""
    def p(u,v,h):
        return (x+u,y+v,z+h) if across else (x-v,y+u,z+h)
    a,b=(w/2,d/2) if across else (d/2,w/2)
    for s in (-1,1):
        m.tri(p(a*s,-b,0),p(a*s,b,0),p(a*s,0,rise),wall)
        k=a+over
        d0=(b+over)*s
        m.quad(p(-k,0,rise),p(k,0,rise),p(k,d0,-over*rise/b),p(-k,d0,-over*rise/b),roof)


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def flowerbed(m,x,y,z,rx,ry,bloom,seed=0,*,mulch="638644",curb="c8ad86"):
    """An oval bed with clusters of color raised above the leaf plane."""
    n=16 if m.detail else 9
    ring=[(x+rx*cos(i*tau/n),y+ry*sin(i*tau/n)) for i in range(n)]
    m.prism(ring,z-.21,z+.19,curb,mulch)
    if m.detail:
        for j in range(min(19,round(rx*ry*2)+2)):
            a=j*2.39996+seed
            r=.85*sqrt((j+1)/(min(19,round(rx*ry*2)+2)))
            u,v=x+r*rx*cos(a),y+r*ry*sin(a)
            w=.24+.16*abs(sin(a*3))
            m.dome(u,v,z+.16,w,.39,leaf(mulch),5,2)
            m.dome(u+w*.13,v,z+.45,w*.8,.22,bloom if j%3 else "ffd889",5,2)


def pond(m,x,y,z,rx,ry,seed=0,*,bank="aba180",color="439998",rise=.27):
    """Irregular shore with a low stone coping, lilies and marsh plants."""
    n=26 if m.detail else 14
    ring=[]
    for j in range(n):
        a=j*tau/n
        r=1+.17*sin(3*a+seed)+.08*cos(5*a-seed)
        ring.append((x+rx*r*cos(a),y+ry*r*sin(a)))
    m.prism(scale(ring,1.072,x,y),z-2.73,z+rise,bank)
    m.cap(ring,z+rise+.053,water(color))
    if m.detail:
        for j in range(0,n,2):
            u,v=ring[j]
            if j%3:
                boulder(m,u,v,z+rise,.78,.54,.42,j+seed,"a39b87","c9b992")
            else:
                sedge(m,u,v,z+rise,.96,j)
            for dx,dy in [(0,0),(.32,.23)]:
                m.column(x*.27+u*.73+dx,y*.27+v*.73+dy,z+rise+.061,.21,.056,"799148",6)


def footbridge(m,x,y,z,span,w,h,deck,trim,*,angle=0):
    """Shallow arch with a gently curved handrail."""
    def point(t,s,d=0):
        return (x+span*t*cos(angle)-s*sin(angle),y+span*t*sin(angle)+s*cos(angle),
                z+h*(1-4*t*t)+d)
    n=14 if m.detail else 6
    for j in range(n):
        a,b=j/n-.5,(j+1)/n-.5
        girder(m,point(a,0),point(b,0),w,.29,deck)
        for s in (-w*.47,w*.47):
            girder(m,point(a,s,1.19),point(b,s,1.19),.105,.13,trim)
            if not j%2:
                m.box(*point(a,s),.13,.13,1.33,trim)
            if m.detail:
                m.wire(point(a,s,.67),point(b,s,.67),.066,trim)
    for s in (-w*.47,w*.47):
        m.box(*point(.5,s),.13,.13,1.33,trim)


def build(m):
    rock=ashlar("d4c4a3")
    trim=lit_stone("eee2c7")
    steel=metal("6a7265")
    roof=standing_seam("6c8f86")
    glassy=warm("56736b")
    # Lower, west-facing wing with a deep porch beside the entrance.
    m.box(-.04,-14.54,-3.8,19.03,7.64,7.75,rock,top="999e8e")
    m.box(-3.11,-3.41,-2.17,5.05,13.59,6.28,rock,top="bcbfb0")
    m.box(4.19,.1,-3.76,10.63,36.21,7.76,rock)
    gable(m,4.2,-3.87,4.03,10.72,23.4,2.63,roof,rock,across=False,over=.81)
    hip(m,4.17,13,3.91,11.87,11.64,1.24,roof,ridge=7.43)
    m.box(-.01,-16.74,3.81,20.26,4.22,.36,steel,top=roof)
    m.box(-7.32,-4.06,3.98,4.61,14.38,.33,trim,top=roof)
    for y in (-10,-6,-2,2):
        m.column(-9.21,y,1.1,.17,2.96,steel,7)
    west=m.wall((-5.67,3.46),(-5.67,-10.51))
    storefront(m,west,6.79,1.58,12.64,2.37,5,steel,glassy,entry=[1,2])
    m.box(-9.67,-3.49,-1.9,8.27,13.18,3.57,rock,top=pavers("e4dac6"))
    m.box(-14.45,-2.92,.4,1.69,5.48,1.12,rock)
    # Long band of glass looks out over the lower garden beds.
    sun=m.wall((9.53,-18),(9.53,18.1))
    sun.box(18,.68,36.22,.42,.31,trim,.12)
    for j in range(3):
        storefront(m,sun,6.08+j*11.92,.94,10.74,2.74,4,steel,glassy,entry=[1])
    m.box(12.03,-.65,-4.13,5.1,32.26,5.13,rock,top=pavers("ebceaa"))
    pickets(m,m.wall((14.58,-16.71),(14.58,-4.67)),1,1,steel,2.36)
    pickets(m,m.wall((14.58,-1.21),(14.58,15.37)),1,1,steel,2.36)
    for j in range(13):
        m.box(14.78+j*.41,-2.99,-3.3,.44,3.41,4.18-j*.222,rock,top=trim)
    pond(m,23.11,6.43,-1.85,5.92,7.1,3)
    footbridge(m,23.22,7.13,-1.41,13.4,1.98,1.21,"9d6c39","be5634",angle=.11)
    with m.drape():
        for x,y in [(-8,9),(-12,14),(5,24),(19,-19),(26,18),(30,-4),(-13,-19)]:
            m.tree(x,y,.06,6.3+abs(x%4),"oak")
        for j in range(3):
            for i in range(2):
                flowerbed(m,18.87+6.74*i,-8.17-j*4.18,.12,2.84,1.33,["da6367","f4bdca","ca5080"][j],2*i+j)
        for j in range(3):
            flowerbed(m,-3.9-j*1.38,6.76+j*5,.12,2.34,1.51,"ed8b7d",j)
        for x,y in [(29.4,6.39),(26.27,15.84),(12.36,18.82),(-11.6,-13.93)]:
            m.tree(x,y,.14,5.1,"redbud")
    if m.detail:
        for y in (-14,-9,2,10,14):
            planter(m,13.03,y,1,.76,"a06b46","64a14b","df899b")
        for y in (-7.1,1,11):
            bench(m,11.81,y,1.04,2.53,pi/2)
        for x in (11.23,13.67):
            for y in range(3,15,3):
                m.column(x,y,1,.111,2.63,"866a49",6)
        for j in range(19):
            m.box(12.47,2.74+j*.54,3.58,3.72,.14,.24,"94744e")
        for j in range(4):
            m.light(10.5,-12.5+j*8.73,3.31,6.2,"ffcf89",True)
    m.light(-6.67,-3,3.78,7.04,"ffe5b1",True)
    m.light(23,7,1.16,6.57,"d7f9e1")
