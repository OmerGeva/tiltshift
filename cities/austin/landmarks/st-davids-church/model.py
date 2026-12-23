"""St. David’s Episcopal Church · Austin, Texas."""
from math import cos, pi, sin, tau
from art import ashlar, curtain, glass, lit_stone, rectangle, shingle, warm
from details import hip, roundel
from architecture import facade, mechanical

PLACE = {'name': 'St. David’s Episcopal Church',
 'at': [-97.73934741, 30.26863304],
 'angle': -17.66,
 'group': 'attraction',
 'order': 61,
 'view': [-33, -25, 9.27, 19.76, 47, 41.66],
 'detail': 67,
 'replace': [[6.99, -0.33, 3, 3]],
 'anchor': [-34.46, -37, 24.6]}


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


def lancet(w,s,z,width,h,fill,trim,out=.1,split=True):
    """Narrow opening with a two-centred pointed head."""
    m=w.model
    r=width/2
    rise=min(1.4*r,h*.48)
    if not m.detail:
        w.panel(s,z,width,h-rise,fill,out)
        m.tri(w.pt(s-r,z+h-rise,out),w.pt(s+r,z+h-rise,out),w.pt(s,z+h,out),fill)
        return
    w.panel(s,z,width,h-rise,fill,out)
    for sign in (-1,1):
        w.box(s+sign*(r+.062),z,.14,.17,h-rise,trim,out+.04)
        def p(t):
            return w.pt(s+sign*r*(1-t*t),z+h-rise*(1-t),out)
        for j in range(4):
            a,b=p(j*.25),p((j+1)*.25)
            m.tri(w.pt(s,z+h-rise,out),a,b,fill)
            m.wire(a,b,.081,trim)
    w.box(s,z-.09,width+.46,.28,.15,trim,out+.07)
    if split:
        w.box(s,z,.07,.09,h-rise*.42,trim,out+.043)
        w.box(s,z+.44*h,width,.08,.068,trim,out+.04)
        for sign in (-1,1):
            m.wire(w.pt(s,z+h-rise*.4,out+.04),w.pt(s+sign*.82*r,z+h-rise*1.05,out+.04),.042,trim)


def rosette(w,s,z,r,tint,trim,*,out=.17):
    m=w.model
    roundel(w,s,z,r,tint,trim,out,.119*r,24 if m.detail else 10)
    if not m.detail:
        return
    for j in range(12):
        a=tau*j/12
        x=s+r*.641*cos(a)
        y=z+r*.641*sin(a)
        roundel(w,x,y,r*.156,tint if j%2 else warm("805c56"),trim,out+.04,.073,10)
        m.wire(w.pt(s,z,out+.065),w.pt(s+r*.84*cos(a+pi/12),z+r*.84*sin(a+pi/12),out+.065),.053,trim)
    roundel(w,s,z,r*.242,glass("7799aa"),trim,out+.1,.085,14)


def build(m):
    wall=ashlar("d6c4a7")
    edge=lit_stone("efe3cc")
    bright="f2e8da"
    slate=shingle("5c686f")
    pane=warm("384961")
    # A long gallery, parish buildings and garage wrap around two small courts.
    for x,y,w,d,h,n in [(-7.23,-11.72,40.12,18.65,16.83,3),(19.52,-13.9,14.91,30.86,16.16,4),
                         (21.82,-35,41.86,14.41,17.43,4),(34.96,-16.04,16.02,23.77,9.38,2),
                         (-8.56,6.72,13.77,8.58,12.98,3),(-19.51,14.39,5.09,15.31,11.61,2)]:
        m.box(x,y,-6,w,d,h+6,"c4b3a5",top="a7a49c")
        if m.detail:
            fenestration(m,rectangle(x,y,w,d),-.6,h,n,3.73,curtain("4d6373"),"e3dbcf",width=.61)
    gable(m,-7.81,-11.71,16.83,38.9,18.34,1.28,slate,wall,over=.2)
    m.box(-14.04,2.81,3.1,2.53,12.15,2.2,wall)
    m.box(-16.12,7.98,3.1,5.68,2.23,2.2,edge)
    garage=rectangle(13.25,26.77,55.33,34.39)
    facade(m,garage,-5.1,25.69,"555762","b6ac99",floors=9,bay=6.7,belt=1.41,pier=.85,cap="9a9690",crown="d9cdb9")
    mechanical(m,-6.88,15.47,25.69,10.5,7.26,3.36,"c7bbac")
    for j in range(4):
        m.box(18+5.8*j,36.1,25.69,2.85,3.2,.61,"c9c5ba",top="7f8283")
    # Buttressed nave and lower apse.
    a=-34.51
    m.box(a,-22.96,-1.11,13.22,35.33,12.48,wall)
    gable(m,a,-22.96,11.37,13.22,35.33,5.9,slate,edge,across=False)
    m.box(a,-5.49,-1.23,8.62,4.66,10.83,wall)
    hip(m,a,-5.49,9.6,9.28,5.16,2.13,slate)
    back=m.wall((a+4.31,-3.16),(a-4.31,-3.16))
    for u in (2.19,4.31,6.43):
        lancet(back,u,3.87,1.18,4.88,pane,edge)
    rosette(m.wall((a+6.61,-5.29),(a-6.61,-5.29)),6.61,13.46,1.53,pane,edge)
    m.box(-27.28,-26.74,-2,2.88,18.7,10.63,wall)
    m.box(-41.41,-11.35,-1.2,3.51,5.45,9.74,wall)
    for side in (-1,1):
        x=a+6.61*side
        f=m.wall((x,-20.83-side*14.02),(x,-20.83+side*14.02))
        f.box(14,10.87,28.1,.56,.31,bright)
        f.box(14,2.74,28.1,.31,.54,edge)
        for i in range(8):
            f.box(4*i,2.51,.71,1,7.74,wall,.24)
            f.box(4*i,10.25,.78,1.02,.28,bright,.24)
            if i<7:
                lancet(f,4*i+2,4.36,1.73,5.36,pane,edge)
    # The gable rises between a matching pair of crenellated corner towers.
    face=m.wall((a-6.61,-40.64),(a+6.61,-40.64))
    lancet(face,6.61,2.55,4.08,6.77,edge,"d6bda2",.14,False)
    lancet(face,6.61,2.55,3.33,5.97,pane,bright,.27,False)
    face.panel(6.61,2.58,2.91,3.39,"86433c",.32)
    face.panel(6.61,2.58,.11,3.39,"e1cea8",.35)
    for i in (-1,0,1):
        lancet(face,6.61+i*1.29,10,.91,4.54-abs(i)*1.08,pane,edge,.12,False)
    for side in (-1,1):
        m.wire((a,-40.83,17.67),(a+6.65*side,-40.83,11.58),.24,edge)
        x=a+4.89*side
        y=-38.93
        m.box(x,y,-1,3.69,4.28,16.14,wall)
        for k,f in enumerate(m.walls(rectangle(x,y,3.69,4.28))):
            s=f.length/2
            for z in (3,8.7,14.86):
                f.box(s,z,f.length+.29,.37,.21,edge)
            if k!=2:
                for z in (4.32,10.09):
                    lancet(f,s,z,.86,3.71,pane,edge,.13,False)
            f.box(s,15.14,f.length+.08,.35,.42,edge)
            for j in range(3):
                f.box(f.length*(j+.5)/3,15.56,.62,.39,.72,edge)
            f.box(.24,2.31,.61,.83,10.87,wall,.19)
            if m.detail:
                for j in range(14):
                    f.box(.26,2.89+j*.81,.68,.94,.28,edge,.16)
    m.box(a,-38.39,14.11,3.51,3.71,6.92,wall)
    for f in m.walls(rectangle(a,-38.39,3.51,3.71)):
        for off in (-.57,.57):
            lancet(f,f.length/2+off,17.63,.76,2.39,"484e50",edge,.13,False)
        f.box(f.length/2,20.78,f.length+.42,.61,.37,edge)
    hip(m,a,-38.39,21.14,3.87,4.03,1.64,slate)
    m.box(a,-38.39,22.66,.13,.14,1.7,edge)
    m.box(a,-38.39,23.72,.91,.13,.14,edge)
    for i in range(6):
        m.box(a,-41.54-.39*i,1.1,5.1+i*.31,.56,1.53-i*.17,wall,top=bright)
    for x,y in [(a,-42.9),(-42.33,-38),(-42.3,-22),(-42.3,-10)]:
        m.light(x,y,4.52,6.2,"ffd39b")
