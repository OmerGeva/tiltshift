"""The West Building: skylit galleries on an elongated H, around a stone dome."""
from math import sqrt, tau
from art import rectangle, ashlar, glass, warm, water
from architecture import portico, pillar
from details import hip

# Low skylights and stores in the areaways beside the pavilions. Survey
# outlines without their tiny jogs, median roof heights, and a glazed top or not.
SHEDS = [
    ([(-105.8,-53.5),(-79.6,-53.5),(-79.6,-47.9),(-100.5,-47.9),(-100.5,-28.6),(-105.9,-28.6)], 2.42, True),
    ([(-62.05,-53.9),(-56.9,-53.9),(-56.9,-49.3),(-62.05,-49.3)], 2.39, False),
    ([(57.2,-53.8),(64.5,-53.8),(64.5,-48),(57.2,-48)], 2.17, False),
    ([(66,-52.2),(106.8,-52.2),(106.8,-45.8),(100.5,-45.8),(100.5,-47.5),(66,-47.5)], 2.59, True),
    ([(102.4,-44.6),(117.7,-44.6),(117.7,-28.9),(102.4,-28.9)], 3.2, False),
    ([(-106.8,33.5),(-100.7,33.5),(-100.7,51.9),(-106.8,51.9)], 2.42, True),
    ([(-94.4,47.3),(-79.5,47.3),(-79.5,53.2),(-94.4,53.2)], 2.24, True),
    ([(-75.3,48.05),(-67.7,48.05),(-67.7,53.05),(-75.3,53.05)], 2, True),
]
FLAT = [(-78.7,-53.55),(-63.95,-53.55),(-63.95,-49.95),(-78.7,-49.95)]

PLACE = dict(
    name='National Gallery of Art · West Building',
    at=[-77.01990764, 38.89131508],
    angle=0.86,
    group='museum',
    order=20,
    detail=62,
    replace=[[-0.02, -0.22, 4, 4], FLAT]+[shed[0] for shed in SHEDS],
    view=[0.0, 0.0, 16.91, 17.333, 50, -18.86],
)

marble = ashlar("f0e0d2")
plinth = ashlar("e2d0c1")
trim = "f9ecdf"
shade = "c9b6a7"
niche = "8f8177"
deck = "cdc2b5"
tiles = "bcaea8"
shaft = "f2e5d9"
dome = "ddd4ca"
skylight = glass("a2a8a5")
bar = "c6cbc7"
bronze = "443d37"
DECK, PARAPET = 19.2, 19.86


def skylights(m, x, y, w, d, z, rise):
    """Hipped glass roof with raised glazing bars and a ridge cap."""
    long, short = max(w,d), min(w,d)
    ridge = long-short*.45
    hip(m,x,y,z,w,d,rise,skylight,ridge=ridge)
    if not m.detail:
        return
    def at(along, across, up):
        return (x+along,y+across,up) if w>=d else (x-across,y+along,up)
    n = round(ridge/3.6)
    for j in range(n+1):
        s = ridge*(j/n-.5)
        for a,b in ((-short/2,0),(0,short/2)):
            za,zb = (z,z+rise) if b==0 else (z+rise,z)
            m.quad(at(s-.12,a,za+.06),at(s+.12,a,za+.06),
                   at(s+.12,b,zb+.06),at(s-.12,b,zb+.06),bar)
    m.quad(at(-ridge/2,-.2,z+rise+.1),at(ridge/2,-.2,z+rise+.1),
           at(ridge/2,.2,z+rise+.1),at(-ridge/2,.2,z+rise+.1),bar)


def blind_window(w, s):
    """Hooded niche on the main floor, below a sunk panel."""
    w.panel(s,6.3,1.9,5.3,niche,.12)
    if w.model.detail:
        for t in (-1.2,1.2):
            w.box(s+t,6.1,.5,.36,5.6,trim,.18)
        w.box(s,6,3.1,.5,.32,trim,.25)
        w.box(s,11.6,3.5,.8,.5,trim,.4)
        w.panel(s,13.3,2.9,1.5,shade,.06)


def dress(w, kind):
    """Rusticated ground storey, blank main floor, frieze and cornice."""
    m, c = w.model, w.length/2
    w.box(c,4.75,w.length+.4,.4,.55,trim,.2)
    w.box(c,16.75,w.length+1.1,1.1,.62,trim,.0)
    w.box(c,DECK-.35,w.length+.5,.9,PARAPET-DECK+.35,trim,-.2)
    if m.detail:
        w.box(c,5.85,w.length+.2,.2,.24,trim,.1)
        w.box(c,15.75,w.length+.24,.24,.26,trim,.12)
    if kind=='end':
        piers = [1,c-16.4,c-14.2,c+14.2,c+16.4,w.length-1]
        for t in (-20.9,20.9):
            blind_window(w,c+t)
    elif kind=='front':
        piers = [1,8.4,w.length-8.4,w.length-1]
        for s in (4.7,w.length-4.7):
            blind_window(w,s)
    elif kind=='return':
        piers = [1,w.length-1]
        blind_window(w,c)
    else:
        n = 5
        piers = [1.1+(w.length-2.2)*j/n for j in range(n+1)]
        for a,b in zip(piers,piers[1:]):
            w.panel((a+b)/2,6.3,.95,2.2,niche,.1)
            if m.detail:
                w.panel((a+b)/2,6.1,b-a-2.2,8.9,shade,.05)
                w.panel((a+b)/2,6.1,b-a-2.7,8.65,marble,.075)
                w.panel((a+b)/2,6.05,1.5,2.75,trim,.085)
    for s in piers:
        w.box(s,5.3,1.15,.36,11.45,marble,.1)
    if kind in ('end','front') and m.detail:
        width = 23 if kind=='end' else w.length-22
        w.panel(c,13.4,width,1.35,shade,.05)
        w.panel(c,13.6,width-.4,.95,marble,.08)
    n = round(w.length/4.6)
    for j in range(n):
        s = (j+.5)*w.length/n
        if kind=='end' and abs(s-c)<5:
            continue
        lit = (5*j+round(w.a[0]+w.a[1]))%7==0
        if m.detail or lit:
            w.panel(s,1.5,1.35,1.75,warm("4a5557") if lit else "48514f",.09)
    if kind=='end':
        # Street doors on Fourth and Seventh Streets, under a low attic.
        w.panel(c,-1.5,3.5,10.6,bronze,.14)
        for t in (-2.25,2.25):
            w.box(c+t,-3,1,.6,12.5,trim,.3)
        w.box(c,9.1,5.5,.6,1.1,trim,.3)
        w.box(c,10.2,6.5,1.1,.45,trim,.55)
        w.box(c,PARAPET,33.8,1.6,.55,trim,-.8)


def half(m, k):
    """One wing, its two pavilions and the end block. k is -1 or 1."""
    ring = [(18,-26.5),(54.9,-26.5),(54.9,-46.95),(99.5,-46.95),(99.5,-26.5),(119.9,-26.5),
            (119.9,26.5),(99.5,26.5),(99.5,46.95),(54.9,46.95),(54.9,26.5),(18,26.5)]
    kinds = ['wing','return','front','return','plain','end','plain','return','front','return','wing',None]
    if k<0:
        ring = [(-x,y) for x,y in ring[::-1]]
        kinds = kinds[-2::-1]+[None]
    m.prism(ring,-5,4.8,plinth,cap=False)
    m.prism(ring,4.8,DECK,marble,cap=deck)
    for w,kind in zip(m.walls(ring),kinds):
        if kind:
            dress(w,'return' if kind=='plain' else kind)
    z = DECK+.12
    for y in (-36.1,36.1):
        skylights(m,k*77.2,y,40.5,17.6,z,2.95)
    skylights(m,k*108.8,0,15.6,48.4,z,1.75)
    for y in (-20.1,20.1):
        skylights(m,k*59.7,y,77,9,z,1.2)
    skylights(m,k*94,0,8.2,30.4,z,1.2)
    for y,d in ((-10.9,7.8),(0,12.4),(10.9,7.8)):
        skylights(m,k*42.7,y,42.6,d,z,1.2)
    # The garden court is a glazed roof inside its own stone parapet.
    x = k*77.2
    m.box(x,0,DECK,24,30.6,.5,deck,bottom=False)
    for w in m.walls(rectangle(x,0,24,30.6)):
        w.box(w.length/2,DECK,w.length,1.3,1.75,marble,-.65,top=trim)
    skylights(m,x,0,16,25.5,DECK+.62,1.95)


def gable(m, side, front):
    """One level ridge from pediment to rotunda, with stone ribs on both slopes."""
    a, z, h = 17.74, 21.217, 4.8
    y0, y1 = side*20.7, side*front
    west, east = (-a,a) if side>0 else (a,-a)
    m.quad((west,y1,z),(west,y0,z),(0,y0,z+h),(0,y1,z+h),tiles)
    m.quad((east,y0,z),(east,y1,z),(0,y1,z+h),(0,y0,z+h),tiles)
    m.tri((west,y0,z),(east,y0,z),(0,y0,z+h),marble)
    face = side*(front-.35)
    m.tri((east,face,z),(west,face,z),(0,face,z+h),shaft)
    for x in (west,east):
        m.beam((x,side*(front-.12),z+.02),(0,side*(front-.12),z+h-.02),.3,trim,4)
    if not m.detail:
        return
    n = round((front-21.6)/1.9)
    for j in range(n):
        y = side*(21+(front-21.6)*j/n)
        for k in (-1,1):
            u, v = (y-.12,y+.12) if k>0 else (y+.12,y-.12)
            m.quad((k*a,u,z+.12),(k*a,v,z+.12),(0,v,z+h+.12),(0,u,z+h+.12),"a99c96")


def temple_front(m, w, south):
    depth, floor, tall = (13.2 if south else 11.9), 5.4, 13.79
    portico(w,19,floor,35,depth,tall,8,shaft,trim,radius=.93,base=-4.21)
    span = 35-3.25*.93
    for sign in (-1,1):
        # One return column, then a solid flank back to the building.
        pillar(m,*w.xy(19+sign*span/2,depth-6.1),floor,tall,.93,shaft,trim)
        w.box(19+sign*16.55,floor,1.5,depth-8,tall,marble,(depth-8)/2)
        w.panel(19+sign*9.4,floor,1.9,5.2,bronze,.09)
        m.light(*w.xy(19+sign*8,depth-5),8.4,10,"ffe3b9")
        if m.detail:
            w.box(19+sign*9.4,floor+5.2,3.1,.7,.45,trim,.35)
    w.box(19,floor,5,.5,10.2,trim,.25)
    w.panel(19,floor,3.3,8.9,bronze,.56)
    w.panel(19,floor+5.4,2.7,3,warm("5b4b3c"),.62)
    if m.detail:
        for k in range(8):
            w.box(19+span*(k/7-.5),floor+tall*.915,2.85,1.55,.72,trim,depth-1.6*.93)


def mall_steps(m, w, out):
    """Broad flight that spreads as it falls to the Mall, with stepped cheeks."""
    n, run, drop = (18 if m.detail else 6), 23.5, 5.4
    stair = "e3cdc2"
    for j in range(n):
        t = (j+.5)/n
        width = 33 if t<.36 else 39 if t<.55 else 39+27*(t-.55)/.45
        w.box(19,-4.2,width,run/n,4.2+drop*(1-j/n)-.04,stair,out+run*t)
    for sign in (-1,1):
        w.box(19+sign*18.1,-4.2,3.2,5,9.6,trim,out+2.5)
        w.box(19+sign*18.6,-4.2,4.2,4,7.7,trim,out+7)
        w.box(19+sign*33.3,-4.2,8,1.4,5.7,trim,out+run-1)


def build(m):
    for k in (-1,1):
        half(m,k)
    # The attic stands clear of the lower roofs behind both pediments.
    m.box(0,0,-4,38,53,25.1,marble,top=deck)
    m.box(0,0,DECK,41.6,34,2.82,marble,top=deck,bottom=False)
    for w in m.walls(rectangle(0,0,41.6,34)):
        w.box(w.length/2,21.9,w.length+.3,.9,.72,trim,-.3)
    south, _, north, _ = m.walls(rectangle(0,0,38,53))
    temple_front(m,south,True)
    temple_front(m,north,False)
    gable(m,-1,40.03)
    gable(m,1,38.73)
    mall_steps(m,south,13.2)
    # Constitution Avenue has no outside stair, just doors in the podium.
    for t in (-4.4,0,4.4):
        north.panel(19+t,-1.6,2.3,5.4,bronze,11.99)
        north.panel(19+t,2.5,1.8,.95,warm("5b4b3c"),12.03)
    north.box(19,4.75,35.9,.4,.65,trim,11.95)
    m.light(*north.xy(19,14),2.8,7,"ffe3b9")

    # Plain drum, stone steps at the haunch, shallow shell and glazed oculus.
    n = 48 if m.detail else 20
    m.column(0,0,22.02,20.5,5.3,marble,n,cap=False)
    m.column(0,0,27.32,20.92,.75,trim,n)
    rings = [(20.3,28.07,29.3),(19.6,29.3,30.5),(18.9,30.5,31.6),(18.2,31.6,32.55)]
    for r,z,top in rings:
        m.column(0,0,z,r,top-z,dome,n,cap=trim)
    count = 7 if m.detail else 4
    profile = []
    for i in range(count+1):
        r = 17.7+(4.5-17.7)*i/count
        profile.append((r,28.07+11.63*sqrt(1-(r/20.31)**2)))
    shift = profile[0][1]-32.55
    profile = [(r,z-shift*(1-i/count)) for i,(r,z) in enumerate(profile)]
    m.lathe(0,0,profile,dome,n)
    m.column(0,0,39.1,4.6,1.0,trim,24 if m.detail else 12)
    m.column(0,0,40.1,3.95,.16,glass("6f8c8f"),24 if m.detail else 12)
    if m.detail:
        for i in range(8):
            a = tau*i/16
            m.box(0,0,40.2,7.8,.14,.05,bar,a,bottom=False)

    for ring,h,glazed in SHEDS:
        m.prism(ring,-3,h,plinth,cap=skylight if glazed else deck)
        if m.detail:
            for w in m.walls(ring):
                w.box(w.length/2,h-.2,w.length,.4,.34,trim,-.2)
    # Twin fountain basins in the south gardens.
    for x,y,r in ((-41.8,-41.8,4.6),(42.1,-41.65,4.85)):
        m.column(x,y,-1,r,1.55,trim,24 if m.detail else 12,cap=water("7fb0ba"))
        m.column(x,y,.5,.6,1,trim,10,.5)
        m.column(x,y,1.4,.8,.75,trim,16 if m.detail else 8,2.3,cap=water("8fc0c8"))
