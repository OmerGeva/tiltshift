"""50 UN Plaza, three projecting glass bays facing First Avenue."""
from art import glass, metal, window

PLACE = dict(name="50 United Nations Plaza", at=[-73.96817, 40.7517],
             angle=-29, group="tower", detail=84, anchor=[0, 2, 162.46],
             view=[0, 2, 82, 17.42, 60, -37], replace=[[0, 2, 12, 10]])

STEEL = metal("b8c7cd")
RIB = metal("455461")
SHADOW = glass("2c404e")
DECK = "979d9a"


def panel(m, a, b, z, top, paint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def occupied(floor, room):
    return (floor*37 + room*17 + floor*room*7 + floor**2*3) % 101 < 17


def build(m):
    # The recessed lobby leaves the curved corners of the slab exposed.
    m.box(-.5, 2, 0, 24, 21, 6, SHADOW, top=False)
    for side in ((-1, 1) if m.detail else ()):
        for i in range(7):
            m.column(side*12.15, 2+(i-3)*3.6, 0, .28, 6, STEEL, 8)
        for i in range(9):
            m.box(i*2.9-12, 2+side*10.52, 0, .15, .16, 6, RIB)
    m.box(8.2, -11.2, 0, 4.2, 5.6, 4.1, glass("527280"))
    m.box(8.2, -11.4, 4.1, 4.6, 6, .28, STEEL)
    for i in (-1, 1):
        m.box(8.2+i*.87, -14.04, .1, 1.59, .1, 3.6, window("917b63"))

    # Walk counterclockwise up the east face and down the west.
    # Each bow has a wide picture pane flanked by turning lights.
    ring = []
    for side in (1, -1):
        for bay in range(3):
            cy = 2 + side*(bay-1)*7.6
            x = (12.0 + bay*.36) if side == 1 else 13.25
            profile = [(0,-3.8), (1.55,-1.4), (1.55,1.4), (0,3.8)]
            if m.detail:
                profile = [(0,-3.8), (1,-2.85), (1.55,-1.4),
                           (1.55,1.4), (1,2.85), (0,3.8)]
            pts = [(side*(x+dx), cy+side*dy) for dx,dy in profile]
            ring.extend(pts if bay == 0 else pts[1:])
            if bay:
                pts[0] = ring[-len(pts)]
            for k,(a,b) in enumerate(zip(pts, pts[1:])):
                center = k == len(pts)//2-1
                tint = "83a5b4" if center else ("678899" if k < 2 else "56798a")
                room = bay + (3 if side < 0 else 0)
                for f in range(42):
                    z = 6.5 + min(f,40)*3.4 + max(f-40,0)*5
                    top = z + (3.4 if f < 40 else 5)
                    paint = window(tint) if center and occupied(f,room) else glass(tint)
                    panel(m, a, b, z, z+.43, RIB)
                    if m.detail:
                        panel(m, a, b, z+.43, z+.56, STEEL)
                    panel(m, a, b, z+(.56 if m.detail else .43), top, paint)
                if m.detail:
                    m.box(*a, 6.5, .12, .12, 146, STEEL)
            if bay < 2:
                m.box(*pts[-1], 6.5, .52, .48, 146, RIB)
                m.box(pts[-1][0]+side*.3, pts[-1][1], 6.5, .16, .36, 146, STEEL)

    m.prism(ring, 6, 6.5, STEEL, cap=False, bottom=True)
    # Upper apartments pull back from the flat end walls.
    m.cap(ring, 142.5, DECK)
    for s in (-1, 1):
        y = 2 + s*11.4
        left, right = -13.25, 12.36+s*.36
        a,b = ((right,y),(left,y)) if s > 0 else ((left,y),(right,y))
        panel(m, a, b, 6.5, 142.5, glass("405968"))
        for f in range(40):
            z = 6.5+f*3.4
            panel(m, (a[0],y+s*.08), (b[0],y+s*.08), z,z+.39, STEEL)
            for j in range(8):
                if occupied(f, 7+j+4*s+4):
                    x = -11.2+3.05*j
                    panel(m, (x+s*1.22,y+s*.09), (x-s*1.22,y+s*.09),
                          z+.63,z+3.22,window("628391"))
        if m.detail:
            for j in range(17):
                m.box(-12.725+j*1.525,y+s*.15,6.5,.1,.12,136,RIB)
        for x, inner in ((left,-12.4),(right,11.6)):
            panel(m,(x,y),(inner,y),142.5,152.5,RIB)
            panel(m,(inner,y),(inner,2+s*7.5),142.5,152.5,SHADOW)
        m.box(-.4,y,142.5,25.6,.18,1,glass("90adb6"))
        panel(m,(-12.4,2+s*7.5),(11.6,2+s*7.5),142.5,152.5,SHADOW)
    n = len(ring)//2
    roof = (ring[:n] + [(11.6,13.4),(11.6,9.5),(-12.4,9.5),(-12.4,13.4)]
            + ring[n:] + [(-12.4,-9.4),(-12.4,-5.5),(11.6,-5.5),(11.6,-9.4)])
    m.cap(roof,152.5,DECK)
    m.box(-.4,2,147.3,24.2,15.2,.25,STEEL)
    # Dark mechanical enclosure with rounded ends and horizontal louvers.
    hood = [(-13,-1), (11,-1), (13,0), (13,4), (11,5), (-13,5), (-14,4), (-14,0)]
    m.prism(hood,152.5,154,SHADOW)
    m.prism(hood,154,162.46,RIB,cap="707f86")
    if m.detail:
        lip = [(x*1.008,2+(y-2)*1.03) for x,y in hood]
        for i in range(13):
            m.sides(lip,154.2+i*.66,lip,154.31+i*.66,metal("83929b"))
        for x in (-8,-3,2,7):
            m.box(x,2,162.38,3,3,.15,SHADOW)
