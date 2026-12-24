"""Truist Park. A sunken diamond inside an open horseshoe of overhanging decks.

Plan points are metres east and north of the city origin, read from the USGS
survey, and P() moves them to the object origin in right-centre field. Heights
are above the surveyed playing field.
"""
from math import atan2, cos, hypot, pi, sin
from art import (along, brick, circle, clay, curtain, display, glass, lit, metal,
                 pavers, seats, standing_seam, turf, water)

PLACE=dict(name="Truist Park",at=[-84.4677297,33.8907746],angle=0,group="sport",order=1,
           view=[3,8,14,16.95,52,24],detail=110,anchor=[-20,85,48],replace=[])

# The 32 m map terrain cannot hold the survey's crisp 12 m bowl. Lifting only
# the field and first rows keeps grass above it. Every roof stays as measured.
F=2.35
# Field wall, front of the second deck, inner and outer canopy edge.
RIBS=[((-25,-80),(-35,-80),(-46.5,-102),(-74,-107)),
      ((-26,-72),(-39.5,-72),(-52.5,-89),(-82,-91)),
      ((-30,-60),(-43,-64.5),(-58,-78),(-82.5,-78)),
      ((-29,-50),(-45,-55),(-58,-62),(-84.5,-62)),
      ((-25.5,-40),(-44,-43),(-56.5,-46),(-85.5,-46)),
      ((-21,-26),(-38.5,-27),(-51,-29),(-80.5,-29)),
      ((-17,-16),(-35,-15),(-47,-13),(-74.5,-9)),
      ((-12.5,-4),(-30.5,0),(-41,3),(-67,14)),
      ((-10,5),(-27.5,9.5),(-37,15.5),(-62,27)),
      ((-9.5,12),(-24.5,17),(-34,27),(-55.5,46)),
      ((-7,20),(-21,26),(-29,35),(-49,57)),
      ((-4,25),(-17,33),(-24,42.7),(-41,66)),
      ((1,30),(-11,40),(-17,50),(-31,74.5)),
      ((6,31),(-4,44.5),(-9,54.5),(-20,81)),
      ((12,31),(4.5,47.3),(2,58.5),(-6,85.5)),
      ((19,31),(16,47.5),(15.5,59.2),(12.5,87.7)),
      ((27,28),(27,44.5),(29,56),(31,85.5)),
      ((35,20),(38.5,39),(41,49.8),(47,78.6)),
      ((43,16),(50.5,32.5),(55,42.5),(66.6,68.4)),
      ((53,13),(62,26),(68.7,35.1),(82,60.7)),
      ((62,8.5),(74.7,19.8),(84.4,28.5),(101,51.5)),
      ((69,5.5),(84,15),(93.5,24),(115,45)),
      ((77,3.5),(89.5,12),(102.5,19.5),(126,33.4)),
      ((84,0),(97,6),(109.5,11.5),(134.5,23)),
      ((90,-5),(103,0),(117,3.5),(141,11.5)),
      ((93.5,-11),(106,-8),(119.7,-5),(145,0)),
      ((95.5,-17.5),(108.5,-16),(123.3,-15),(149.5,-12)),
      ((104,-23),(110,-25),(126.3,-27),(151.5,-27))]
OPEN=2                                  # The first two bays stand clear of the canopy.
GATES=(7,18,25)                         # Paired brick towers in the survey.
FENCE=[(-25,-80),(-17.5,-84),(-11.4,-88),(2,-95.5),(9,-100),(17,-102),(25,-103),(42,-104),
       (50,-103),(58,-100),(66,-96),(73,-91),(79,-85),(91,-73),(101,-59),(104.6,-51),(105.5,-42),(104,-23)]
PLATE=(12,14)
APRON={7:12,18:24,25:22}

GREEN=seats("2d4a42")
CONCRETE="c9c3b6"
CREAM="e2d6bd"
BRICK=brick("9c5647")
STEEL=metal("48525a")
DARK="333c42"
ROOF=standing_seam("ccd2d5")
PANE=glass("4a606b")
ROOM=curtain("50636c")
WALL="29483d"
LAMP=lit("fff6e2")
WHITE="f7f3e8"


def P(p,z=None):
    q=(p[0]-25,p[1]+25)
    return q if z is None else (*q,z)


def out(p,q,d):
    """Go d metres beyond p on the line through q."""
    n=hypot(q[0]-p[0],q[1]-p[1])
    return p[0]+(q[0]-p[0])*d/n,p[1]+(q[1]-p[1])*d/n


def face(m,a,b,c,d,paint,eye):
    """A quad whose front looks towards eye. Its first edge stays along the row."""
    u=[b[i]-a[i] for i in range(3)]
    v=[d[i]-a[i] for i in range(3)]
    n=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
    if sum(n[i]*(eye[i]-a[i]) for i in range(3))<0:
        a,b,c,d=b,a,d,c
    m.quad(a,b,c,d,paint)


SKY=(0,0,900)
INSIDE=(0,0,20)
BELOW=(0,0,-900)


def rake(m,a,b,c,d,z,t,rows,aisles=2):
    """One seating wedge from the front pair a, b to the back pair c, d."""
    n=rows if m.detail else 1
    for i in range(n):
        s,e=i/n,(i+1)/n
        h,k=z+(t-z)*s,z+(t-z)*e
        l,r,u,v=along(a,c,s),along(b,d,s),along(a,c,e),along(b,d,e)
        if m.detail:
            face(m,P(l,h),P(r,h),P(r,k),P(l,k),CONCRETE,INSIDE)
            h=k
        face(m,P(l,h),P(r,h),P(v,k),P(u,k),GREEN,SKY)
    if not m.detail:
        return
    lift=(t-z)/n+.08
    wide=.62/max(1,hypot(c[0]-d[0],c[1]-d[1]))
    for i in range(aisles):
        f=i/aisles+wide
        ends=[P(along(p,q,f+g),h) for p,q,h,g in ((a,b,z+lift,-wide),(a,b,z+lift,wide),
                                                 (c,d,t+.08,wide),(c,d,t+.08,-wide))]
        face(m,*ends,"d8d0bf",SKY)


def bowl(m):
    ribs=[]
    for w,a,i,o in RIBS:
        ribs.append(dict(w=w,a=a,i=i,o=o,b=out(a,i,5.5),t2=out(i,o,1),
                         t3=out(i,o,-1.2),t3b=out(i,o,6),t4=out(i,o,3.2),t4b=out(i,o,14),
                         post=out(i,o,15.2),edge=out(o,i,.4)))
    last=len(ribs)-2
    for j,(p,q) in enumerate(zip(ribs,ribs[1:])):
        def wall(k,z,t,paint,eye=INSIDE):
            face(m,P(p[k],z),P(q[k],z),P(q[k],t),P(p[k],t),paint,eye)
        def floor(k,l,z,t,paint,eye=SKY):
            face(m,P(p[k],z),P(q[k],z),P(q[l],t),P(p[l],t),paint,eye)
        wall("w",F-.4,F+.95,WALL if j%3 else BRICK)
        rake(m,p["w"],q["w"],p["b"],q["b"],F+.95,7.6,14)
        # Each cantilever has a pale nosing. The club deck carries a ribbon board.
        wall("a",8.9,10.9,"b9b7ae")
        wall("b",7.4,9.2,DARK)
        floor("a","b",8.9,8.9,DARK,BELOW)
        rake(m,p["a"],q["a"],p["t2"],q["t2"],10.7,15.7,8)
        wall("t2",15.6,19.2,ROOM)
        wall("t3",19.1,21,CREAM)
        floor("t3","t2",19.1,19.1,DARK,BELOW)
        rake(m,p["t3"],q["t3"],p["t3b"],q["t3b"],20.8,24.6,6)
        wall("t3b",24.5,28,BRICK if 11<=j<=15 else ROOM)
        wall("t4",27.8,29.7,CREAM)
        floor("t4","t3b",27.8,27.8,DARK,BELOW)
        rake(m,p["t4"],q["t4"],p["t4b"],q["t4b"],29.5,36.2,10)
        far=(P(p["o"])[0]*9,P(p["o"])[1]*9,20)
        wall("t4b",27.5,37.2,"99a09f",far)
        floor("t4b","o",28.2 if j>=OPEN else 31.4,28.2 if j>=OPEN else 31.4,"b8bab5")
        l,r=out(p["a"],p["i"],-.08),out(q["a"],q["i"],-.08)
        face(m,P(l,9.25),P(r,9.25),P(r,10.35),P(l,10.35),display("3b6388"),INSIDE)
    # Closed ends of the decks, towards left field and the right-field terrace.
    for r,eye,roof in ((ribs[0],(-40,-900,20),31.4),(ribs[-1],(110,-900,20),28.2)):
        for a,b,low,z,t in (("w","b",F-1,F+.95,7.6),("a","t2",8.9,10.7,15.7),
                            ("t3","t3b",19.1,20.8,24.6),("t4","t4b",27.8,29.5,36.2)):
            face(m,P(r[a],low),P(r[b],low),P(r[b],t),P(r[a],z),CONCRETE,eye)
        face(m,P(r["t2"],-1),P(r["o"],-1),P(r["o"],roof),P(r["t2"],roof),CREAM,eye)
    canopy(m,ribs)
    facade(m,ribs)


def canopy(m,ribs):
    for j,(p,q) in enumerate(zip(ribs[OPEN:],ribs[OPEN+1:]),OPEN):
        # Survey section: a shallow trough three quarters of the way back.
        pv,qv=along(p["i"],p["o"],.74),along(q["i"],q["o"],.74)
        lines=((p["i"],q["i"],45.7),(pv,qv,44.7),(p["o"],q["o"],45.1))
        for (a,b,z),(c,d,t) in zip(lines,lines[1:]):
            face(m,P(a,z),P(b,z),P(d,t),P(c,t),ROOF,SKY)
        face(m,P(p["i"],44.75),P(q["i"],44.75),P(q["o"],44.1),P(p["o"],44.1),"79817f",BELOW)
        for k,z,t,eye in (("i",44.75,45.7,INSIDE),
                          ("o",44.1,45.1,(P(p["o"])[0]*9,P(p["o"])[1]*9,45))):
            face(m,P(p[k],z),P(q[k],z),P(q[k],t),P(p[k],t),STEEL,eye)
        bank(m,j,p,q)
    for j,r in enumerate(ribs[OPEN:],OPEN):
        x,y=P(r["post"])
        strut=P(r["edge"],28.4),P(out(r["i"],r["o"],22),44.3)
        if not m.detail:
            # Cables keep the posts and raking struts in the overview for free.
            m.wire((x,y,28.2),(x,y,44.5),.45,STEEL)
            m.wire(*strut,.24,STEEL)
        else:
            m.column(x,y,28.2,.5,16.3,STEEL,8,cap=False)
            m.beam(*strut,.24,STEEL,4)
            m.beam(P(r["post"],37.5),P(out(r["i"],r["o"],4),44.6),.24,STEEL,4)
            m.beam(P(r["edge"],28.4),P(r["edge"],44.2),.16,STEEL,4)
            m.beam(P(r["i"],44.55),P(r["o"],43.9),.33,STEEL,4)
            for a,b,z,t in ((r["i"],along(r["i"],r["o"],.74),45.76,44.76),
                            (along(r["i"],r["o"],.74),r["o"],44.76,45.16)):
                m.wire(P(a,z),P(b,t),.09,"929b9f")
    if m.detail:
        for r,s in zip(ribs[OPEN:],ribs[OPEN+1:]):
            for a,b in ((r,s),(s,r)):
                m.wire(P(a["post"],37.4),P(along(a["post"],b["post"],.5),44.2),.13,STEEL)
            mid=along(along(r["i"],s["i"],.5),along(r["o"],s["o"],.5),.03)
            tail=along(along(r["i"],s["i"],.5),along(r["o"],s["o"],.5),.74)
            m.wire(P(mid,45.74),P(tail,44.76),.05,"a3abae")


def bank(m,j,p,q):
    """Floodlight racks on the two straight stretches of the canopy lip."""
    if not (2<=j<=8 or 16<=j<=24):
        return
    a,b=P(p["i"]),P(q["i"])
    w=m.wall(a,b)
    s=1 if w.sn*(-a[0])-w.cs*(-a[1])>0 else -1
    if not m.detail:
        # Same open rack, with each lamp group as a pair of sheets lit both ways.
        for z in (45.78,48.9):
            m.wire(w.pt(0,z,-.5*s),w.pt(w.length,z,-.5*s),.18,STEEL)
        n=max(3,round(w.length/3.4))
        for i in range(n):
            u,h=(i+.5)*w.length/n,w.length/n*.31
            for d,eye in ((-.2,INSIDE),(-.7,(a[0]*9,a[1]*9,47))):
                face(m,w.pt(u-h,46.35,d*s),w.pt(u+h,46.35,d*s),w.pt(u+h,48.4,d*s),
                     w.pt(u-h,48.4,d*s),LAMP,eye)
        m.light(*w.pt(w.length/2,33,s*6),17,"fff1d2")
        return
    w.box(w.length/2,45.6,w.length,.7,.35,STEEL,-.5*s)
    w.box(w.length/2,48.75,w.length,.7,.3,STEEL,-.5*s)
    n=max(3,round(w.length/1.9))
    for row in (46.25,47.55):
        for i in range(n):
            u=(i+.5)*w.length/n
            w.box(u,row,w.length/n*.62,.5,.95,LAMP,-.45*s)
    m.light(*w.pt(w.length/2,33,s*6),17,"fff1d2")


def facade(m,ribs):
    """Precast wall, brick bays and three pairs of taller entrance towers."""
    for j,(p,q) in enumerate(zip(ribs,ribs[1:])):
        # Counterclockwise around the ballpark gives each wall an outward front.
        w=m.wall(P(q["o"]),P(p["o"]))
        L=w.length
        top=33 if j<OPEN else 28.6
        w.panel(L/2,-1,L,top+1,CREAM,0)
        w.box(L/2,top-.9,L,.55,.9,CREAM,.2)
        near=any(g in (j,j+1) for g in GATES)
        if near:
            continue
        # Two projecting brick bays to a structural bay, each with tall panes.
        n=2 if L>10 else 1
        for i in range(n):
            u=L*(i+.5)/n
            wide=min(5.6,L/n*.72)
            if m.detail:
                w.box(u,-1,wide,1.2,24.4,BRICK,.3)
                w.box(u,23.4,wide+.5,1.5,.75,CREAM,.35)
            else:
                w.panel(u,-1,wide,24.4,BRICK,.9)
                w.panel(u,23.4,wide+.5,.75,CREAM,.95)
            lamp=(j*7+i*3)%5
            for k,(z,h) in enumerate(((13.3,3.7),(18.1,3.7))):
                paint=lit("dcae72") if lamp==k else PANE
                w.panel(u,z,wide*.62,h,paint,.96)
                if m.detail:
                    w.panel(u,z-.3,wide*.72,.28,CREAM,.99)
                    w.panel(u,z+h*.5,wide*.62,.13,WHITE,1.01)
                    w.panel(u,z,.13,h,WHITE,1.02)
            if m.detail:
                w.panel(u,11.6,wide,.4,"8e9290",.97)
    for g in GATES:
        o=ribs[g]["o"]
        a,b=ribs[g+1]["o"],ribs[g-1]["o"]
        angle=atan2(b[1]-a[1],b[0]-a[0])
        t=(cos(angle),sin(angle))
        n=(t[1],-t[0])
        def at(s,d):
            return o[0]+t[0]*s+n[0]*d,o[1]+t[1]*s+n[1]*d
        for side in (-1,1):
            w=m.wall(P(at(side*11.3-7,3)),P(at(side*11.3+7,3)))
            m.box(*P(at(side*11.3,-.6)),-1,14,7.2,32.2,BRICK,angle,"b9b7ae")
            m.box(*P(at(side*11.3,-.6)),30.2,14.8,8,3.9,CREAM,angle)
            for k,(z,h) in enumerate(((13.6,4),(18.2,4),(22.8,3.6))):
                w.panel(7,z,6.6,h,lit("e2b577") if (k+side+g)%4==0 else PANE,.06)
                if m.detail:
                    for s in (4.8,7,9.2):
                        w.panel(s,z,.15,h,WHITE,.1)
                    w.panel(7,z+h/2,6.6,.14,WHITE,.1)
            if m.detail:
                w.panel(7,26.5,7.4,.55,CREAM,.09)
                for z in (17.8,22.4,28):
                    w.panel(7,z,14,.32,"8e9290",.05)
        # Recessed entrance under an exposed steel arch, with a blank header.
        w=m.wall(P(at(-4.4,1)),P(at(4.4,1)))
        w.panel(4.4,-1,8.8,20,DARK,0)
        w.panel(4.4,13,7.6,4.6,lit("d9a566"),.05)
        for z in (25.2,29):
            w.box(4.4,z,8.8,.5,.55,STEEL,1.2)
        pts=[w.pt(4.4+4.3*cos(pi*i/6),20.6+3.4*sin(pi*i/6),1.2) for i in range(7)]
        m.rail(pts[::-1],.25,STEEL,4)
        if m.detail:
            for i in range(4):
                m.wire(w.pt(i*2.2,25.6 if i%2 else 29,1.2),w.pt((i+1)*2.2,29 if i%2 else 25.6,1.2),.16,STEEL)
        m.light(*P(at(0,8)),15.5,17,"ffd39b")
        # Estimated paved apron under the measured entrance canopy.
        with m.drape():
            m.quad(*[P(at(s,d),.14) for s,d in ((-19,1),(-19,APRON[g]),(19,APRON[g]),(19,1))],pavers("c4b9a6"))
    # Freestanding entrance canopies measured in front of all three gates.
    for x,y,L,W,z,angle in ((-75.8,18.5,17,5.5,17.2,1.2),(75,87.2,36,5,17.1,-.43),(163.5,0,27,5,12.7,-1.32)):
        c,s=cos(angle),sin(angle)
        m.box(*P((x,y)),z-.45,L,W,.45,STEEL,angle,"626d73")
        for i in range(4):
            u=(i-1.5)*L*.29
            m.box(*P((x+u*c,y+u*s)),2,.4,.4,z-2.4,STEEL,angle,top=False,bottom=False)


def terrace(m):
    """The roofless right-field stack, measured apart from the horseshoe."""
    front=((110,-25),(110,-53))
    def strip(a,b,z,t,rows):
        rake(m,a[0],a[1],b[0],b[1],z,t,rows,5)
    club=((121.5,-26.5),(121.5,-59.5))
    high=((122.5,-26.5),(122.5,-60))
    deck=((130.5,-27),(130.5,-63.5))
    rear=((141,-27),(141,-66))
    back=((152,-27),(152,-69))
    face(m,P(front[0],F),P(front[1],F),P(front[1],11.5),P(front[0],11.5),CONCRETE,INSIDE)
    strip(front,club,11.5,16.3,8)
    face(m,P(high[0],16.2),P(high[1],16.2),P(high[1],20.8),P(high[0],20.8),ROOM,INSIDE)
    strip(high,deck,20.8,26.8,8)
    face(m,P(deck[0],26.85),P(deck[1],26.85),P(rear[1],26.85),P(rear[0],26.85),"bdb8aa",SKY)
    m.prism([P(p) for p in (rear[0],rear[1],back[1],back[0])],-1,31,CREAM,"d8dad5")
    ends=(front[1],club[1],high[1],deck[1],rear[1])
    for a,b,z,t in zip(ends,ends[1:],(11.5,16.3,20.8,26.85),(16.3,20.8,26.8,26.85)):
        face(m,P(a,-1),P(b,-1),P(b,t),P(a,z),CREAM,(100,-900,10))
    w=m.wall(P(back[1]),P(back[0]))
    for i in range(6):
        for k in range(4):
            w.panel(4.5+i*6.6,8.2+k*5.2,4.3,2.8,lit("e4bb80") if (i*3+k*5)%7==0 else PANE,.06)
    w=m.wall(P(rear[1]),P(back[1]))
    for z in (14,20,26):
        w.panel(5.7,z,5.5,2.1,PANE,.06)


def field(m):
    ring=[P(r[0]) for r in RIBS[::-1]]+[P(p) for p in FENCE[1:-1]]
    # Red warning track, then grass set in from the fence.
    m.cap(ring[::-1] if area(ring)<0 else ring,F,clay("b0694f"))
    grass=[(9,24),(1,18),(-2,8),(-8,-12),(-16,-34),(-20.5,-48),(-21,-62),(-20.5,-76),(-14,-81),(4,-91),
           (18,-97),(42,-99),(56,-95.5),(70,-88),(87,-70.5),(96.5,-56),(100.5,-42),(100,-27),(88,-15),
           (80,-6),(62,2.5),(44,9.5),(30,16),(22,23)]
    ring=[P(p) for p in grass]
    m.cap(ring[::-1] if area(ring)<0 else ring,F+.05,turf("5f9a45"))
    # Unit vectors along the foul lines. Both posts agree with the published
    # distances of 335 and 325 feet from the surveyed corner of the field.
    def at(u,v):
        return PLATE[0]-.363*u+.932*v,PLATE[1]-.932*u-.363*v
    def ground(pts,z,paint):
        r=[P(p) for p in pts]
        m.cap(r[::-1] if area(r)<0 else r,z,paint)
    if m.detail:
        # The real mowers run from home plate out towards left-centre.
        for k in range(-3,9):
            band=grass
            for edge,sign in ((k*13,1),(k*13+6.5,-1)):
                def side(p):
                    return sign*((p[0]-PLATE[0])*.95+(p[1]-PLATE[1])*.31-edge)
                kept=[]
                for a,b in zip(band,band[1:]+band[:1]):
                    u,v=side(a),side(b)
                    if u>=0:
                        kept.append(a)
                    if u*v<0:
                        kept.append(along(a,b,u/(u-v)))
                band=kept
            if len(band)>2:
                ground(band,F+.09,turf("6eab50"))
    n=24 if m.detail else 12
    arc=[at(13+29*cos((-18+126*i/n)*pi/180),13+29*sin((-18+126*i/n)*pi/180)) for i in range(n+1)]
    ground([at(-1.6,-1.6),at(28,-1.8)]+arc+[at(-1.8,28)],F+.13,clay("b8744e"))
    ground([at(1.6,1.6),at(25.7,1.6),at(25.7,25.7),at(1.6,25.7)],F+.17,turf("69a24b"))
    for u,v,r in ((0,0,4),(13.04,13.04,2.75)):
        ground([(at(u,v)[0]+x,at(u,v)[1]+y) for x,y in circle(0,0,r,n)],F+.21,clay("c07f58"))
    for a,b in ((at(0,0),at(101,0)),(at(0,0),at(0,98.5))):
        w=m.wall(P(a),P(b))
        w.box(w.length/2,F+.2,w.length,.24,.05,WHITE)
    for u,v in ((27.4,0),(27.4,27.4),(0,27.4)) if m.detail else ():
        m.box(*P(at(u,v)),F+.2,.8,.8,.12,WHITE,.37)
    for u,v in ((102,0),(0,99)):
        m.column(*P(at(u,v)),F,.2,21,"f0c846",6)
    if m.detail:
        # Dugout roofs beside each base line.
        for a,b in (((-9.5,-8),(-15.3,-24)),((33.5,17.5),(48.5,11.8))):
            w=m.wall(P(a),P(b))
            w.box(w.length/2,F,w.length,2.3,1.35,DARK,top="446055")
    for a,b in zip(FENCE,FENCE[1:]):
        w=m.wall(P(a),P(b))
        if not m.detail:
            face(m,w.pt(0,F-3),w.pt(w.length,F-3),w.pt(w.length,F+2.74),w.pt(0,F+2.74),WALL,INSIDE)
        else:
            w.box(w.length/2,F-3,w.length,.4,5.6,WALL)
            w.box(w.length/2,F+2.6,w.length,.45,.14,"e5bd45")
    for p in ((-5,-25),(20,-10),(45,-70),(75,-45),(60,-15)):
        m.light(*P(p),F+11,42,"dfe4c0")


def area(r):
    return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))


def outfield(m):
    # Right-field pavilion, a continuous wedge from the fence to the concourse.
    front=[(73,-91),(79,-85),(91,-73),(101,-59),(104.6,-51)]
    back=[(88,-106.5),(95,-100),(108,-89),(119,-74),(122,-62)]
    inner=[(92,-111),(100,-105),(113,-94),(125,-77),(129,-66)]
    outer=[(100,-122),(108,-116.5),(119.5,-105),(134,-85.5),(143.5,-69)]
    for j in range(4):
        rake(m,front[j],front[j+1],back[j],back[j+1],F+2.2,8.1,14)
        face(m,P(back[j],7.7),P(back[j+1],7.7),P(inner[j+1],7.7),P(inner[j],7.7),CONCRETE,SKY)
    m.quad(*[P(p,z) for p,z in ((front[0],F),(back[0],F),(back[0],8.1),(front[0],F+2.2))],CONCRETE)
    # The low brick range closes the ring from centre field to the terrace.
    ring=[(143.5,-69),(129,-66)]+inner[-2::-1]+[(83,-120),(56,-128.5),(56,-137),(82,-131.5)]+outer[:-1]
    ring=[P(p) for p in ring]
    ring=ring if area(ring)>0 else ring[::-1]
    m.prism(ring,-2,12.1,BRICK,"bfb9ad")
    for a,b in zip([(56,-137),(82,-131.5)]+outer,[(82,-131.5)]+outer):
        w=m.wall(P(a),P(b))
        w.panel(w.length/2,-1.6,w.length,6.4,"68757c",.07)
        w.panel(w.length/2,11.3,w.length,.8,CREAM,.07)
        if m.detail:
            for i in range(round(w.length/3)):
                w.panel(3*i+1.5,-1.6,.12,6.4,"566269",.1)
    # Centre-field seats, bullpen strip and concourse.
    a,b,c,d=(8,-108.5),(50,-108.5),(8,-122),(50,-122)
    rake(m,a,b,c,d,6.6,11.2,9,5)
    face(m,P(a,F-3),P(b,F-3),P(b,6.6),P(a,6.6),BRICK,INSIDE)
    ground=[P(p) for p in ((8,-99),(17,-102),(25,-103),(42,-104),(50,-103),(50,-108.5),(8,-108.5))]
    m.cap(ground if area(ground)>0 else ground[::-1],F,turf("558943"))
    deck=[P(p) for p in ((-34.6,-81),(-30,-86),(-27,-88.5),(-13,-95.5),(1,-103),(8,-108),(8,-122),(56,-122),
                        (56,-128.5),(5,-130),(-8,-126),(-24,-121),(-41,-106),(-46.3,-102))]
    m.prism(deck if area(deck)>0 else deck[::-1],-1,13.2,BRICK,"bdb7ab")
    m.prism([P(p) for p in ((28,-128),(56,-127),(56,-123),(28,-124))],17.3,17.8,STEEL,"8b9495")
    # Left-field rows below the flat restaurant roof.
    f=[(-25,-80),(-17.5,-84),(-11.4,-88),(2,-95.5),(8,-99.5)]
    r=[(-31,-87),(-21,-91),(-14,-95),(-.5,-102.5),(6,-106.5)]
    for j in range(4):
        rake(m,f[j],f[j+1],r[j],r[j+1],F+2.6,8.4,8,1)
        face(m,P(r[j],8.3),P(r[j+1],8.3),P(r[j+1],13.2),P(r[j],13.2),BRICK,INSIDE)
    house=[P(p) for p in ((-35.5,-100.5),(-21.5,-112.5),(-3.5,-114.5),(.5,-109.5),(-28,-89),(-35.5,-92))]
    m.prism(house,13.2,17.3,ROOM,cap=False)
    m.prism([(x+dx,y+dy) for (x,y),(dx,dy) in zip(house,((-1,0),(-.5,-1),(.6,-1),(1.2,.3),(.3,1.2),(-1,.8)))],
            17.3,18,STEEL,"d9dcda",bottom=True)
    # Dark batter's eye with a planted, rocky water feature at its foot.
    w=m.wall(P((74,-102)),P((50.5,-110)))
    w.box(w.length/2,F-3,w.length,1.4,14.4,"24392f")
    bed=[P(p) for p in ((50,-103),(58,-100),(66,-96),(73,-91),(74.5,-101),(50.5,-109))]
    m.cap(bed if area(bed)>0 else bed[::-1],F+1.6,"65794b")
    m.box(*P((63,-102)),F+1.7,9,2.6,.25,water("6fa9b8"),.33)
    for x,y,s in ((57,-104.5,2.4),(60.5,-104,3),(66,-102,2.8),(69.5,-99.5,2.1)):
        if m.detail:
            m.column(*P((x,y)),F+1.4,s*.75,s*.7,"a08f7b",6,upper=s*.45)
    for x,y in ((55,-103),(63.5,-98.6),(71,-97)):
        m.tree(*P((x,y)),F+1.6,7,"pine")
    m.box(*P((97,-109)),12,12.5,11,6.5,"8c6248",.79,"787f80")
    m.box(*P((95.3,-107.3)),18.5,8.5,2.2,6.2,DARK,.79)
    board(m,(80,-106.3),(46,-120.3),24.4,45,4.2)
    board(m,(128.8,-69.5),(115.6,-90.2),20.2,33.7,1.5)
    # Open blank crown on the main board. No sponsor lettering is reproduced.
    w=m.wall(P((80,-107.8)),P((46,-121.8)))
    w.box(w.length/2,47.1,w.length*.72,.35,.35,STEEL)
    for i in range(7):
        w.box(w.length*(.14+.12*i),45,.25,.25,2.2,STEEL)
    for i,(x,y) in enumerate(((-9,-118.5),(12.6,-126.3),(116,-89.8),(128.3,-70.5))):
        tower(m,x,y,-.35 if i<2 else 1.0,33.9 if i>1 else 13)


def board(m,a,b,z,t,deep):
    """Blank screen facing the plate, with its frame and legs."""
    w=m.wall(P(a),P(b))
    s=1 if w.sn*(-P(a)[0])-w.cs*(-P(a)[1])>0 else -1
    L=w.length
    w.box(L/2,z,L,deep,t-z,DARK,-s*deep/2)
    c=[w.pt(.7,z+.8,s*.08),w.pt(L-.7,z+.8,s*.08),w.pt(L-.7,t-.8,s*.08),w.pt(.7,t-.8,s*.08)]
    face(m,*c,display("3f6a86"),INSIDE)
    for i in range(4 if deep>2 else 0):
        w.box(L*(.14+.24*i),7,.9,.9,z-7,STEEL,-s*deep/2)
    if m.detail:
        for k in range(1,5):
            w.box(L/2,z+(t-z)*k/5,L,.2,.2,STEEL,-s*(deep+.1))


def tower(m,x,y,angle,low):
    """A four-legged steel lattice, 63 m above the field, with stacked lamps."""
    x,y=P((x,y))
    c,s=cos(angle),sin(angle)
    def at(u,v,z):
        return x+u*c-v*s,y+u*s+v*c,z
    top=62.2
    feet=[(-1.65,-1.2),(1.65,-1.2),(1.65,1.2),(-1.65,1.2)]
    for u,v in feet:
        a=at(u,v,0)
        m.box(a[0],a[1],7,.4,.4,top-7,STEEL,angle,top=False,bottom=False)
    levels=[13+(top-13)*i/11 for i in range(12)]
    for i,(z,t) in enumerate(zip(levels,levels[1:])):
        for j in range(4):
            a,b=feet[j],feet[(j+1)%4]
            if m.detail:
                m.wire(at(*a,z),at(*b,z),.12,STEEL)
                m.wire(at(*a,z),at(*b,t),.12,STEEL)
                m.wire(at(*b,z),at(*a,t),.12,STEEL)
            elif i%2==0 and j%2==0:
                m.wire(at(*a,z),at(*b,levels[min(11,i+2)]),.16,STEEL)
    # Lamps stop above the left-field deck and above the smaller scoreboard.
    for i in range(6):
        z=45.5+i*2.75
        if m.detail:
            m.box(x,y,z,3.6,2.5,.22,DARK,angle)
        px,py,_=at(0,1.05 if at(0,1,0)[0]*x+at(0,1,0)[1]*y<x*x+y*y else -1.05,0)
        for u in ((-1.1,0,1.1) if m.detail else (0,)):
            m.box(px+u*c,py+u*s,z+.55,.8 if m.detail else 2.8,.5,1.25,LAMP,angle)
    m.box(x,y,top,3.7,2.7,.35,STEEL,angle)
    m.column(x,y,top+.35,.22,.65,lit("f04b3a"),6)
    m.light(x,y,56,24,"fff3da",True)


def sign(m):
    """Unlettered carrier for the big rooftop name above the third-base gate."""
    w=m.wall(P((84,60.8)),P((46.5,79.6)))
    L=w.length
    for z in (46.6,50.7):
        w.box(L/2,z,L,.25,.25,STEEL)
    n=12 if m.detail else 6
    for i in range(n+1):
        if m.detail:
            w.box(L*i/n,45,.22,.3,5.9,STEEL)
        else:
            m.wire(w.pt(L*i/n,45),w.pt(L*i/n,50.9),.12,STEEL)
    w.box(L*.54,47.4,L*.8,.3,2.7,"dfe4e6",.25)
    w.box(L*.06,46.9,3.4,.4,5.2,"bcc6cb",.25)


def build(m):
    field(m)
    bowl(m)
    terrace(m)
    outfield(m)
    sign(m)
