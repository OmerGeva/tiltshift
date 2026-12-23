"""Saint Mary Cathedral · Austin, Texas."""
from math import cos, pi, sin, tau
from art import ashlar, curtain, edges, glass, lit_stone, rectangle, standing_seam, warm
from details import roundel
from architecture import mechanical

PLACE = {'name': 'Saint Mary Cathedral',
 'at': [-97.73965804, 30.27100749],
 'angle': -18.04,
 'group': 'attraction',
 'order': 60,
 'view': [-32.4, 6.18, 14.21, 19.58, 47, -139.96],
 'detail': 67,
 'replace': [[-2.61, 2.61, 3, 3]],
 'anchor': [-25.63, 14.04, 39.1],
 'clear': [[-31, 0, 21, 41.2]]}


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


def pinnacle(m,x,y,z,r,h,stone,cap):
    m.column(x,y,z,r,h*.4,stone,6,r*.82)
    m.column(x,y,z+h*.38,r*1.1,h*.07,cap,6)
    m.column(x,y,z+h*.45,r*.89,h*.55,cap,6,.027)
    if m.detail:
        m.column(x,y,z+h*.84,r*.4,.076,stone,6)
        m.column(x,y,z+h,r*.158,.22,cap,6)


def build(m):
    wall=ashlar("c6b39a")
    edge=lit_stone("eddfc6")
    trim="f1e4ce"
    slate=standing_seam("657582")
    pane=warm("3c526e")
    # The old survey combines the church and a long low parish complex.
    for x,y,w,d,h in [(-15.3,2.57,10.68,24.99,9.53),(16.8,12.54,49.96,10.33,9.12),
                      (19,-5,33.21,13.34,9.8),(25.46,4.46,29.78,6.48,9.11),
                      (-14.5,15,21.9,6.91,10.01),(-26.4,-17.76,10.52,5.6,7.21)]:
        m.box(x,y,-2,w,d,h+2,"c4b49e",top="99988d")
        if m.detail:
            fenestration(m,rectangle(x,y,w,d),.76,h,2,3.17,curtain("62666b"),"deceb9",width=.46)
    mechanical(m,15.5,-5,9.8,8,4,1.8,"ada99e")
    # North-south ridge, crossing and polygonal apse.
    a=-34.12
    m.box(a,.94,-2,15.68,34.76,13.73,wall)
    gable(m,a,.94,11.73,15.68,34.76,8.43,slate,wall,across=False)
    m.box(-33.94,-10.37,-2,17.02,8.4,14.08,wall)
    gable(m,-33.94,-10.37,12.08,17.02,8.4,5.87,slate,wall,over=.21)
    poly=[(a-5.7,-15.3),(a-4.13,-19.16),(a,-20.77),(a+4.13,-19.16),(a+5.7,-15.3)]
    m.prism(poly,-2,11.95,wall)
    for p,q in edges(poly):
        m.tri((*p,11.95),(*q,11.95),(a,-15.16,19.54),slate)
        if p[0]<q[0]:
            back=m.wall(p,q)
            lancet(back,back.length/2,3.31,1.79,7.24,pane,edge)
    for side in (-1,1):
        x=a+7.84*side
        f=m.wall((x,2.87-side*8.93),(x,2.87+side*8.93))
        f.box(8.93,11.3,17.89,.36,.3,edge)
        for k in range(6):
            s=3.57*k
            f.box(s,.2,.66,1.16,9.06,wall,.31)
            f.box(s,9.26,.74,1.17,.44,edge,.29)
            if k==5:
                break
            lancet(f,s+1.78,2.96,1.7,7.45,pane,trim)
        end=m.wall((-33.94+8.51*side,-10.37-side*4.2),(-33.94+8.51*side,-10.37+side*4.2))
        for s in (2.09,4.2,6.31):
            lancet(end,s,2.46,1.47,8.41,pane,edge)
        rosette(end,4.2,13.26,1.51,pane,trim)
    # Axial gable, splayed doorways and a radial rose on Tenth Street.
    m.box(a,17.63,-2,15.81,2.25,15.8,wall)
    gable(m,a,17.63,13.8,15.81,2.25,10.67,wall,edge,over=.11,across=False)
    front=m.wall((a+7.905,18.76),(a-7.905,18.76))
    for k in (-1,0,1):
        s=7.905+k*4.48
        h=6.55 if k==0 else 5.04
        lancet(front,s,1,3.86,h+.4,edge,wall,.11,False)
        lancet(front,s,1,3.28,h,pane,trim,.29,False)
        front.panel(s,1.06,2.87,h*.56,"754033",.33)
        front.box(s,1,.092,.11,h*.56,edge,.38)
        if k:
            lancet(front,s,7.19,1.47,5.99,pane,edge,.15)
    rosette(front,7.905,12.05,3.07,pane,trim,out=.23)
    for i in (-1,0,1):
        lancet(front,7.905+1.57*i,16.5,.84,4.2-abs(i)*1.42,warm("62695e"),edge,.13,False)
    for side in (-1,1):
        m.wire((a+side*7.99,18.83,13.78),(a,18.83,24.61),.235,trim)
        x=a+side*7.37
        m.box(x,18.63,-1,1.31,1.36,17.54,wall)
        pinnacle(m,x,18.63,16.54,.78,7.6,edge,trim)
    m.box(a,18.7,24.22,.24,.26,2.52,trim)
    m.box(a,18.7,25.71,1.58,.24,.23,trim)
    for j in range(5):
        m.box(a,19.17+j*.39,-.25,13.6+j*.21,.54,1.34-.16*j,wall,top=trim)
    # The four corner pinnacles project above the open belfry.
    x,y=-25.63,14.05
    m.box(x,y,-1,6.19,6.42,30.85,wall)
    for f in m.walls(rectangle(x,y,6.19,6.42)):
        s=f.length/2
        for z in (6.06,13.91,20.28,28.68,29.64):
            f.box(s,z,f.length+.4,.56,.31,edge)
        for z,h in [(7.33,5.56),(15.07,4.46),(21.49,6.21)]:
            for u in (s-1.03,s+1.03):
                lancet(f,u,z,1.41,h,pane if z<20 else "43454b",trim,.14,z<20)
                if m.detail and z>20:
                    for j in range(8):
                        f.box(u,z+.16+j*.55,1.37,.12,.128,"968675",.23)
        for u in (.32,f.length-.32):
            f.box(u,.44,.73,.69,29.87,edge,.14)
        f.box(s,29.85,f.length+.1,.37,.93,wall)
        for j in range(4):
            f.box((j+.5)*f.length/4,30.78,.68,.43,.61,edge)
        pinnacle(m,*f.pt(s,30.76),.35,2.56,edge,trim)
    for i in (-1,1):
        for j in (-1,1):
            pinnacle(m,x+2.74*i,y+2.89*j,30.3,.85,7.62,edge,trim)
    for x,y,z,r in [(-37,20,2,7.3),(-30.4,20,2,7.1),(-25,18.01,23,6.9),(-42.9,1.2,4.3,8.2)]:
        m.light(x,y,z,r,"ffc176")
