"""Neill-Cochran House Museum · Austin, Texas."""
from math import cos, sin, sqrt, tau
from art import ashlar, leaf, lit_stone, rectangle, standing_seam, warm
from details import doric, hip, sash, shrub

PLACE = {'name': 'Neill-Cochran House Museum',
 'at': [-97.74826553, 30.28748756],
 'angle': -4.56,
 'group': 'attraction',
 'order': 58,
 'view': [0.15, 0.13, 4.59, 19.76, 54, -60.44],
 'detail': 67,
 'replace': [[1.53, -0.56, 3, 3]],
 'anchor': [8, -0.6, 11.08],
 'clear': [[3.1, -0.02, 28, 19.63], [-11, -4.24, 10, 11], [17.4, 4.2, 3, 3]]}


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


def build(m):
    stone=ashlar("d9c79d")
    trim=lit_stone("fff7df")
    chalk="fff9ed"
    green="295747"
    dark=warm("38575e")
    roof=standing_seam("797d78")
    m.box(3.66,0,-1.74,21.63,16.74,2.42,stone,top="d7bea1")
    m.box(1.95,0,.68,18.21,16.72,7.33,stone,top=False)
    # Wide cornice and low hipped roof with corbelled chimneys.
    m.box(3.7,0,7.95,22.16,17.26,.44,trim)
    m.box(3.7,0,8.38,22.46,17.59,.14,chalk)
    hip(m,3.7,0,8.52,22.91,17.93,1.24,roof,5.38)
    for x,y in [(-4.68,4.43),(-4.68,-4.57),(.49,5.67),(.49,-5.67)]:
        m.box(x,y,8.51,.77,1.23,2.16,stone)
        m.box(x,y,10.57,.99,1.45,.22,chalk)
    # Six round columns face the entrance walk.
    for i in range(6):
        y=-7.53+3.01*i
        m.box(13.76,y,.68,1.08,1.07,.27,chalk)
        doric(m,13.76,y,.95,6.86,.37,trim,chalk)
        m.box(13.76,y,7.81,1.02,1.02,.24,chalk)
    m.box(12.58,0,4.17,3.06,15.46,.25,chalk,top="b49775")
    for u,v in [(-7.8,-1.59),(1.59,7.8)]:
        pickets(m,m.wall((13.74,u),(13.74,v)),4.4,1.05,chalk,.235)
    for i in range(5):
        m.box(14.48+i*.32,0,-.48,.42,3.31,1.09-i*.14,stone,top="ead3b1")
    for i,f in enumerate(m.walls(rectangle(1.95,0,18.21,16.72))):
        n=5 if i%2 else 6
        for j in range(n):
            u=(j+.5)*f.length/n
            for level in (0,1):
                z=level*3.72
                if i==1 and j==2:
                    f.box(u,z+.71,2.04,.28,2.88,chalk,.083)
                    f.panel(u,z+.77,1.34,2.43,"633923",.26)
                    f.panel(u,z+3.26,1.59,.28,dark,.25)
                    for sign in (-1,1):
                        f.panel(u+sign*.84,z+.89,.23,2.24,dark,.25)
                else:
                    sash(f,u,z+1.37,1.14,2.01,dark,chalk,arched=False)
                    for sign in (-1,1):
                        f.box(u+sign*.931,z+1.39,.46,.13,2.03,green,.09)
                    if m.detail:
                        f.box(u,z+3.43,1.57,.29,.17,trim,.11)
    # The lower, offset western part remains tucked under its own roof.
    m.box(-10.58,-4.11,-.95,7.86,8.39,5.21,stone)
    hip(m,-10.58,-4.11,4.26,8.42,9.14,1.32,roof)
    west=m.wall((-14.56,.05),(-14.56,-8.31))
    for j in range(3):
        sash(west,1.42+j*2.77,1.34,1.17,2,dark,chalk,arched=False)
    m.wall((-14.46,-8.34),(-7.07,-8.34)).row(3,1.38,1.91,1.01,dark)
    for x,y in [(12.42,0),(12.42,5.86),(12.42,-5.86),(-9,-9)]:
        m.light(x,y,3.91,5.71,"ffcd96",True)
    with m.drape():
        m.cap([(-16,9),(-16,-9.72),(16,-10),(22,-7),(21,10),(-9,11)],.12,"91ae64")
        for x,y,h in [(-11,7.4,8.92),(15.19,9.52,6.18),(-14.65,-9.47,6.58),(17.81,-9.28,5.27)]:
            m.tree(x,y,.22,h,"oak")
        if m.detail:
            for s in (-1,1):
                for j in range(6):
                    shrub(m,15.11,s*(2.22+j*1),.18,.63,"538347")
                flowerbed(m,18.49,s*4.51,.22,1.18,2.32,"e78c62",s)
