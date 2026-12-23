"""100 Congress · Austin, Texas."""
from art import (
    ashlar, brass, clear_glass, glass, lit_stone, metal, pavers, standing_seam, turf, warm,
    window,
)
from architecture import arcade

PLACE = {'name': '100 Congress',
 'at': [-97.74478642, 30.26399283],
 'angle': -17.58,
 'group': 'building',
 'order': 94,
 'view': [-6, -1.8, 39.9, 18.139, 37, -2.42],
 'detail': 67,
 'replace': [[-4.67, 0.87, 3, 3]],
 'anchor': [-9.1, -2, 98.91]}


def corners(x,y,w,d,k):
    """Bevel the four corners of a rectangular floor plate."""
    a,b=w/2,d/2
    return [(x+u,y+v) for u,v in [(-a+k,-b),(a-k,-b),(a,-b+k),(a,b-k),
                                   (a-k,b),(-a+k,b),(-a,b-k),(-a,-b+k)]]


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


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


def build(m):
    sandstone=ashlar("d0b895")
    white=lit_stone("e7d4af")
    granite="976e56"
    metalwork=metal("806957")
    glasswork=warm("544f4b")
    base=[(-23.88,-40.47),(22.51,-37.46),(22.51,-28.89),(18.81,-24.08),
          (6.17,-14.39),(6.17,12.19),(23.65,26.49),(23.65,34.07),
          (19.71,34.07),(19.71,40.15),(-23.88,40.84)]
    arcade(m,base,13.87,sandstone,glasswork,bay=5.16,arch=True,base=-3.01,sill=.54,
           margin=.18,sides=(0,1,3,5,6,8,9,10),cap="b5a38e")
    f=m.walls(base)[4]
    storefront(m,f,f.length/2,.18,f.length-.21,11.39,10,metalwork,glass("4d6876"),entry=(4,5))
    for j in range(11):
        f.box(.3+j*2.59,.31,.14,.97,10.99,clear_glass("89b4bd"),.71)
    f.arch(f.length/2,.31,10.17,12.23,white,1.23)
    f.arch(f.length/2,.31,9.26,11.57,glass("436576"),1.29)
    canopy(m,f,f.length/2,4.62,10.86,5.13,metalwork,"b89e7f",posts=False)
    with m.drape():
        m.cap([(6.42,-14.14),(20.12,-24.29),(20.12,23.11),(6.42,11.97)],.17,pavers("dfcfb5"))
        for y in (-10.1,10.1):
            m.box(15.51,y,.17,8.23,2.46,.62,granite,top=turf("6b8654"))
            m.tree(16.37,y,.79,5.14,"oak")
    for y in (-13,10):
        m.light(7.32,y,9.1,11,"fed996",True)
    # Chamfered ends below two narrower clerestory tiers.
    for idx,(w,d,k,z,top,n) in enumerate([(30.07,71.27,9.41,13.87,63.97,13),
                                          (24.33,71.27,9.16,63.97,75.68,3),
                                          (18.43,65.39,6.05,75.68,87.09,3)]):
        plan=corners(-8.93,-1.47,w,d,k)
        m.prism(plan,z,top,sandstone,cap="b8a88d")
        pitch=(top-z)/n
        for j,f in enumerate(m.walls(plan)):
            count=round(f.length/3.73)
            width=f.length/count
            for t in range(n):
                level=z+t*pitch
                if m.detail:
                    f.panel(f.length/2,level+.14,f.length,.28,granite,.056)
                    f.row(count,level+.77,2.21,width*.791,lambda i: glasswork if (i*7+t*9+j*5)%11 in (0,4,7) else window("544f4b"),out=.08)
                    f.panel(f.length/2,level+2.88,f.length,.12,metalwork,.12)
                else:
                    f.panel(f.length/2,level+.74,f.length-.48,2.16,glasswork,.095)
            f.box(f.length/2,top-.74,f.length+.15,.62,.73,white,.22)
            if m.detail and j in (2,6):
                for i in range(1,count,3):
                    f.box(i*width,z,.31,.29,top-z,granite,.15)
    # Standing-seam ridgeline with two lit triangular end walls.
    gable(m,-9.05,-1.47,87.09,11.66,59.36,11.61,standing_seam("806451"),white,over=.11,across=False)
    m.box(-9.05,-1.47,98.53,.72,59.72,.34,metalwork)
    for end in (-1,1):
        y=-1.47+end*29.77
        m.tri((-13.39,y,88.21),(-4.71,y,88.21),(-9.05,y,96.91),granite)
        m.light(-9.05,y,90.18,9.47,"ffce91")
        if m.detail:
            for i in range(5):
                m.box(-9.05,y+.051*end,88.96+i*1.02,6.61-i*1.02,.12,.26,metalwork)
