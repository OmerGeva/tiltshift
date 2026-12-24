"""Wrigley Field. Plan coordinates are metres in the city survey frame.

Heights are above the playing field, which sits about 2.2 m below Clark
Street. build() shifts the finished plan to the landmark's own origin.
"""
from math import sin, cos, hypot, radians, atan2
from art import (along, circle, rectangle, metal, glass, window, lit, washed,
                 seats, turf, clay, brick, leaf, display, shingle, Paint)

AT = (38, 14)
# Four matching lines around the grandstand, north end round to the right field
# end: field wall, roof front, roof back and street facade.
WALL = [(1.5,95),(1.5,78),(.5,60),(-1.5,40),(-3,20),(-3.5,0),(-3.5,-12),(-1.5,-18.5),
        (2,-22.5),(7.5,-25.5),(14,-26.8),(21,-26.5),(30,-25),(43,-20),(58,-14),
        (74,-8.5),(90,-4.5),(104,-1.5)]
FRONT = [(-17,97),(-18,79),(-19.5,60),(-21.5,40),(-22,20),(-22,0),(-22,-17),(-19.5,-28),
         (-14,-36.5),(-6,-43),(2.5,-47),(12,-48),(27,-47.5),(43,-44),(59,-38),
         (79,-30.5),(98,-23),(115,-17)]
BACK = [(-36,97),(-37,79),(-38.5,60),(-40,40),(-40,20),(-40,0),(-40,-20),(-38.5,-35),
        (-32,-47.5),(-22.5,-57.5),(-8,-63.5),(6,-65.5),(26,-65.5),(44,-63.5),(63,-57.5),
        (84,-50),(104,-42),(122,-34.5)]
OUTER = [(-50,97),(-50,79),(-50.5,60),(-51.5,40),(-52,20),(-52,0),(-52,-22),(-49.5,-40),
         (-42,-54),(-29,-67.5),(-13,-75.5),(4,-78),(26,-78),(45,-77),(67,-70),
         (88,-61),(107,-53.5),(125,-47)]
# Street level beside each facade station.
STREET = [2.2,2.2,2.2,2.2,2.2,2.2,2.3,2.4,2.4,2.4,2.1,1.9,1.7,1.5,1.2,1.0,.8,.6]
# Outfield wall, back of the bleachers, street edge, seat top, rear deck.
BLEACHERS = [((9,96.5),(9,107),(9,113),8,6.9),((26,96),(26,107),(26,113),8,6.9),
             ((42,94),(42,106),(42,113),8.4,6.9),((58,91),(60,105),(60,113),9,6.9),
             ((74,88.5),(79,104),(81,113),9.6,6.9),((84,85.5),(93,103),(99,112.5),12,7),
             ((93,81.5),(106,97),(115,107),13,7.2),((101,75),(117,86),(127,97),13,7.4),
             ((106.5,66),(122,74),(134,83),11.4,10.2),((110,54),(124,58),(134,60),10.4,10.2),
             ((113.5,40),(125,41),(134,40),10.2,10.2),((115,29),(125,29),(133,29),8.8,6.8),
             ((116.5,18),(125.5,18),(132.5,18),7.2,6.8),((120.5,4),(126,4),(132,4),7,6.8)]
HOME, TILT = (14.5,-9.5), radians(6.7)
LEFT_POLE, RIGHT_POLE = (1.9,97), (121.3,3)

OUTLINE = OUTER+[(126,-47),(126,2),(132.5,2),(133,29),(134,40),(134,83),(127,97),(115,107),
                 (99,112.5),(81,113),(-28,113),(-28,104),(-50,104)]
PLACE = dict(name="Wrigley Field", at=[-87.65554172, 41.94812604], angle=0,
             group="sport", order=1, view=[0,-6,8,17.15,50,28], detail=110,
             replace=[], clear=[[(x-AT[0],y-AT[1]) for x,y in OUTLINE]])

F = 1.06                     # level field, clear of the 32 m terrain grid
TOP = 16.6                   # upper concourse roof and terrace
GREEN, DARK = metal("2f6650"), "24493d"
STEEL = metal("cfd8d6")
CREAM, STONE = "e2dac5", "cfc7b2"
SEAT, SEAT2 = seats("3b7259"), seats("326750")
CONC = "c9c3b4"
ROOF = "7b807f"
TILE = shingle("a5573f")
BRICK = brick("a9583f")
PANE = glass("33454a")
ROOM = window("ffd294")
WHITE = washed("fbf6e8")


def segs(*lines):
    """Consecutive pairs from parallel station lines."""
    for i in range(len(lines[0])-1):
        yield (i, *[(line[i], line[i+1]) for line in lines])


def slab(m, fr, bk, z0, z1, tint):
    """Upward sheet between a front edge at z0 and a back edge at z1."""
    m.quad((*bk[0],z1),(*bk[1],z1),(*fr[1],z0),(*fr[0],z0),tint)


def under(m, fr, bk, z0, z1, tint):
    m.quad((*fr[0],z0),(*fr[1],z0),(*bk[1],z1),(*bk[0],z1),tint)


def face(m, a, b, z0, z1, tint):
    """Vertical sheet that faces the right-hand side when walking a to b."""
    m.quad((*a,z0),(*b,z0),(*b,z1),(*a,z1),tint)


def rake(m, fr, bk, z0, z1, rows, tint, aisles=True):
    """Stepped seating. Rows run along the edge, aisles run front to back."""
    if not m.detail:
        slab(m,fr,bk,z0,z1,tint)
        return
    h = (z1-z0)/rows
    at = lambda t: (along(fr[0],bk[0],t), along(fr[1],bk[1],t))
    for k in range(rows):
        p, q, z = at(k/rows), at((k+1)/rows), z0+k*h
        face(m,p[1],p[0],z,z+h,CONC)
        slab(m,p,q,z+h,z+h,tint)
    if aisles:
        wide = hypot(bk[0][0]-bk[1][0],bk[0][1]-bk[1][1])
        n = max(1,round(wide/9))
        for k in range(n):
            u, w = (k+.5)/n, .55/max(wide,1)
            f = [along(*fr,u-w),along(*fr,u+w)]
            b = [along(*bk,u-w),along(*bk,u+w)]
            slab(m,f,b,z0+h+.1,z1+h*.2+.1,CREAM)


def field(m):
    fence = [b[0] for b in BLEACHERS]
    edge = WALL+[(121,2.2)]+fence[::-1]+[(1.9,97)]
    m.cap(edge,F,clay("c99069"))
    # Grass stops short of the wall, leaving the clay warning track.
    grass = [(6,91),(5.6,70),(4,40),(3,16),(9,-5),(14.5,-14),(25,-16.5),(44,-12),(75,-3.4),
             (100,1.4),(114,6),(111.5,18),(110,29),(108.5,40),(105,53),(101.5,64),(96.5,72),
             (90,77.5),(82,81),(73,83.7),(57,86.2),(42,89),(26,91)]
    m.cap(grass,F+.06,turf("5f9f50"))
    if m.detail:
        # Mowing bands run square to the diamond.
        ca, sa = cos(TILT), sin(TILT)
        for j in range(-1,12):
            poly = grass
            for lim, sg in ((j*9.6,1),(j*9.6+4.8,-1)):
                out = []
                for a, b in zip(poly,poly[1:]+poly[:1]):
                    u = ((a[0]-HOME[0])*ca+(a[1]-HOME[1])*sa-lim)*sg
                    v = ((b[0]-HOME[0])*ca+(b[1]-HOME[1])*sa-lim)*sg
                    if u >= 0: out.append(a)
                    if u*v < 0: out.append(along(a,b,u/(u-v)))
                poly = out
                if len(poly) < 3: break
            if len(poly) >= 3: m.cap(poly,F+.1,turf("6cab59"))
    ca, sa = cos(TILT), sin(TILT)
    P = lambda u,v: (HOME[0]+u*ca-v*sa, HOME[1]+u*sa+v*ca)
    dirt = clay("cb8f66")
    # 90 ft bases, 60 ft 6 in pitching distance and a 95 ft infield arc.
    arc = []
    n = 32 if m.detail else 14
    for i in range(n+1):
        a = radians(-19+128*i/n)
        arc.append(P(13.04+28.96*cos(a),13.04+28.96*sin(a)))
    m.cap(arc+[P(-1.5,28),P(-1.5,-1.5),P(28,-1.5)],F+.15,dirt)
    m.cap([P(1.6,1.6),P(25.8,1.6),P(25.8,25.8),P(1.6,25.8)],F+.2,turf("67a655"))
    m.cap(circle(*HOME,4,20),F+.24,dirt)
    m.column(*P(13.04,13.04),F+.2,2.7,.26,dirt,16,1.3)
    for pole, uv in ((LEFT_POLE,(0,1)),(RIGHT_POLE,(1,0))):
        m.beam((*P(*uv),F+.3),(*pole,F+.3),.09,WHITE,4)
        m.column(*pole,F,.2,26,metal("f2c63c"),6)
    for uv in ((27.4,0),(27.4,27.4),(0,27.4)):
        m.box(*P(*uv),F+.2,.6,.6,.14,WHITE,TILT)
    if m.detail:
        m.box(*P(13.04,13.04),F+.47,.61,.2,.05,WHITE,TILT-.785)
        m.cap(circle(*HOME,.4,5),F+.27,WHITE)
        for s in (-1,1):
            q = P(-1.1*.7*s,1.1*.7*s)
            m.edge(rectangle(*q,1.2,1.8,TILT-.785),F+.28,.045,WHITE,3)
            m.cap(circle(*P(8*(s<0)-3.8*(s>0)*0-2,8*(s>0)-2),1.8,14),F+.25,dirt)


def grandstand(m):
    lines = segs(WALL,FRONT,BACK,OUTER)
    for i, wa, fr, bk, ou in lines:
        n = 9 if m.detail else 1
        # Brick field wall, the lower boxes in the open and the terrace beneath.
        face(m,wa[1],wa[0],-.5,1.95,BRICK)
        rake(m,wa,fr,1.95,3.9,n,SEAT)
        mid = (along(fr[0],bk[0],.9),along(fr[1],bk[1],.9))
        rake(m,fr,mid,3.9,9.4,8,SEAT2)
        face(m,mid[1],mid[0],9.4,14,"43594f")
        # Upper deck. Its front edge follows the lidar line under the roof.
        lip = (along(wa[0],fr[0],.96),along(wa[1],fr[1],.96))
        cross = (along(fr[0],bk[0],.38),along(fr[1],bk[1],.38))
        rear = (along(fr[0],bk[0],.97),along(fr[1],bk[1],.97))
        face(m,lip[1],lip[0],12.9,14.6,GREEN)
        if m.detail:
            m.beam((*lip[0],14.95),(*lip[1],14.95),.05,STEEL,4)
        rake(m,lip,cross,14.0,16.4,5,SEAT)
        face(m,cross[1],cross[0],16.4,17.6,CREAM)
        rake(m,cross,rear,17.6,22.4,8,SEAT2)
        under(m,lip,bk,12.9,15.8,"5d6b63")
        # Rear screen, open just below the roof.
        face(m,*bk,TOP-.4,22.9,"8d9a90")
        # Low-pitched roof with a shallow ridge.
        ridge = (along(fr[0],bk[0],.55),along(fr[1],bk[1],.55))
        slab(m,fr,ridge,27.2,28.7,ROOF)
        slab(m,ridge,bk,28.7,26.8,"70777a")
        under(m,fr,ridge,26.6,27.9,"98a29a")
        under(m,ridge,bk,27.9,26.2,"98a29a")
        face(m,fr[1],fr[0],26.6,27.2,CREAM)
        face(m,*bk,26.2,26.8,GREEN)
        # Upper concourse and terrace.
        slab(m,bk,ou,TOP,TOP,"a7a89f")
        length = hypot(fr[1][0]-fr[0][0],fr[1][1]-fr[0][1])
        bays = max(1,round(length/(6 if m.detail else 12)))
        for k in range(bays):
            t = k/bays
            f = along(along(*fr,t),along(*bk,t),.10)
            c = along(along(*fr,t),along(*bk,t),.62)
            b = along(*bk,t)
            m.beam((*f,3.9),(*f,27),.17,STEEL,4 if m.detail else 3)
            if m.detail:
                m.beam((*c,17),(*c,27),.17,STEEL,4)
                m.beam((*b,22.8),(*b,26.4),.15,GREEN,4)
            if m.detail:
                m.beam((*f,25.2),(*along(*fr,t),26.5),.09,STEEL,3)
                m.beam((*f,25.2),(*c,27),.1,STEEL,3)
                m.beam((*along(*fr,t),27.25),(*along(*ridge,t),28.75),.06,"646b6b",3)
    # Close both exposed ends with their raked section and roof truss.
    for i, flip in ((0,1),(len(WALL)-1,0)):
        w, f, b, o = WALL[i], FRONT[i], BACK[i], OUTER[i]
        def sheet(pts, tint):
            pts = pts if flip else pts[::-1]
            for j in range(1,len(pts)-1): m.tri(pts[0],pts[j],pts[j+1],tint)
        mid = along(f,b,.9)
        sheet([(*w,-.5),(*w,1.95),(*f,3.9),(*f,-.5)],"8c9189")
        sheet([(*f,-.5),(*f,3.9),(*mid,9.4),(*b,9.4),(*b,-.5)],"8c9189")
        sheet([(*b,-.5),(*b,TOP),(*o,TOP),(*o,-.5)],CREAM)
        r = along(f,b,.38)
        sheet([(*f,12.9),(*f,14.2),(*r,17.4),(*b,22.9),(*b,15.8)],GREEN)
        ridge = along(f,b,.55)
        sheet([(*f,26.6),(*f,27.2),(*ridge,28.7),(*b,26.8),(*b,26.2),(*ridge,27.9)],STEEL)
        for t in ((.05,.35,.65,.98) if m.detail else (.05,.98)):
            p = along(f,b,t)
            m.beam((*p,4),(*p,27),.24,STEEL,4)
        if m.detail:
            for s, t in ((.05,.35),(.65,.35),(.65,.98)):
                m.beam((*along(f,b,s),23),(*along(f,b,t),27),.12,STEEL,4)
            m.beam((*along(f,b,.05),23),(*along(f,b,.98),23),.14,STEEL,4)


def ends(m):
    """Uncovered seats past the grandstand, at both outfield corners."""
    # Right field corner climbs towards Sheffield Avenue.
    a, b = ((104,-1.5),(121,2.2)), ((115,-17),(126,-14))
    rake(m,a,b,1.95,6.6,9 if m.detail else 1,SEAT)
    face(m,(121,2.2),(104,-1.5),-.5,1.95,BRICK)
    m.cap([(115,-17),(122,-34.5),(125,-47),(126,-47),(126,-14)],6.6,CONC)
    m.tri((126,-14,6.6),(126,2,6.8),(121,2.2,1.95),SEAT)
    face(m,(125,-47),(126,-47),-1.2,7.6,BRICK)
    face(m,(126,-47),(126,2),-1.2,6.6,BRICK)
    face(m,(126,-47),(126,2),6.6,7.6,GREEN)
    face(m,(126,2),(121,2.2),-.5,6.8,"6f7f76")
    # Left field corner patio and the Waveland gate block.
    m.prism([(-17,97),(9,96.8),(9,113),(-28,113),(-28,104),(-17,104)],-1.2,4.2,BRICK,cap=CONC)
    m.prism([(-50,97),(-17,97),(-17,104),(-50,104)],-1,11.4,CREAM,cap="989c95")
    m.edge([(-50,97),(-17,97),(-17,104),(-50,104)],11.4,.2,GREEN,4)
    if m.detail:
        w = m.wall((-17,104),(-50,104))
        for k in range(6):
            s = 2.75+k*5.5
            w.panel(s,2.4,3.6,3,DARK,.06)
            w.panel(s,7,3.4,2.4,ROOM if k in (1,4) else PANE,.06)
            w.box(s-2.75,1,.4,.4,10.4,GREEN,.1)
        for a, b in (((-28,113),(-28,104)),((9,113),(-28,113))):
            m.beam((*a,5.2),(*b,5.2),.06,GREEN,4)


def facade(m):
    """Clark and Addison: tiled canopy, brick band, open concourse and terrace."""
    for i, (a, b) in enumerate(zip(OUTER,OUTER[1:])):
        w = m.wall(a,b)
        L, g = w.length, min(STREET[i],STREET[i+1])
        gm = (STREET[i]+STREET[i+1])/2
        face(m,a,b,-1.2,gm+6.2,CREAM)
        face(m,a,b,gm+6.2,gm+7,BRICK)
        face(m,a,b,gm+7,14.5,DARK)
        face(m,a,b,14.5,TOP,CREAM)
        n = max(1,round(L/6))
        # Clay tile canopy.
        lo, hi = gm+3.1, gm+4.0
        m.quad(w.pt(0,lo,1.25),w.pt(L,lo,1.25),w.pt(L,hi,.02),w.pt(0,hi,.02),TILE)
        m.quad(w.pt(L,lo,1.25),w.pt(0,lo,1.25),w.pt(0,lo,0),w.pt(L,lo,0),"8a4030")
        for z, d, h in ((14.4,.3,.24),(TOP-.2,.3,.24),(gm+7,.25,.3)):
            if m.detail: w.box(L/2,z,L,d,h,GREEN,.1)
            else: w.panel(L/2,z,L,h,GREEN,.1)
        for k in range(n):
            s = (k+.5)*L/n
            if not m.detail:
                w.panel(k*L/n+.3,g+4.2,.6,TOP-g-4.2,GREEN,.08)
                continue
            w.box(k*L/n,g+4.2,.5,.45,TOP-g-4.2,GREEN,.2)
            # Entry bays alternate with solid ground floor bays.
            gate = (k+i)%3 == 0
            w.panel(s,g-.3,L/n*(.72 if gate else .3),3,DARK if gate else PANE,.07)
            for d in (-.22,.22):
                room = (k*5+i*3+(d>0))%7 == 0
                w.panel(s+d*L/n,gm+4.6,1.05,1.45,ROOM if room else PANE,.07)
                w.panel(s+d*L/n,gm+4.45,1.35,.14,WHITE,.09)
            # Concourse guard rail and diagonal ornamental grille.
            w.panel(s,gm+7.3,L/n-.5,.9,GREEN,.1)
            for d in (-1,1):
                m.beam(w.pt(s-d*L/n*.44,gm+8.4,.12),w.pt(s+d*L/n*.44,14.3,.12),.055,GREEN,3)
            w.panel(s,14.8,L/n-1,1.3,WHITE,.05)
            if k % 2 == 0:
                m.light(*w.xy(s,1.2),gm+2.8,5,"ffc27c")
        # Terrace balustrade.
        if m.detail:
            m.beam(w.pt(0,TOP+1.1),w.pt(L,TOP+1.1),.07,GREEN,4)
            m.beam(w.pt(0,TOP+.6),w.pt(L,TOP+.6),.04,GREEN,3)
            for k in range(n*2):
                p = w.xy(k*L/n/2)
                m.beam((*p,TOP),(*p,TOP+1.1),.05,GREEN,3)
    # Setback rooms that rise above the terrace in the survey.
    for i, t0, t1, h, d0, d1 in ((1,.1,.6,3,.1,.75),(2,.35,.95,2.7,0,.8),(4,.75,1,2.7,0,.8),
                                 (5,0,.5,2.7,0,.8),(8,.1,.9,2.8,.05,.55),(9,.1,.9,2.8,.05,.55),
                                 (11,.55,1,2.9,.1,.8),(14,.3,.75,2.8,.05,.8),(16,.45,.95,2.7,.05,.8)):
        o0, o1 = along(OUTER[i],OUTER[i+1],t0), along(OUTER[i],OUTER[i+1],t1)
        b0, b1 = along(BACK[i],BACK[i+1],t0), along(BACK[i],BACK[i+1],t1)
        ring = [along(b0,o0,d1),along(b1,o1,d1),along(b1,o1,d0),along(b0,o0,d0)]
        m.prism(ring,TOP,TOP+h,CREAM,cap="8f938f")
        if m.detail: m.edge(ring,TOP+h,.16,GREEN,4)
        w = m.wall(ring[0],ring[1])
        n = max(2,round(w.length/2.6))
        for k in range(n):
            if m.detail or (k+i) % 4 == 0:
                w.panel((k+.5)*w.length/n,TOP+1,w.length/n*.8,1.2,
                        ROOM if (k+i) % 4 == 0 else PANE,.06)
    # The blank red marquee over the entrance, facing Clark and Addison.
    a, b = OUTER[8], OUTER[9]
    w = m.wall(a,b)
    s, z = w.length/2, 7.2
    red = washed("d5473f")
    w.box(s,z,9.4,.7,4.4,red,.85)
    outline = [(-4.2,z+4.4),(4.2,z+4.4),(4.2,z+5.2),(3.3,z+5.5),(2.6,z+6.1),(1.3,z+6.5),(0,z+6.65),
               (-1.3,z+6.5),(-2.6,z+6.1),(-3.3,z+5.5),(-4.2,z+5.2)]
    for d, order in ((1.2,1),(.5,-1)):
        pts = [w.pt(s+x,h,d) for x, h in outline][::order]
        for j in range(1,len(pts)-1): m.tri(pts[0],pts[j],pts[j+1],red)
    for (x0,h0),(x1,h1) in zip(outline[1:],outline[2:]):
        m.quad(w.pt(s+x0,h0,1.2),w.pt(s+x0,h0,.5),w.pt(s+x1,h1,.5),w.pt(s+x1,h1,1.2),red)
    w.panel(s,z+1.5,8.6,1.75,"262c2b",1.24)
    for h in (z+1.25,z+3.4): w.panel(s,h,8.8,.09,lit("fff0dc"),1.25)
    if m.detail:
        for j in range(3): w.panel(s,z+4.5+j*.55,(6.6,5.6,3.6)[j],.08,lit("ffb7a2"),1.24)
        for x in (-4.4,4.4): w.box(s+x,z-.6,.18,.9,6,GREEN,.4)
        m.light(*w.xy(s,3),7.5,9,"ff8d74")


def rack(m, a, b, lines=5):
    """A lattice light standard on the roof, lamps towards the field."""
    w = m.wall(b,a)
    L = w.length
    n = max(3,round(L/(4 if m.detail else 9)))
    for k in range(n+1):
        s = k*L/n
        m.beam(w.pt(s,27.6),w.pt(s,40),.17,STEEL,4)
        m.beam(w.pt(s,26.9,-6),w.pt(s,38.6),.14,STEEL,4)
        if m.detail:
            m.beam(w.pt(s,32.5),w.pt(s,32,-3),.09,STEEL,3)
            if k < n:
                m.beam(w.pt(s,28.6),w.pt(s+L/n,35.2),.09,STEEL,3)
                m.beam(w.pt(s+L/n,28.6),w.pt(s,35.2),.09,STEEL,3)
    for z in (31.9,35.4): m.beam(w.pt(0,z),w.pt(L,z),.13,STEEL,4)
    for k in range(3):
        z = 36+k*1.4
        w.box(L/2,z,L,.35,.9,"8d9997",.2)
        if m.detail:
            c = round(L/1.7)
            for j in range(c):
                w.panel((j+.5)*L/c,z+.12,1.0,.66,lit("fff4d6"),.4)
        else:
            w.panel(L/2,z+.25,L*.96,.42,lit("e9dfc2"),.4)
    m.light(*w.xy(L/2,3),38,12,"fff1cf")


def bleachers(m):
    for i, (p, q) in enumerate(zip(BLEACHERS,BLEACHERS[1:])):
        fe, re, st = (p[0],q[0]), (p[1],q[1]), (p[2],q[2])
        d = p[4]
        # Bleacher stations run clockwise, so flip each pair to face the field.
        fe, re, st = fe[::-1], re[::-1], st[::-1]
        z0, z1 = q[3], p[3]
        # Ivy over brick, with the wire basket along the top.
        face(m,fe[1],fe[0],-.6,4.3,BRICK)
        w = m.wall(fe[1],fe[0])
        w.panel(w.length/2,F,w.length,2.75,leaf("4f8a45"),.12)
        if m.detail:
            n = max(1,round(w.length/2.6))
            for k in range(n):
                h = (.25,.5,.1,.38)[(k*3+i)%4]
                w.panel((k+.5)*w.length/n,F+2.75,w.length/n,h,leaf("5b984c"),.13)
            m.beam(w.pt(0,4.2,.9),w.pt(w.length,4.2,.9),.05,STEEL,3)
        eye = 4 <= i <= 7
        f2 = fe
        if eye:
            # Planted batter's eye in straightaway centre.
            f2 = (along(fe[0],re[0],.38),along(fe[1],re[1],.38))
            slab(m,fe,f2,4.3,4.8,leaf("3f7440"))
            face(m,f2[1],f2[0],4.8,6.2,GREEN)
            if m.detail:
                for k in range(4):
                    x, y = along(along(*fe,(k+.5)/4),along(*f2,(k+.5)/4),.55)
                    m.ellipsoid(x,y,4.8,1.5,1.3,1.1,leaf(("4c8546","3a6d3c")[k%2]),6,4)
        base = 6.2 if eye else 4.4
        # Benches. Each end keeps its own height, so the bowl stays continuous.
        rows = 8 if m.detail else 1
        at = lambda e, t: (*along(f2[e],re[e],t), base+((z0,z1)[e]-base)*t)
        for k in range(rows):
            u, v = k/rows, (k+1)/rows
            a, b, c, e = at(0,u), at(1,u), at(1,v), at(0,v)
            if m.detail:
                m.quad(b,a,(*a[:2],e[2]),(*b[:2],c[2]),"4c6f5f")
                a, b = (*a[:2],e[2]), (*b[:2],c[2])
            m.quad(e,c,b,a,seats("5f8a76"))
        if m.detail:
            for u in (.02,.5):
                a, c = [(*along(f2[0],f2[1],u+s),base+.55+(0 if s else 0)) for s in (0,.06)]
                za = z0+(z1-z0)*u
                g, h = [(*along(re[0],re[1],u+s),za+.15) for s in (0,.06)]
                m.quad(g,h,c,a,CREAM)
        # Rear wall, promenade and the brick street front.
        m.quad((*re[0],d-.1),(*re[1],d-.1),(*re[1],z1),(*re[0],z0),GREEN)
        slab(m,re,st,d,d,CONC)
        # Close the step where the promenade changes level.
        if i and abs(BLEACHERS[i-1][4]-d) > .05:
            face(m,p[1],p[2],min(BLEACHERS[i-1][4],d)-.1,max(BLEACHERS[i-1][4],d),STONE)
        w = m.wall(*st)
        L = w.length
        face(m,*st,-1.6,d-1.1,BRICK)
        face(m,*st,d-1.1,d,GREEN)
        m.beam((*st[0],d+1.1),(*st[1],d+1.1),.07,GREEN,4)
        n = max(1,round(L/5.2))
        for k in range(n):
            s = (k+.5)*L/n
            if m.detail:
                w.box(k*L/n,-1.5,.4,.36,d+.4,GREEN,.1)
                w.panel(s,.1,L/n*.62,3.1,"54392f" if (k+i)%3 else DARK,.06)
                w.panel(s,3.2,L/n*.7,.2,STONE,.1)
                m.beam(w.pt(s,d),w.pt(s,d+1.1),.05,GREEN,3)
        if m.detail: m.light(*w.xy(L/2,1),3.2,6,"ffbf7a")
    face(m,(132,4),(126,4),-1,6.8,BRICK)
    if m.detail:
        # Open pergola over the left field promenade.
        for x in range(8,28,3):
            m.beam((x,108.4,6.9),(x,108.4,12),.12,GREEN,4)
            m.beam((x,112.4,6.9),(x,112.4,12),.12,GREEN,4)
            m.beam((x,107.8,12),(x,112.9,12),.13,GREEN,4)
    for y in (108.4,112.4): m.beam((8,y,12),(26,y,12),.15,GREEN,4)


def board(m, a, b, z0, z1, foot, depth):
    """A blank screen on a steel frame. The right side of a-b is the front."""
    w = m.wall(a,b)
    L = w.length
    w.box(L/2,z0,L,depth,z1-z0,DARK,-depth/2)
    w.panel(L/2,z0+.6,L-1.2,z1-z0-1.8,display("2c4b56"),.08)
    w.box(L/2,z1,L,.5,.35,GREEN,-.2)
    for k in range(5 if m.detail else 3):
        s = L*(k+.5)/(5 if m.detail else 3)
        for d in (-.6,-depth+.4): m.beam(w.pt(s,foot,d),w.pt(s,z0+.2,d),.28,GREEN,4)
    if m.detail:
        back = m.wall(b,a)
        for k in range(7): back.box(L*(k+.5)/7,z0,.25,.25,z1-z0,GREEN,depth+.1)
        for k in range(3): back.panel(L/2,z0+(k+.6)*(z1-z0)/3,L,.2,STEEL,depth+.24)


def scoreboard(m):
    """The 1937 hand-operated board: 27 by 75 ft, no numerals drawn."""
    front = [(101.9,101.6),(107.2,98.4),(112.4,93.7),(117.0,88.4),(120.2,83.2)]
    ux, uy = .69, .72
    back = [(x+3.6*ux,y+3.6*uy) for x, y in front]
    z0, z1 = 18.3, 26.5
    m.prism(front[::-1]+back,z0,z1,GREEN,cap="a9b1a8",bottom=True)
    for i, (a, b) in enumerate(zip(front,front[1:])):
        w = m.wall(a,b)
        L = w.length
        w.box(L/2,z1-.35,L,.5,.45,CREAM,.1)
        if m.detail:
            for j in range(6):
                for k in range(5):
                    if i in (1,2) and j > 3 and k in (1,2,3): continue
                    w.panel((k+.5)*L/5,z0+.6+j*1.18,L/5*.76,.86,"1f3d33",.07)
            w.panel(L/2,z0+4.0,L,.09,CREAM,.09)
        rear = m.wall(back[i+1],back[i])
        for k in range(1,4 if m.detail else 1): rear.panel(L/2,z0+k*2.05,L,.12,"5d8874",.06)
        for k in range(3): rear.panel(L*k/2.02+.05,z0,.12,8.2,"5d8874",.07)
    # Clock on the crown.
    w = m.wall(along(front[1],front[2],.55),along(front[2],front[3],.45))
    c = w.length/2
    w.box(c,z1,3.2,.6,3.1,GREEN,-.3)
    if m.detail: w.clock(c,z1+1.55,1.25,.12,face=washed("fdf4d8"))
    else: w.panel(c,z1+.6,2,2,washed("fdf4d8"),.08)
    # Legs to the promenade and the flag mast above.
    for p, q in ((front[0],back[0]),(front[2],back[2]),(front[4],back[4])):
        for r in (along(p,q,.15),along(p,q,.85)): m.beam((*r,7),(*r,z0+.1),.36,GREEN,5)
    m.prism([along(front[1],back[1],.2),along(front[1],back[1],.9),
             along(front[3],back[3],.9),along(front[3],back[3],.2)][::-1],7,z0,"3f6b59",cap=False)
    x, y = along(front[2],back[2],.75)
    m.column(x,y,z1,.16,13,STEEL,6,.08)
    m.beam((x-3*uy,y+3*ux,33.5),(x+3*uy,y-3*ux,33.5),.09,STEEL,4)
    if m.detail:
        for s, z, tint in ((-3,33.4,"4b76b0"),(3,33.4,"c9544c"),(0,39.2,"4b76b0")):
            px, py = x+s*uy, y-s*ux
            for k in range(3):
                h = z-.2-k*1.15
                A, B = (px,py,h), (px+1.5,py+.5,h-.15)
                C, D = (px+1.5,py+.5,h-.95), (px,py,h-.8)
                tone = tint if k % 2 == 0 else "f0ece0"
                m.quad(A,B,C,D,tone); m.quad(D,C,B,A,tone)


def build(m):
    field(m)
    grandstand(m)
    ends(m)
    facade(m)
    bleachers(m)
    for a, b in (((-26,98-1.5),(-30,65)),((-30.5,56),(-32.5,26)),((-32,14),(-32.5,-6)),
                 ((26,-58),(46,-54.5)),((50,-53),(78,-42.8)),((88,-39.5),(119,-26))):
        rack(m,a,b)
    # Left board faces south to the plate, right board faces west.
    board(m,(43,106.2),(73,106.2),13.5,26.3,6.9,4.2)
    board(m,(127.2,27),(127.2,3.4),12.2,21.5,6.8,3.4)
    scoreboard(m)
    # Dugouts sit just outside the foul lines.
    for a, b in (((-3.1,17),(-1.9,35)),((40,-21.2),(57,-14.4))):
        w = m.wall(b,a)
        w.box(w.length/2,F,w.length,2.6,1.35,GREEN,.9,"47705f")
        if m.detail: w.panel(w.length/2,F+.15,w.length-.8,.8,"1d2f29",2.24)
    for x, y in ((14,12),(40,8),(35,45),(70,30),(65,65),(95,45)):
        m.light(x,y,3,30,"e9dfb8")
    # Shift from the survey frame to the landmark origin.
    ox, oy = AT
    go = lambda p: (p[0]-ox,p[1]-oy,p[2])
    m.faces = [(go(a),go(b),go(c),t) for a,b,c,t in m.faces]
    m.lights = [(x-ox,y-oy,*r) for x,y,*r in m.lights]
    m.wires = [(go(a),go(b),*r) for a,b,*r in m.wires]
