"""The Envoy Hotel, 70 Sleeper Street, Fort Point Channel.

Local X follows Sleeper Street towards the harbor. Positive Y faces the channel.
The plan, terrace, roof and equipment heights are from the 2022 city model.
Curtain wall rhythm, ground floor and bar are original, judged by eye.
"""
from art import glass, clear_glass, lit, warm

PLACE=dict(name="The Envoy Hotel",at=[-71.0483491,42.353644],angle=59.8,
           group="building",order=60,view=[0,0,11,18.6,61,72],detail=70,
           replace=[[0,0,60,21]])

# Survey: 61.7 x 22.7 m block, terrace at 22.23, canopy at 25.38.
WEST,EAST,NORTH,SOUTH=11.36,-11.36,30.87,-30.91
DECK,TOP,SOFFIT=22.23,25.38,24.62
BASE=5.3
FLOOR=(DECK-BASE)/5
PEN=22.42                     # north edge of the canopy and the metal wall

SLATE="4a5b67"
SEAM="3b4b57"
DARK="36434c"
SILVER="a3b0b5"
PANE=glass("5b8b9e")
SPANDREL=glass("3c687c")
DRAPE=glass("91b2b9")
SHOP=glass("48685f")
ROOM=warm("879a93")
LOBBY=warm("82856a")
DOOR=glass("607a76")
WOOD="a5663b"
ROOF="cdd0ce"
PAVING="8b9290"
UNIT="a9b0b0"


def occupied(face,floor,bay):
    """A sparse, fixed choice of rooms, the same at both distances."""
    return (face*37+floor*floor*11+floor*23+bay*bay*7+bay*31)%17 in (3,11)


def curtain_wall(m,a,b,bays,face):
    """Room-wide bays. The narrow opening sash swaps sides on each floor."""
    w=m.wall(a,b)
    w.panel(w.length/2,BASE,w.length,DECK-BASE,PANE,0)
    step=w.length/bays
    for f in range(5):
        z=BASE+f*FLOOR
        for i in range(bays):
            flip=(f+i//3)%2
            def at(t):
                return (i+(1-t if flip else t))*step
            blind=.25*step
            w.panel(at(.125),z,blind,FLOOR,SPANDREL,.035)
            if occupied(face,f,i):
                w.panel(at(.73),z+.12,step*.48,FLOOR-.62,ROOM,.04)
            elif (i*5+f*3+face)%4 or not m.detail:
                w.panel(at(.76),z+.12,step*.42,FLOOR-.62,DRAPE,.04)
            if m.detail:
                for t in (.25,.45):
                    w.panel(at(t),z,.07,FLOOR,SILVER,.075)
                for h in (.72,FLOOR-.55):
                    w.panel(at(.35),z+h,step*.2,.07,SILVER,.075)
                w.panel(at(.725),z+FLOOR-.5,step*.55,.045,SPANDREL,.075)
    if m.detail:
        for i in range(bays+1):
            w.box(min(max(i*step,.06),w.length-.06),BASE,.12,.16,DECK-BASE,SILVER,.07)
        for f in range(1,5):
            w.box(w.length/2,BASE+f*FLOOR-.08,w.length,.2,.16,SILVER,.08)
    else:
        for i in range(bays+1):
            w.panel(min(max(i*step,.08),w.length-.08),BASE,.12,DECK-BASE,SILVER,.09)
        for f in range(1,5):
            w.panel(w.length/2,BASE+f*FLOOR-.07,w.length,.14,SILVER,.1)


def street_wall(m):
    """The dark metal plane on Sleeper Street, taller than the glass box."""
    m.box((SOUTH+PEN)/2,-11.14,BASE-.5,PEN-SOUTH,.44,TOP-BASE+.5,SLATE)
    m.box((SOUTH+8)/2,-11.14,-1.2,8-SOUTH,.44,BASE+.7,SLATE,top=False)
    w=m.wall((SOUTH,EAST),(PEN,EAST))
    if m.detail:
        z=.7
        while z<TOP-.3:
            low=z<BASE-.5
            span=8-SOUTH if low else w.length
            w.panel(span/2,z,span,.05,SEAM,.03)
            z+=FLOOR/4
    for f in range(5):
        z=BASE+f*FLOOR+.86
        for i in range(12):
            s=6.6+i*3.86+(.55 if f%2 else 0)
            hot=occupied(5,f,i)
            w.panel(s,z,2.0,1.8,DARK,.05)
            w.panel(s+.12,z+.06,1.68,1.62,ROOM if hot else PANE,.085)
            if m.detail:
                w.panel(s-.3,z+.06,.07,1.62,DARK,.12)
    # Service doors and the timber entrance, all at the pavement.
    for s in (13.5,20.5):
        w.panel(s,0,3.6,3.5,WOOD,.05)
        if m.detail:
            w.panel(s,0,.07,3.5,SEAM,.085)
    # A blank blade sign on the bridge corner.
    m.box(SOUTH-.36,-10.55,12.1,.72,.3,7.2,DARK)


def storefront(m,a,b,bays,lights,z=0,h=4.75):
    w=m.wall(a,b)
    w.panel(w.length/2,z-1.2,w.length,h+1.2-z,SHOP,0)
    step=w.length/bays
    for i in range(bays):
        if i%lights==1:
            w.panel((i+.5)*step,z+.5,step*.84,2.5,LOBBY,.04)
        if m.detail:
            w.box(i*step+.05,z,.08,.12,h-z,SILVER,.06)
    for q in (.38,3.12,3.98):
        w.panel(w.length/2,z+q,w.length,.09,SILVER,.11)
    w.panel(w.length/2,z-1.2,w.length,1.55,DARK,.07)


def ground(m):
    # Lobby at each end, set back below the rooms. The northwest corner is open.
    storefront(m,(8,-10.4),(28.4,-10.4),12,3)
    storefront(m,(28.4,-10.4),(28.4,3.2),8,2)
    storefront(m,(28.4,3.2),(19.2,3.2),5,3)
    storefront(m,(19.2,3.2),(19.2,8.5),3,2)
    storefront(m,(19.2,8.5),(-28.7,8.5),24,3)
    storefront(m,(-28.7,8.5),(-28.7,-10.92),10,3)
    street=m.wall((8,-10.4),(28.4,-10.4))
    street.box(3.4,-1.2,6.8,.24,5.95,WOOD,.12)
    channel=m.wall((19.2,8.5),(-28.7,8.5))
    channel.box(30.5,-1.2,3.2,.24,5.95,WOOD,.12)
    if m.detail:
        for z in range(1,8):
            street.panel(3.4,z*.6,6.8,.035,"7d482a",.27)
            channel.panel(30.5,z*.6,3.2,.035,"7d482a",.27)
        for s in (9.2,10.3):
            street.panel(s,.05,.95,2.55,DOOR,.15)
        for s in (5.8,17.8,36):
            channel.panel(s,.05,1.8,2.5,DOOR,.15)
    # Round columns under the overhang.
    for x in (-29.7,-20.2,-10.2,-.2,9.8,19.8,29.7):
        m.column(x,10.15,-1.2,.38,6,SILVER,12 if m.detail else 6,cap=False)
    # Underside and a pale edge around the upper volume.
    x0,x1,y0,y1=-30.4,NORTH,-10.92,WEST
    m.quad((x0,y0,4.75),(x0,y1,4.75),(x1,y1,4.75),(x1,y0,4.75),"8d938f")
    ring=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    m.sides(ring,4.75,ring,BASE,SILVER)
    # The timber-lined ledge wraps the entrance corner.
    m.box(20.2,-11.68,4.78,23.2,1.45,.48,SILVER,bottom=False)
    m.box(31.31,-6.7,4.78,.98,8.5,.48,SILVER,bottom=False)
    m.quad((8.6,-12.4,4.77),(8.6,-10.95,4.77),(31.8,-10.95,4.77),(31.8,-12.4,4.77),WOOD)
    m.quad((30.82,-10.95,4.77),(30.82,-2.45,4.77),(31.8,-2.45,4.77),(31.8,-10.95,4.77),WOOD)
    for x,y in ((25,-11.8),(14,-11.8),(-20,9.8),(4,9.8),(24,7)):
        m.light(x,y,3.9,5,"ffbd78")


def penthouse(m):
    ring=[(SOUTH,EAST),(PEN,EAST),(PEN,7.8),(SOUTH,7.8)]
    # The equipment court stays open to the sky.
    well=[(-27.4,-10.92),(-20.4,-10.92),(-20.4,-.7),(3.7,-.7),(3.7,5),(-27.4,5)]
    m.cap(ring,TOP,ROOF,[well])
    fascia=[(PEN,-10.92),(PEN,7.8),(SOUTH,7.8),(SOUTH,-10.92)]
    for a,b in zip(fascia,fascia[1:]):
        m.wall(a,b).panel(m.wall(a,b).length/2,SOFFIT,m.wall(a,b).length,TOP-SOFFIT,SLATE,0)
    def under(x0,y0,x1,y1):
        m.quad((x0,y0,SOFFIT),(x0,y1,SOFFIT),(x1,y1,SOFFIT),(x1,y0,SOFFIT),"707d85")
    under(SOUTH,-10.92,-27.6,7.8)
    under(-27.6,5.2,PEN,7.8)
    under(13,-10.92,PEN,5.2)
    # Louvred screens, a solid stair core and the inner sides of the court.
    m.box(-27.5,-2.86,DECK,.2,16.12,SOFFIT-DECK,DARK,top=False,bottom=False)
    m.box(-7.3,5.1,DECK,40.6,.2,SOFFIT-DECK,DARK,top=False,bottom=False)
    for a,b in (((-20.4,-.7),(-20.4,-10.92)),((3.7,-.7),(-20.4,-.7)),((3.7,5),(3.7,-.7))):
        w=m.wall(a,b)
        w.panel(w.length/2,DECK,w.length,TOP-DECK,"a3a9a8",0)
    for a,b in (((-27.4,-10.92),(-27.4,5)),((-27.4,5),(3.7,5))):
        w=m.wall(b,a)
        w.panel(w.length/2,SOFFIT,w.length,TOP-SOFFIT,ROOF,0)
    back=m.wall((13,-10.92),(13,5.2))
    back.panel(back.length/2,DECK,back.length,SOFFIT-DECK,"78665a",0)
    back.panel(8.5,DECK+.95,6.2,.8,LOBBY,.05)
    m.box(15.1,-2.2,DECK,.75,7.6,1.08,"d2cec3")
    for x,y in ((20.3,6.2),(20.3,-3.5)):
        m.column(x,y,DECK,.24,SOFFIT-DECK,SILVER,10 if m.detail else 6,cap=False)
    # Surveyed equipment, with simple fans and housings.
    for x,y,w,d,top in ((-26.0,-1.75,1.84,9.4,24.33),(-23.0,-1.17,2.44,4.74,24.93),
                        (-16.3,2.3,4.28,1.72,24.78),(-8.55,.45,4.24,1.32,25.48),
                        (-8.7,3.5,5.52,1.42,24.38),(-.6,1.6,5.0,2.28,25.08)):
        m.box(x,y,DECK,w,d,top-DECK,UNIT,bottom=False)
        if m.detail:
            n=max(1,round(max(w,d)/2.2))
            for i in range(n):
                t=(i+.5)/n-.5
                p=(x+(t*w if w>d else 0),y+(t*d if d>=w else 0))
                m.column(*p,top,min(w,d)*.36,.12,DARK,10)
    m.box(-16.05,-7.15,TOP,3.9,3.1,1.1,"eceeea",bottom=False)
    m.box(12.6,-4.6,TOP,3.4,3.9,1.0,"eceeea",bottom=False)
    if m.detail:
        w=m.wall((-27.6,5.2),(-27.6,-10.92))
        v=m.wall((13,5.2),(-27.6,5.2))
        for i in range(1,8):
            for side in (w,v):
                side.panel(side.length/2,DECK+i*.3,side.length,.055,"5b6870",.035)
        # White membrane seams and small roof fittings.
        m.box(3.72,-6.0,TOP,.16,10.6,.14,"c4c9c7",bottom=False)
        for x,y in ((8.5,-8),(8.8,-2),(-3.5,-6.2),(-9.8,-4.7),(17.3,-1.2),(17.8,2.7)):
            m.box(x,y,TOP,.55,.55,.42,UNIT,bottom=False)
        for y in (-7.8,-1.5,3.6):
            m.box(17.8,y,SOFFIT-.07,5.6,.09,.05,lit("ffc987"),top=False)
    for y in (-7,2.5):
        m.light(18,y,DECK+.5,2.6,"ffb56e")


def terrace(m):
    m.cap([(-30.4,-10.92),(NORTH,-10.92),(NORTH,WEST),(-30.4,WEST)],DECK,PAVING)
    path=[(PEN,-10.86),(NORTH-.08,-10.86),(NORTH-.08,WEST-.08),(-30.3,WEST-.08),(-30.3,7.9)]
    for a,b in zip(path,path[1:]):
        w=m.wall(a,b)
        w.panel(w.length/2,DECK,w.length,1.05,clear_glass("a7cdd2"),0)
        w.box(w.length/2,DECK+1.05,w.length,.07,.06,SILVER)
        w.box(w.length/2,DECK-.02,w.length,.14,.16,SILVER)
    # Two long, dark lounge covers seen from overhead. Their height is estimated.
    for x in (25.0,28.1):
        m.box(x,-5.6,DECK,1.95,7.6,.75,"4a5257",bottom=False)
    if m.detail:
        for x,y in ((28.6,8.7),(28.2,5.2),(25.3,2.2),(25.0,5.9),(24.6,9.4)):
            m.column(x,y,DECK+.02,.06,.72,DARK,5,cap=False)
            m.column(x,y,DECK+.74,.62,.06,"d5d6cd",12)
            for dx,dy in ((-.95,0),(.95,0),(0,.95),(0,-.95)):
                m.box(x+dx,y+dy,DECK,.42,.42,.46,"596469",bottom=False)
        for i in range(8):
            x=18-i*5.8
            m.box(x,9.7,DECK,1.65,.65,.38,"d3cba9" if i%2 else "697276",bottom=False)


def build(m):
    curtain_wall(m,(PEN,-10.95),(NORTH,-10.95),2,1)
    curtain_wall(m,(NORTH,-10.95),(NORTH,WEST),6,2)
    curtain_wall(m,(NORTH,WEST),(-30.4,WEST),15,3)
    curtain_wall(m,(-30.4,WEST),(-30.4,-10.92),6,4)
    ground(m)
    street_wall(m)
    terrace(m)
    penthouse(m)
