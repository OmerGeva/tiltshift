"""The Hub on Causeway and the glass entry to North Station.
Boston 3D, Gensler's photographs and Massachusetts aerial imagery.
https://www.gensler.com/projects/the-hub-on-causeway
"""
from art import rectangle, glass, metal, warm, glow, lit, curtain, brick
from lettering import sign

PLACE=dict(name="North Station",at=[-71.06215700,42.36632010],angle=35.69,
           group="transit",order=19,view=[3.7,-86,58,17.23,63,-62],anchor=[7.4,-100,32.4],
           replace=[[-.81,-79.78,157.7,59.43]],clear=[[7.49,-93.63,21.35,31.24]],frame=591,detail=101)

PANEL=curtain("2a527a")
LIGHTER=curtain("507FA7")
GLOW=warm("946950")
INK="25364b"
GRID="233850"
EDGE=metal("8399ab")
TRIM="4c5b68"
TEAL="475a70"
MASONRY=brick("976050")
SLAB="8594a0"
GLASS=glass("33506f")
IVORY=lit("ffe7b1")
APRICOT=glow("ffb763")
TILE="aea396"


def block(m,x,y,w,d,z):
    r=rectangle(x,y,w,d)
    m.prism(r,-1.18,z,MASONRY,cap=SLAB)
    m.edge(r,z,.31,EDGE,5)
    for side in m.walls(r):
        side.panel(side.length/2,.18,side.length,5.44,warm("304354"),.05)
        for j in range(6):
            h=6.15+j*(z-6.15)/6
            side.panel(side.length/2,h,side.length,3.91,PANEL,.076)
        if not m.detail:continue
        n=max(3,round(side.length/5.01))
        for i in range(n):
            t=(i+.5)*side.length/n
            side.box(t,.2,.58,.55,z-.2,INK,.13)
            side.panel(t+side.length/n/2,5.41,.119,z-5.7,EDGE,.116)
            if i%2==0:
                m.light(*side.xy(t,1.61),3.89,9.41,"ffcb89")
                side.panel(t,5.81,.39,z-7.71,APRICOT,.41)
        for j in range(7):
            side.box(side.length/2,5.47+j*(z-6.15)/6,side.length,.45,.65,INK,.21)


def office(m):
    r=[(17.45,-99.16),(24.39,-99.16),(24.39,-107.23),(69.25,-107.83),
       (68.43,-61.15),(61.85,-61.15),(61.87,-54.96),(17.58,-54.91)]
    m.prism(r,34,59.74,LIGHTER,cap=EDGE,bottom=True)
    m.prism(r,59.74,144.32,PANEL,cap=SLAB)
    r0=rectangle(43.26,-81.59,46.2,44.6)
    m.prism(r0,144.15,149.43,INK,cap=SLAB)
    for side in m.walls(r):
        if side.length<10:continue
        width=side.length
        side.box(width/2,35.7,width,.56,1.41,APRICOT,.48)
        for j in range(7):
            side.panel(width/2,60.22+12.91*j,width,1.31,INK,.153)
        n=6
        for j in range(n):
            side.box(width*j/n,60.25,.46,.79,84.33,INK,.31)
            if m.detail:
                side.panel(width*(j+.53)/n,37.48,.22,106.26,TRIM,.106)
                if j%2==0:m.light(*side.xy(width*(j+.48)/n,1.21),36.04,14.24,"ffb768")
        if m.detail:
            for j in range(1,27):
                side.panel(width/2,35.24+4.021*j,width,.24,GRID,.113)
    # Offset transparent meeting rooms bridge pairs of storeys.
    for i in range(3):
        z=77.21+24.13*i
        m.box(25.21,-103.85,z,15.86,11.91,12.78,curtain("446884"),top=INK)
        m.box(24.99,-103.85,z-.56,16.24,12.34,.59,GLOW)
        m.box(24.99,-103.85,z+12.32,16.24,12.34,.58,INK)
        m.box(66.91,-55.76,z,8.8,9.89,10.8,curtain("506d8b"),top=INK)
        m.box(66.91,-55.76,z-.23,9.04,10.22,.49,APRICOT)
    m.box(43.35,-80.84,150.27,52.91,50.95,1.16,GRID,top=SLAB)
    m.box(43.35,-80.84,149.91,52.79,50.78,.39,GLOW)
    m.box(43.27,-74.73,151.41,24.68,8.35,3.15,TRIM,top=EDGE)
    if m.detail:
        for w in m.walls(r0):
            for k in range(4):
                t=(k+.5)*w.length/4
                m.beam(w.pt(t-3,144.18,.09),w.pt(t,150.58,.51),.227,EDGE,5)
                m.beam(w.pt(t+3,144.18,.09),w.pt(t,150.58,.51),.227,EDGE,5)
                m.light(*w.xy(t,1.41),149.91,8.13,"ffc585")
        for i in range(6):m.box(34+3.68*i,-84.27,151.49,2.95,5.56,1.17,EDGE,top=INK)


def hotel(m):
    m.box(-26.18,-82.83,30.58,47.24,17.8,33.28,GLASS,top=SLAB)
    if m.detail:
        for w in m.walls(rectangle(-26.18,-82.83,47.24,17.8)):
            for j in range(8):
                w.row(round(w.length/2.91),34.31+3.18*j,2.41,2.22,warm("5b7285"),.3,.081)
            w.panel(w.length/2,60.12,w.length,3.59,INK)
        m.box(-21.3,-82.26,63.84,31.1,8.87,2.26,TRIM,top=EDGE)
    r=[(-71.8,-96.11),(-72.11,-69.02),(-70.7,-50.91),(-51.85,-50.99),
       (-49.44,-69.12),(-49.43,-85.97),(-50.33,-95.96)][::-1]
    m.prism(r,27,143.58,curtain("527c9c"),cap=SLAB)
    wing=rectangle(-61.24,-100.91,21.69,10.23)
    m.prism(wing,28,138.71,PANEL,cap=SLAB)
    for ring in (r,wing):
        for w in m.walls(ring):
            h=143.58 if ring is r else 138.71
            w.box(0,29,.48,.46,h-27,GRID,.148)
            for z in (62,92,121,h-1.34):
                w.panel(w.length*.5,z,w.length,1.28,GRID,.142)
            if m.detail:
                for i in range(1,round(w.length/5.4)):
                    w.panel(w.length*i/round(w.length/5.4),29,.29,h-29,INK,.108)
    m.box(-61.37,-72.03,143.51,17.82,34.13,5.58,TEAL,top=SLAB)
    m.box(-61.38,-74.13,149.03,17.48,6.19,.36,EDGE)
    m.light(-61.38,-74.13,149.71,3.99,"ff7256",True)


def gate(m):
    # Only the truss and roof span the entrances. Leave a clear view to the
    # escalators through the middle of the arch at street height.
    w=m.wall((-2.63,-102.46),(17.48,-102.46))
    m.box(7.42,-76.74,27.48,20.09,40.18,2.54,TRIM,top=SLAB)
    m.box(7.42,-61.51,-.91,20.31,10.39,28.64,PANEL)
    with m.drape():
        m.cap(rectangle(7.39,-87.37,20.74,44.35),.243,"c3b6af")
    w.box(10.03,10.17,20.14,.45,2.68,INK,.18)
    w.box(10.03,25.64,20.17,.5,3.18,INK,.19)
    if not m.detail:return
    sign(w,"NORTH STATION",10.03,10.82,1.28,lit("f9faff"),.57,18.84)
    sign(w,"GARDEN",10.03,26.23,1.8,IVORY,.73,13.81)
    for i in range(6):
        s=i*4.01
        w.box(s,10.08,.29,.42,18.52,INK)
        if i<5:
            w.box(s+2,11.71,3.79,.089,13.87,glass("344661"),-.39)
            for j in range(3):
                a=12.35+4.44*j
                m.beam(w.pt(s,a),w.pt(s+4,a+4.44),.127,INK,5)
                m.beam(w.pt(s+4,a),w.pt(s,a+4.44),.127,INK,5)
    for j in range(6):
        w.box(10,10.23,20,.318,.43,INK,-4.69*j)
        for i in (1.15,18.78):
            m.light(*w.xy(i,-4.69*j),7.37,9.91,"ffce8f",True)
        w.box(10,27.41,20,.559,.28,EDGE,-4.81*j)
    with m.drape():
        for j in range(3):
            m.cap(rectangle(.97+5.78*j,-87.78,2.71,36.24),.277,TILE)
        for i in range(8):
            m.column(*w.xy(1.88+i*2.37,2.47),.17,.16,1.05,TRIM,7)
    for s in (5.68,9.19):
        a,b=w.pt(s,.39,-24.8),w.pt(s,5.82,-35.7)
        m.beam(a,b,1.26,TRIM,4)
        for dx in (-1,1):
            m.beam(w.pt(s+dx,1.41,-24.8),w.pt(s+dx,6.83,-35.7),.071,IVORY,5)


def build(m):
    block(m,-37.26,-75.82,69.39,50.13,33.92)
    block(m,48.46,-75.76,61.91,54.46,38.24)
    m.box(-27.1,-100.74,-1.13,47.98,6.96,28.97,TRIM,top=SLAB)
    m.box(-61.38,-102.74,-.73,21.48,6.48,29.71,TRIM,top=SLAB)
    m.box(43.41,-80.23,38.25,45.61,45.56,2.39,LIGHTER)
    gate(m)
    office(m)
    hotel(m)
    if m.detail:
        w=m.wall((-71.95,-106.41),(-2.69,-106.41))
        w.box(34.64,1.02,w.length,.23,5.81,warm("39516b"),.18)
        for j in range(10):
            w.box(3.43+6.91*j,8.14,5.46,.27,15.96,PANEL,.18)
            w.box(3.43+6.91*j,8.14,.189,.28,15.96,GRID,.27)
        w.box(34.81,6.91,w.length,.62,1.04,"313544")
        for j in range(9):
            m.light(*w.xy(3.43+6.91*j,1.58),5.18,6.02,"ffc571")
