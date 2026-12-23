"""Allens Boots · Austin, Texas."""
from math import tan
from art import (
    ashlar, brass, brick, convex_parts, edges, lit, lit_stone, metal, rectangle,
    standing_seam, warm, washed, window,
)
from details import planter
from architecture import mechanical
from lofts import canvas

PLACE = {'name': 'Allens Boots',
 'at': [-97.75050462, 30.24854098],
 'angle': -17.8,
 'group': 'building',
 'order': 31,
 'view': [12.2, -33, 5.36, 20.28, 66, -47.2],
 'detail': 67,
 'replace': [[3.91, -0.69, 3, 3]],
 'frame': 810,
 'anchor': [21, -35.32, 11.92],
 'clear': [[22, -36, 6, 18]]}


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


def placard(m,wall,s,z,profile,depth,body,rim,out=.11):
    """A blank cutout, mounted parallel to a wall."""
    for v in (out,out+depth):
        for patch in convex_parts(profile):
            p=[wall.pt(s+x,z+y,v) for x,y in patch]
            for j in range(1,len(p)-1):
                m.tri(p[0],p[j],p[j+1],body)
    for (a,b),(c,d) in edges(profile):
        m.quad(wall.pt(s+a,z+b,out),wall.pt(s+c,z+d,out),wall.pt(s+c,z+d,out+depth),
               wall.pt(s+a,z+b,out+depth),rim)
        if m.detail:
            m.wire(wall.pt(s+a,z+b,out+depth+.035),wall.pt(s+c,z+d,out+depth+.035),.051,rim)


def build(m):
    tan=ashlar("cfaf88")
    white=lit_stone("f7dec1")
    black=metal("403834")
    pane=window("4c4842")
    crimson=washed("cd3520")
    # One City footprint covers several distinct tenancies.
    for low,high,end,h,color in [(-45.4,-27.23,-11.83,6.37,brick("884032")),
                                  (-27.23,-12,-13.32,5.99,"c38e68"),
                                  (-12,.07,-20.98,7.88,brick("a26342")),
                                  (.07,15.53,-4.82,7.12,tan),
                                  (15.53,29,-4.93,5.71,"d5b7a5"),(29,45.49,-5,4.54,"bcc3ba")]:
        p=rectangle((21.55+end)/2,(low+high)/2,21.55-end,high-low)
        m.prism(p,-3.18,h,color,"aaa198")
        wall=m.wall((21.55,low),(21.55,high))
        span=wall.length
        s=span/2
        wall.box(s,h-.21,span,.68,.41,white,.21)
        if low>-40:
            storefront(m,wall,s,-.032*low,span-1.4,3.51,max(3,int(span/3.12)),black,pane,entry=[1])
            awning(m,wall,s,4.12-.032*low,span-.24,1.44,.64,("9a4d34" if low<0 else "60716a"))
            if h>6.9:
                wall.row(5,5.08,1.49,1.31,pane)
        if m.detail:
            mechanical(m,9,low+3,h,3.23,2.37,.87,"8a908e",vents=1)
    # Warehouses at the rear remain visible from the reverse view.
    m.box(-8.2,-28.54,.58,7.14,32.76,7.54,tan)
    gable(m,-8.2,-28.54,8.12,7.15,32.76,1.28,standing_seam("989493"),tan,across=False)
    m.box(-5.47,-15.72,6.02,5.16,16.62,4.93,brick("9a7054"),top="a09c95")
    m.box(-13,13.26,-1.5,17,7.05,7.47,brick("b47c59"))
    m.box(-11.66,21.47,-1.54,10.97,11.43,6.73,tan)
    rear=m.wall((-11.78,-45.4),(21.55,-45.4))
    rear.row(7,3.57,1.31,1.51,pane,out=.14)
    rear.box(16.65,5.38,33.27,.23,.17,white,.17)
    rear.panel(22.1,1.18,3.6,2.32,black,.16)
    rear.panel(22.1,1.22,3.14,2.07,metal("776758"),.19)
    # Projecting verandah and a plain boot-shaped silhouette.
    w=m.wall((21.55,-45.4),(21.55,-27.23))
    storefront(m,w,9.1,1.14,16.93,3.28,6,black,warm("493c2d"),entry=[2,3])
    canopy(m,w,9.09,4.56,18.35,2.94,black,metal("645151"))
    w.box(9.09,4.96,18.2,.54,1.37,"6d4130",.18)
    for j in (1.35,5.48,12.55,16.74):
        w.box(j,4.31,.32,2.41,.32,white,1.61)
        m.wire(w.pt(j,6.48),w.pt(j,4.87,2.87),.067,black)
    for j in (9.5,10.85):
        w.box(j,5.46,.19,.28,4.49,black,.42)
    boot=[(-3.73,.84),(-3.37,.38),(-2.23,.2),(-.37,.54),(.68,.58),
          (1.09,.12),(2.31,.12),(2.36,1.53),(2.09,2.16),(2.48,5.23),
          (1.22,4.83),(-.09,5.18),(-.36,2.03),(-1.35,1.41),(-3.3,1.08)]
    placard(m,w,10.01,6.49,boot,.36,crimson,lit("ffae6c"),.59)
    for y in (-40,-36,-32):
        m.light(23.46,y,6.68,5.4,"ffa968")
    with m.drape():
        for y in (-44,-29):
            planter(m,24.55,y,.1,.74,"6f4533","7b9342")
