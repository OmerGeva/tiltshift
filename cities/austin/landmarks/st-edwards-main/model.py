"""St. Edward’s University Main Building · Austin, Texas."""
from math import pi
from art import ashlar, brick, circle, lit_stone, rectangle, standing_seam, warm
from details import sash

PLACE = {'name': 'St. Edward’s University Main Building',
 'at': [-97.7550415, 30.22966037],
 'angle': -26.18,
 'group': 'attraction',
 'order': 63,
 'view': [0.34, 0, 17, 19.32, 62, -134.82],
 'detail': 67,
 'replace': [[0.04, 0.26, 3, 3]],
 'anchor': [1.03, -8.68, 45]}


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


def pinnacle(m,x,y,z,r,h,stone,cap):
    m.column(x,y,z,r,h*.4,stone,6,r*.82)
    m.column(x,y,z+h*.38,r*1.1,h*.07,cap,6)
    m.column(x,y,z+h*.45,r*.89,h*.55,cap,6,.027)
    if m.detail:
        m.column(x,y,z+h*.84,r*.4,.076,stone,6)
        m.column(x,y,z+h,r*.158,.22,cap,6)


def build(m):
    rust=brick("a76c50")
    pearl=ashlar("e3d5b5")
    ivory=lit_stone("f5e8ce")
    pale="ece1c9"
    slate=standing_seam("596775")
    trim="71858c"
    pane=warm("384958")
    # The centre has three rows of window groups and a projecting north porch.
    m.box(.24,.65,-1.37,33.63,16.61,16.57,rust)
    gable(m,.24,.65,15.2,33.63,16.61,4.3,slate,rust)
    north=m.wall((17.06,8.97),(-16.56,8.97))
    north.box(16.81,-.67,33.72,.19,15.87,pearl,.08)
    def bay(f,u,n=3):
        for j in range(n):
            s=u+1.32*(j-(n-1)/2)
            if m.detail:
                lancet(f,s,2.05,.92,3.95,pane,ivory,.325,False)
                sash(f,s,7.18,.92,2.76,pane,pale,.325,False)
                lancet(f,s,11.13,.81,2.78,pane,ivory,.325,False)
            else:
                for z in (2.05,7.18,11.13):
                    f.panel(s,z,.91,2.76,pane,.34)
    for u in (4.84,10.24,23.59,28.73):
        bay(north,u)
    for z in (1.4,6.53,10.48,14.78):
        north.box(16.8,z,33.64,.47,.31,ivory,.25)
    m.box(.63,8.98,0,6.27,1.45,15.55,pearl)
    gable(m,.63,8.98,15.55,6.27,1.45,5.91,slate,pearl,across=False,over=.18)
    for j in (-1,0,1):
        f=m.wall((3.77,9.71),(-2.51,9.71))
        lancet(f,3.14+1.41*j,9.55,1,7.36-abs(j)*1.52,pane,ivory)
    m.box(.63,10.94,-.5,6.17,3.99,7.63,pearl)
    gable(m,.63,10.94,7.13,6.17,3.99,3.65,slate,pearl,across=False,over=.14)
    entrance=m.wall((3.72,12.94),(-2.46,12.94))
    lancet(entrance,3.09,1.71,4.51,6.77,ivory,"b29775",.14,False)
    lancet(entrance,3.09,1.71,3.47,5.85,pane,pearl,.3,False)
    entrance.panel(3.09,1.78,3.12,3.54,"933b31",.38)
    entrance.box(3.09,1.78,.16,.21,3.55,ivory,.4)
    for j in range(9):
        m.box(.63,13.09+j*.41,-.38,5.64+j*.46,.5,2.08-.19*j,pearl,top=ivory)
    # The two ends are taller. A central gable and paired corner turrets face the lawn.
    for side in (-1,1):
        x=.26+side*24.27
        m.box(x,.21,-1.48,16.35,25.18,18.56,rust)
        gable(m,x,.21,17.08,16.35,25.18,6.32,slate,rust,across=False)
        f=m.wall((x+8.19,12.84),(x-8.19,12.84))
        f.box(8.19,-.61,16.38,.21,17.69,pearl,.07)
        m.tri((x-8.2,13.01,17.08),(x+8.2,13.01,17.08),(x,13.01,23.41),pearl)
        for u in (3.1,8.19,13.28):
            bay(f,u)
        for j in (-1,0,1):
            lancet(f,8.19+j*1.42,16.27,1.03,4.8-abs(j)*1.17,pane,ivory,.31,False)
        for z in (1.4,6.53,10.48,14.78):
            f.box(8.19,z,16.51,.53,.34,ivory,.26)
        for j in (-1,1):
            m.wire((x,13.28,23.6),(x+8.26*j,13.28,17.15),.244,ivory)
            u=x+2.56*j
            m.box(u,13,-.42,.73,1.19,19.94,pearl)
            pinnacle(m,u,13,19.52,.54,3.73,ivory,trim)
            u=x+7.65*j
            m.box(u,12.92,-.56,1.32,1.71,17.97,pearl)
            m.column(u,13.1,17.41,.83,3.37,ivory,10)
            m.column(u,13.1,20.78,1.01,.49,pearl,10)
            m.column(u,13.1,21.27,.91,3.82,slate,10,.045)
        if m.detail:
            fenestration(m,rectangle(x,.21,16.35,25.18),.88,17.08,4,3.08,pane,ivory,arch=(0,3),sides=(0,1,3),lintel=True)
        for u in (-3.48,3.48):
            m.box(x+u,3.12,18.54,1.4,1.52,6.71,rust,top=ivory)
            m.box(x+u,3.12,24.67,1.57,1.7,.41,ivory)
    if m.detail:
        fenestration(m,rectangle(.24,.65,33.63,16.61),.79,15.17,3,2.81,pane,pearl,sides=(0,),lintel=True)
    # Round embedded tower, open octagon above the eaves and four small gables.
    x,y=1.04,-8.57
    m.column(x,y,-.8,4.37,21.78,pearl,20)
    for j in (-1,1):
        m.box(x+4*j,y-.57,-.66,1.19,5.19,19.84,pearl)
        for z in (5.16,10.53,15.91,19.08):
            m.box(x+4*j,y-.57,z,1.37,5.29,.32,ivory)
    m.column(x,y,20.97,4.67,.78,ivory,16)
    lantern=circle(x,y,4.41,8,pi/8)
    m.prism(lantern,21.75,29.48,pearl)
    for f in m.walls(lantern):
        lancet(f,f.length/2,22.36,2.11,6.24,"36414b",ivory,.18)
    m.column(x,y,29.48,4.79,1.04,ivory,8,phase=pi/8)
    m.column(x,y,30.52,4.44,11.19,slate,8,.117,phase=pi/8)
    for f in m.walls(lantern)[::2]:
        x0,y0,z0=f.pt(f.length/2,31.3,-.79)
        m.column(x0,y0,z0,.93,1.42,pearl,6)
        m.column(x0,y0,z0+1.42,1.1,1.77,slate,6,.07)
    m.box(x,y,41.56,.21,.21,2.52,ivory)
    m.box(x,y,43.11,1.59,.22,.2,ivory)
    for a,b in [(-25,15),(25,15),(.61,14),(1,-14),(-10,11),(10,11)]:
        m.light(a,b,3.1,7.83,"ffd99c")
