"""Moody Center · Austin, Texas.

Levels are metres above the map's ground at the centre of the arena. The
hill climbs from about -4.5 at the west plaza to +7 on the east side, so
one level terrace meets the slope and the glass above it runs all round.
"""
from math import hypot
from art import along, edges, glass, metal, mirror, pavers, washed, window

# The surveyed outline without its uncovered west terrace.
ROOF=[(-73.8,52.3),(-76.5,50.8),(-78.6,48.5),(-79.8,45.3),(-79.5,40.6),
      (-77,21.2),(-74.5,1.9),(-71.8,-18.5),(-69.2,-39),(-67.8,-45.4),
      (-65.7,-48.8),(-62.2,-50.5),(-38,-55.8),(-14,-61.1),(10.4,-66.4),
      (18.6,-67.1),(25.6,-66.9),(42.3,-61.5),(59,-55.4),(75.7,-49.4),
      (78.3,-47),(79.9,-41.8),(76.6,-15.8),(73.4,10.3),(70.1,36.3),
      (68,46),(65.4,49.1),(61.6,50.6),(39.2,55.4),(16.9,60.3),(-5.5,65.1),
      (-16.6,67.5),(-22.1,68.1),(-28.9,66.6),(-45.2,61.5),(-59.5,56.9)]

PLACE = {'name': 'Moody Center',
 'at': [-97.73063194, 30.28098318],
 'angle': -32.43,
 'group': 'attraction',
 'order': 21,
 'view': [-20, 2, 6, 18.2, 66, 106],
 'detail': 67,
 'replace': [[-0.79, 0.07, 3, 3]],
 'anchor': [0, 0, 26],
 'clear': [ROOF[::3], [(-67,50),(-81,-21),(-70,-33),(-60,0)]]}

GRADE, SCREEN, DECK, SOFFIT, EDGE, TOP = -9, 5.2, 10.2, 20.3, 21.6, 23.88


def soften(points, n=5):
    """Round every corner. Each point is x, y and a cut along both edges."""
    ring=[]
    for i,(x,y,cut) in enumerate(points):
        a,b=[along((x,y),q[:2],cut/hypot(q[0]-x,q[1]-y))
             for q in (points[i-1],points[(i+1)%len(points)])]
        if cut<.1:
            ring.append((x,y))
            continue
        for j in range(n+1):
            t=j/n
            ring.append(along(along(a,(x,y),t),along((x,y),b,t),t))
    return ring


def stations(ring, step):
    """Even positions around a loop, with the wall that owns each one."""
    lengths=[hypot(c-a,d-b) for (a,b),(c,d) in edges(ring)]
    n=round(sum(lengths)/step)
    gap,i,start=sum(lengths)/n,0,0
    for k in range(n):
        s=(k+.5)*gap
        while s>start+lengths[i]:
            start+=lengths[i]
            i+=1
        yield i,s-start


def screen_foot(x, y):
    """Fins drop low at the northwest corner and rise with the hillside."""
    if x<-58 and y<27:
        return SCREEN
    if y>20:
        return .9+5.9*min(1,max(0,(x+24)/39))
    return SCREEN+1.6*min(1,max(0,(x+20)/70))


def build(m):
    bronze=metal("77675a")
    panel=metal("4b4643")
    dark=metal("37393c")
    frame=metal("3f464a")
    wood=washed("b06a37")
    pane=mirror("587f91")

    plan=soften([(-67,50,10),(-80.5,-21.5,3),(-66,-48.6,9),(18,-65.8,13),
                 (76,-46,14),(66,45,15),(-18,62,14)])
    hall=soften([(-59,45,21),(-69,-14,17),(-58,-43.5,14),(16,-61.5,22),
                 (72,-41.5,20),(62,40.5,20),(-16,57.5,22)],6)

    # Lower walls. The west side steps back behind a row of slim columns.
    low=plan[:6]+[(-70.9,29),(-62.6,30.6),(-70.2,-12),(-66.4,-31)]+plan[12:]
    m.sides(low,GRADE,low,SCREEN,panel)
    m.prism(soften([(-61,-20,.05),(-77.6,-17,3),(-78,-22,2),(-67,-35,3)],4),
            GRADE,.1,panel,"6d6a67")
    for side,(a,b) in enumerate(((low[7],low[8]),(low[8],low[9]))):
        w=m.wall(a,b)
        n=round(w.length/4.35)
        bay=w.length/n
        for j in range(n):
            for k,(z,h) in enumerate(((-6,4.7),(-1.15,2.95),(1.95,3.1))):
                on=(3*j+2*k+side)%5 in (0,2)
                w.panel((j+.5)*bay,z,bay-.16,h,
                        window("5d7a86") if on else glass("4f7482"),.06)
            if m.detail:
                w.panel(j*bay+.08,-6,.16,11.2,frame,.14)
                w.panel((j+.5)*bay,-6,.1,4.7,frame,.12)
                if 2<=j<n-1 and not side:
                    w.box((j+.5)*bay,-2,bay-.3,.7,.24,dark,.4)
    # The corner shop has glass below the long fins.
    for i in range(3,6):
        w=m.wall(low[i],low[i+1])
        w.panel(w.length/2,-6,w.length-.12,6.4,
                window("647f88") if i==4 else glass("4f7482"),.07)

    # The bronze screen forms the parapet of a continuous paved terrace.
    m.sides(plan,SCREEN,plan,DECK+.35,panel if m.detail else metal("5c5149"))
    m.cap(plan,SCREEN,"ddd5c6")
    m.cap(plan,DECK,pavers("cdc4b5"))
    walls=m.walls(plan)
    for i,s in stations(plan,1.12 if m.detail else 4.48):
        w=walls[i]
        x,y=w.xy(s)
        foot,h=screen_foot(x,y),DECK+.95
        half,out=(.15,.52) if m.detail else (.42,.3)
        a,b,c,d=[w.xy(*p) for p in ((s-half,0),(s-half,out),(s+half,out),(s+half,0))]
        for u,v in ((a,b),(b,c),(c,d)) if m.detail else ((b,c),):
            m.quad((*u,foot),(*v,foot),(*v,h),(*u,h),bronze)
    west=m.wall((-70.9,29),(-79.9,-18.6))
    for j in range(6):
        x,y=west.xy(3.2+j*8.35,-.8)
        m.column(x,y,GRADE,.33,SCREEN-GRADE,bronze,8 if m.detail else 5,cap=False)
    west.box(36.8,5.5,8.7,.42,4.7,metal("8d7a62"),.82)

    # Two-storey curtain wall around the concourse. Occupied bays agree at
    # both levels of detail and stay separate rooms at night.
    m.sides(hall,DECK,hall,SOFFIT,pane)
    walls=m.walls(hall)
    for k,(i,s) in enumerate(stations(hall,4.5)):
        w=walls[i]
        half=min(1.95,s-.03,w.length-s-.03)
        for tier,(z,h) in enumerate(((DECK+.35,4.05),(15.25,4.6))):
            if (5*k+3*tier+k//7)%8<3 and half>.7:
                w.panel(s,z,half*2,h,window("83a9bc"),.05)
    for w in walls:
        w.panel(w.length/2,14.65,w.length,.42,frame,.12)
    if m.detail:
        for i,s in stations(hall,2.25):
            walls[i].panel(s,DECK,.13,SOFFIT-DECK,frame,.1)
        # Glazed terrace vestibules.
        for y in (14,-7):
            x=-66.2-.17*(14-y)
            m.box(x+1.4,y,DECK,3.6,6.4,2.95,mirror("7fa0ab"),.17,top=False,bottom=False)
            m.box(x+1.3,y,DECK+2.95,4,6.8,.3,bronze,.17)
            for dy in (-3.2,-1.07,1.07,3.2):
                m.box(x-.42-.17*dy,y+dy,DECK,.16,.16,2.95,frame,.17,top=False)

    # A thin, level canopy with long cantilevers at the rounded corners.
    m.cap(ROOF,SOFFIT,wood,[hall[::-1]])
    m.sides(ROOF,SOFFIT,ROOF,EDGE,dark)
    crest=[]
    for x,y in ROOF:
        c,s=x/hypot(x,y),y/hypot(x,y)
        r=(abs(c/63)**2.6+abs(s/51)**2.6)**(-1/2.6)
        crest.append((r*c,r*s))
    # Pale membrane falls from the white centre to the bronze edge. The
    # overhead photo shows no exposed plant, ribs or skylights.
    m.sides(ROOF,EDGE,crest,TOP,"aeb2b0")
    m.cap(crest,TOP,"d9d9d3")
    if m.detail:
        for i,s in stations(ROOF,7.6):
            w=m.wall(ROOF[i],ROOF[(i+1)%len(ROOF)])
            p=w.xy(s)
            q=min(hall,key=lambda h:hypot(h[0]-p[0],h[1]-p[1]))
            m.wire((*p,SOFFIT-.05),(*q,SOFFIT-.05),.05,"6d4022")
    for y in (17,3,-10):
        m.light(-75-.18*(17-y),y,-3.4,6.5,"ffc27c")
