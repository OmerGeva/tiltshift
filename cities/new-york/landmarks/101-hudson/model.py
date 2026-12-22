"""101 Hudson Street. Stepped stone piers and a bronze window grid."""
from art import glass, metal, washed, warm, rectangle, pavers

PLACE = dict(name="101 Hudson Street", at=[-74.03489576,40.716136], angle=-11.15,
             group="tower", order=15, anchor=[-7.5,0,175],
             view=[-7,0,89,16.96,62,-144], detail=99,
             replace=[[-3,-6,105.5,64.1]],clear=[[-6,-8,94,50]])

BLUE = glass("4d6e86")
BRONZE = glass("374952")
WARM = warm("566d80")
RIB = metal("afa795")
STONE = "dbd2c3"
SILL = "c9bdac"
IVORY = "e6dfcf"
ZINC = metal("756e69")
ROOF = pavers("b3b2ad")


def grid(m, ring, z, top, floors, crown=False):
    m.prism(ring,z,top,BLUE,cap=ROOF)
    for side,w in enumerate(m.walls(ring)):
        n = max(1,round(w.length/4.23))
        dx = w.length/n
        dz = (top-z)/floors
        spine = w.length>33
        for i in range(n+1):
            wide = spine and abs(i-n/2)<2.8
            color = IVORY if wide else STONE
            thick = 1.01 if wide else .81
            if m.detail or wide:
                w.box(i*dx,z,thick,.63,top-z,color,.2)
            else:
                w.panel(i*dx,z,thick,top-z,color,.327)
            if i==n:
                continue
            s = dx*(i+.5)
            if wide:
                w.panel(s,z,dx-.35,top-z,BRONZE,.035)
            if m.detail:
                w.panel(s,z,.102,top-z,RIB,.162)
            for j in range(floors):
                if (i*23+j*13+side*37+round(z)*7+i*j*3)%43<9:
                    w.panel(s,z+dz*j+.9,dx-.72,dz-1.07,WARM,.11)
        for j in range(floors):
            floor = z+dz*j
            w.panel(w.length/2,floor,w.length,.88,SILL,.19)
            if m.detail:
                w.panel(w.length/2,floor+.76,w.length,.14,IVORY,.25)
        w.box(w.length/2,top-.38,w.length+.5,.53,.38,STONE,.096)
        if crown:
            # Small projecting corbels remain readable on the far silhouette.
            for j in range(n):
                s = (j+.5)*dx
                w.box(s,top-1.72,.79,.85,2.03,IVORY,.34)
                if m.detail:
                    w.panel(s,top-.83,.48,.59,washed("eac08c"),.8)


def shoulders(width, depth, cut):
    # Right-angled returns follow the four measured corner setbacks.
    a,b = width/2,depth/2
    corner = [(a-cut,-b),(a-cut,-b+.5*cut),(a,-b+.5*cut)]
    east = corner + [(x,-y) for x,y in reversed(corner)]
    west = [(-x,y) for x,y in reversed(east)]
    return [(x-7.46,y) for x,y in east+west]


def build(m):
    # The podium turns back on the plaza side, leaving the northeast open.
    base = [(-53.9,-33.1),(-47,-33.1),(-47,-36.3),(29,-35.1),
            (29,-32.1),(48.4,-32.1),(48.4,-9.1),(30.37,-9.1),
            (30.37,22.19),(-24.9,22.19),(-24.9,24.06),(-53.9,24.06)]
    m.prism(base,-1,14.64,BRONZE,cap=False)
    for w in m.walls(base):
        n = max(1,round(w.length/4.16))
        for i in range(n):
            s = (i+.5)*w.length/n
            w.box(i*w.length/n,-.43,.91,1.36,15.07,STONE,.21)
            w.panel(s,.42,.76*w.length/n,6.9,WARM,.067)
            if m.detail:
                w.panel(s,.4,.16,14.22,RIB,.122)
                for z in (4.52,7.37,10.23):
                    w.panel(s,z,w.length/n-.8,.186,ZINC,.19)
    grid(m,base,14.64,48.22,8)
    grid(m,[(-49.63,-31.06),(-21,-31.06),(-21,-28.7),(10,-28.7),
            (10,-31.06),(29.94,-31.06),(29.94,22.02),(-26.2,22.02),
            (-26.2,23.19),(-49.63,23.19)],48.22,52.7,1)
    m.box(34.47,-22.73,48.22,11.76,13.2,5.48,ZINC,top="b7b6b2",bottom=False)
    # Express the separate southern projection above York Street.
    grid(m,rectangle(-5.5,-32.09,29.3,6.66),48.22,58.19,2)
    grid(m,rectangle(-6.42,-24.18,45.4,5.64),52.7,66.69,3)
    grid(m,shoulders(74.46,43.34,4.22),52.7,134.21,20)
    grid(m,shoulders(74.26,43.16,9.15),134.21,142.61,2)
    grid(m,shoulders(72.5,42.95,12.83),142.61,151.03,2)
    grid(m,shoulders(68.82,37.31,13.37),151.03,159.57,2)
    grid(m,shoulders(55.35,23.82,6.81),159.57,167.18,2,True)
    # Low mechanical screens and glints on the main roof.
    for x in (-23.37,-6.32,10.22):
        m.box(x,.45,167.18,9.15,6.98,1.29,ZINC,top="b6b1a6",bottom=False)
        if m.detail:
            for i in range(5):
                m.box(x,-2+i*1.1,168.47,8.43,.46,.097,"6b7780")
        m.column(x,.48,168.47,.172,.5,washed("ff7263"),6)
    if m.detail:
        m.box(32.2,3.28,6.13,4.11,12.18,.55,RIB,top="c6baad")
        for i in range(4):
            m.column(33.81,-2.28+i*3.68,-.4,.18,6.58,RIB,7)
        for i in range(6):
            m.tree(43.05,-3.4+i*4.24,0,5.36+i%3*.32,"oak")
    for x,y in ((34,4),(32,16),(4,24),(-24,26),(-55,-12),(8,-37)):
        m.light(x,y,5.61,10.78,"ffcd91")
