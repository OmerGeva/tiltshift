"""One Vanderbilt, four glass volumes stepping into a lit lantern."""
from art import rectangle, edges, metal, glass, curtain, washed, glow, warm, lit
from architecture import section, fins, ribbon

PLACE = dict(name="One Vanderbilt", at=[-73.97854972,40.75297318], angle=-29.11,
             order=21, group="tower", replace=[[0,0,63,58]], detail=38,
             frame=400, view=[1,1,225,16.18,61,153])

HEIGHT = 427.03
ROOF = 1301*.3048
DECK = 302
SKY = curtain("568ca9")
DARK = curtain("2e6a88")
STEEL = metal("b4c7d1")
SILVER = washed("cce3ec")
TERRA = "e5ddd1"
BLUE = glass("527d99")


def plan(width, depth, offset, x=0, y=0):
    # Fold a square at four different points. The shoulders follow the
    # same path up the building with progressively smaller floor plates.
    a,b=width/2,depth/2
    pts=[(-a+offset,-b),(a*.55,-b),(a*.55,-b+offset),(a,-b+offset),
         (a,b*.62),(a-offset,b*.62),(a-offset,b),(-a*.48,b),
         (-a*.48,b-offset),(-a,b-offset),(-a,-b*.41),(-a+offset,-b*.41)]
    return [(x+u,y+v) for u,v in pts]


def podium(m,base):
    m.box(-2,0,-.9,50,49,30,glass("475d75"))
    m.box(-1.8,.4,0,58,54,9.8,BLUE,top=STEEL)
    m.box(-26,2,.1,12.4,50,69.9,SKY,top="878d91")
    # The dramatically raked, warm soffit faces the station.
    def lower(p):
        return (*p,21.8+p[0]*.16)
    for a,b in edges(base):
        m.quad(lower(a),lower(b),(*b,30),(*a,30),SKY)
        m.tri(lower(a),lower(b),(0,0,21.8),"c07b48")
        m.beam(lower(a),lower(b),.42,STEEL,4)
    if not m.detail:
        return
    for w in m.walls(rectangle(-1.8,.4,58,54)):
        w.row(13,.18,8.8,w.length/13-.24,warm("516b77"))
        w.box(w.length*.5,9.1,w.length+.2,1.18,1.04,STEEL,.46)
    for i in range(-3,4):
        m.column(i*7,-26.8,-1,.71,18+i*1.12,SILVER,10)
        m.column(27,i*6,-1,.58,27,STEEL,10)
    for j in range(1,8):
        m.box(-32.12,2,8.8*j,.36,50.4,1.13,TERRA)
    for i in range(5):
        m.light(28.2,-20+10*i,8.6,13,"ffcb91")


def lantern(m,x,y,width,depth,z,peak,tint):
    a=rectangle(x,y,width,depth)
    b=rectangle(x,y,width-.75,depth-.75)
    m.prism(a,z,peak,tint,roof=b,cap=STEEL)
    fins(m,a,b,z,peak,STEEL,.16,2.65)
    m.edge(b,peak,.29,SILVER,4)
    if not m.detail:
        return
    n=max(1,round((peak-z)/8))
    for k in range(n):
        low=section(a,b,(k+.08)/n)
        high=section(a,b,(k+.92)/n)
        for i,(u,v) in enumerate(zip(m.walls(low),m.walls(high))):
            m.beam(u.pt(u.length*(i%2),z+(k+.08)*(peak-z)/n,.16),
                   v.pt(v.length*(1-i%2),z+(k+.92)*(peak-z)/n,.16),.19,SILVER,4)
    for w in m.walls(b):
        m.light(*w.xy(w.length*.5,1.16),peak-2.7,11,"84c5ff")


def build(m):
    base=plan(62,58,4)
    upper=plan(40,37,3,2,1)
    podium(m,base)
    for i,((a,b),(c,d)) in enumerate(zip(edges(base),edges(upper))):
        m.quad((*a,30),(*b,30),(*d,DECK),(*c,DECK),SKY if i//3%2 else DARK)
    fins(m,base,upper,30,DECK,STEEL,.17,2.4)
    ribbon(m,base,upper,30,DECK,51,TERRA,1.12,.23,far=2)
    for k in (9,22,34,46):
        level=30+(DECK-30)*k/51
        ring=section(base,upper,k/51)
        m.edge(ring,level,.84,"445863",4)
        m.edge(ring,level+.84,.22,STEEL,4)
    obs=plan(39.5,36.4,2.9,2,1)
    m.prism(upper,DECK,318,BLUE,roof=obs,cap="94a8af")
    fins(m,upper,obs,DECK,318,STEEL,.18,2)
    ribbon(m,upper,obs,DECK,318,3,SILVER,.6,.24,far=1)
    for i in (0,3,6,9):
        w=m.walls(obs)[i]
        if m.detail:
            for j in (1,2,3):
                m.light(*w.xy(w.length*j/4,1.34),312,10,"ffdfa9")
    lantern(m,11.9,-2,17.8,28,318,333,SKY)
    lantern(m,-5.4,4,16,27,318,352,BLUE)
    lantern(m,4,4,14.8,15,318,ROOF,glass("6798ac"))
    for x in (-2,1.1):
        m.box(x,12.4,308,2.52,2.7,60,glass("6da1bb"),top=SILVER)
    m.column(5,6,ROOF,1.05,HEIGHT-ROOF-.5,STEEL,12,.44)
    for j in range(5):
        m.column(5,6,ROOF+2+5.5*j,1.18-j*.11,.37,glow("cff0ff"),10)
    m.column(5,6,HEIGHT-.5,.5,.5,lit("ff9b82"),10)
    m.light(5,6,HEIGHT,4.2,"ff876b",True)
