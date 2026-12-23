"""Socony–Mobil, with 42nd Street along the positive Y edge."""
from art import glass, metal, window

PLACE = dict(name="Socony–Mobil Building", at=[-73.97552741, 40.7507618],
             angle=-29.1, group="tower", replace=[[0, 0, 124, 57]],
             view=[0, 0, 81, 17.16, 45, -96], detail=100)

STEEL = metal("b9c6cc")
EDGE = metal("e4e7e5")
PANE = glass("36576b")
ON = window("557486")
ROOF = "79858a"


def build(m):
    def block(l, r, b, t, z, top, paint=STEEL):
        m.box((l+r)/2, (b+t)/2, z, r-l, t-b, top-z, paint, top=ROOF, bottom=False)
        return m.walls([(l,b), (r,b), (r,t), (l,t)])

    def grid(w, bottom, top, rows, seed, base=False):
        n = round(w.length / (3.15 if base else 2.54))
        pitch, step = (w.length-.8)/n, (top-bottom)/rows
        mid = w.length/2
        for j in range(rows):
            z = bottom + j*step
            h = step * (.64 if base else .55)
            sill = z + .23*step
            if not m.detail:
                w.panel(mid, sill, w.length-.8, h, PANE, .07)
            for i in range(n):
                code = (i*71+j*109+seed*37+i*j*13) % 149
                occupied = code < 26
                if occupied or m.detail:
                    w.panel(.4+(i+.5)*pitch, sill, pitch*.78, h,
                            ON if occupied else PANE, .13)
                if m.detail and not base:
                    # Two opposed triangular facets suggest the pressed panels.
                    c = .4+(i+.5)*pitch
                    left, right = w.pt(c-.85,z-.36,.09), w.pt(c+.85,z-.36,.09)
                    peak = w.pt(c,z+.07,.22)
                    foot = w.pt(c,z-.75,.07)
                    if j:
                        m.tri(left,foot,peak,metal("9dabb4"))
                        m.tri(peak,foot,right,EDGE)
            if m.detail and not base:
                # Fold the sheet out along the spandrel to catch the sky.
                a, b = .2, w.length-.2
                m.quad(w.pt(a,z,.04), w.pt(b,z,.04), w.pt(b,z+.39,.2),
                       w.pt(a,z+.39,.2), metal("99aab3"))
                m.quad(w.pt(a,z+.39,.2), w.pt(b,z+.39,.2),
                       w.pt(b,z+.75,.04), w.pt(a,z+.75,.04), EDGE)
        for i in range(n+1):
            w.panel(.4+i*pitch, bottom, .14 if m.detail else pitch*.22,
                    top-bottom, EDGE if m.detail else STEEL, .24)
        w.panel(mid, top-.27, w.length, .27, EDGE, .29)

    podium = block(-63.8,63.8,-30,30,-1.5,17.4,glass("1d4662"))
    for k,w in enumerate(podium):
        grid(w,6,17.4,2,k,True)
        mid = w.length/2
        w.panel(mid,.36,w.length,4.95,glass("203442"),.06)
        w.panel(mid,5.3,w.length,.45,STEEL,.09)
        if m.detail:
            w.row(round(w.length/3),.4,4.9,.22,STEEL,out=.16)
        if k in (2,3):
            radius = 10 if k==2 else 6
            for sign in (-1,1):
                w.box(mid+sign*radius,0,.9,1.6,5.6,"999b99",.65)
            w.panel(mid,.1,2*radius-.9,5.2,glass("112631"),.31)
            for i in range(-2,3):
                w.panel(mid+i*1.6,.2,1.4,3.7,ON if i%2 else PANE,.4)
            def point(i, out, lift):
                u = i/6-1
                return w.pt(mid+radius*u, 5.3+1.65*(1-u*u)+lift, out)
            for i in range(12):
                m.quad(point(i,2,0),point(i+1,2,0),point(i+1,2,.45),point(i,2,.45),EDGE)
                m.quad(point(i,2,.45),point(i+1,2,.45),point(i+1,0,.45),point(i,0,.45),STEEL)

    # Shared spine, with short returns into the two light courts.
    tower = block(-33,28,-18.7,13,17.4,171.4)
    grid(tower[2],17.4,156,36,9)
    grid(tower[0],35.3,156,31,10)
    for k in (1,3):
        grid(tower[k],57,156,26,10+k)
    for k,w in enumerate(tower):
        mid = w.length/2
        for z in (157,160,163):
            w.panel(mid,z,w.length-3,1.15,metal("85959f"),.09)
            if m.detail:
                w.panel(mid,z+.53,w.length-3,.12,EDGE,.17)
        w.row(round(w.length/5),166,3.2,4.55,lambda i: ON if (i+k)%5==1 else PANE)
        w.panel(mid,170.8,w.length,.6,EDGE,.1)

    rear = block(-38,33,-24,-18.7,17.4,35.3)
    grid(rear[0],17.4,35.3,5,16)
    for k,(l,r,inner,outer,top) in enumerate(((-58,-38,-33,-52,53.6),(33,53,28,47,53.5))):
        wing = block(l,r,-25,24,17.4,top)
        side = 3 if k==0 else 1
        for i in (0,2,side):
            grid(wing[i],17.4,top,10,20+4*k+i)
        x = r if k==0 else l
        a,b = (13,24) if not k else (24,13)
        grid(m.wall((x,a),(x,b)),17.4,top,10,30+k)
        a,b = sorted((inner,outer))
        block(a,b,-18.7,13,top,57 if not k else 56.8)
        a,b = sorted((x,inner))
        bridge = block(a,b,-18.7,13,17.4,top)
        grid(bridge[2],17.4,top,10,32+k)
        if m.detail:
            for y in (-11,-4,3,10):
                block(outer-1.5,outer+1.5,y-1,y+1,56.8,57.8,metal("879399"))

    block(-16,2,-11.5,7,171.4,174.5,metal("a4afb2"))
    block(2,6,-6,1,171.4,174.5)
    if m.detail:
        for x in (-26,13,20):
            for y in (-9,0,7):
                m.box(x,y,171.4,4,4,1.3,STEEL,top="52616b")
                m.column(x,y,172.7,1.4,.23,metal("364852"),10)
