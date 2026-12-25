"""Warren Towers, 700 Commonwealth Avenue. Three brick slabs on one podium.

Boston's survey gives the outlines and roof levels. +X follows Commonwealth
Avenue toward Kenmore, +Y faces the street. Tower A, at the east end, wears
its 2026 copper trim and roof screen. B and C keep their original windows.
"""
from math import cos, sin, pi
from art import brick, glass, window, warm, standing_seam

PLACE=dict(name="Warren Towers",at=[-71.10388313,42.34930498],angle=-9.3,
           group="building",order=60,view=[-12,0,24,17.95,63,150],detail=60,
           replace=[[-11.2,0,166,34]],anchor=[0,0,64])

# Metres above local ground, from the survey.
PODIUM,ROOF,LOW,TALL=19.8,57.4,60.3,62.9
HALF,DEEP=10.2,17.5
WEST,STEP,EAST=-94.5,-72.4,72.1
TOWERS=((45.9,True),(.05,False),(-45.8,False))    # A, B, C
FLOORS=14
RISE=(ROOF-PODIUM)/FLOORS
RECESS=.55
SLOT,PITCH,FIRST=1.8,3.68,15.25
GROUPS=(2,3,5,7,10)                 # copper breaks, in floors from below

TAN=brick("d2bb9a")
CLEAN=brick("c6ab86")
STONE="cfc4b0"
COPPER="bd7654"
SCREEN=standing_seam("c98562")
SLATE="414b56"
DEEPER="2b343e"
FRAME="a9b0b2"
PANES=(glass("4b6479"),glass("57718a"),glass("8b979d"),glass("425a70"))
TEAL=(glass("4f7c84"),glass("5b8990"),glass("426d78"))
STRIP=glass("46596b")
CANOPY=standing_seam("9db3c1")
RED="a63c32"
GRAVEL,TAR="aa9f8f","596068"
GREY="939da1"
LIT=(window("b7a68a"),window("b09c7c"),window("aaa291"))


def occupied(tower,face,bay,floor,rate=19):
    """The same scattered rooms stay lit at both levels of detail."""
    n=(tower*7919+face*1543+bay*389+floor*97+bay*floor*53)*2654435761 & 0xffffffff
    return (n>>9)%100<rate


def pane(paints,tower,face,bay,floor):
    if occupied(tower,face,bay,floor):
        return LIT[(bay+floor+tower)%3]
    return paints[(bay*5+floor*3+face+bay*floor)%len(paints)]


def parapet(m,x,y,w,d,top,paint=STONE,t=.38,h=.62):
    """Four coping walls. The roof sits below their top edge."""
    z=top-h
    for s in (-1,1):
        m.box(x,y+s*(d-t)/2,z,w,t,h+.1,paint,bottom=False)
        m.box(x+s*(w-t)/2,y,z,t,d-2*t,h+.1,paint,bottom=False)


def strip(m,w,s,tower,face,new):
    """The single column of paired windows on a narrow end."""
    z0,z1=PODIUM+.2,ROOF-1.15
    trim=COPPER if new else SLATE
    w.panel(s,z0-.15,4.1,z1-z0+.45,trim,.05)
    w.panel(s,z0,3.62,z1-z0,DEEPER if new else SLATE,.09)
    if not m.detail:w.panel(s,z0,3.3,z1-z0,STRIP,.12)
    for f in range(FLOORS):
        z=PODIUM+f*RISE+.72
        for k in (0,1):
            paint=pane(TEAL if new else PANES,tower,face,k,f)
            if m.detail or occupied(tower,face,k,f):
                w.panel(s+(k-.5)*1.72,z,1.56,1.62,paint,.17)
        if m.detail:
            for k in (-1.05,1.05):
                w.panel(s+k,z,.09,1.62,COPPER if new else FRAME,.21)
        if new and f in GROUPS:
            w.box(s,z-.8,4.1,.3,.5,COPPER,.1)


def slab(m,number,cx,new):
    paint=CLEAN if new else TAN
    inner=HALF-RECESS
    m.box(cx,0,PODIUM-.6,2*inner,2*DEEP,ROOF-PODIUM+.6,paint,top=False,bottom=False)
    m.cap([(cx-HALF,-DEEP),(cx+HALF,-DEEP),(cx+HALF,DEEP),(cx-HALF,DEEP)],
          ROOF-.5,GRAVEL if number==1 else TAR)
    slots=[FIRST-PITCH*i for i in range(9)]
    for face,side in ((0,1),(1,-1)):
        # Solid piers stand proud of the glazing, joined by one lintel.
        edge=DEEP
        for y in slots+[-DEEP-SLOT/2]:
            low=y+SLOT/2
            m.box(cx+side*(HALF-RECESS/2),(edge+low)/2,PODIUM-.6,RECESS,edge-low,
                  ROOF-PODIUM-.5,paint,top=False,bottom=False)
            edge=y-SLOT/2
        m.box(cx+side*(HALF-RECESS/2),0,ROOF-1.1,RECESS,2*DEEP,1.1,paint,top=False)
        x=cx+side*inner
        w=m.wall((x,-DEEP),(x,DEEP)) if side>0 else m.wall((x,DEEP),(x,-DEEP))
        at=lambda y:DEEP+y if side>0 else DEEP-y
        for bay,y in enumerate(slots):
            s=at(y)
            w.panel(s,PODIUM,SLOT,ROOF-1.1-PODIUM,DEEPER if new else SLATE,.03)
            if not m.detail:
                w.panel(s,PODIUM+.4,SLOT-.44,ROOF-2-PODIUM,TEAL[1] if new else STRIP,.09)
            for f in range(FLOORS):
                z=PODIUM+f*RISE+(.38 if new else .8)
                h=1.98 if new else 1.55
                if f==FLOORS-1:h=min(h,ROOF-1.25-z)
                tint=pane(TEAL if new else PANES,number,face,bay,f)
                if m.detail and not new:w.panel(s,z-.09,SLOT-.18,h+.18,FRAME,.07)
                if m.detail or occupied(number,face,bay,f):
                    w.panel(s,z,SLOT-.42,h,tint,.14)
                if m.detail and new:w.panel(s+.3,z,.08,h,COPPER,.18)
                if m.detail and not new and f:
                    w.box(s,z-.86,SLOT,.16,.13,STONE,.1)
            if new:
                for k in (-1,1):
                    w.box(s+k*(SLOT/2-.1),PODIUM,.2,RECESS+.05,ROOF-1.1-PODIUM,COPPER,
                          RECESS/2,top=False)
                w.box(s,ROOF-1.32,SLOT,RECESS+.05,.24,COPPER,RECESS/2)
                for f in GROUPS:
                    w.box(s,PODIUM+f*RISE-.3,SLOT,RECESS,.52,COPPER,RECESS/2)
    front=m.wall((cx+HALF,DEEP),(cx-HALF,DEEP))
    back=m.wall((cx-HALF,-DEEP),(cx+HALF,-DEEP))
    if m.detail:
        for w in (front,back):
            for f in range(1,FLOORS):
                w.panel(HALF,PODIUM+f*RISE,2*HALF,.1,"c3ad8d" if not new else "b69c79",.025)
    strip(m,front,HALF+.7,number,2,new)
    strip(m,back,HALF-.7,number,3,new)
    for bay,s in enumerate((4.1,15.3)):
        for f in range(FLOORS):
            z=PODIUM+f*RISE+.85
            if m.detail:back.panel(s,z-.1,1.22,1.6,COPPER if new else FRAME,.05)
            if m.detail or occupied(number,4,bay,f):
                back.panel(s,z,.98,1.4,pane(PANES,number,4,bay,f),.1)
    crown(m,number,cx,new)


def crown(m,number,cx,new):
    if new:
        # Corrugated copper screen, twice as tall around the south plant.
        parapet(m,cx,0,2*HALF,2*DEEP,ROOF)
        w,split,t=2*HALF-.7,-4.3,.22
        n,s=DEEP-.35,-DEEP+.35
        m.box(cx,n-t/2,ROOF-.5,w,t,3.3,SCREEN,bottom=False)
        for k in (-1,1):
            m.box(cx+k*(w-t)/2,(n+split)/2,ROOF-.5,t,n-split,3.3,SCREEN,bottom=False)
            m.box(cx+k*(w-t)/2,(s+split)/2,ROOF-.5,t,split-s,5.9,SCREEN,bottom=False)
        for y in (s+t/2,split-t/2):
            m.box(cx,y,ROOF-.5,w-2*t,t,5.9,SCREEN,bottom=False)
        m.box(cx,11.75,ROOF-.5,6.8,6.1,TALL-ROOF+1.1,GREY)
        m.box(cx,2,ROOF-.5,6.2,13,LOW-ROOF-.1,GREY)
        for i in range(4):
            m.box(cx-6+i*4,-10.8,ROOF-.4,3.3,9.2,4.3,"879195")
            if m.detail:
                for y in (-13.5,-10.8,-8.1):
                    m.column(cx-6+i*4,y,ROOF+3.9,1.05,.22,SLATE,10)
        m.column(cx-2.6,13.8,TALL+.6,.22,1.5,GREY,8)
        if m.detail:
            for k in (-1,1):
                for y in (12,4.5):m.box(cx+k*6.4,y,ROOF-.4,2.6,5.2,2,GREY)
        return
    parapet(m,cx,0,2*HALF,2*DEEP,ROOF)
    m.box(cx,-1.95,ROOF-.5,6.5,21.3,LOW-ROOF+.5,TAN,top=TAR,bottom=False)
    m.box(cx,11.75,ROOF-.5,6.8,6.1,TALL-ROOF+.5,TAN,top=TAR,bottom=False)
    if number==2:
        m.box(cx+5.1,-3,ROOF-.5,3.5,5.6,2.9,TAN,top=TAR,bottom=False)
    if m.detail:
        parapet(m,cx,11.75,6.8,6.1,TALL,t=.22,h=.1)
        # Louvred roof lights and round fans shown in the overhead view.
        for y,z in ((12,TALL),(6.7,LOW),(-11.3,LOW)):
            m.box(cx+.4,y,z,2.6,2.1,.42,FRAME)
            for k in (-.8,0,.8):m.box(cx+.4+k,y,z+.42,.3,1.9,.1,SLATE)
        for x,y in ((-1.3,4),(1.4,4),(-1.3,-5.3),(1.4,-5.3)):
            m.column(cx+x,y,LOW,.68,.8,"d5d8d5",10,.5)


def band(m,w,s,width,n,z,h,key):
    """Fourth floor dining and lobby windows, divided by slate fins."""
    w.panel(s,z-.22,width+.5,h+.44,SLATE,.06)
    step=width/n
    for i in range(n):
        a=s-width/2+(i+.5)*step
        on=occupied(9,key,i,3,34)
        if m.detail or on:
            w.panel(a,z,step-.5,h,LIT[i%3] if on else PANES[(i*3+key)%4],.12)
    if not m.detail:w.panel(s,z,width-.4,h,STRIP,.09)
    else:
        w.box(s,z-.42,width+.8,.4,.2,STONE,.12)
        for i in range(1,n):w.box(s-width/2+i*step,z,.2,.26,h,SLATE,.16)


def grille(m,w,s,z,h=2.5,width=1.5):
    w.panel(s,z,width,h,"4a4540",.06)
    if m.detail:
        for k in (-.45,0,.45):w.panel(s+k,z,.09,h,"8c7b66",.1)
        for k in range(1,4):w.panel(s,z+h*k/4-.045,width,.09,"8c7b66",.11)


def shops(m,a,b,key):
    """Glazed shopfronts between brick piers, in the shade of the canopy."""
    w=m.wall((b,DEEP),(a,DEEP))
    n=max(1,round((b-a)/5.3))
    step=(b-a)/n
    for i in range(n):
        s=(i+.5)*step
        w.panel(s,.1,step-1.1,3.6,DEEPER,.05)
        on=(i*3+key)%5 in (0,3)
        if m.detail:
            for k in (-1,0,1):
                w.panel(s+k*(step-1.4)/3,.5,(step-1.4)/3-.14,2.9,
                        warm("bfa582") if on and k else PANES[(i+k)%4],.11)
        elif on:
            w.panel(s,.5,(step-1.4)*.62,2.9,warm("bfa582"),.11)


def canopy(m,a,b):
    """The long quarter-round awning over the Commonwealth Avenue shops."""
    n=6 if m.detail else 3
    arc=[(DEEP+.04+3.2*sin(pi/2*i/n),4.7+3.9*cos(pi/2*i/n)) for i in range(n+1)]
    for (y1,z1),(y2,z2) in zip(arc,arc[1:]):
        m.quad((a,y2,z2),(b,y2,z2),(b,y1,z1),(a,y1,z1),CANOPY)
        m.quad((a,y1,z1-.1),(b,y1,z1-.1),(b,y2,z2-.1),(a,y2,z2-.1),"66737c")
    m.box((a+b)/2,DEEP+3.2,4.52,b-a,.16,.24,GREY)
    if m.detail:
        count=max(2,round((b-a)/7.6))
        for i in range(count+1):
            x=a+.12+(b-a-.24)*i/count
            m.beam((x,DEEP+.1,4.75),(x,DEEP+3.1,4.75),.09,RED)
            m.beam((x,DEEP+.1,8.25),(x,DEEP+3.0,4.85),.07,RED)
            m.beam((x,DEEP+.1,4.8),(x,DEEP+2.1,7.2),.06,RED)
        for i in range(count):
            m.light(a+(b-a)*(i+.5)/count,DEEP+1.7,4.2,4.4,"ffc98c")


def entrance(m,x):
    """A tall glazed portal. The mural panels and lettering are left out."""
    w=m.wall((x+5.4,DEEP),(x-5.4,DEEP))
    w.panel(5.4,.05,10.8,12,GREY,.06)
    if not m.detail:
        w.panel(5.4,3.4,10.2,8.3,PANES[1],.1)
        w.panel(5.4,.2,6.2,2.7,warm("c9ad84"),.12)
        return
    widths=(2.5,.95,2.5,.95,2.5)
    s=.5
    for i,width in enumerate(widths):
        w.panel(s+width/2,.2,width-.12,2.65,warm("c9ad84") if i in (0,2,4) else PANES[0],.12)
        for j in range(3):
            w.panel(s+width/2,3.45+j*2.78,width-.12,2.62,
                    warm("bdab90") if (i,j) in ((1,0),(3,1),(2,2)) else PANES[(i+j*2)%4],.12)
        s+=width+.1
    w.box(5.4,2.95,11,.7,.36,GREY,.3)
    for k in (-.25,11.05):w.box(k,0,.5,.9,12.3,TAN,.3)
    m.light(x,DEEP+2.2,3.1,6,"ffd29a")


def podium(m):
    m.box((STEP+EAST)/2,0,-1.6,EAST-STEP,2*DEEP,PODIUM+1.6,TAN,top=False,bottom=False)
    m.box((WEST+STEP)/2,-.15,-1.6,STEP-WEST,2*DEEP-.3,16.9,TAN,top=False,bottom=False)
    m.box((WEST+STEP)/2,-.15,14.7,STEP-WEST-.1,2*DEEP-.4,.12,GRAVEL,bottom=False)
    parapet(m,(WEST+STEP)/2,-.15,STEP-WEST,2*DEEP-.3,15.3)
    gaps=((STEP,-56),(-35.6,-10.15),(10.25,35.7),(56.1,EAST))
    for i,(a,b) in enumerate(gaps):
        m.cap([(a,-DEEP),(b,-DEEP),(b,DEEP),(a,DEEP)],PODIUM-.5,GRAVEL)
        for s in (-1,1):
            m.box((a+b)/2,s*(DEEP-.19),PODIUM-.6,b-a,.38,.72,STONE,bottom=False)
            if m.detail and s>0:
                m.box((a+b)/2,DEEP-.19,PODIUM+.34,b-a,.24,.2,STONE)
                n=round((b-a)/2.8)
                for k in range(n+1):
                    m.box(a+.12+(b-a-.24)*k/n,DEEP-.19,PODIUM+.12,.2,.2,.22,STONE,bottom=False)
        w=m.wall((b,DEEP),(a,DEEP))
        count=(5,8,7,5)[i]
        band(m,w,(b-a)/2,b-a-1.5,count,14.05,3.15,i)
        spots=((3,6.2,10.4,13.4),(18.7,22.8),(2.2,6.6,17.6,22.2),(2.3,5.5,10.6,13.6))[i]
        for s in spots:grille(m,w,s,9.7)
    for x in (STEP+.19,EAST-.19):
        m.box(x,0,PODIUM-.6,.38,2*DEEP-.76,.72,STONE,bottom=False)

    side=m.wall((EAST,-DEEP),(EAST,DEEP))
    for i,s in enumerate((5.8,17.2,28.9)):
        band(m,side,s,8.6,4,14.05,3.15,5+i)
        for k in (-3.2,-1.05,1.05,3.2):
            grille(m,side,s+k,9.7)
            if i:grille(m,side,s+k,5.8,3)
    side.panel(5.8,-.4,6.4,4.5,DEEPER,.06)           # garage ramp
    if m.detail:side.box(5.8,4.1,7,.35,.4,STONE,.12)

    low=m.wall((STEP,17.2),(WEST,17.2))
    band(m,low,11,18.6,6,10.1,2.5,8)
    end=m.wall((WEST,17.2),(WEST,-DEEP))
    for s in (5,7.3,16.2,18.5,27.4,29.7):grille(m,end,s,10.1)

    shops(m,WEST+.6,-28.3,1)
    shops(m,-13.6,EAST-.5,2)
    canopy(m,STEP,-28)
    canopy(m,-13.9,EAST-.2)
    entrance(m,-21)

    # Dining hall plant, stair heads and glazed roof on the podium.
    for x,y,w,d,h in ((22.3,-2.95,8.8,17.9,21.6),(-22.4,-7.25,5.6,8.5,21.6),
                      (65.55,-7.05,5.6,8.7,21.4)):
        m.box(x,y,PODIUM-.5,w,d,h-PODIUM+.5,"8d8880",bottom=False,top=TAR)
    if m.detail:
        m.box(29.2,.3,PODIUM-.5,2.8,2.9,2.2,FRAME,bottom=False)
        m.box(68.1,1.6,PODIUM-.5,2.1,2.9,2,FRAME,bottom=False)
        m.box(22.2,11.2,PODIUM-.5,4.6,6.4,.55,STONE,bottom=False)
        for k in range(4):
            m.box(20.5+k*1.13,11.2,PODIUM+.05,.98,6,.22,glass("7f9fa9"))
        for x in (17,20.5,24,27.5):
            m.column(x,-15.2,PODIUM-.5,.6,1.1,"d0d2ce",10,.45)
        for x,y in ((60.2,9.5),(-30,3),(-64,4),(-60.5,-9)):
            m.box(x,y,PODIUM-.5,2.2,2.6,1.7,FRAME,bottom=False)


def build(m):
    podium(m)
    for number,(cx,new) in enumerate(TOWERS):
        slab(m,number,cx,new)
