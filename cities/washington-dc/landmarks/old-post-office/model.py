"""Richardsonian post office: turreted pavilions, stone dormers and a clock tower.

The plan follows the District's roof outline. Upper storeys step back between the
turrets on all four sides, above low entrance blocks on the streets.
"""
from math import cos, sin, pi
from art import rectangle, ashlar, shingle, warm, glass, lit
from details import hip

PLACE = dict(
    name='Old Post Office and Clock Tower',
    at=[-77.02753698, 38.89412479],
    angle=0,
    group='landmark',
    order=47,
    detail=62,
    replace=[[-3.51, 0.99, 4, 4]],
    view=[-4.27, 2.04, 38.97, 17.751, 53, 151],
)

granite = ashlar("cbc5ba")
rustic = ashlar("aea79b")       # rock-faced lower storeys
trim = "d8d2c5"
shade = "8d877d"
slate = shingle("5d6871")
copper = "7fa596"
iron = "343a3c"
dark = glass("454e55")
room = warm("5c5a55")

# Levels above local ground. The survey gives the peak, the rest are estimates.
BELT, UPPER, EAVE, DECK, RIDGE = 13.4, 29.2, 39.5, 47., 53.
PEAK = 92.79

W, E, S, N = -35.3, 27., -47.2, 47.2
IW, IE = -17.9, 9.6             # inner corners of the end pavilions
CW, CE, CS = -30.8, 22.5, -41.95
MID = 8.9
# The outline omits what stands behind the portico. Set the recessed wall half a
# pavilion back, and give the tower half the surveyed width of the portico.
CN = N-(IW-W)/2
TOWER = 13.6
TX, TY = -4.33, CN+1.3-TOWER/2

PLAN = [(W,S),(IW,S),(IW,CS),(IE,CS),(IE,S),(E,S),(E,-MID),(CE,-MID),(CE,MID),(E,MID),
        (E,N),(IE,N),(IE,CN),(IW,CN),(IW,N),(W,N),(W,MID),(CW,MID),(CW,-MID),(W,-MID)]

# Turret centre and the direction of its windows.
TURRETS = [(-33.5,45.65,135),(-19.9,45.65,60),(11.3,45.65,120),(25.3,45.8,45),
           (25.4,10.5,-20),(25.4,-10.3,20),(25.4,-45.55,-45),(11.7,-45.6,-120),
           (-19.8,-45.7,-60),(-33.5,-45.8,-135),(-33.65,-10.6,160),(-33.7,10.6,200)]


def occupied(*key):
    """Same rooms at both scales, about one opening in four."""
    n = 17
    for k in key:
        n = (n*31 + round(k*7) + 11) % 1009
    return n*n % 101 < 26


def bay(w, s, width, key, low=True, awning=False):
    """One structural bay: wide arches below, a paired arcade above."""
    m = w.model
    pane = lambda j: room if occupied(key, j) else dark
    size = min(3.4, width*.62)
    if low:
        if m.detail:
            w.arch(s, 1.5, size+1.5, 7.55, trim, .07, 9)
        w.arch(s, 1.5, size, 6.7, pane(0), .15, 8 if m.detail else 3)
        w.panel(s, 10.2, size, 2.2, pane(1), .1)
        if m.detail:
            w.panel(s, 5.0, size, .24, trim, .21)
            w.panel(s, 1.5, .2, 3.5, trim, .21)
            w.panel(s, 10.2, .62, 2.2, rustic, .16)
            w.panel(s, 9.98, size+.4, .22, trim, .17)
        if awning:
            a, b = s-size/2-.1, s+size/2+.1
            m.quad(w.pt(a,4.7,1.3), w.pt(b,4.7,1.3), w.pt(b,5.9,.24), w.pt(a,5.9,.24), "2f3336")
    for j, z in enumerate((14.8, 19.4)):
        w.panel(s, z, size, 3.35, pane(2+j), .1)
        if m.detail:
            w.panel(s, z, .36, 3.35, trim, .17)
            w.panel(s, z+2.35, size, .12, trim, .15)
            w.panel(s, z-.22, size+.4, .22, trim, .17)
    if m.detail:
        w.arch(s, 23.9, size+1.35, 4.75, trim, .07, 10)
    w.arch(s, 23.9, size, 4.0, pane(4), .15, 8 if m.detail else 3)
    if m.detail:
        for o in (-size*.2, size*.2):
            w.panel(s+o, 23.9, .16, 3.4, trim, .21)
        w.panel(s, 25.9, size, .16, trim, .21)
    # The upper two floors share tall narrow arches, two to a bay.
    slim = min(1.5, width*.29)
    for i, o in enumerate((-width*.23, width*.23)):
        if m.detail:
            w.arch(s+o, 30.4, slim+.62, 7.1, trim, .07, 7)
        w.arch(s+o, 30.4, slim, 6.75, pane(5+i), .15, 6 if m.detail else 2)
        if m.detail:
            w.panel(s+o, 33.05, slim, .95, granite, .21)
    if m.detail:
        w.panel(s, 30.4, .3, 5.8, trim, .24)


def dormer(w, s, width, slope, key, rise=8., eye=True):
    """A stone gable on the wall line. Its slate roof dies into the main slope."""
    m = w.model
    h = rise*.46
    a, b = s-width/2, s+width/2
    z, out = EAVE, .12
    m.quad(w.pt(a,z,out), w.pt(b,z,out), w.pt(b,z+h,out), w.pt(a,z+h,out), granite)
    m.tri(w.pt(a,z+h,out), w.pt(b,z+h,out), w.pt(s,z+rise,out), granite)
    back, deep = -h/slope, -rise/slope
    m.tri(w.pt(a,z,0), w.pt(a,z+h,out), w.pt(a,z+h,back), granite)
    m.tri(w.pt(b,z,0), w.pt(b,z+h,back), w.pt(b,z+h,out), granite)
    m.quad(w.pt(a,z+h,back), w.pt(a,z+h,out), w.pt(s,z+rise,out), w.pt(s,z+rise,deep), slate)
    m.quad(w.pt(b,z+h,out), w.pt(b,z+h,back), w.pt(s,z+rise,deep), w.pt(s,z+rise,out), slate)
    w.panel(s, z+.75, width*.62, h-1.05, room if occupied(key, 9) else dark, out+.07)
    m.column(*w.xy(s,-.1), z+rise-.3, .2, 1.25, trim, 5 if m.detail else 3, .3)
    if m.detail:
        w.panel(s, z+.75, .3, h-1.05, trim, out+.13)
        w.panel(s, z+.5, width*.7, .25, trim, out+.13)
        m.rail([w.pt(a,z+h,out), w.pt(s,z+rise,out), w.pt(b,z+h,out)], .16, trim, 4)
        if eye:
            centre = z+h+(rise-h)*.3
            for r, tint, d in ((.62,trim,.07),(.38,"4b5257",.13)):
                ring = [w.pt(s+r*cos(pi*i/4), centre+r*sin(pi*i/4), out+d) for i in range(8)]
                for i in range(1,7):
                    m.tri(ring[0], ring[i], ring[i+1], tint)
        for u in (a, b):
            x, y = w.xy(u, .05)
            m.column(x, y, z, .3, h+.55, trim, 6)
            m.column(x, y, z+h+.55, .34, .65, trim, 6, 0)


def turret(m, x, y, bearing, key):
    n = 12 if m.detail else 7
    m.column(x, y, -2.5, 2.1, BELT+2.5, rustic, n, cap=False)
    m.column(x, y, BELT, 1.98, 42.3-BELT, granite, n, cap=False)
    # Stepped stone cap and finial.
    if m.detail:
        for z in (BELT-.3, UPPER-.25, 38.6, 42.):
            m.column(x, y, z, 2.23, .5, trim, n)
        for i in range(4):
            m.column(x, y, 42.5+.86*i, 2.2-.5*i, .86, trim, n, 1.88-.5*i)
    else:
        m.column(x, y, 42.3, 2.2, 3.7, trim, n, .2)
    m.column(x, y, 45.8, .17, 1.5, trim, 5 if m.detail else 3, .3)
    if not m.detail:
        return
    for i in range(n):
        t = 2*pi*(i+.5)/n
        slot = m.wall((x+1.93*cos(t)+.24*sin(t), y+1.93*sin(t)-.24*cos(t)),
                      (x+1.93*cos(t)-.24*sin(t), y+1.93*sin(t)+.24*cos(t)))
        slot.panel(slot.length/2, 39.7, .44, 1.75, "555a5b", .05)
    centre = round((bearing*pi/180)/(2*pi/n)-.5)
    for k in (centre-1, centre+1):
        t = 2*pi*(k+.5)/n
        px, py = x+1.96*cos(t), y+1.96*sin(t)
        face = m.wall((px+.4*sin(t), py-.4*cos(t)), (px-.4*sin(t), py+.4*cos(t)))
        for j, z in enumerate((2.4, 6.4, 10.3, 15.1, 19.7, 24.3, 30.6, 35.)):
            face.panel(.4, z, .74, 2.2, room if occupied(key,k,j) else dark, .16)


def opening(w, s, z, width, spring, top, deep, n, stone, skirt=.9):
    """An open arch. 'width' is the clear span and 'skirt' adds a pier each side."""
    m = w.model
    r = width/2
    curve = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for sign in (-1, 1):
        w.panel(s+sign*(r+skirt/2), -2.5, skirt, top+2.5, stone, 0)
    w.panel(s, -2.5, width, z+2.5, stone, 0)
    path = [(s-r,z)]+curve+[(s+r,z)]
    for (a,h),(b,k) in zip(path, path[1:]):
        # Underside of the vault, facing into the passage.
        m.quad(w.pt(a,h,0), w.pt(a,h,-deep), w.pt(b,k,-deep), w.pt(b,k,0), stone)
    for (a,h),(b,k) in zip(curve, curve[1:]):
        m.quad(w.pt(a,h), w.pt(b,k), w.pt(b,top), w.pt(a,top), stone)
        if m.detail:
            f = (r+.85)/r
            p = [(s+(u-s)*f, spring+(v-spring)*f) for u,v in ((a,h),(b,k))]
            m.quad(w.pt(a,h,.12), w.pt(b,k,.12), w.pt(*p[1],.12), w.pt(*p[0],.12), trim)
    m.quad(w.pt(s-r,z,0), w.pt(s+r,z,0), w.pt(s+r,z,-deep), w.pt(s-r,z,-deep), trim)
    w.panel(s, z, width, spring+r-z, granite, -deep)
    # Doors with a small lit fanlight.
    w.panel(s, z, width*.36, 3.1, "4a4038", .06-deep)
    w.arch(s, z+3.25, width*.36, width*.2, room, .06-deep, 6 if m.detail else 3)


def entrance(m, a, b, spans, deep, back, windows):
    """Low entrance block between two turrets, with a parapet and terrace."""
    w = m.wall(a, b)
    skip = 0
    for s, z, width, spring, skirt in spans:
        opening(w, s, z, width, spring, 9.4, deep, 12 if m.detail else 5, rustic, skirt)
        half = width/2+skirt
        if s-half-skip > .02:
            w.panel((skip+s-half)/2, -2.5, s-half-skip, 11.9, rustic, 0)
        skip = s+half
    if w.length-skip > .02:
        w.panel((skip+w.length)/2, -2.5, w.length-skip, 11.9, rustic, 0)
    w.panel(w.length/2, 9.4, w.length, BELT-9.4, rustic, 0)
    m.quad(w.pt(0,BELT), w.pt(w.length,BELT), w.pt(w.length,BELT,-back), w.pt(0,BELT,-back), "b8ae9d")
    w.box(w.length/2, BELT-.3, w.length, .6, 1.3, trim, -.08)
    if m.detail:
        w.panel(w.length/2, 9.3, w.length, .35, trim, .14)
    for i, s in enumerate(windows):
        w.panel(s, 10.2, 1.05, 2.3, room if occupied(w.length, i) else dark, .1)
    return w


def banner(m, w, s, plain=False):
    """Angled pole over the portico, with the cloth hanging from its outer half."""
    foot, tip = w.pt(s,13.5,.2), w.pt(s,18.1,5.3)
    m.beam(foot, tip, .09, iron, 5 if m.detail else 3)
    n = 13 if m.detail and not plain else 1 if plain else 3
    def at(t, drop):
        x, y, z = (p+(q-p)*t for p, q in zip(foot, tip))
        return x+.42*sin(9*t+.5*drop)*min(1, drop)+.22*drop, y, z-.12-drop
    for i in range(n):
        t, u = 1-.5*i/n, 1-.5*(i+1)/n
        color = "3d4a72" if plain else "f3efe4" if i % 2 else "c4473f"
        parts = [(0, 4., color)]
        if not plain and i < round(n*.54):
            parts = [(0, 1.6, "3a4c78"), (1.6, 4., color)]
        for low, high, c in parts:
            p = [at(t,low), at(t,high), at(u,high), at(u,low)]
            m.quad(*p, c)
            m.quad(*p[::-1], c)


def roofs(m):
    """Steep outer slopes, copper ridges and a flat court around the skylight."""
    for x in ((W+IW)/2, (E+IE)/2):
        for sign in (-1, 1):
            y = sign*(MID+N)/2
            hip(m, x, y, EAVE, abs(W-IW), N-MID, RIDGE-EAVE, slate)
            half = (N-MID-abs(W-IW))/2
            m.beam((x,y-half,RIDGE), (x,y+half,RIDGE), .28, copper, 4 if m.detail else 3)
            for v in (y-half, y+half):
                m.column(x, v, RIDGE, .3, 1.7, copper, 5 if m.detail else 3, .08)
    low = 49.5
    # Ranges between the pavilions: eave, ridge and the edge of the court.
    for eave, ridge, court in ((CW,-25.4,-22.7), (CE,17.1,14.4)):
        for u, h, v, k in ((eave,EAVE,ridge,low), (ridge,low,court,DECK)):
            p = [(u,15.6,h), (u,-15.6,h), (v,-15.6,k), (v,15.6,k)]
            m.quad(*(p if eave < 0 else p[::-1]), slate)
        m.beam((ridge,-14.9,low), (ridge,14.9,low), .22, copper, 3)
    for eave, ridge, court in ((CS,-36.5,-34.), (CN,32.6,30.2)):
        for u, h, v, k in ((eave,EAVE,ridge,low), (ridge,low,court,DECK)):
            p = [(-24.3,u,h), (16.,u,h), (16.,v,k), (-24.3,v,k)]
            m.quad(*(p if eave < 0 else p[::-1]), slate)
        m.beam((-24.,ridge,low), (15.7,ridge,low), .22, copper, 3)
    m.cap(rectangle(-4.15,-1.9,37.1,64.2), DECK, "b9b1a3")
    # Atrium glazing, meeting the back of the tower.
    # Its sides line up with the surveyed inner corners of the pavilions.
    south, north = -34+(IW+22.7), TY-TOWER/2+.8
    x, y, w, d = (IW+IE)/2, (south+north)/2, IE-IW, north-south
    m.box(x, y, DECK, w+.5, d+.5, .7, copper, bottom=False)
    z, h, k = DECK+.72, 5.1, (d-w)/2
    hip(m, x, y, z, w, d, h, glass("506973"))
    bar = "8fb0a6"
    n = 4 if m.detail else 3
    m.beam((x,y-k,z+h), (x,y+k,z+h), .2, bar, n)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.beam((x+sx*w/2,y+sy*d/2,z), (x,y+sy*k,z+h), .16, bar, n)
        for j in range(-3, 4) if m.detail else (-3, 0, 3):
            v = y+j*k/3
            m.beam((x+sx*w/2,v,z+.03), (x,v,z+h+.03), .13, bar, n)
        if m.detail:
            for t in (.25, .5, .75):
                u = x+sx*w/2*(1-t)
                e = d/2*(1-t)+k*t
                m.beam((u,y-e,z+h*t+.03), (u,y+e,z+h*t+.03), .08, bar, 3)
    if m.detail:
        for j in range(-3, 4):
            u = j*w/8
            m.beam((x+u,y-d/2,z+.03), (x+u,y-d/2+(d/2-k)*(1-abs(j)/4),z+h*(1-abs(j)/4)+.03), .1, bar, 3)
    # Stair heads, air handlers and condensers in the court.
    for u, v in ((-23.6,22.5), (15.3,22.), (-23.6,-27.), (15.3,-25.5)):
        m.box(u, v, DECK, 2.8, 5.8, 3.4, copper, bottom=False)
    for u, v, a, b in ((-20.9,8.,1.5,3.2),(-20.9,-3.5,1.5,3.2),(-20.9,-15.,1.5,2.4),(12.6,11.5,1.5,3.2),
                       (12.6,1.,1.5,3.2),(12.6,-12.,1.5,2.4),(-14.5,-31.4,3.6,1.8),(-3.,-31.4,2.4,1.6),(8.5,-31.4,3.6,1.8)):
        m.box(u, v, DECK, a, b, 1.6, "a3a8a6", bottom=False)


def dial(w, s, z):
    """Pale dial with a dark rim, twelve radial marks and two hands."""
    m = w.model
    n = 28 if m.detail else 10
    def at(t, r, d):
        return w.pt(s+r*sin(t), z+r*cos(t), d)
    for r, tint, d in ((2.95,"4a4a45",.24), (2.65,lit("efe3c4"),.32)):
        for i in range(1, n-1):
            m.tri(at(0,r,d), at(2*pi*(i+1)/n,r,d), at(2*pi*i/n,r,d), tint)
    marks = [(2*pi*i/12, 1.75, 2.4, .1) for i in range(12)] if m.detail else []
    # Eight minutes past ten, legible at both scales.
    for t, low, high, k in marks+[(2*pi*(10+8/60)/12,-.3,1.4,.15), (2*pi*8/60,-.3,2.1,.11)]:
        u, v = k*cos(t), -k*sin(t)
        p = [w.pt(s+q*sin(t)+e*u, z+q*cos(t)+e*v, .42) for q, e in ((low,-1),(low,1),(high,1),(high,-1))]
        m.quad(*p, "3d3f3e")


def tower(m):
    x, y = TX, TY
    m.prism(rectangle(x,y,14.6,14.4), BELT, 40., granite, trim)
    front = m.wall((x+7.3,y+7.2), (x-7.3,y+7.2))
    c = front.length/2
    if m.detail:
        front.arch(c, 15., 5.6, 15.2, trim, .08, 12)
    front.arch(c, 15., 4.2, 14.2, dark, .16, 10 if m.detail else 5)
    if m.detail:
        front.panel(c, 15., .4, 12.6, trim, .24)
        front.panel(c, 19.2, 4.2, 1.5, granite, .24)
        front.panel(c, 26.4, 4.2, .25, trim, .24)
    for j in (-1, 0, 1):
        front.arch(c+2.7*j, 34.6, 1.35, 3.2, room, .12, 6 if m.detail else 3)
    m.box(x, y, 39.7, 15.3, 15.1, .7, trim)
    shaft = rectangle(x, y, TOWER, TOWER)
    m.prism(shaft, 40.4, 76., granite, cap=False)
    walls = m.walls(shaft)
    for i, w in enumerate(walls):
        c = w.length/2
        if m.detail:
            # Long relieving channels with staggered slits.
            for j in range(4):
                s = c+(j-1.5)*2.75
                w.panel(s, 41.4, .3, 17.6, shade, .06)
                for k in range(3):
                    w.panel(s, 42.8+5.4*k+(j%2)*2.5, .42, 1.15, "42474a", .12)
        # Blind arch and clock.
        w.arch(c, 57.4, 9.3, 10.9, trim, .08, 14 if m.detail else 7)
        w.arch(c, 57.4, 8., 10.2, granite, .15, 14 if m.detail else 7)
        dial(w, c, 63.1)
        # Belfry openings.
        for j in (-1, 0, 1):
            s = c+3.35*j
            if m.detail:
                w.arch(s, 70., 3.1, 5., trim, .08, 9)
            w.arch(s, 70., 2.15, 4.4, "3a3f42", .16, 8 if m.detail else 4)
            if m.detail:
                w.panel(s, 70., 2.15, .75, trim, .23)
        if m.detail:
            for j in range(13):
                w.panel(.6+(w.length-1.2)*j/12, 75.1, .4, .75, shade, .1)
    m.box(x, y, 69., 14.5, 14.5, .6, trim)
    m.box(x, y, 75.9, 15.5, 15.5, .95, trim)
    # Attic, corner pinnacles and the slate pyramid.
    attic = rectangle(x, y, 13., 13.)
    m.prism(attic, 76.85, 80.6, granite, trim)
    if m.detail:
        for w in m.walls(attic):
            for j in range(5):
                w.arch(w.length/2+(j-2)*1.75, 77.9, .75, 1.7, "555a5b", .08, 5)
            w.box(w.length/2, 80.3, w.length, .4, .35, trim)
    for u, v in rectangle(x, y, 12.5, 12.5):
        m.column(u, v, 76.85, 1.12, 5.35, granite, 8 if m.detail else 6, cap=False)
        m.column(u, v, 82.2, 1.36, 2.75, "8d8b84", 8 if m.detail else 6, .15)
        m.column(u, v, 84.8, .12, .9, trim, 4 if m.detail else 3, .2)
        if m.detail:
            m.column(u, v, 81.95, 1.4, .32, trim, 8)
    hip(m, x, y, 80.6, 11.7, 11.7, 10.4, slate, ridge=0)
    m.column(x, y, 90.35, .45, .75, copper, 6 if m.detail else 4, .2)
    m.column(x, y, 91.1, .14, PEAK-91.1, copper, 6 if m.detail else 4, .06)


def build(m):
    m.prism(PLAN, -2.5, BELT, rustic, cap=False)
    m.prism(PLAN, BELT, EAVE, granite, cap=False)
    for i, w in enumerate(m.walls(PLAN)):
        c = w.length/2
        for z, h, out in ((BELT-.3,.6,.42), (UPPER-.2,.4,.3), (EAVE-.55,.6,.72)):
            if m.detail:
                w.box(c, z, w.length, out, h, trim, out/2)
            elif z != UPPER-.2:
                w.panel(c, z, w.length, h, trim, .2)
        if m.detail:
            # Stone brackets read as a dotted shadow under the eave.
            n = round(w.length/1.15)
            for j in range(n):
                w.panel(w.length*(j+.5)/n, EAVE-1.45, .55, .8, shade, .09)
    roofs(m)

    steep = (RIDGE-EAVE)/(abs(W-IW)/2)
    def face(a, b, bays, trims, gables, slope=steep, low=True, awning=False,
             size=4.2, rise=8.2, eye=True):
        w = m.wall(a, b)
        start, room_ = trims[0], w.length-sum(trims)
        for j in range(bays):
            bay(w, start+room_*(j+.5)/bays, room_/bays, a[0]*3+a[1]+j*5, low, awning)
        for j in range(gables):
            dormer(w, start+room_*(j+.5)/gables, size, slope, a[0]+a[1]*3+j*7, rise, eye)

    # Long sides of the four pavilions, then their narrow ends.
    face((E,S), (E,-MID), 6, (4,4), 3)
    face((E,MID), (E,N), 6, (4,4), 3)
    face((W,N), (W,MID), 6, (4,4), 3, awning=True)
    face((W,-MID), (W,S), 6, (4,4), 3, awning=True)
    face((W,S), (IW,S), 2, (4,4), 1)
    face((IE,S), (E,S), 2, (4.2,3.8), 1)
    face((E,N), (IE,N), 2, (3.9,3.9), 1, awning=True)
    face((IW,N), (W,N), 2, (4,3.9), 1, awning=True)
    # Recessed ranges. The entrance blocks hide the lower openings.
    small = dict(size=2.7, rise=6.2, eye=False)
    face((CW,MID), (CW,-MID), 3, (1.4,1.4), 3, 10/5.4, False, **small)
    face((CE,-MID), (CE,MID), 3, (1.4,1.4), 3, 10/5.4, False, **small)
    face((IW,CS), (IE,CS), 5, (1.4,1.4), 3, 10/5.45, True, **small)
    face((IE,CN), (TX+7.3,CN), 1, (.8,.4), 1, 10/(CN-32.6), False, **small)
    face((TX-7.3,CN), (IW,CN), 1, (.4,.8), 1, 10/(CN-32.6), False, **small)
    for x, a, b in ((IE,N,CN), (IW,CN,N)):
        near = (3.9,.3) if a == N else (.3,3.9)
        face((x,a), (x,b), 1, near, 1, steep, False, **small)

    for i, (x, y, bearing) in enumerate(TURRETS):
        turret(m, x, y, bearing, i*13)

    # Pennsylvania Avenue: three equal arches, flags and shallow stairs.
    y = 46.36
    a, b = (9.3,y), (-17.97,y)
    step = (a[0]-b[0])/3
    spans = [(step*(j+.5), .9, 6.5, 4.9, (step-6.5)/2) for j in range(3)]
    north = entrance(m, a, b, spans, 3.4, y-CN,
                     [step*(j+.5)+o for j in range(3) for o in (-1.65,0,1.65)])
    for j, (s, *_) in enumerate(spans):
        for k in range(3 if m.detail else 1):
            north.box(s, -.6, 6.4, .45*(3-k), .6+.3*(k+1), trim, .225*(3-k))
        m.light(*north.xy(s,-1.4), 5.6, 7.5, "ffbd74")
    for j in range(5):
        banner(m, north, north.length*(j+1)/6, plain=j == 2)

    # 12th Street and the matching court side: one broad arch between two small ones.
    for a, b in (((-34.25,MID),(-34.25,-MID)), ((25.95,-MID),(25.95,MID))):
        c = MID
        spans = [(c-5.25,1.5,1.9,4.4,.8), (c,.9,5.6,4.7,1.5), (c+5.25,1.5,1.9,4.4,.8)]
        w = entrance(m, a, b, spans, 2.6, 3.45,
                     [c+k*4.4+o for k in (-1,0,1) for o in (-.8,.8)])
        w.box(c, -.6, 5.5, .8, 1.2, trim, .4)
        m.light(*w.xy(c,-1.), 5.2, 6.5, "ffbd74")

    # Survey link on the east and the iron canopy over the south court.
    pane = glass("80938f")
    m.box(30.85, .3, 4.7, 9.8, 5.45, .3, pane)
    m.box(30.85, .3, 4.35, 10., 5.65, .35, iron)
    for u in (31., 35.4):
        for v in (-2.1, 2.7):
            m.column(u, v, -.8, .16, 5.2, iron, 6 if m.detail else 3, cap=False)
    x0, x1, y0, y1 = -17.7, 9.5, -46.2, CS
    m.quad((x0,y0,6.1), (x1,y0,6.1), (x1,y1,7.), (x0,y1,7.), pane)
    m.quad((x0,y1,6.9), (x1,y1,6.9), (x1,y0,6.), (x0,y0,6.), iron)
    m.beam((x0,y0,5.85), (x1,y0,5.85), .3, iron, 4)
    for j in range(5):
        x = x0+.7+(x1-x0-1.4)*j/4
        m.column(x, y0, -.8, .17, 6.6, iron, 6 if m.detail else 3, cap=False)
    if m.detail:
        for j in range(1, 14):
            x = x0+(x1-x0)*j/14
            m.beam((x,y0,6.14), (x,y1,7.04), .06, iron, 3)
    tower(m)
