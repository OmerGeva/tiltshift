"""George Washington Bridge. Local +Y runs from the Palisades to Manhattan."""
from math import pi, sin, cos
from art import washed, floodlit, metal, lit, ashlar, along
from bridges import Deck, girder, sweep

P = 533.4
WEST, EAST = -P-610*.3048, P+650*.3048
BOTH = (-1, 1)
PLACE = dict(name="George Washington Bridge", group="bridge",
             at=[-73.952648, 40.851651], angle=-104.45,
             view=[0, -235, 90, 16.17, 70, 72], frame=930, detail=520,
             anchor=[0, P, 185],
             roadCut=[[0, -302, 38, 668], [0, -677, 38, 40]],
             outlineCut=[[0, 43, 38, 1220]],
             replaceWays=[10*i for i in (88953,88954,98994,204613,88952,98992,
                          98993,130367,130369,130363,130360,133345,133089,
                          133303,133088)] + [64438516,64453571,641330653,641185257,64392307])

PEARL = floodlit("d7dcdd")
ZINC = washed("aab9c4")
SHADOW = metal("617486")
EDGE = washed("dbe1df")
BED = "646b75"
STONE = ashlar("a29585")


def grade(y):
    a = abs(y)/P
    return 70.85 + 5.8*(1-a*a) if a < 1 else 70.85-.022*(abs(y)-P)


def tower(m, y):
    # Four built-up corner chords per leg, flaring in both axes at the foot.
    def depth(z):
        return 8.75-.015*z

    def post(s, i, j, z):
        return s*(15.25+(185-z)*.022+i*(12.7+(185-z)*.005)), y+j*depth(z), z

    def bar(a, b, r, color=ZINC):
        if m.detail and r >= .46:
            girder(m, a, b, 1.85*r, 2*r, color, SHADOW)
        else:
            m.wire(a, b, r, color)

    levels = [7, 25, 43, 61, 76, 91, 106, 120, 134, 148, 162, 176, 184]
    for s in BOTH:
        x = s*25.5
        m.box(x, y, -5, 18, 23, 10, STONE)
        m.box(x, y, 5, 16.8, 21.6, 2, "c6bdab")
        for i in (0, 1):
            for j in BOTH:
                a, b = [post(s,i,j,z) for z in (7,184)]
                girder(m, a, b, 1.95, 2.18, PEARL, ZINC)
                if m.detail:
                    # Exposed flange edges and fine zig-zag lacing.
                    def flange(z, k):
                        u,v,_ = post(s,i,j,z)
                        return u+k*.83, v+j*1.03, z
                    for k in BOTH:
                        m.wire(flange(7,k), flange(184,k), .16, EDGE)
                    for n in range(88):
                        k = (-1)**n
                        m.wire(flange(7+2*n,k), flange(9+2*n,-k), .104, SHADOW)
        for lo, hi in zip(levels, levels[1:]):
            for j in BOTH:
                for face in (0,1):
                    def pt(k,z):
                        return post(s,k,j,z) if face else post(s,(j+1)//2,2*k-1,z)
                    bar(pt(0,hi), pt(1,hi), .56, PEARL)
                    for k in (0,1):
                        a,b = pt(k,lo),pt(1-k,hi)
                        bar(a,b,.49,PEARL if face else ZINC)
                        if m.detail:
                            # Gusset plates at the knees.
                            m.tri(a,along(a,pt(1-k,lo),.24),along(a,pt(k,hi),.22),ZINC)
        m.box(s*17.1,y,176,5.9,13.8,8.6,ZINC)
        m.box(s*17.1,y,184.6,6.4,14.2,.55,EDGE)
        m.wire((s*17,y,185),(s*17,y,186.4),.37,lit("ff5b46"))
        m.light(s*17,y,186.4,6,"ff5b46",True)
        for z in (12,73,130,174):
            m.light(x,y,z,21,"ffe6c7")

    # The longitudinally paired arch ribs frame two open portals.
    for j in BOTH:
        def node(x,z):
            return x,y+j*depth(z),z
        for z,r in [(61,1.25),(151,.9),(163,.8),(176,1.1),(184,1.2)]:
            bar(node(-19,z),node(19,z),r,PEARL)
        for h,w,top in [(32,18.6,61),(127,16.4,151)]:
            n = 20 if m.detail else 12
            def arc(i):
                t = pi*i/n
                return node(w*cos(t),h+w*sin(t))
            for i in range(n):
                a,b = arc(i),arc(i+1)
                bar(a,b,.86,PEARL)
                if m.detail:
                    m.wire(a,(a[0],2*y-a[1],a[2]),.29,ZINC)
                    if i%2 == 0:
                        bar(a,node(a[0],top),.36)
                        bar(node(a[0],top),arc(i+2),.27)
        for z,t in [(151,163),(163,176),(176,184)]:
            for i in range(-2,2):
                a,b = 7.9*i,7.9*(i+1)
                bar(node(a,z),node(a,t),.55,PEARL)
                bar(node(a,z),node(b,t),.39)
                if z<176:
                    bar(node(b,z),node(a,t),.39)
            bar(node(15.8,z),node(15.8,t),.55,PEARL)
    for z in (61,151,176,184):
        for x in range(-16,16,8):
            bar((x,y-depth(z),z),(x+8,y+depth(z),z),.36)
            bar((x,y+depth(z),z),(x+8,y-depth(z),z),.36)


def cable(y, end):
    if end is None:
        return 179.7-327*.3048*(1-(y/P)**2)
    t = (abs(y)-P)/(abs(end)-P)
    return 179.7-125*t+10*t*t


def span(m, a, b, count, end=None):
    deck = Deck(m,grade)
    p = deck.point
    step = (b-a)/count
    # One hanger station per pair of alternating truss panels.
    for s in BOTH:
        for x in (14.65,17.85):
            def main(i):
                y = a+i*step
                return s*x,y,cable(y,end)
            for i in range(count):
                u,v = main(i),main(i+1)
                m.wire(u,v,.46,EDGE)
                if i==0 or u[2]<grade(u[1])+1:
                    continue
                y = u[1]
                if m.detail:
                    m.wire((u[0],y-.42,u[2]),(u[0],y+.42,u[2]),.63,SHADOW)
                m.wire(u,p(s*14.8,y,-.6),.099 if m.detail else .14,ZINC)
                if x>16 and i%2==0:
                    m.light(*u,7,"bddeff",True)
                    m.wire(u,(u[0],u[1],u[2]+.84),.53,lit("b4e3ff"))
        for i in range(count):
            y = a+i*step
            x = s*14.8
            u,v = p(x,y,-.82),p(x,y+step,-.82)
            foot = p(x,y+step/2,-8.7)
            for q in (u,v):
                m.wire(q,foot,.34,EDGE)
            if m.detail:
                m.wire(foot,p(x,y+step/2,-1),.115,SHADOW)
                m.wire(u,p(-x,y,-1),.41,ZINC)
                m.wire(foot,p(-x,y+step/2,-8.7),.34,SHADOW)
            if i%3==1:
                q = p(s*14,y,7.8)
                m.wire(p(s*14,y),q,.125,SHADOW)
                tip = p(s*11.6,y,8.45)
                m.wire(q,tip,.12,ZINC)
                m.light(*tip,16,"ffd396",True)
                m.wire(tip,(s*12.6,y,tip[2]),.26,lit("ffda91"))
                m.light(*p(s*11,y,-2),9,"ffbd78",True)

    stride = 5 if m.detail else 10
    for i in range(0,count,stride):
        u,v = a+i*step,a+min(count,i+stride)*step
        deck.slab(0,u,v,29.6,0,1.4,ZINC,BED)
        deck.slab(0,u,v,29.6,-8.1,1.48,SHADOW,"505b67")
        deck.slab(0,u,v,.58,.94,.94,"b4afa2")
        for s in BOTH:
            deck.slab(s*14.1,u,v,.48,.96,.96,EDGE)
            for h in (-1.32,-9.42):
                m.wire(p(s*14.86,u,h),p(s*14.86,v,h),.21,EDGE)
            if m.detail:
                deck.highway(s*7.1,u,v,13.25,4,.065)
                deck.highway(s*6.2,u,v,11.6,3,-8.03)


def build(m):
    for s in BOTH:
        tower(m,s*P)
    span(m,-P,P,110)
    span(m,WEST,-P,19,WEST)
    span(m,P,EAST,20,EAST)
    for s in BOTH:
        # Paths skirt the outside chords on brackets at each tower.
        nodes = [(WEST,16.45)]
        for y in (-P,P):
            nodes.extend((y+d,x) for d,x in [
                (-34,16.45),(-24,18),(-14,32.9),(-10,33.55),
                (10,33.55),(14,32.9),(24,18),(34,16.45)])
            for d in (-12,12):
                girder(m,(s*15,y+d,grade(y)-3),(s*34,y+d,grade(y)-.4),1,1,ZINC)
        nodes.extend((y,16.45) for y in range(-480,481,60))
        nodes.append((EAST,16.45))
        path = [(s*x,y,grade(y)+.28,3.45) for y,x in sorted(nodes)]
        sweep(m,path,.74,"9fabb3","b3ada3",rail=False,lines=False,side=.2)
        for (x,y,z,_),(u,v,h,_) in zip(path,path[1:]):
            for k in BOTH:
                m.wire((x+1.53*k,y,z+1.35),(u+1.53*k,v,h+1.35),.12,ZINC)
            if m.detail:
                count = max(1,round((v-y)/3))
                for i in range(count):
                    q = along((x+s*1.53,y,z),(u+s*1.53,v,h),i/count)
                    m.wire(q,(*q[:2],q[2]+1.35),.062,SHADOW)
        m.box(s*19,EAST-5,-2,8,23,65,STONE)
        m.box(s*19,EAST-5,63,8.4,23.4,3.6,"c8bfae")
        m.box(s*17.45,WEST+7,44,6.4,14,27,STONE)
        m.box(s*17.45,WEST+7,71,6.8,14.3,.85,ZINC)
        for end,direction in ((WEST,1),(EAST,-1)):
            for x in (14.65,17.85):
                y = end+direction*16
                m.beam((s*x,end,64.7),(s*x,y,cable(y,end)),1.03,ZINC,8)
                m.box(s*x,end+direction*2,64,2.4,4,3.5,SHADOW)

    # Carry the upper level over the lower approach to the ramp split.
    def transition(y):
        return grade(EAST)-.095*(y-EAST)

    deck = Deck(m, transition)
    deck.slab(0,EAST,854,29.6,0,1.5,ZINC,BED)
    deck.slab(0,EAST,837,.58,.94,.94,"b4afa2")
    for s in BOTH:
        deck.slab(s*14.1,EAST,796,.48,.96,.96,EDGE)
        if m.detail:
            deck.highway(s*7.1,EAST,825,13.25,4,.065)
        for y in (768,800):
            m.box(s*14,y,51,1.5,2,transition(y)-52.4,ZINC)
