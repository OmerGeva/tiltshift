"""75 Wall Street, looking down the long axis towards Wall Street."""
from math import hypot, atan2
from art import glass, window, metal, brick, ashlar

PLACE = dict(name="75 Wall Street", at=[-74.0079774, 40.7051514], angle=43.7,
             group="building", replace=[[0, 0, 16, 12]], view=[0, 0, 82, 17.69, 48, 20])

stone = ashlar("d9b8a0")
rose = brick("bc7963")
rib = "d79578"
bronze = metal("735751")
slate = glass("415365")
roof = "908584"


def plan(cut, inset=0):
    x, y = 26.6-inset, 15.25-inset
    return [(-x+cut,-y), (x-cut,-y), (x,-y+cut), (x,y-cut),
            (x-cut,y), (-x+cut,y), (-x,y-cut), (-x,-y+cut)]


def build(m):
    # Each successive pair of diagonal returns eats one bay at either end.
    tiers = [(0, 17, 2.3, 0, stone), (17, 114, 2.3, 0, rose),
             (114, 126, 6.1, 0, rose), (126, 134, 10.6, 0, rose),
             (134, 146, 9.6, 1.65, "ad6d5c")]
    for tier, (lo, hi, cut, inset, paint) in enumerate(tiers):
        ring = plan(cut, inset)
        m.prism(ring, lo, hi, paint, cap=roof if tier else False)
        for side, ((x,y), (u,v)) in enumerate(zip(ring, ring[1:]+ring[:1])):
            length = hypot(u-x,v-y)
            dx, dy = (u-x)/length, (v-y)/length
            diagonal = side % 2
            count = (max(1, round(length/4.1)) if diagonal else
                     (11 if side%4 == 0 else 6) - 2*max(0,min(2,tier-1)))
            pitch = length/count

            def point(t, out, z):
                return x+t*dx+out*dy, y+t*dy-out*dx, z

            def panel(t, width, z, h, color, out=.12):
                a, b = t-width/2, t+width/2
                m.quad(point(a,out,z), point(b,out,z), point(b,out,z+h),
                       point(a,out,z+h), color)

            def pier(t, w, z, h, depth, color):
                m.box(*point(t,depth*.4,z), w, depth, h, color,
                      angle=atan2(dy,dx), bottom=False)

            for j in range(count):
                t = (j+.5)*pitch
                w = pitch*(.69 if diagonal else .65)
                if not tier:
                    panel(t,w, .25, 8.6, slate)
                    panel(t,w, 10, 1.15, bronze)
                    panel(t,w, 12.4, 3.2, slate)
                    if m.detail:
                        pier(t,.16,.2,8.7,.33,bronze)
                        panel(t,w,5.9,.28,bronze,.22)
                        panel(t,w,8.55,.26,bronze,.22)
                        if not diagonal:
                            pier(j*pitch+.25,.65,0,16.6,.68,stone)
                    continue

                if not diagonal and tier < 4:
                    panel(t,w+.16,lo+.08,hi-lo-.16,"a06759",.055)
                rows = round((hi-lo)/4)
                for row in range(rows):
                    z = lo+(row+.24)*(hi-lo)/rows
                    key = (row+31*tier)*157 + side*89 + j*43
                    occupied = (key*key//17 + key*29) % 19 < 4
                    pane = window("596070") if occupied else slate
                    panel(t,w,z,2.12,pane,.16)
                    if m.detail:
                        panel(t,.105,z,2.12,bronze,.24)
                if j and not diagonal:
                    if m.detail or tier >= 3:
                        pier(j*pitch,pitch*.29,lo,hi-lo,.52 if tier<4 else 2,rib)
                    if tier == 4:
                        pier(j*pitch,.74,hi,2.4,2,stone)

    for z,h,d,c in [(9.1,.65,.19,stone),(16.35,.65,.35,stone),(17,.23,.14,bronze)]:
        m.prism(plan(2.45,-d),z,z+h,c)
    # Wall Street portal and a secondary entrance on the long elevation.
    for x,y,w,d in [(28.1,0,3.6,10),(5,-16.6,9,3.3)]:
        m.box(x,y,5.6,w,d,.44,bronze,top=metal("a49282"))
        if m.detail:
            m.box(x,y,5.36,w-.25,d-.22,.24,"e6c595")
            m.light(x,y,4.9,6,"ffcf94",True)

    m.prism(plan(5,6.35),146,148,slate,cap="c7b49c")
    core = [(-17.7,-8.5),(5,-8.5),(5,-7.6),(17.7,-7.6),
            (17.7,6.6),(4.5,6.6),(4.5,5.5),(-17.7,5.5)]
    m.prism(core,148,152.1,stone,cap=roof)
    for x,y,w,d,h in [(-10.5,2.1,6.4,3,2.8),(2.2,.7,3.2,6,5.9)]:
        m.box(x,y,152.1,w,d,h,metal("807778"),top="bdb6aa",bottom=False)
        if m.detail:
            for k in range(1,int(h*2)):
                m.box(x,y,152.1+k*.5,w+.14,d+.14,.13,metal("554f52"))
