"""Norwood Tower · Austin, Texas."""
from art import ashlar, curtain, lit_stone, metal, rectangle, turf, warm, washed
from details import pediment, roundel
from architecture import facade, mechanical
from skyline import crown

PLACE = {'name': 'Norwood Tower',
 'at': [-97.74325572, 30.2697345],
 'angle': -18.39,
 'group': 'building',
 'order': 72,
 'view': [10.47, -25.81, 23.81, 19.2, 38, -25.61],
 'detail': 67,
 'replace': [[-3.33, -4.28, 3, 3]],
 'anchor': [12.4, -27.7, 58.65]}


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


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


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
    stone=lit_stone("e4dcca")
    cream=ashlar("d2c6af")
    trim="f4edd9"
    pale="c2bbaa"
    metalwork=metal("566263")
    pane=warm("3b515f")
    x,y=12.39,-28.36
    # The Motoramp is lower and wider, with open decks behind concrete piers.
    garage=rectangle(-12.4,-20.99,24.53,42.14)
    facade(m,garage,-4.56,18.72,"696768","c9bbab",bay=4.11,pier=.95,floors=6,belt=1.76,crown=stone,cap="b1aca3")
    for i in range(5):
        m.box(-17.46,-18+6*i,18.72,7.03,.12,.03,"e7dfce")
    m.box(-11.1,-14.47,18.72,4.27,20.84,.19,metalwork)
    m.box(-8.12,14.46,-2.61,33.79,28.9,15.73,"baa897",top="b8b0a7")
    m.box(-9.94,35.17,-2.33,29.97,13.97,13.73,"c6b5a5",top="aaa294")
    m.box(12.2,-7.34,-3.91,24.53,15.23,16.67,"bbb2a3",top="ada89d")
    if m.detail:
        for u,v,w,d,t in [(-8.12,14.46,33.79,28.9,13.12),(-9.94,35.17,29.97,13.97,11.4),(12.2,-7.34,24.53,15.23,12.76)]:
            fenestration(m,rectangle(u,v,w,d),.62,t,3,4.12,curtain("57585b"),pale)
    mechanical(m,-5.41,8.32,13.12,13.27,10.51,3.6,"9e9c91")
    shaft=rectangle(x,y,24.38,27.41)
    m.prism(shaft,-4.57,42.27,cream,cap="a09988")
    for k,f in enumerate(m.walls(shaft)):
        n=7
        pitch=f.length/n
        for i in range(n):
            u=(i+.5)*pitch
            if k==0 and i==3:
                lancet(f,u,-2.18,5.32,10.41,stone,trim,.32,False)
                lancet(f,u,-2.18,4.45,9.17,pane,trim,.49)
                f.panel(u,-2.17,3.92,4.27,"72583c",.61)
                f.panel(u,-2.13,.13,4.23,trim,.64)
            elif k in (0,1) and abs(i-3)>1:
                lancet(f,u,-1.81,2.37,7.62,pane,stone)
            for j in range(10):
                z=6.84+j*3.4
                for sign in (-1,1):
                    s=u+sign*pitch*.158
                    f.panel(s,z,pitch*.268,2.43,pane,.094)
                    if m.detail:
                        f.panel(s,z+1.21,pitch*.27,.097,pale,.149)
                if m.detail:
                    f.box(u,z-.12,pitch*.68,.27,.17,stone,.16)
            f.box(pitch*i+.13,4.39,.57,.68,37.91,stone,.17)
            if m.detail:
                f.box(pitch*i+.13,5.69,.26,.33,36.53,trim,.43)
                roundel(f,u,40.89,.42,pale,trim,.13,.12,8)
            if i in (0,1,6):
                pinnacle(m,*f.pt(pitch*i+.13,41.94,.11),.49,3.07,stone,trim)
        for z,h,depth in [(5.83,.54,.61),(39.81,.37,.53),(41.67,.59,.68)]:
            f.box(f.length/2,z,f.length+depth,depth,h,trim)
    # Shallow terraces at all four corners reveal the cross plan.
    for u,v,w,d in [(x,y,11.88,27.38),(x,y,24.32,12.82)]:
        a=rectangle(u,v,w,d)
        m.prism(a,42.27,47.07,stone,cap="bbb09b")
        for k,f in enumerate(m.walls(a)):
            if f.length>17:
                continue
            for j in range(4):
                lancet(f,(j+.5)*f.length/4,42.94,1.87,3.36,pane,trim,.14)
            for s in (.21,f.length-.21):
                f.box(s,40.98,.76,.86,6.61,stone,.14)
                pinnacle(m,*f.pt(s,47.59,.14),.52,3.85,stone,trim)
    crown=rectangle(x,y+.68,11.67,12.19)
    m.prism(crown,47.07,54.08,cream,cap="a49c8f")
    for k,f in enumerate(m.walls(crown)):
        for j in range(5):
            s=f.length*(j+.5)/5
            for z in (47.51,50.64):
                lancet(f,s,z,1.35,2.55,pane,trim,.17,False)
        f.box(f.length/2,53.63,f.length+.48,.65,.54,trim)
        pinnacle(m,*f.pt(.21,53.97),.66,3.97,stone,trim)
    m.box(x,y+1.36,54.08,5.49,6.61,1.62,stone,top="aaa296")
    f=m.wall((x-5.88,y-13.73),(x+5.88,y-13.73))
    f.box(5.88,41.14,4.23,.74,7.74,stone,.47)
    if m.detail:
        f.clock(5.88,45.82,1.76,.89,face=washed("f3d9a4"),ink=metalwork)
    else:
        roundel(f,5.88,45.82,1.76,"eadabc",metalwork,.89)
    pediment(f,5.88,48.94,4.74,2.06,stone,trim,1)
    for dx in (-8.83,8.83):
        for dy in (-9.91,9.91):
            terrace(m,x+dx,y+dy,42.27,4.23,2.42,2)
    for u,v,z,r in [(x,-44,1.83,7.63),(24,-38,8,4.93),(x,-43.37,44.1,5.08),(x,-35.43,49,4.14)]:
        m.light(u,v,z,r,"ffdaa3")
