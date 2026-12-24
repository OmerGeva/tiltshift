"""21 West End Avenue. Local axes follow 61st Street and West End Avenue."""
from math import hypot
from art import ashlar, edges, glass, metal, rectangle, silvered, turf, window

PLACE = dict(name="21 West End", at=[-73.9904289, 40.7727182], angle=-28.6,
             group="tower", view=[0, 12, 78, 17.35, 56, -61], detail=85,
             anchor=[-6, 22, 161], replace=[[5, 10, 38, 33]])

SITE = [(-30.3, -10.9), (-2.4, -10.9), (-2.4, -18.7), (35.8, -18.7),
        (42.3, 26.5), (42.3, 40.4), (8, 40.4), (8, 36.9), (-30.3, 36.9)]
SILL = metal("99b1be")
STONE = ashlar("e3d6bd")
DECK = "859097"


def panel(m, a, b, left, right, low, high, offset, paint):
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = hypot(dx, dy)
    def point(t, z):
        return (a[0]+(dx*t+dy*offset)/length, a[1]+(dy*t-dx*offset)/length, z)
    m.quad(point(left, low), point(right, low), point(right, high), point(left, high), paint)


def block(m, plan, base, rows, color, seed):
    top = base + rows*3.25
    m.prism(plan, base, top, silvered(color), cap=DECK)
    if seed == 3:
        m.quad((-2,-18.5,base),(-2,-4,base),(18,-4,base),(18,-18.5,base),DECK)
    if seed != 1:
        for a,b in edges(plan):
            panel(m,a,b,0,hypot(b[0]-a[0], b[1]-a[1]),top,top+.8,0,SILL)
        x,y = (21,30) if seed==2 else (8,0)
        m.box(x,y,top,9,7,2.8,"697b86",top="acbbc2")
        if m.detail:
            for dx in (-2,2):
                m.column(x+dx,y,top+2.8,1.55,.4,SILL,10)
                m.column(x+dx,y,top+3.2,1.25,.15,"384653",10)
            for i in range(6):
                px,py = (30+i,30) if seed==2 else (8,-12+i)
                m.box(px,py,top,.72 if seed==2 else 12,11 if seed==2 else .72,.14,"a2b1b4")
    for side, (a, b) in enumerate(edges(plan)):
        length = hypot(b[0]-a[0], b[1]-a[1])
        bays = round(length/1.65)
        pitch = length/bays
        for i in range(rows):
            z = base+i*3.25
            panel(m,a,b,0,length,z,z+.54,.08,glass("50718a" if seed==1 else "423f50"))
            if m.detail:
                panel(m,a,b,0,length,z+.54,z+.65,.1,SILL)
            for j in range(bays):
                # Neighbouring pairs share a tenancy with occasional single lights.
                key = (i*719 + (j//2)*313 + side*103 + seed*173)
                if (key*key*37 + j*11) % 149 < 22:
                    panel(m,a,b,j*pitch+.13,(j+1)*pitch-.13,z+.7,z+2.99,.09,window(color))
        for j in range(bays+1):
            x = j*pitch
            if seed==2 and j%5==2:
                panel(m,a,b,x-pitch,x,base,top,.12,glass("453f4b"))
            if m.detail or j%3==0:
                panel(m,a,b,x-.064,x+.064,base,top,.18,SILL)
        panel(m,a,b,0,length,top-.28,top,.11,SILL)
    return top


def build(m):
    # Leave the southern portico open below the projecting apartments.
    school = SITE[:2] + [(-2.4,-4),(18,-4),(18,-18.7)] + SITE[3:]
    m.prism(school,0,5,glass("345362"),cap=False)
    m.prism(school,5,18,STONE,cap=DECK)
    for k,(a,b) in enumerate(edges(school)):
        length = hypot(b[0]-a[0], b[1]-a[1])
        count = max(1,round(length/5))
        pitch = length/count
        for j in range(count):
            x = pitch*j
            panel(m,a,b,x,x+.55,0,5,.12,STONE)
            for i in range(3):
                z = 6+i*4
                paint = window("425b69") if (i*7+j+k)%9==0 else glass("305260")
                panel(m,a,b,x+.65,x+pitch-.65,z,z+2.45,.08,paint)
                if m.detail:
                    panel(m,a,b,x+pitch/2-.08,x+pitch/2+.08,z,z+2.45,.16,SILL)
        panel(m,a,b,0,length,17.65,18.1,.14,"f8ebd6")
    for x in (0,8,16):
        for y in (-16,-8):
            m.column(x,y,0,.57,18,STONE,10)
    m.box(8,-6,4.1,16,4.5,.45,metal("84969f"))
    for x in (2,8,14):
        m.light(x,-6,3.8,6,"ffc385")
    m.box(-15,-1,18,24,13,.32,turf("79935a"))
    m.box(26,10,18,14,16,.35,"c4b89f")
    if m.detail:
        for a,b in edges(school):
            m.beam((*a,18.24),(*b,18.24),.27,STONE,4)
        for x in (-25,-20,-15,-10,-5):
            m.box(x,4,18.32,4,1.2,.54,"bda585")
            m.box(x,4,18.86,3.8,1,.76,"50734e")
        for y in (5,10,15):
            m.box(30,y,18.35,3,1,.5,"b19170")
        for x in range(1,17,2):
            m.box(x,-4.27,0,.17,.2,4,SILL)
        for x in (4,12):
            m.box(x,-5.4,0,2.8,2.4,.2,"978576")
            m.box(x,-5.4,.2,2.5,2,3.8,glass("547286"))
    # Interlocking glass volumes, with the two darker wings stopping well below the sky screen.
    tower = rectangle(-7.5,22,39,28)
    top = block(m,tower,18,39,"5282a3",1)
    block(m,rectangle(25,30,25,19),18,16,"526878",2)
    block(m,rectangle(8,-5.5,20,26),18,10,"36465f",3)
    m.box(12.25,28,18,1,13,48,glass("354861"))
    m.box(3,7.8,18,12,1,30,glass("354861"))
    # Raked glass parapet enclosing an inset mechanical roof.
    def height(p):
        return 161-(p[0]+27)*.23
    for a,b in edges(tower):
        za,zb = height(a),height(b)
        m.quad((*a,top),(*b,top),(*b,zb),(*a,za),glass("7196ac"))
        m.beam((*a,za),(*b,zb),.25,SILL,4)
        length = hypot(b[0]-a[0], b[1]-a[1])
        n = round(length/1.65)
        for i in range(0,n,1 if m.detail else 3):
            t = i/n
            panel(m,a,b,t*length,t*length+.14,top,za+(zb-za)*t,.14,SILL)
        if m.detail:
            for level in (.26,.52,.78):
                m.beam((*a,top+(za-top)*level),(*b,top+(zb-top)*level),.09,SILL,4)
    m.box(-10,22,top,26,19,6,"728594",top="acb7ba")
    for x in (-18,-11,-4):
        m.box(x,22,top+6,5,10,1.6,"596b77")
        if m.detail:
            for y in (20,24):
                m.column(x,y,top+7.6,1.89,.35,SILL,12)
                m.column(x,y,top+7.95,1.53,.12,"384653",12)
