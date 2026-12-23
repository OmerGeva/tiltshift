"""O. Henry Museum · Austin, Texas."""
from math import cos, sin, sqrt, tau
from art import ashlar, brick, leaf, lit_stone, rectangle, shingle, warm
from details import hip, roundel, sash, shrub
from bridges import girder

PLACE = {'name': 'O. Henry Museum',
 'at': [-97.73911536, 30.26568098],
 'angle': -17.53,
 'group': 'attraction',
 'order': 57,
 'view': [0, 0.18, 2.88, 20.762, 51, -176.47],
 'detail': 67,
 'replace': [[0.43, -0.45, 3, 3]],
 'anchor': [0, 2.33, 7.61],
 'clear': [[0, 0.72, 15.73, 16.72],
           [-3, 13.9, 11.6, 5.24],
           [5, 13, 2.62, 3.02],
           [9.22, -4.1, 2.12, 3.2]]}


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


def build(m):
    siding=lit_stone("f3dfac")
    ivory="fff7d8"
    trim="286258"
    ochre="b65236"
    pane=warm("3c5a5b")
    shingles=shingle("69605c")
    buff=ashlar("b6a68a")
    m.box(.36,-.26,-.92,10.64,11.84,1.54,buff,top="b5895b")
    m.box(.54,-.93,.62,10.94,10.51,3.36,siding,top=False)
    m.box(-5.38,-3,.21,1.43,6.05,3.79,siding,top=False)
    m.box(.54,-.93,3.88,11.34,10.81,.21,trim,top=False)
    hip(m,.54,-.93,4.07,11.91,11.55,1.83,shingles,3.29)
    m.box(3.43,3.72,.59,5.19,5.09,3.61,siding,top=False)
    gable(m,3.43,3.17,4.18,5.32,6.19,1.92,shingles,siding,across=False)
    gable(m,-3.43,-3,3.99,5.32,6.18,1.73,shingles,siding)
    m.box(-1.3,-1.37,4.64,.88,.85,1.65,brick("98563f"))
    m.box(-1.3,-1.37,6.29,1.07,1.06,.17,ochre)
    # Narrow side lights and paired openings in the front bay.
    for w,n in [(m.wall((6.05,6.28),(.83,6.28)),2),(m.wall((6.07,-6.18),(6.07,6.19)),4),
                (m.wall((-4.91,-6.23),(6.03,-6.23)),4),(m.wall((-6.12,-.01),(-6.12,-6.07)),2),
                (m.wall((-4.96,4.19),(-4.96,-.09)),1)]:
        for j in range(n):
            s=w.length*(j+.5)/n
            sash(w,s,1.38,1,1.87,pane,trim,arched=False)
            w.box(s,3.32,1.51,.21,.14,ochre,.09)
        if m.detail:
            for j in range(18):
                w.box(w.length/2,.74+j*.175,w.length,.043,.018,"d6b57d",.018)
    front=m.wall((6.08,6.31),(.76,6.31))
    front.box(2.66,4.03,5.4,.28,.16,ochre,.13)
    roundel(front,2.66,4.87,.36,pane,trim,.19,.093,14)
    for sign in (-1,1):
        girder(m,(3.43,6.64,6.12),(3.43+2.93*sign,6.64,3.99),.14,.18,ivory)
        girder(m,(3.43,6.67,5.87),(3.43+2.31*sign,6.67,4.17),.14,.08,trim)
    # Turned posts and small cutouts in the shaded porch.
    m.box(-1.89,5.29,.34,5.48,2.01,.35,"b17d54")
    m.quad((-4.89,4.11,4.07),(.93,4.11,4.07),(.93,6.61,3.43),(-4.89,6.61,3.43),shingles)
    m.box(-1.98,6.53,3.17,5.84,.21,.27,trim,top=ivory)
    for x in (-4.39,-2.85,-.86,.65):
        m.lathe(x,6.13,[(.124,.69),(.124,1.58),(.082,1.71),(.112,1.79),(.074,2),
                          (.074,2.71),(.116,2.79),(.118,3.36)],ivory,8)
        for sign in (-1,1):
            girder(m,(x,6.13,2.77),(x+sign*.48,6.13,3.24),.104,.081,ochre)
        m.box(x,6.12,.69,.27,.26,.86,trim,top=ivory)
    for a,b in [(-4.39,-2.85),(-.86,.65)]:
        w=m.wall((a,6.19),(b,6.19))
        pickets(m,w,.69,.79,ivory,.14)
        if m.detail:
            for i in range(5):
                w.box(.21+i*.26,.97,.14,.131,.17,ochre)
    for i in range(4):
        m.box(-1.86,6.49+i*.32,-.07,2.03,.38,.63-i*.13,ivory,top="9e714c")
    back=m.wall((.86,4.36),(-4.93,4.36))
    back.box(2.7,.65,1.32,.19,2.63,trim)
    back.panel(2.7,1.89,.92,1.04,pane,.14)
    for x in (1.16,4.31):
        sash(back,x,1.41,.88,1.66,pane,trim,arched=False)
    m.light(-2.13,5.37,3.13,4.36,"ffdb99",True)
    m.light(3.39,6.62,1.11,3.27,"ffd694")
    with m.drape():
        m.cap(rectangle(-.06,-.23,16.73,16.9),.132,"96b169")
        for x,y,h in [(-8.51,2.2,7.75),(7.95,-6.05,8.81),(-6.8,-7.81,5.93)]:
            m.tree(x,y,.17,h,"oak")
        if m.detail:
            for j in range(6):
                shrub(m,1.42+j*.91,6.98,.2,.58,"648243")
            for x,y in [(-5.36,4.81),(6.94,.52),(7.11,3.56)]:
                flowerbed(m,x,y,.16,.9,1.36,"dc6645",round(y))
