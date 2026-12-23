"""Continental Club · Austin, Texas."""
from art import brass, brick, lit, lit_stone, metal, warm, washed, window
from architecture import mechanical
from lofts import canvas

PLACE = {'name': 'Continental Club',
 'at': [-97.74900957, 30.25054068],
 'angle': -16.64,
 'group': 'attraction',
 'order': 30,
 'view': [-2, -0.7, 3.78, 20.399, 64, 89.64],
 'detail': 67,
 'replace': [[-0.64, -0.5, 3, 3]],
 'anchor': [-12, -4, 7.3],
 'clear': [[-13, -2, 4.6, 17]]}


def fenestration(m, plan, z, top, floors, pitch, pane, trim, *, arch=False, sides=None,
                 width=.55, height=.61, lintel=False, cornice=True):
    """Regular punched openings, keeping sills and recessed lights at street scale."""
    rise=(top-z)/floors
    for index,wall in enumerate(m.walls(plan)):
        if sides is not None and index not in sides:
            continue
        n=max(1,round(wall.length/pitch))
        step=wall.length/n
        w=min(width*step,1.73*height*rise if arch else step-.1)
        for i in range(floors):
            level=z+(i+.45*(1-height))*rise
            for j in range(n):
                u=(j+.5)*step
                if m.detail and (arch is True or (arch and i in arch)):
                    wall.arch(u,level,w,rise*height,pane,.078,6)
                else:
                    wall.panel(u,level,w,rise*height,pane,.078)
                if m.detail and lintel:
                    wall.panel(u,level-.12,w+.36,.16,trim,.14)
                    wall.panel(u,level+.044,.092,height*rise-.16,trim,.17)
        if cornice:
            wall.box(wall.length/2,top-.45,wall.length+.62,.53,.45,trim,.16)


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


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


def build(m):
    cream=lit_stone("ecddc0")
    red=brick("964231")
    trim=metal("403b3b")
    pane=warm("3a3432")
    blue=lit("83e0ff")
    plan=[(-11.29,-1.18),(11.81,-1.18),(8.35,7.22),(-11.29,7.22)]
    m.prism(plan,-2.53,7.65,red,"9b978c")
    fascia(m,plan,7.37,.31,cream,.11)
    fenestration(m,plan,3.91,7.45,1,3.32,pane,cream,width=.65,lintel=True,cornice=False,sides=[1,2,3])
    north=m.wall((-11.29,7.22),(-11.29,-1.18))
    storefront(m,north,4.24,-.12,7.51,3.27,3,trim,pane,entry=[0])
    awning(m,north,4.2,3.89,8.36,1.37,.7,"353b41")
    hall=[(-11.2,-8.78),(14.07,-8.78),(11.81,-1.18),(-11.2,-1.18)]
    m.prism(hall,-2.42,5.05,red,"847d73")
    front=m.wall((-11.2,-1.18),(-11.2,-8.78))
    front.panel(3.83,-1,7.57,5.31,"732b28",.09)
    storefront(m,front,3.81,.03,5.26,2.98,3,trim,window("392427"),entry=[1],out=.13)
    front.box(3.79,4.98,7.67,.42,.49,cream,.16)
    # Layers of folded metal, a warm lightbox and sky-blue neon.
    for z,h,c in [(2.87,.2,trim),(3.07,.11,lit("ffab4f")),(3.18,.95,washed("fff2cc")),
                  (4.13,.12,lit("f38243")),(4.25,.19,trim)]:
        front.box(3.81,z,6.65,2.94,h,c,1.45)
    for z in (4.67,5.61):
        front.box(3.8,z,6.42,.1,.084,blue,2.81)
    for s in (-1,1):
        front.box(3.81+s*3.16,4.35,.12,.124,1.31,blue,2.81)
        front.box(3.81+s*2.61,4.34,.12,.12,.91,trim,1.4)
        m.wire(front.pt(3.8+s*2.91,4.34,2.51),front.pt(3.8+s*2.91,5.47),.055,trim)
        m.light(*front.pt(3.8+s*1.88,5.1,3.02),3.7,"67adff")
        m.light(*front.pt(3.8+s*1.72,2.63,2),3.67,"ffb564",True)
    for s in (-1,1):
        front.box(3.81+s*3.24,-.51,.33,.43,3.38,cream,.14)
        front.box(3.81+s*3.26,.21,.29,.41,1.94,red,.31)
    if m.detail:
        for j in range(11):
            front.box(1+j*.56,2.96,.116,.085,.1,lit("fff5b8"),3)
        mechanical(m,2,3.25,7.65,4.95,2.46,.75,"a39d90")
        mechanical(m,6.5,-5.12,5.06,2.78,2.19,.74,"837f77",vents=1)
        for x in (-9,-7,1.2,6):
            m.column(x,.24,7.68,.25,.61,trim,7)
        back=m.wall(hall[1],hall[2])
        back.panel(3.6,1.37,1.81,2.67,trim)
