"""The Monarch · Austin, Texas. Two curved halves, each the other turned 180 degrees."""
from art import glass, metal, pavers, water, warm, window
from architecture import mechanical

PLACE = {'name': 'The Monarch',
 'at': [-97.7521476, 30.2691159],
 'angle': 0,
 'group': 'building',
 'order': 99,
 'view': [0, 0, 50, 17.95, 55, 163],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'clear': [[-15.7, -1, 6.4, 38]],
 'anchor': [0, 0, 101]}

DECK, SECOND, RISE = 1.55, 4.8, 3.05
SIXTH = SECOND+4*RISE           # continuous balconies begin here
TERRACE = SECOND+26*RISE        # floor 28, below the two-level penthouses
ROOF = 91.2
STREET = -6.2                   # foundations reach the creek bank
BAYS = [29.6-6.06*i for i in range(11)]

CREAM = "dcc7a3"
PALE = "e8e3d8"
GREY = "cfcfca"
SOFFIT = "d2ae74"
WHITE = "eff0ec"
CONCRETE = "b5b0a5"
PANE = glass("45687d")
RAIL = glass("8fabb4")
FRAME = metal("5b6568")


def edge(y):
    """Half width at the balcony line, fitted to the survey outline."""
    return 14.7-.0036*y*y


def lift(x):
    """Upper surface of a wing. It climbs from the slot to the outer rim."""
    return 93.3+.32*abs(x)


def occupied(floor, bay, side):
    return (floor*7+bay*11+side*5+floor*bay*3) % 13 < 4


def wing(m, at):
    """Folded roof plate with four real openings."""
    def outer(y): return -edge(y)-.3
    zones = [(29.3,26.6,.6,None), (26.6,21.9,.6,(7.6,10.7)), (21.9,20.8,.6,None),
             (20.8,11.4,7.3,None), (11.4,4.7,7.3,(9.8,13)), (4.7,-6,7.3,None),
             (-6,-12.9,7.3,(9.8,13)), (-12.9,-21.6,7.3,None), (-21.6,-23.7,.6,None),
             (-23.7,-28.4,.6,(8.2,10.8)), (-28.4,-29.8,.6,None)]
    def p(x,y,low=0): return (*at(x,y),lift(x)-low)
    def rim(a,b,tint=WHITE): m.quad(p(*a,.58),p(*b,.58),p(*b),p(*a),tint)
    def plate(ring):
        m.quad(*[p(*v) for v in ring],WHITE)
        m.quad(*[p(*v,.58) for v in ring[::-1]],SOFFIT)
    for north,south,inner,hole in zones:
        a,b=outer(north),outer(south)
        if hole:
            u,v=-hole[0],-hole[1]
            plate([(a,north),(b,south),(v,south),(v,north)])
            plate([(u,north),(u,south),(-inner,south),(-inner,north)])
            ring=[(v,north),(u,north),(u,south),(v,south)]
            for i in range(4):
                rim(ring[i],ring[(i+1)%4],PALE)
        else:
            plate([(a,north),(b,south),(-inner,south),(-inner,north)])
        rim((a,north),(b,south))
        rim((-inner,south),(-inner,north))
    # Raked ends, one over the blade and one over the set-back corner.
    x=outer(29.3)
    n=[(-.6,33.15),(-10.6,34.65)]
    plate([n[1],(x,29.3),(-.6,29.3),n[0]])
    rim(n[0],n[1]);rim(n[1],(x,29.3));rim((-.6,29.3),n[0])
    x=outer(-29.8)
    s=[(-10.9,-32.1),(-.6,-33.4)]
    plate([(x,-29.8),s[0],s[1],(-.6,-29.8)])
    rim((x,-29.8),s[0]);rim(s[0],s[1]);rim(s[1],(-.6,-29.8))
    rim((-7.3,20.8),(-.6,20.8));rim((-.6,-21.6),(-7.3,-21.6))


def blade(m, at, side):
    """Full-height end wall with staggered two-storey slots."""
    ring=[(.2,33.0),(-10.35,34.5),(-11.5,29.6),(.2,29.6)]
    for i in range(4):
        a,b=ring[i],ring[(i+1)%4]
        m.quad((*at(*a),STREET),(*at(*b),STREET),(*at(*b),lift(b[0])-.55),
               (*at(*a),lift(a[0])-.55),CREAM if i!=1 else GREY)
    face=m.wall(at(*ring[0]),at(*ring[1]))
    for j in range(13):
        z=11.9+j*6.1
        for k,(u,dz) in enumerate(((2.3 if j%2 else 3.5,2.6),(7.2 if j%3 else 8.4,0))):
            if z+dz+5.5<lift(0)-1:
                on=(j*5+k*3+side)%9<2
                face.panel(u,z+dz,.68,5.35,window("48677a") if on else PANE,.06)
    # Tall glazed corner beside the street door.
    face.panel(5.6,DECK,4.3,9.6,glass("52727e"),.07)
    if m.detail:
        for u in (3.45,4.9,6.3,7.75):
            face.panel(u,DECK,.14,9.6,FRAME,.12)
        for z in (4.6,7.7,11.05):
            face.panel(5.6,z,4.4,.14,FRAME,.14)
    face=m.wall(at(*ring[1]),at(*ring[2]))
    for j in range(29):
        z=SECOND+j*RISE+.72
        on=(j*5+side*3)%11<3
        if m.detail or on:
            face.panel(3.05,z,2.5,1.75,window("58788a") if on else PANE,.06)
            if m.detail:
                face.panel(3.05,z,.09,1.75,PALE,.1)
    if not m.detail:
        face.panel(3.05,SECOND,2.5,TERRACE-SECOND,PANE,.03)
    face.panel(2.6,DECK,4.3,2.75,warm("756e60"),.06)


def slab(m, at, z, i, j, deep):
    """One run of balcony, following the curve between two party walls."""
    if not m.detail:
        # One pale band stands for the slab and its glass rail at a distance.
        for k in range(i,j,2):
            a,b=BAYS[k],BAYS[min(k+2,j)]
            w=m.wall(at(-edge(a),a),at(-edge(b),b))
            w.panel(w.length/2,z-.24,w.length,1.2,"a5b4b9",0)
        return
    for k in range(i,j):
        a,b=BAYS[k],BAYS[k+1]
        o=[at(-edge(a),a),at(-edge(b),b)]
        n=[at(-edge(b)+deep,b),at(-edge(a)+deep,a)]
        m.quad((*o[0],z-.24),(*o[1],z-.24),(*o[1],z),(*o[0],z),PALE)
        m.quad(*[(*q,z) for q in (*o,*n)],"d2cabc")
        m.quad(*[(*q,z-.24) for q in (*n[::-1],*o[::-1])],PALE)
        w=m.wall(*o)
        w.panel(w.length/2,z+.08,w.length,.94,RAIL,-.09)
        w.panel(w.length/2,z+1.02,w.length,.09,WHITE,-.06)


def facade(m, at, side):
    """Party walls and glass stay behind the long balconies."""
    deep=1.75
    for k in range(10):
        a,b=BAYS[k],BAYS[k+1]
        w=m.wall(at(-edge(a)+deep,a),at(-edge(b)+deep,b))
        c=w.length/2
        if not m.detail:
            w.panel(c+.5,SIXTH,w.length-1.5,TERRACE-SIXTH,PANE,.05)
        for f in range(22):
            z=SIXTH+f*RISE
            on=occupied(f,k,side)
            if m.detail:
                w.panel(c-.62,z+.1,2.7,2.48,window("587d92") if on else PANE,.06)
                w.panel(c+1.92,z+.1,1.35,2.48,PANE,.06)
                w.panel(c-.62,z+.1,.1,2.48,PALE,.1)
            elif on:
                w.panel(c-.62,z+.3,2.7,2.2,window("587d92"),.09)
    for f in range(23):
        slab(m,at,SIXTH+f*RISE,0,10,deep)
    # Slender white posts divide the deck into apartments.
    for k in (2,4,6,8,10):
        y=BAYS[k]+(.15 if k==10 else 0)
        m.box(*at(-edge(y)+.16,y),SIXTH,.26,.26,TERRACE-SIXTH,WHITE,top=False,bottom=False)
        if m.detail:
            w=m.wall(at(-edge(y)+deep,y),at(-edge(y)+.35,y))
            for out in (.05,-.05):
                p,q=(0,w.length) if out>0 else (w.length,0)
                m.quad(w.pt(p,SIXTH,out),w.pt(q,SIXTH,out),w.pt(q,TERRACE,out),w.pt(p,TERRACE,out),GREY)
    # Floors two to five alternate cream walls with short, separate balconies.
    for k in range(10):
        a,b=BAYS[k],BAYS[k+1]
        solid=k in (0,3,5,8)
        if solid:
            ring=[at(-edge(a)+.12,a),at(-edge(b)+.12,b),at(-edge(b)+deep,b),at(-edge(a)+deep,a)]
            m.prism(ring,SECOND,SIXTH-.2,GREY if k==0 else CREAM,cap=False,bottom=True)
            w=m.wall(*ring[:2])
            for f in range(4):
                for n,u in enumerate((w.length*.3,w.length*.72)):
                    on=(f*3+k+n*4+side)%7<2
                    if (m.detail or on) and k:
                        w.panel(u,SECOND+f*RISE+.9,.95,1.45,window("58717c") if on else PANE,.06)
        else:
            w=m.wall(at(-edge(a)+deep,a),at(-edge(b)+deep,b))
            for f in range(4):
                z=SECOND+f*RISE
                on=(f*5+k*3+side)%7<2
                if m.detail or on:
                    w.panel(w.length*.42,z+.1,3.3,2.48,window("587d92") if on else PANE,.06)
                if m.detail:
                    w.panel(w.length*.42,z+.1,.1,2.48,PALE,.1)
                slab(m,at,z,k,k+1,deep)


def corner(m, at, side):
    """Windows and shallow balconies beside the opposite blade."""
    w=m.wall(at(-9.75,-29.95),at(-.2,-31.2))
    for f in range(26):
        z=SECOND+f*RISE
        for k,u in enumerate((1.7,4.7,7.7)):
            on=(f*4+k*5+side*2)%11<3
            if m.detail or on:
                w.panel(u,z+.55,2.45,1.95,window("587d92") if on else PANE,.06)
        if m.detail:
            w.box(3.2,z-.24,6.4,1.5,.24,PALE,.75)
            w.panel(3.2,z+.08,6.3,.94,RAIL,1.42)
            w.panel(3.2,z+1.02,6.3,.09,WHITE,1.45)
        else:
            w.panel(3.2,z-.24,6.4,1.2,"a5b4b9",1.45)
    if not m.detail:
        for u in (1.7,4.7,7.7):
            w.panel(u,SECOND,2.45,TERRACE-SECOND,PANE,.03)
    w.box(4.4,TERRACE-.24,8.8,2.0,.26,PALE,1.0)
    if m.detail:
        w.panel(4.4,TERRACE+.08,8.7,.94,RAIL,1.92)


def penthouses(m, at, side):
    """Double-height glass bays below the wing, joined by slatted shades."""
    for n,(a,b) in enumerate(((20.8,11.7),(4.4,-5.7),(-13.2,-21.3))):
        x=-min(edge(a),edge(b))+2.2
        ring=[at(x,a),at(x,b),at(-9,b),at(-9,a)]
        m.prism(ring,TERRACE,ROOF-.35,CREAM,PALE)
        w=m.wall(*ring[:2])
        c=w.length/2
        w.panel(c,TERRACE+.35,w.length-1.9,5.35,glass("4a7890"),.06)
        w.panel(c+(-1.9 if n%2 else 1.9),TERRACE+.35,2.6,2.55,window("6d8e9b"),.09)
        w.box(c,TERRACE+6.0,w.length,.7,.3,WHITE,.25)
        if m.detail:
            for i in range(6):
                w.panel(1+(w.length-2)*i/5,TERRACE+.35,.12,5.35,PALE,.12)
            for z in (1.7,3.0,4.3):
                w.panel(c,TERRACE+z,w.length-1.9,.1,PALE,.13)
    if m.detail:
        for a,b in ((11.7,4.4),(-5.7,-13.2)):
            y=(a+b)/2
            for i in range(5):
                m.box(*at(-9.8-.62*i,y),90.05,.24,a-b,.14,WHITE)
    w=m.wall(at(-9,29.6),at(-9,-29.9))
    for u in (4.6,21.5,38.7,54.6):
        w.panel(u,TERRACE+.3,2.9,5.6,PANE,.06)
        if m.detail:
            w.panel(u,TERRACE+3.0,2.9,.24,PALE,.1)
    w=m.wall(at(-9,-29.9),at(-.2,-31.0))
    w.panel(4.4,TERRACE+.3,6.8,5.1,glass("4a7890"),.06)
    if m.detail:
        for u in (1,2.7,4.4,6.1,7.8):
            w.panel(u,TERRACE+.3,.12,5.1,PALE,.12)


def ground(m, at, side):
    """Glass common rooms behind round concrete columns."""
    ring=[(-7.8,29.6),(-7.8,-28.4)]
    w=m.wall(at(*ring[0]),at(*ring[1]))
    w.panel(w.length/2,DECK,w.length,SECOND-DECK,glass("4d6468"),0)
    for k in range(10):
        if k%3!=1:
            w.panel(2.9+5.8*k,DECK+.15,4.2,2.7,warm("6d655a"),.05)
        if m.detail:
            w.panel(5.8*k,DECK,.16,3.25,FRAME,.09)
    m.quad(*[(*at(*p),z) for p,z in (((-7.8,-28.4),DECK),((0,-29.4),DECK),((0,-29.4),SECOND),((-7.8,-28.4),SECOND))],
           glass("4d6468"))
    for k in range(1,11):
        y=BAYS[k]+(.7 if k==10 else 0)
        x=-edge(y)+1.55
        m.column(*at(x,y),DECK-.1,.62,SECOND-DECK+.1,CONCRETE,10 if m.detail else 6,cap=False)
        if k%2:
            m.light(*at(x+2.4,y+3),SECOND-.45,4.6,"ffc27b")


def build(m):
    west=lambda x,y:(x,y)
    east=lambda x,y:(-x,-y)
    # The shared core and the ends of both curved apartment ranges.
    inside=[(-edge(y)+1.75,y) for y in BAYS]
    half=[(.2,29.6)]+inside[:-1]+[(-9.75,-29.95),(-.2,-31.2)]
    ring=half+[(-x,-y) for x,y in half]
    m.prism(ring,SECOND,TERRACE,CREAM,cap="cdc7ba",bottom=True)
    upper=[(.2,29.6),(-9,29.6),(-9,-29.9),(-.2,-31)]
    m.prism(upper+[(-x,-y) for x,y in upper],TERRACE,ROOF,GREY,cap="d9d6cc")
    for side,at in enumerate((west,east)):
        blade(m,at,side)
        facade(m,at,side)
        corner(m,at,side)
        penthouses(m,at,side)
        ground(m,at,side)
        wing(m,at)
    # Pool terrace above Shoal Creek and the lower arrival level.
    floor=[(10.7,-34.3),(14.3,-12),(14.7,0),(14.3,12),(11.2,31.6),(0,33),(-10.35,34.4),
           (-13.4,19.2),(-18.3,17.6),(-18.3,-18.6),(-14.2,-31.6)]
    m.prism(floor,STREET,DECK,CONCRETE,cap=pavers("c9beaa"))
    m.box(-15.05,-2,DECK,4.7,21,.2,PALE,top="e8e1d1",bottom=False)
    m.box(-15.05,-2,DECK+.2,3.9,20.2,.04,PALE,top=water("4eb4c6"),bottom=False)
    m.light(-15,-2,DECK+1.1,7.5,"74d9e2")
    for a,b in (((-13.4,19.2),(-18.3,17.6)),((-18.3,17.6),(-18.3,-18.6)),((-18.3,-18.6),(-14.2,-31.6))):
        w=m.wall(a,b)
        w.panel(w.length/2,DECK,w.length,1.15,RAIL,-.05)
        if m.detail:
            w.panel(w.length/2,DECK+1.15,w.length,.08,WHITE,-.03)
    if m.detail:
        for i in range(7):
            y=11.7+i*.92 if i>3 else -14.2-i*.95
            m.box(-15.4,y,DECK+.3,1.9,.62,.18,WHITE)
    # A small white arrival portal, without lettering.
    m.box(16.05,-1.6,5.0,3.4,6.8,.42,WHITE,top="e0e1dc")
    m.box(15.9,-4.65,DECK-2,2.8,.4,5.5,FRAME)
    m.box(15.9,1.45,DECK-2,2.8,.4,5.5,FRAME)
    m.light(16.2,-1.6,4.5,6,"ffc885")
    # Recorded roof plant. Heights follow distinct clusters of laser returns.
    m.box(-.1,14.7,ROOF,5.2,9.6,3.8,"e2dccd",top="efeadc",bottom=False)
    m.box(-.4,-1,ROOF,6.1,11,3.8,"dad5c8",top="eee9dc",bottom=False)
    mechanical(m,2.9,-8.8,ROOF,8.2,3.2,1.9,metal("8f9ba1"),vents=3)
    mechanical(m,6,-15.6,ROOF,2.9,9.2,2.8,metal("b9b6aa"),vents=1)
    m.box(-.1,-16,ROOF,2.7,4.8,1.1,metal("76858d"),bottom=False)
    m.box(-5.8,-1.2,92.7,.95,38.6,1.1,metal("a3adb1"))
    m.box(-3,-20.1,92.7,4.8,.95,1.1,metal("a3adb1"))
    m.box(-4.4,18,92.7,1.9,.95,1.1,metal("a3adb1"))
    if m.detail:
        for y in (8.4,11.4,14.4,17.2):
            m.box(-4.1,y-.6,ROOF,1.8,1.7,2.3,metal("7f8c92"),bottom=False)
            m.column(-4.1,y-.6,ROOF+2.3,.62,.2,"475258",9)
        for y in (-14,-4,6,16):
            m.box(-5.8,y,ROOF,.3,.3,1.5,FRAME,top=False,bottom=False)
