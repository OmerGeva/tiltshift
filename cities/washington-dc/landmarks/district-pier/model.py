"""District Pier, its lattice light masts and the folded-roof Dockmaster Building."""
from math import sin
from art import metal, glass, lit, warm, standing_seam
from details import shrub

PLACE = dict(
    name='The Wharf · District Pier',
    at=[-77.0262264, 38.8792701],
    angle=44.15,
    group='attraction',
    order=83,
    detail=62,
    replace=[[-66.71, -2.24, 4, 4]],
    pierCut=[[-17.4, -1.61, 138.63, 21.28]],
    view=[-17.4, -1.73, 4.3, 18.157, 59, -25.15],
)


DECK = 2.2
UPPER = DECK+3.2          # second floor, reached by the bleacher stair
SOFFIT = .85              # depth of the folded roof
VALLEY = -66.77
# Surveyed roof outline, widest at the valley. Counterclockwise from the south valley point.
ROOF = [(-66.58,-9.48),(-52.93,-8.23),(-52.92,3.91),(-66.95,5.1),(-80.59,3.66),(-80.36,-8.53)]
RING = [(-86.08,-5.71),(-83.28,-11.63),(51.27,-10.21),(51.02,8.42),
        (-59.11,6.67),(-83.21,6.63),(-86.04,.82)]

timber = "ad8762"
weathered = "a3937c"
bench_top = "c9b698"
fascia = metal("7d858c")
steel = metal("3a4047")
louver = "5a5f63"
pane = glass("55788a")
room = warm("8a7a62")
glow = lit("ffc987")


def center(x):
    return -1.57+.012*x


def crest(x):
    """Roof height. Two planes rise from the valley to the shore and channel ends."""
    if x > VALLEY:
        return 9.1+1.2*(x-VALLEY)/(-52.93-VALLEY)
    return 9.1+1.74*(VALLEY-x)/(VALLEY+80.5)


def side(x, south, inset=0):
    """Edge of the surveyed roof at x, moved inward."""
    if south:
        end = -8.23 if x > VALLEY else -8.53
        y = -9.48
    else:
        end = 3.91 if x > VALLEY else 3.66
        y = 5.1
    t = (x-VALLEY)/(-52.93-VALLEY) if x > VALLEY else (VALLEY-x)/(VALLEY+80.5)
    y += (end-y)*t
    return y+inset if south else y-inset


def roof(m):
    z = [9.1,10.3,10.3,9.1,10.84,10.84]
    top = [(*p,h) for p,h in zip(ROOF,z)]
    low = [(*p,h-SOFFIT) for p,h in zip(ROOF,z)]
    seam = standing_seam("555b64")
    m.quad(top[0],top[1],top[2],top[3],seam)
    m.quad(top[0],top[3],top[4],top[5],seam)
    m.quad(low[3],low[2],low[1],low[0],timber)
    m.quad(low[5],low[4],low[3],low[0],timber)
    for i in range(6):
        j = (i+1)%6
        m.quad(low[i],low[j],top[j],top[i],fascia)
    m.box(-55.9,-5.9,10,1.15,1.05,.62,"e4e4df")
    if m.detail:
        m.beam((-66.58,-9.4,9.13),(-66.95,5.02,9.13),.09,"a7adb1",4)


def glazing(m, a, b, z, top, bays, lights, transom):
    """A glazed wall whose head follows the roof. The same bays glow at both scales."""
    w = m.wall(a,b)
    def head(s):
        return top(w.xy(s)[0]) if callable(top) else top
    m.quad(w.pt(0,z),w.pt(w.length,z),w.pt(w.length,head(w.length)),w.pt(0,head(0)),pane)
    step = w.length/bays
    for j in lights:
        s,e = step*j+.1,step*(j+1)-.1
        m.quad(w.pt(s,z+.12,.05),w.pt(e,z+.12,.05),
               w.pt(e,head(e)-.12,.05),w.pt(s,head(s)-.12,.05),room)
    for j in range(bays+1):
        if m.detail or j in (0,bays):
            s = step*j
            w.box(s,z,.13,.17,head(s)-z,steel,.07)
    if m.detail and transom:
        w.box(w.length/2,z+transom,w.length,.13,.1,steel,.07)


def pavilion(m):
    def under(x):
        return crest(x)-SOFFIT+.03
    # Timber-clad service end toward the shore, dressed with louvers under the roof.
    x0,x1 = -60.4,-55.2
    s0,s1 = side(x0,True,1.1),side(x1,True,1.1)
    n0,n1 = side(x0,False,1.1),side(x1,False,1.1)
    for a,b in (((x0,s0),(x1,s1)),((x1,s1),(x1,n1)),((x1,n1),(x0,n0)),((x0,n0),(x0,s0))):
        m.quad((*a,DECK),(*b,DECK),(*b,under(b[0])),(*a,under(a[0])),timber)
    for a,b in (((x0,s0),(x1,s1)),((x1,n1),(x0,n0))):
        w = m.wall(a,b)
        w.panel(w.length/2,7.05,w.length-.7,1.35,louver,.05)
        w.panel(1.6 if a[0] == x0 else w.length-1.6,DECK+.3,1.5,2.1,louver,.05)
        if m.detail:
            for j in range(5):
                w.box(w.length/2,7.16+.26*j,w.length-.7,.08,.07,"777d80",.08)
            for z in (3.1,4,4.9,5.8,6.7):
                w.box(w.length/2,z,w.length,.03,.05,"956b46",.02)
    front = m.wall((x1,s1),(x1,n1))
    mid = front.length/2
    for s in (1.55,front.length-1.55):
        front.panel(s,7.6,2.5,1.45,louver,.05)
    # Entry doors on the axis of the pier.
    front.panel(mid,UPPER,4.8,3.9,pane,.06)
    for j in (1,2):
        front.panel(mid-1.8+1.2*j,UPPER+.1,1.05,2.2,room,.1)
    for j in range(5):
        if m.detail or j in (0,4):
            front.box(mid-2.4+1.2*j,UPPER,.12,.14,3.9,steel,.12)
    front.box(mid,UPPER+2.35,4.9,.14,.13,steel,.12)

    # Two glass storeys open to the channel, wrapped by a balcony.
    end = -75.4
    for z,top,inset,rows in ((DECK,UPPER-.42,2.15,((0,2),(1,),(1,3),(0,),(2,))),
                             (UPPER,under,1.9,((1,2),(0,3),(1,2,4),(1,3),(0,2)))):
        path = [(x0,side(x0,True,inset)),(VALLEY,side(VALLEY,True,inset)),(end,side(end,True,inset)),
                (end,side(end,False,inset)),(VALLEY,side(VALLEY,False,inset)),(x0,side(x0,False,inset))]
        path = path[::-1]
        for (a,b),bays,lights in zip(zip(path,path[1:]),(4,5,6,5,4),rows):
            glazing(m,a,b,z,top,bays,lights,2.15 if z == UPPER else 0)
    tip = -79.7
    path = [(x0,side(x0,False,.45)),(VALLEY,side(VALLEY,False,.45)),(tip,side(tip,False,.45)),
            (tip,side(tip,True,.45)),(VALLEY,side(VALLEY,True,.45)),(x0,side(x0,True,.45))]
    m.prism(path,UPPER-.42,UPPER,fascia,"a99a86",bottom=True)
    m.rail([(*p,UPPER+1.08) for p in path],.055,steel,4)
    if m.detail:
        for a,b in zip(path,path[1:]):
            w = m.wall(a,b)
            n = round(w.length/1.6)
            for j in range(n):
                w.box(w.length*j/n,UPPER,.07,.07,1.08,steel)
            for h in (.25,.45,.65,.85):
                m.wire(w.pt(0,UPPER+h),w.pt(w.length,UPPER+h),.02,steel)
    for south in (True,False):
        y = side(-77.6,south,1.7)
        m.column(-77.6,y,DECK,.13,under(-77.6)-DECK,steel,6)
    # Low pools on the balcony and terrace, clear of the roof above.
    m.light(-77.6,-2.2,UPPER+.3,4.4,"ffce8d")
    m.light(-79.5,-2.2,DECK+1,6,"ffce8d")


def stair(m):
    """Bleacher seats on the axis with a flight of steps on either side."""
    y,top,foot,tiers = -2.16,-53.2,-45.5,7
    run,rise = (foot-top)/(tiers-1),(UPPER-DECK)/tiers
    m.box(-54.2,y,DECK,2,11,UPPER-DECK,timber,top="a88b70",bottom=False)
    for j in range(tiers):
        h = UPPER-DECK-rise*j
        x = top+run*(j-.5)
        if j:
            m.box(x,y,DECK,run,5.5,h,"9c7d60",top="b3936f",bottom=False)
        # Concealed strip under each seat, as built.
        w = m.wall((x+run/2,y-2.75),(x+run/2,y+2.75))
        w.panel(2.75,DECK+h-.2,5.4,.09,glow,.03)
    for sign in (-1,1):
        yy = y+sign*4.12
        a,b = yy-1.37,yy+1.37
        if m.detail:
            n = 20
            for j in range(n):
                xa,xb = top+(foot-top)*j/n,top+(foot-top)*(j+1)/n
                z,z1 = UPPER-(UPPER-DECK)*j/n,UPPER-(UPPER-DECK)*(j+1)/n
                m.quad((xa,a,z),(xb,a,z),(xb,b,z),(xa,b,z),"8d7664")
                m.quad((xb,a,z1),(xb,b,z1),(xb,b,z),(xb,a,z),"6d594b")
        else:
            m.quad((top,a,UPPER),(foot,a,DECK),(foot,b,DECK),(top,b,UPPER),"7f6a59")
        o = y+sign*5.5
        m.tri((top,o,DECK),(foot+.1,o,DECK),(top,o,UPPER+.12),timber)
        for q in (o,y+sign*2.85):
            m.beam((top,q,UPPER+1),(foot,q,DECK+1),.05,steel,4)
            if m.detail:
                for j in range(6):
                    t = j/5
                    m.box(top+(foot-top)*t,q,UPPER-(UPPER-DECK)*t,.07,.07,1,steel)
                m.wire((top,q,UPPER+.55),(foot,q,DECK+.55),.022,steel)
    m.light(-47,y,DECK+1.3,8,"ffbf78")


def mast(m, x, y, h=12.5):
    """Tapered square lattice on a solid plinth, with a blue beacon and warm spots."""
    m.box(x,y,DECK,.78,.78,2.3,steel)
    if m.detail:
        def pt(i,z):
            r = .31-.12*(z-2.3)/(h-2.3)
            return (x+(r if i in (0,3) else -r),y+(r if i < 2 else -r),DECK+z)
        for i in range(4):
            m.beam(pt(i,2.3),pt(i,h),.062,steel,4)
        for j in range(1,13):
            z = 2.3+(h-2.3)*j/12
            r = .31-.12*j/12
            m.box(x,y,DECK+z-.1,2*r+.06,2*r+.06,.11,steel)
        for sign in (-1,1):
            m.box(x,y+sign*.42,DECK+h*.74,.24,.24,.26,steel)
    else:
        m.box(x,y,DECK+2.3,.42,.42,h-2.3,steel)
    m.box(x,y,DECK+h,.24,.24,.24,lit("4668ff"))
    m.light(x,y,DECK+h*.74,8.5,"ffc27c")


def banner(m, x, y, rows, canton=0, stars=()):
    """A flag on a slim mast at the end of the roof valley."""
    m.box(x,y,DECK,.3,.3,8.6,steel)
    m.column(x,y,DECK+8.6,.06,4.9,"d9d9d2",5)
    top = DECK+13.3
    def at(u,v,out=0):
        return (x+.06+u*3,y+.17*sin(u*7)+out,top-v*1.75-.3*u)
    cols = 5
    for i in range(cols):
        for c,a,b in rows:
            if i < 2 and b <= canton+.001:
                c = "3a4f7d"
            m.quad(at(i/cols,b),at((i+1)/cols,b),at((i+1)/cols,a),at(i/cols,a),c)
    for u in stars:
        for out in (-.05,.05):
            m.quad(at(u-.07,.15,out),at(u,.27,out),at(u+.07,.15,out),at(u,.03,out),"c8403f")


def edge(m):
    """Timber bulkhead, lit benches and grass planters around the open sides."""
    for i,w in enumerate(m.walls(RING)):
        if i == 2:
            continue          # open to Wharf Street
        n = max(1,round(w.length/7.8))
        pitch = w.length/n
        w.box(w.length/2,.45,w.length,.34,2.3,weathered,.03,top=bench_top)
        for j in range(n):
            s = pitch*(j+.5)
            long = pitch-(1.7 if n > 1 else 2.2)
            w.box(s,DECK,long,.7,.5,"8f7c66",-.55,top=bench_top)
            a,b = w.xy(s-long/2+.05,-.93),w.xy(s+long/2-.05,-.93)
            m.quad((*b,DECK+.28),(*a,DECK+.28),(*a,DECK+.38),(*b,DECK+.38),glow)
            w.model.column(*w.xy(pitch*j,-.6),-2,.42,3.3,"5f5248",6)
            if m.detail:
                q = w.xy(pitch*j+(.5 if j == 0 else 0),-.62)
                m.box(*q,DECK,.95,.8,.55,"5e5a55",w.angle)
                shrub(m,*q,DECK+.5,.52,"7f9a54" if j%3 else "a59a5c",6)
        if m.detail:
            count = round(w.length/2.6)
            for j in range(count):
                w.box(w.length*(j+.5)/count,.2,.34,.2,2.35,"7d6e5b",.28)
            w.box(w.length/2,1.45,w.length,.14,.26,"857560",.26)
        if n > 2:
            for j in range(1,n,3):
                w.box(pitch*j+1.6,-.2,.62,.5,2.5,"2f3338",.55)


def build(m):
    m.prism(RING,1.26,DECK,"746458","80624f",bottom=True)
    if m.detail:
        # Boards run across the pier in slightly different weathered tones.
        for j in range(96):
            x = -83+j*1.4
            tone = ("8b6b59","90705d","886857","937360")[(j*7+j//3)%4]
            y = center(x+.7)
            m.quad((x,y-8.4,DECK+.03),(x+1.4,y-8.4,DECK+.03),
                   (x+1.4,y+8,DECK+.03),(x,y+8,DECK+.03),tone)
    edge(m)
    pavilion(m)
    roof(m)
    stair(m)
    # Six evenly spaced pairs. The last pair flanks the foot of the stair.
    for k in range(6):
        x = 45-18*k
        for sign in (-1,1):
            mast(m,x,center(x)+sign*6.3)
    n = 13 if m.detail else 5
    banner(m,-66.5,-9.95,[("f7f1e6" if j%2 else "c8403f",j/n,(j+1)/n) for j in range(n)],
           canton=7/13 if m.detail else .4)
    banner(m,-67,5.55,[("f7f1e6",0,.3),("c8403f",.3,.5),("f7f1e6",.5,.7),
                       ("c8403f",.7,.9),("f7f1e6",.9,1)],stars=(.25,.5,.75) if m.detail else ())
    # Shore-power cabinets by the berths.
    for x in (18,-18,-74):
        for sign in (-1,1):
            m.box(x+(3*sign if x > -50 else 0),center(x)+sign*7.55,DECK,1.1,.8,1.15,"dfe2e0")
