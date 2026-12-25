"""Red sandstone block with fluted piers, recessed windows and a stepped roof."""
from math import sin, pi
from art import ashlar, glass, metal, rectangle, window, warm, edges

W, D = 57.15, 63.03
HALF = [(-W/2,-D/2),(W/2,-D/2),(W/2,D/2),(-W/2,D/2)]
PLACE = dict(name="Bobst Library", at=[-73.99721677,40.72943689], angle=-32.78,
             group="building", order=60, replace=[[0,0,W-.4,D-.4]], detail=60,
             view=[0,0,21,18.05,57,232])

# Nine bays face the park and ten run along each side at one shared pitch.
BAY, FLUTE, CORNER = 3.57, 2.31, .96
FIN = .34
BASE, SILL, HEAD, ATTIC, LINTEL, TOP = 6.6, 8.3, 39.7, 41.1, 43.2, 45.3
DECK = 44.9
TIER = (HEAD-SILL)/5
STONE = ashlar("c98672")
FLUTED = ashlar("c17c69")
PANEL = ashlar("c4806d")
REVEAL = "a8604f"
SOFFIT = "864a3e"
WEATHERED = "b59078"
JOINT = "965244"
FRAME = metal("2c3032")
GLASS = glass("587383")
DARK = glass("2b363c")
ROOF = "918d86"


def recess(m, w, a, b, low, high, depth, back):
    """An opening with its four stone returns. The caller leaves the face open."""
    p = w.pt
    m.quad(p(a,low,-depth),p(b,low,-depth),p(b,high,-depth),p(a,high,-depth),back)
    m.quad(p(a,low),p(a,low,-depth),p(a,high,-depth),p(a,high),REVEAL)
    m.quad(p(b,low,-depth),p(b,low),p(b,high),p(b,high,-depth),REVEAL)
    m.quad(p(a,low),p(b,low),p(b,low,-depth),p(a,low,-depth),STONE)
    m.quad(p(a,high,-depth),p(b,high,-depth),p(b,high),p(a,high),SOFFIT)


def face(w, a, b, low, high, tint=STONE):
    w.panel((a+b)/2,low,b-a,high-low,tint,0)


def hollow(m, w, a, b, low, high, shelf):
    """A shallow concave shaft that stops on a sloping half-round sill."""
    n = 6 if m.detail else 2
    arc = [(a+(b-a)*i/n,-.58*sin(pi*i/n)) for i in range(n+1)]
    foot = [low+shelf*-d/.58 for _,d in arc]
    for i in range(n):
        (s,d),(t,e) = arc[i],arc[i+1]
        m.quad(w.pt(s,foot[i],d),w.pt(t,foot[i+1],e),w.pt(t,high,e),w.pt(s,high,d),FLUTED)
        if 0 < i:
            m.tri(w.pt(a,low),w.pt(t,foot[i+1],e),w.pt(s,foot[i],d),WEATHERED)
            m.tri(w.pt(a,high),w.pt(s,high,d),w.pt(t,high,e),SOFFIT)


def flute(m, w, s):
    a, b = s+FIN, s+FLUTE-FIN
    face(w,s,a,-1.2,TOP)
    face(w,b,s+FLUTE,-1.2,TOP)
    face(w,a,b,BASE,SILL)
    face(w,a,b,LINTEL,TOP)
    hollow(m,w,a,b,SILL,LINTEL,.95)
    if m.detail:
        hollow(m,w,a,b,-1.2,BASE,.3)
    else:
        face(w,a,b,-1.2,BASE,FLUTED)


def occupied(side, bay, tier, pane, floor):
    """The same scattered reading rooms are lit at both levels of detail."""
    n = (side*37+bay*53+tier*29+floor*17+(bay*tier+side)*11+pane*(tier%3==1)*41)%100
    return n < (42 if side == 2 else 27)


def glazed(m, w, side, bay, s):
    e, mid = s+BAY, s+BAY/2
    depth, half = .92, .19
    recess(m,w,s,e,SILL,HEAD,depth,DARK)
    # The stone mullion stands almost at the outer face.
    w.box(mid,SILL,half*2,.74,HEAD-SILL,STONE,-.5)
    for tier in range(5):
        z = SILL+tier*TIER
        if tier:
            for s0,s1 in ((s,mid-half),(mid+half,e)):
                w.box((s0+s1)/2,z-.29,s1-s0,.5,.58,STONE,-.63)
        low, high = z+(.29 if tier else 0)+.1, z+TIER-(.29 if tier<4 else 0)-.1
        half_z = (low+high)/2
        for pane,(s0,s1) in enumerate(((s+.09,mid-half-.09),(mid+half+.09,e-.09))):
            for floor,(z0,z1) in enumerate(((low,half_z-.16),(half_z+.16,high))):
                light = occupied(side,bay,tier,pane,floor)
                face_paint = window("77807f") if light else GLASS
                w.panel((s0+s1)/2,z0,s1-s0,z1-z0,face_paint,-depth+.05)
            if m.detail:
                w.panel((s0+s1)/2,half_z-.13,s1-s0,.26,FRAME,-depth+.09)


def blind(m, w, s):
    if not m.detail:
        face(w,s,s+BAY,SILL,HEAD,PANEL)
        return
    recess(m,w,s,s+BAY,SILL,HEAD,.17,PANEL)
    w.panel(s+BAY/2,SILL,.09,HEAD-SILL,JOINT,-.135)


def attic(m, w, side, bay, s):
    recess(m,w,s,s+BAY,ATTIC,LINTEL,.92,DARK)
    light = (side*5+bay*7)%11 < 2
    for j in (0,1):
        w.panel(s+BAY*(.26+.48*j),ATTIC+.1,BAY*.44,LINTEL-ATTIC-.2,
                window("77807f") if light else GLASS,-.86)


def ground(m, w, side, bay, s, open_bay):
    mid = s+BAY/2
    if side == 0 and bay == 8:
        # The loading bay on West Third Street has a shutter beside a dark door.
        recess(m,w,s,s+BAY,-1.2,BASE,.75,DARK)
        w.panel(s+BAY*.71,-1.2,BAY*.54,BASE+.9,metal("8d979a"),-.7)
        if m.detail:
            for k in range(1,14):
                w.panel(s+BAY*.71,k*.44,BAY*.54,.05,"6c7679",-.67)
    elif side == 0 and 2 <= bay <= 6:
        recess(m,w,s,s+BAY,-1.2,BASE,1.05,DARK)
        w.box(mid,-1.2,.3,.8,BASE+1.2,STONE,-.55)
    elif open_bay:
        recess(m,w,s,s+BAY,-1.2,BASE,1.35,DARK)
        front = side == 2
        for j in (0,1):
            c = s+BAY*(.255+.49*j)
            lit = (bay+j+side)%3 != 0 if front else (bay+j)%4 == 0
            w.panel(c,2.75,BAY*.46,3.65,warm("6e6a60") if lit else GLASS,-1.28)
            w.panel(c,.1,BAY*.46,2.45,GLASS,-1.28)
        if m.detail:
            w.panel(mid,-.2,.12,BASE+.2,FRAME,-1.22)
            w.panel(mid,2.55,BAY,.18,FRAME,-1.22)
            if front and 3 <= bay <= 5:
                for x in (-.92,0,.92):
                    w.box(mid+x,0,.07,.08,2.5,metal("a7adac"),-1.17)
                w.box(mid,2.42,1.95,.1,.1,metal("a7adac"),-1.15)
    elif not m.detail:
        face(w,s,s+BAY,-1.2,BASE,PANEL)
    else:
        recess(m,w,s,s+BAY,-1.2,BASE,.2,PANEL)
        # Low slots punctuate the southern part of the Schwartz Plaza side.
        if side == 1 and bay < 4:
            w.panel(mid,.15,BAY*.8,1.35,DARK,-.15)


def facade(m, side, w):
    count = 9 if side%2 == 0 else 10
    windows = ((),(5,6,7),(2,3,4,5,6),(2,3,4))[side]
    face(w,0,CORNER,-1.2,TOP)
    face(w,w.length-CORNER,w.length,-1.2,TOP)
    for i in range(count+1):
        flute(m,w,CORNER+i*(BAY+FLUTE))
    for bay in range(count):
        s = CORNER+FLUTE+bay*(BAY+FLUTE)
        ground(m,w,side,bay,s,bay in windows)
        for low,high in ((BASE,SILL),(HEAD,ATTIC),(LINTEL,TOP)):
            face(w,s,s+BAY,low,high)
        if bay in windows:
            glazed(m,w,side,bay,s)
        else:
            blind(m,w,s)
        attic(m,w,side,bay,s)


def tier(m, ring, top):
    """A survey roof tier with the red coping seen from above."""
    m.prism(ring,DECK,top,STONE,cap=ROOF)
    for a,b in edges(ring):
        w = m.wall(a,b)
        if m.detail:
            w.box(w.length/2,top,w.length,.36,.32,STONE,-.18)
        else:
            z = top+.12
            m.quad(w.pt(0,z),w.pt(w.length,z),w.pt(w.length,z,-.4),w.pt(0,z,-.4),STONE)


def roof(m):
    m.cap(HALF,DECK,ROOF)
    for w in m.walls(HALF):
        # Inner side and coping. The outer side belongs to each facade.
        a,b = .45,w.length-.45
        m.quad(w.pt(b,DECK,-.45),w.pt(a,DECK,-.45),w.pt(a,TOP,-.45),w.pt(b,TOP,-.45),REVEAL)
        m.quad(w.pt(0,TOP),w.pt(w.length,TOP),w.pt(b,TOP,-.45),w.pt(a,TOP,-.45),STONE)
    # The high ridge meets the broad atrium roof without overlapping it.
    tier(m,[(-20.7,-28.13),(-13.84,-28.13),(-13.84,-11.94),(-15.21,-11.94),(-15.21,-5.38),
            (19.98,-5.38),(19.98,19.88),(25.72,19.88),(25.72,26.8),(13.88,26.8),(13.88,24.29),
            (-13.92,24.29),(-13.92,26.81),(-26.4,26.81),(-26.4,19.97),(-20.7,19.97),
            (-20.7,-22.82),(-24.1,-22.82),(-24.1,-28.13)],47.9)
    tier(m,rectangle(3.745,-8.66,37.91,6.55),51.1)
    tier(m,[(13.17,-28.27),(23.49,-28.27),(23.49,-22.66),(19.97,-22.66),(19.97,-11.94),(13.17,-11.94)],47.1)
    solar(m)
    # Mechanical wells, access hatches and vents, at estimated sizes.
    for x,y,w,d in ((-25.2,-16.2,2.6,4.6),(25.7,-20.7,2.5,4.7)):
        m.box(x,y,DECK,w,d,1,"777873",top="33383a",bottom=False)
        if m.detail:
            m.box(x,y,DECK+1,w*.55,d*.72,.35,metal("a4a9a7"),bottom=False)
    for x,y in ((-11.4,-16.3),(10.8,-16.3)):
        m.box(x,y,DECK,3.4,3.1,.5,"696c69",top="34393b",bottom=False)
    m.box(-.6,-8.2,51.1,2.4,1.8,.4,"5e6262",top="2f3537",bottom=False)
    if m.detail:
        m.box(-1.6,-18.5,DECK,1.4,1.4,.55,"d9d7cd",bottom=False)
        for i in range(17):
            m.box(1.9,-13.4-i*.92,DECK,.62,.62,.05,"c6c0b2",bottom=False)
        for i in range(12):
            m.box(3+i*1.95,-29.65,DECK,.62,.62,.05,"c6c0b2",bottom=False)


def solar(m):
    """Nine low rows, broken by service aisles around four small vents."""
    cell = metal("28384d")
    for row in range(9):
        y = 20.8-row*2.72
        for low,high in ((-17.2,-7.5),(-6.4,6.4),(7.5,17.2)):
            n = round((high-low)/1.08) if m.detail else 1
            step = (high-low)/n
            for i in range(n):
                a,b = low+i*step,low+(i+1)*step-(.09 if m.detail else 0)
                m.quad((a,y-.72,48.12),(b,y-.72,48.12),(b,y+.72,48.42),(a,y+.72,48.42),cell)
                if m.detail:
                    m.quad((b,y+.72,47.95),(a,y+.72,47.95),(a,y+.72,48.42),(b,y+.72,48.42),"8a8f91")
    for x,y in ((-6.95,16.7),(6.95,16.7),(-6.95,3.1),(6.95,3.1)):
        m.box(x,y,47.9,1,1,.75,"e2dfd5",bottom=False)


def build(m):
    for side,w in enumerate(m.walls(HALF)):
        facade(m,side,w)
    roof(m)
    north = m.wall(HALF[2],HALF[3])
    # Clipped evergreens stand in red planters before the entrance piers.
    for i in range(3,7):
        s = CORNER+FLUTE/2+i*(BAY+FLUTE)
        if m.detail:
            north.box(s,0,1.5,1.3,.85,"bd7b69",1.25,top="4b4034")
            m.tree(*north.xy(s,1.25),.8,2.7,"pine")
    if m.detail:
        for i in (2,4,6):
            s = CORNER+FLUTE+BAY/2+i*(BAY+FLUTE)
            m.light(*north.xy(s,.7),3.2,6.5,"ffd49a")
