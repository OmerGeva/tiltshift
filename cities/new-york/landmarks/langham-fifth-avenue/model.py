"""400 Fifth Avenue. Local east faces the avenue, south faces W 36th."""
from art import ashlar, glass, metal, window, lit, floodlit

PLACE = dict(name="The Langham, New York, Fifth Avenue",
             at=[-73.9838129, 40.750098], angle=-28.65, group="tower",
             view=[0, 2, 104, 17.20, 56, -15], detail=90,
             replace=[[-.85, 1.36, 14, 15]])

STONE = ashlar("dfcdb5")
RIB = "f2e4ce"
FRAME = metal("857e73")
DARK = glass("354651")
PANE = glass("7495a7")
DECK = "8e8982"


def occupied(side, bay, floor):
    seed = floor*347 + bay*71 + side*971
    return (seed*seed + 37*floor*bay + side*41) % 103 < 19


def podium(m):
    plan = [(-20,-19.2), (12.4,-19.2), (14.6,-18.7), (16.6,-17.4),
            (17.9,-15.4), (18.4,-13.1), (18.4,22), (-18.6,22),
            (-18.6,11.4), (-20,11.4)]
    m.prism(plan, 0, 37, STONE, DECK)
    for side, w in enumerate(m.walls(plan)):
        n = [9,1,1,1,1,10,10,3,0,8][side]
        if not n:
            continue
        step = w.length/n
        for i in range(n):
            s = (i+.5)*step
            width = step*.72
            w.panel(s, .18, width, 8.9, DARK, .09)
            w.panel(s, 10, width, 23.7, DARK, .09)
            w.panel(s, 34.1, width, 2.55, DARK, .09)
            for f in range(8):
                paint = window("96aab1") if occupied(side,i,f) else PANE
                if m.detail or paint != PANE:
                    w.panel(s, 10.16+f*2.95, width, 2.56, paint, .19)
            if m.detail:
                w.box(s, 4.9, width, .38, .28, FRAME, .22)
                w.panel(s, .22, .11, 8.8, FRAME, .21)
                w.panel(s, 10, .09, 23.7, FRAME, .24)
                w.box(i*step, 9.8, step*.24, .52, 24.2, STONE, .17)
        if side == 5:
            door = step*4.5
            w.box(door, 4.72, 4.15, 3.7, .32, FRAME, 1.85)
            w.box(door, 4.64, 3.85, 3.4, .08, lit("ffd293"), 1.88)
            w.panel(door, .15, 2.35, 3.65, RIB, .25)
            w.panel(door, .15, 1.86, 3.34, DARK, .33)
            if m.detail:
                for i in range(7):
                    w.box(door+(i-3)*.52, 4.59, .13, 3.42, .05, FRAME, 1.88)
                for sign in (-1,1):
                    m.light(*w.xy(door+sign*1.65,1.6), 4.35, 4, "ffcf91", True)


def shaft(m, w, side, n, base, top, floors, start):
    step = w.length/n
    pitch = (top-base)/floors
    for j in range(n):
        s = j*step
        width = .83 if start == 11 and j == 0 else .68
        w.box(s, base, width, .85, top-base, STONE, .24, top=False)
        if m.detail:
            w.panel(s, base, .32, top-base, RIB, .72)
        a, b = s+.32, s+step-.32
        for k in range(floors):
            z = base+k*pitch
            bright = occupied(side,j,k+start)
            if not m.detail:
                if bright:
                    w.panel((a+b)/2, z+.2, b-a, pitch-.48, window("87a4b3"), .18)
                continue
            # Two planes meet at a projecting waist on each storey.
            for h, d, H, D, tint in [(.15,.06,.62,.54,"506e82"),
                                       (.62,.54,.93,.06,"9bb7c3")]:
                m.quad(w.pt(a,z+h*pitch,d), w.pt(b,z+h*pitch,d),
                       w.pt(b,z+H*pitch,D), w.pt(a,z+H*pitch,D),
                       window(tint) if bright else glass(tint))
        if m.detail:
            w.panel(s+step/2, base, .085, top-base, metal("c6c6bc"), .59)


def build(m):
    podium(m)
    ring = [(-10.8,-14.5),(11.7,-14.5),(11.7,21.1),(-10.8,21.1)]
    m.prism(ring, 37, 180.4, DARK if m.detail else PANE, False)
    m.prism(ring, 180.4, 182.5, FRAME, DECK)
    for side, w in enumerate(m.walls(ring)):
        n = (6,10,6,10)[side]
        shaft(m,w,side,n,37,82,14,11)
        shaft(m,w,side,n,85.4,180.4,32,26)
        w.box(w.length/2,82,w.length+.6,.69,3.4,FRAME,.22)
        for j in range(n):
            s = (j+.5)*w.length/n
            w.panel(s,82.36,w.length/n-.63,2.64,DARK,.61)
            if m.detail:
                for z in (82.8,83.4,84,84.6):
                    w.panel(s,z,w.length/n-.63,.1,FRAME,.66)
    # Recessed mechanical wells inside a flared parapet.
    m.box(.55,-4.6,182.5,19.3,15.9,4.4,FRAME,bottom=False)
    m.box(-5.2,12,182.5,10.7,16.8,9.8,DECK,bottom=False)
    m.box(.75,-.85,186.9,8,8.4,5.4,DECK,bottom=False)
    for side,w in enumerate(m.walls(ring)):
        n = (6,10,6,10)[side]
        step = w.length/n
        for j in range(n):
            a,b = j*step,(j+1)*step
            for x,y,tint in [(a,a+.64,floodlit("ebdcc0")),(a+.64,b,metal("738b98"))]:
                m.quad(w.pt(x,182.5), w.pt(y,182.5),
                       w.pt(y,193,1.15), w.pt(x,193,1.15),tint)
            w.panel(a+.32,180.4,.64,2.1,RIB,.12)
            if m.detail:
                m.quad(w.pt(a+.86,182.5,.06),w.pt(b-.22,182.5,.06),
                       w.pt(b-.22,192.55,1.21),w.pt(a+.86,192.55,1.21),PANE)
        corner = w.pt(0,182.5)
        mid = w.pt(-1.15,193,1.15)
        m.tri(corner,w.pt(0,193,1.15),mid,RIB)
        m.tri(corner,mid,w.pt(-1.15,193),RIB)
        w.box(w.length/2,192.55,w.length+2.36,1.9,.45,RIB,.36)
        w.panel(w.length/2,192.56,w.length+2.36,.13,lit("ffdb96"),1.37)
