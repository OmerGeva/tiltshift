"""Folded white frames climb to a crown split open at its northeast corner."""
from math import dist
from art import along, curtain, edges, glass, metal, pavers, warm, water

PLACE = dict(name="Brooklyn Point",at=[-73.98295642,40.69179298],angle=-2.38,
             order=32,group="tower",detail=72,view=[-1,0,114,16.95,58,236],
             replace=[[0,0,16,12]])
# The city footprint, corner for corner.
BASE = [(-26.3,-16.5),(-23.1,-16.5),(-23.1,-13.1),(8,-13.1),
        (8,-16.6),(31.5,-15.9),(18.4,15.8),(-25.1,16.3),(-25.1,7.1),(-26.3,7.1)]
REVEALS = (0,3)
# Heights hang off three facts: a 720 ft peak, 27 framed tiers, a 745 ft roof
# record. One tier of glazing below and a tier and a half of crown are estimates.
PEAK,BULKHEAD,DECK,TIERS = 219.456,227.08,29.4,27
RISE = (PEAK-DECK)/(1+TIERS+1.5)
SKIRT,CROWN = DECK+RISE,PEAK-1.5*RISE
LOW = PEAK-RISE
NOTCH = CROWN+2
RIM = [LOW,LOW,PEAK,LOW,LOW,PEAK]
WHITE = "f4f4ef"
SHADE = "d0d7da"
MULLION = metal("56697a")
SKY = curtain("34526b")
DARK = glass("203b52")
BRONZE = metal("8d6d50")
STONE = "d6cdbf"


def inset(ring, d):
    """Parallel offset of a convex footprint."""
    lines = []
    for (a,b),(c,e) in edges(ring):
        u,v = c-a,e-b
        k = d/(u*u+v*v)**.5
        lines.append((a-v*k,b+u*k,u,v))
    out = []
    for (a,b,u,v),(c,e,p,q) in zip(lines[-1:]+lines[:-1],lines):
        t = ((c-a)*q-(e-b)*p)/(u*q-v*p)
        out.append((a+u*t,b+v*t))
    return out


def tower_plan(setback=4, cut=2):
    """Step in evenly from the footprint, then cut the two reveal corners.
    The west side steps in half as far, to clear the surveyed cooling plant.
    """
    x = -25.1-setback/2
    sw,se,ne,nw = inset([(x,-16.5),(31.5,-15.9),(18.4,15.8),(x,16.3)],setback)
    toward = lambda a,b: along(a,b,cut/dist(a,b))
    return [toward(sw,nw),toward(sw,se),se,toward(ne,se),toward(ne,nw),nw]


TOWER = tower_plan()


def band(w, z, h, reach, out=.56):
    """A spandrel with a ledge and soffit. Its ends reach out to a mitre."""
    m,L = w.model,w.length
    a,b = -reach[0],L+reach[1]
    m.quad(w.pt(a,z,out),w.pt(b,z,out),w.pt(b,z+h,out),w.pt(a,z+h,out),WHITE)
    m.quad(w.pt(a,z+h,out),w.pt(b,z+h,out),w.pt(L,z+h,0),w.pt(0,z+h,0),WHITE)
    if m.detail:
        m.quad(w.pt(0,z,0),w.pt(L,z,0),w.pt(b,z,out),w.pt(a,z,out),SHADE)


def tier(w, start, n, phase, z, top):
    """Wide and narrow windows trade places on fixed centres at each tier.
    The pier between them is creased, so its two planes catch the light apart.
    """
    m,step = w.model,(w.length-start)/n
    half = lambda k: step*(1/3 if (k+phase)%2 else 1/5)
    for k in range(n+1):
        mid = start+k*step
        a = start if k==0 else mid-step/2+half(k-1)
        b = w.length if k==n else mid+step/2-half(k)
        if not m.detail:
            m.quad(w.pt(a,z,.3),w.pt(b,z,.3),w.pt(b,top(b),.3),w.pt(a,top(a),.3),WHITE)
            continue
        for u,v,p,q,tint in [(a,mid,.24,.5,WHITE),(mid,b,.5,.24,SHADE)]:
            if v-u>.01:
                m.quad(w.pt(u,z,p),w.pt(v,z,q),w.pt(v,top(v),q),w.pt(u,top(u),p),tint)
        p,q = (.5 if k==0 else .24),(.5 if k==n else .24)
        m.quad(w.pt(a,z,0),w.pt(a,z,p),w.pt(a,top(a),p),w.pt(a,top(a),0),SHADE)
        m.quad(w.pt(b,z,q),w.pt(b,z,0),w.pt(b,top(b),0),w.pt(b,top(b),q),SHADE)
        if k<n and (k+phase)%2:
            c = mid+step/2
            m.quad(w.pt(c-.06,z,.05),w.pt(c+.06,z,.05),
                   w.pt(c+.06,top(c),.05),w.pt(c-.06,top(c),.05),MULLION)


def tower(m):
    m.prism(TOWER,SKIRT,CROWN,SKY,pavers("aeb2b1"),bottom=True)
    inner = inset(TOWER,1.8)
    outer = inset(TOWER,-.56)
    rise = RISE
    for i,w in enumerate(m.walls(TOWER)):
        if i in REVEALS:
            w.panel(w.length/2,SKIRT,w.length,NOTCH-SKIRT,DARK,.03)
            c,d = inner[i],inner[(i+1)%6]
            m.quad(w.pt(0,NOTCH),w.pt(w.length,NOTCH),(*d,NOTCH),(*c,NOTCH),SHADE)
            m.quad((*d,CROWN),(*c,CROWN),(*c,NOTCH),(*d,NOTCH),SHADE)
            if m.detail:
                for j in range(TIERS*2):
                    w.panel(w.length/2,SKIRT+j*rise/2,w.length,.24,MULLION,.07)
            continue
        # A strip of bare glass turns the southeast and northwest corners.
        start = 1.5 if i in (2,5) else 0
        n = round((w.length-start)/4.25)
        # Mitre the projecting trim, but cut it square beside a reveal.
        reach = [0 if j%6 in REVEALS else dist(w.xy(s,.56),outer[k%6])
                 for j,k,s in ((i-1,i,0),(i+1,i+1,w.length))]
        for j in range(TIERS):
            z = SKIRT+j*rise
            tier(w,start,n,i+j,z,lambda s: z+rise)
            band(w,z-.3,.62,reach)
            if m.detail:
                w.panel(w.length/2,z+rise/2,w.length,.34,MULLION,.03)
        # The parapet slopes along the wall and folds back to a broad coping.
        a,b = RIM[i],RIM[(i+1)%6]
        L = w.length
        lip = lambda s: a+(b-a)*s/L-.85
        band(w,CROWN-.3,.62,reach)
        m.quad(w.pt(0,CROWN),w.pt(L,CROWN),w.pt(L,b-.6),w.pt(0,a-.6),SKY)
        tier(w,start,n,i+TIERS,CROWN,lip)
        u,v = -reach[0],L+reach[1]
        m.quad(w.pt(u,a-.85,.56),w.pt(v,b-.85,.56),w.pt(v,b,.56),w.pt(u,a,.56),WHITE)
        c,d = inner[i],inner[(i+1)%6]
        m.quad(w.pt(u,a,.56),w.pt(v,b,.56),(*d,b-.25),(*c,a-.25),WHITE)
        m.quad((*d,CROWN),(*c,CROWN),(*c,a-.25),(*d,b-.25),SHADE)
        # Close the cut ends beside the two reveals.
        if (i-1)%6 in REVEALS:
            m.quad((*c,NOTCH),w.pt(0,NOTCH,.56),w.pt(0,a,.56),(*c,a-.25),WHITE)
        if (i+1)%6 in REVEALS:
            m.quad(w.pt(L,NOTCH,.56),(*d,NOTCH),(*d,b-.25),w.pt(L,b,.56),WHITE)


def roof(m):
    # West to east: cooling plant, lift bulkhead, canopy, then pool and deck.
    # The plant follows the city survey. The rest keeps the observed order,
    # with round sizes that fit the plan.
    m.box(-16.33,.12,CROWN,7.58,7.09,4,metal("9da5a6"),bottom=False)
    m.box(-7,0,CROWN,8,8,BULKHEAD-CROWN,"dfe1df",bottom=False)
    for x in (-18.1,-14.56):
        m.column(x,.12,CROWN+4,1.5,.3,"dadedd",12,cap="39464d")
        if m.detail:
            for dx,dy in ((2.5,.3),(.3,2.5)):
                m.box(x,.12,CROWN+4.32,dx,dy,.07,"c4cbcb",bottom=False)
    # A constant walkway separates the raised terrace from the parapet.
    a,b,c,d,e,g = inset(TOWER,3.6)
    left = lambda p,q: along(p,q,(-3-p[0])/(q[0]-p[0]))
    top = NOTCH-.2
    m.prism([left(b,c),c,d,e,left(e,g)],CROWN,top,"cfcfc9",pavers("dedcd4"))
    y = 6
    east = lambda y: along(c,d,(y-c[1])/(d[1]-c[1]))[0]-1
    m.prism([(7,1),(east(1),1),(east(y),y),(7,y)],top,top+.4,"e9edec",water("37c3d6"))
    m.box(11,-3.5,top+.02,11,5,.09,"94694a",bottom=False)
    m.box(-.5,0,top+4,5,7,.32,"56605f")
    if m.detail:
        for u in (-3,3):
            m.box(1.7,u,top,.2,.2,4,"56605f",top=False,bottom=False)
        for i in range(6):
            m.box(6.75+i*1.7,-3.2,top+.11,.8,2.1,.4,"f3f1ea",bottom=False)
        for u in (-5.5,5.5):
            m.box(1,u,top,6,1,.75,"94694a",top="668f55",bottom=False)
        m.light(12,3,top+1,8,"70e1ff")


def podium(m):
    m.prism(BASE,-3,DECK,curtain("40586a"),pavers("b9b4a8"))
    walls = m.walls(BASE)
    for w in walls:
        # A solid parapet around the terrace, seen from both sides.
        w.box(w.length/2,DECK-.75,w.length+.3,.6,1.7,WHITE,.08)
    for i,n in ((5,5),(7,2),(9,4)):
        w = walls[i]
        step = w.length/n
        w.box(w.length/2,14.4,w.length,.62,1.15,WHITE,.2)
        for j in range(n+1):
            s = min(max(j*step,.55),w.length-.55)
            w.box(s,-1,1.1,.66,DECK+.4,WHITE,.2)
        for j in range(n):
            c = (j+.5)*step
            if m.detail:
                for k in (-1,0,1):
                    w.panel(c+k*step*.21,.2,.13,DECK-1,MULLION,.08)
                w.panel(c,4.7,step-1.1,.5,MULLION,.1)
    # Willoughby Street has a closer screen of fins above a stone entrance.
    w = walls[6]
    w.box(w.length/2,6.9,w.length,.7,.9,SHADE,.2)
    n = 21 if m.detail else 11
    for j in range(n+1):
        s = .3+(w.length-.6)*j/n
        if m.detail:
            w.box(s,7.8,.55,.55,DECK-8.5,WHITE,.2)
        else:
            w.panel(s,7.8,.95,DECK-8.5,WHITE,.3)
    c = 20.4
    for s in (c-8.4,c+8.4):
        w.box(s,-1,5.2,.5,7.9,STONE,.2)
    for j in range(6):
        w.panel(c+(j-2.5)*1.93,.3,1.74,5.2,warm("a98a61"),.06)
    w.box(c,5.7,16.6,4.7,1.15,BRONZE,2.6)
    if m.detail:
        for s in (c-5,c,c+5):
            m.light(*w.xy(s,2.4),5.3,7.5,"ffd08a")


def amenity(m):
    # One tall glazed storey sits back under the first row of frames.
    ring = inset(TOWER,1.5)
    m.prism(ring,DECK,SKIRT,curtain("3a5262"),cap=False)
    for i,w in enumerate(m.walls(TOWER)):
        if i in REVEALS:
            continue
        n = max(3,round(w.length/7.5))
        for j in range(n+1):
            s = .7+(w.length-1.4)*j/n
            w.box(s,DECK,1.05,.9,SKIRT-DECK,WHITE,-.5,top=False)
    if m.detail:
        for x in (-20,-13,-6,1,8):
            m.box(x,14.5,DECK,4.4,1.3,.55,"8b7358",top="6d9455",bottom=False)
            m.tree(x,14.5,DECK+.5,3.9,"birch")


def build(m):
    podium(m)
    amenity(m)
    tower(m)
    roof(m)
