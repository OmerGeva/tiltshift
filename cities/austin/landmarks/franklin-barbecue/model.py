"""Franklin Barbecue · Austin, Texas."""
from math import pi
from art import brass, brick, lit_stone, metal, pavers, rectangle, standing_seam, warm, washed
from details import bench
from architecture import mechanical
from lofts import canvas

PLACE = {'name': 'Franklin Barbecue',
 'at': [-97.73126223, 30.27017622],
 'angle': -23.23,
 'group': 'attraction',
 'order': 32,
 'view': [0, -1.55, 3.65, 20.207, 62, -31.77],
 'detail': 67,
 'replace': [[0.22, -0.82, 3, 3]],
 'anchor': [0, -15, 8.3],
 'clear': [[0.1, -16, 19, 5]]}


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


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    mint="5bb6ab"
    silver=metal("adb3ae")
    roof=standing_seam("6b6e70")
    trim=metal("293e42")
    chalk=lit_stone("f5edda")
    red=washed("dd512d")
    pan=warm("3e5754")
    plan=rectangle(.04,-7.94,15.86,15.77)
    m.prism(plan,-2.21,4.86,mint,"8d928e")
    m.box(.04,-8.1,4.74,16.67,16.11,.33,trim,top=roof)
    face=m.wall(plan[0],plan[1])
    storefront(m,face,7.93,1.33,14.67,2.74,5,chalk,pan,entry=[2])
    awning(m,face,7.92,4.64,16.79,2.21,.8,roof)
    for x in (-7.3,-2.56,2.6,7.36):
        m.column(x,-17.87,.34,.072,3.65,trim,6)
    m.box(0,-16.97,-.4,16.36,2.24,1.72,"ad9f87",top=pavers("cfbe9d"))
    for j in range(5):
        m.box(.17,-19.41+j*.301,.27,3.2,.31,.29+j*.184,"d7c5ac")
    for s in (-1,1):
        pickets(m,m.wall((s*1.83,-18.08),(s*8.04,-18.08)),1.31,1.14,trim,1.41)
        m.rail([(1.66*s,-19.63,.43),(1.66*s,-19.61,1.55),(1.66*s,-18.06,2.4)],.063,trim)
        w=m.wall(*([plan[1],plan[2]] if s>0 else [plan[3],plan[0]]))
        w.row(5,1.92,1.97,2.17,pan)
        w.box(w.length/2,1.66,w.length,.13,.19,chalk,.08)
        awning(m,w,w.length/2,4.54,w.length+.26,1.22,.81,roof)
    m.box(0,-13.95,5,.23,.19,2.29,trim)
    m.box(0,-15.35,7.15,.23,3.18,.26,trim)
    m.ellipsoid(0,-16.59,6.24,2.73,.21,1.38,red,24,9)
    m.ellipsoid(0,-16.68,6.23,2.42,.24,1.08,washed("f4e2b1"),24,9)
    # The large vents and lower cooking bays make the second wing legible.
    m.prism([(-7.62,0),(8,0),(8,15.83),(-7.43,13.61)],-3,4.35,brick("9f6a4b"),"949798")
    for x in (-3.79,3.86):
        gable(m,x,7.42,4.35,7.68,14.78,1.57,roof,silver,across=False)
        for i in range(3):
            y=2.89+i*4.77
            m.column(x+.68,y,5.58,.43,3.2,metal("5d6264"),10)
            m.column(x+.68,y,8.68,.58,.23,trim,10)
            m.column(x+.68,y,9.18,.72,.33,trim,10,.17)
            if m.detail:
                for k in (-1,1):
                    m.column(x+.68+k*.42,y,8.82,.042,.44,trim,5)
        if m.detail:
            w=m.wall((x+3.24,14.77),(x-3.24,14.77))
            w.panel(3.24,0,5.19,3.79,"463730")
            m.beam((x-2.07,15.23,1.28),(x+2.07,15.23,1.28),.71,trim,14)
            for sign in (-1,1):
                m.ellipsoid(x+sign*2.06,15.23,1.28,.42,.71,.71,trim,10,5)
                m.box(x+sign*1.88,15.34,-.78,.23,.5,1.9,trim)
    if m.detail:
        mechanical(m,-2,-5.42,5.07,4.4,3.13,.81,"9d9b90")
        for j in range(4):
            with m.drape():
                bench(m,9.84,-11.45+j*3.04,.1,2.12,pi/2)
    m.light(0,-17,6,5.41,"ff955f")
    for j in (-6,-2,2,6):
        m.light(j,-17.3,3.56,5.1,"ffce93",True)
