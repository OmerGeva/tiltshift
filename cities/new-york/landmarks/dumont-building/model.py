"""DuMont Building at Madison and East 53rd."""
from art import ashlar, brick, glass, metal, window, warm, rectangle

PLACE = dict(name="DuMont Building", at=[-73.97369676, 40.75974837],
             angle=-29, group="tower", detail=110, anchor=[10, 12, 180],
             view=[3, 2, 94, 17.3, 55, 66], replace=[[0, 0, 6, 6]])

stone = ashlar("e9dec9")
ivory = brick("d7cbb7")
roof = metal("877e72")
bronze = metal("916a43")
steel = metal("554c48")
pane = glass("405462")
shade = "897e73"

# West and south street fronts retreat toward the northeast shaft.
base = [(-26,-12.5),(20,-12.5),(20,18),(0,18),(0,5.3),(-26,5.3)]


def tier(m, ring, lo, hi, floors, start, crown=False):
    m.prism(ring, lo, hi, ivory, roof)
    rise = (hi-lo)/floors
    for side, w in enumerate(m.walls(ring)):
        length = w.length
        if length < 2:
            continue
        w.panel(length/2, hi-.54, length, .48, stone, .08)
        bays = round((length-1)/2.53)
        if bays < 1:
            continue
        step = (length-1)/bays
        width = min(1.62, step*.64)
        for i in range(bays):
            s = .5+(i+.5)*step
            w.panel(s, lo+.18, width, hi-lo-.79, shade, .055)
            if m.detail:
                w.box(s-width/2-.12, lo, .21, .22, hi-lo-.55, stone, .03)
            for j in range(floors):
                z = lo+j*rise
                h = rise*.61
                occupied = ((start+j)*37+i*17+side*11+i*j*3+side*j*5) % 31 < 6
                if occupied or m.detail:
                    paint = (warm("746655") if i%3 else window("65727a")) if occupied else pane
                    w.panel(s, z+.21*rise, width, h, paint, .116)
                if m.detail:
                    w.panel(s, z+.83*rise, width, .32, stone, .14)
                    w.panel(s, z+.63*rise, width, .095, steel, .18)
                    for dx in ((-.43, 0, .43) if j == floors-1 else ()):
                        w.panel(s+dx, z+.06, .13, .47, stone, .135)
        if crown and (hi > 160 or side == 0):
            for i in range(bays+1):
                s = .5+i*step
                tip = 1.45 if i in (0,bays) else .65
                w.box(s, lo, .56, .58, hi-lo+tip, stone)
                x,y = w.xy(s)
                m.prism(rectangle(x,y,.56,.58), hi+tip, hi+tip+.75, stone,
                        roof=rectangle(x,y,.1,.1))
        elif m.detail:
            w.box(length/2, hi-.38, length, .42, .3, stone)


def broadcast(m):
    # Open steel truss with a narrow whip above the maintenance deck.
    m.box(10,13.5,165.6,6,5,1.3,steel)
    def frame(i):
        width = 4.4-.52*i
        return [(x,y,166.9+3*i) for x,y in rectangle(10,13.5,width,width)]
    for a,b in zip(frame(0),frame(6)):
        m.beam(a,b,.18,steel,4)
    for i in range(6):
        lower, upper = frame(i), frame(i+1)
        for k in range(4):
            m.beam(lower[k],upper[k-1],.115,steel,3)
            if m.detail:
                m.beam(lower[k-1],upper[k],.08,steel,3)
                m.beam(upper[k-1],upper[k],.09,steel,3)
    m.box(10,13.5,183,3,3,.55,steel)
    m.column(10,13.5,183.55,.32,9,steel,6,.11)


def build(m):
    m.prism(base,0,12,stone,False)
    for side,w in enumerate(m.walls(base)):
        n = max(2,round(w.length/5.5))
        step = w.length/n
        for i in range(n):
            s = step*(i+.5)
            w.panel(s,.32,step-.55,6.65,pane,.08)
            w.panel(s,8.1,step-1,2.96,glass("53616a"),.08)
            if side == 5 and i == 1:
                w.box(s,0,5.2,.48,6.85,steel)
                w.arch(s,.12,4.3,5.94,warm("ab8055"),.31)
                w.box(s,6.5,5.5,1.8,.36,bronze,.65)
            elif m.detail:
                for dx in (-.25,.25):
                    w.arch(s+dx*step,4.3,step*.43,2.6,bronze,.14)
                    w.arch(s+dx*step,4.4,step*.39,2.32,pane,.2)
                w.box(s,4,step-.4,1,.28,bronze,.36)
        for z in (7.2,11.55):
            w.box(w.length/2,z,w.length,.56,.38,stone)
    tier(m,base,12,51.5,10,3)
    tier(m,[(-22.5,-11.5),(-6.3,-11.5),(-6.3,-9.5),(19,-9.5),
            (19,17.2),(.5,17.2),(.5,4.6),(-22.5,4.6)],51.5,66.4,4,13)
    tier(m,[(-19.6,-9.7),(-9,-9.7),(-9,-6.9),(19,-6.9),
            (19,17.2),(.5,17.2),(.5,4.6),(-19.6,4.6)],66.4,76.7,3,17)
    tier(m,[(-16.9,-6.8),(-2.7,-6.8),(-2.7,-4.5),(19,-4.5),
            (19,17.2),(.5,17.2),(.5,4.6),(-16.9,4.6)],76.7,87.6,3,20)
    m.box(-6.1,.8,87.6,13,7.6,3.2,ivory,top=roof,bottom=False)
    tier(m,rectangle(9.75,9.85,18.5,14.7),87.6,153.2,16,23,True)
    tier(m,rectangle(9.75,13.65,18.5,7.1),153.2,165.6,3,39,True)
    broadcast(m)
