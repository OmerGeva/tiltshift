"""THEA at Metropolis, the fourth tower of the group. 1000 West 8th Street.

+X faces the Harbor Freeway, -Y faces 8th Street. The plan has half-turn
symmetry: each long side carries a full-height slot, and the glass crown
climbs to opposite corners. Zero is the 8th Street sidewalk.
"""
from math import cos, sin, tau
from art import glass, metal, pavers, rectangle, warm, washed

HX, HY = 20.55, 17.57
PLACE = dict(name="THEA at Metropolis", at=[-118.26361567, 34.048831], angle=142.05,
             group="building", view=[0, 0, 92, 17.3, 60, 103], detail=62,
             anchor=[0, 0, 190],
             # The tower, then the low retail front it shares with its own wing.
             replace=[[(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)],
                      [(-57.3, -26.6), (-10.6, -20.9), (-10.6, -21.8), (9.8, -19.75),
                       (9.8, -HY), (-57.3, -HY)]])

DECK = 25.3            # podium garden, first residential floor
ROOF = 178.0
WALK = 181.2           # grated ring behind the glass crown
PAD = 186.9            # helipad
FLOORS = 52
RISE = (ROOF-DECK)/FLOORS
BAND = 18              # floor beside the top of the neighboring wing
SLOT = (9.2, 11.6)     # and its half-turn image on the south side
HIGH, LOW = 187.5, 183.9

BLUE = glass("46728f")
DEEP = glass("2d4c63")
SLOTGLASS = glass("1c3042")
SPANDREL = metal("37576d")
DARK = metal("27323e")
FIN = "d9e0e2"
ROOM = warm("8d9490")
PALE = "bfc2be"
GREY = metal("8c969b")
GRATE = metal("59636a")
PLANT = metal("a5adaf")
RED = washed("b9483f")

a, b = SLOT
PLAN = [(-HX, -HY), (a, -HY), (a, -HY+1.5), (b, -HY+1.5), (b, -HY), (HX, -HY),
        (HX, HY), (-a, HY), (-a, HY-1.5), (-b, HY-1.5), (-b, HY), (-HX, HY)]


def crown(x, y):
    """Bilinear saddle through the four measured corner heights."""
    return (HIGH+LOW)/2+(HIGH-LOW)/2*(x/HX)*(y/HY)


def chance(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k+17))*16777619) & 0xffffffff
        n ^= n >> 13
    return (n % 1009)/1009


def spans(w, side):
    """Glazed stretches of each face, leaving the slots open."""
    if side == 0:
        return [(0, a+HX), (b+HX, w.length)]
    if side == 2:
        return [(0, HX+a), (HX+b, w.length)]
    return [(0, w.length)]


def facade(m, w, side):
    parts = spans(w, side)
    bays = 14 if side % 2 == 0 else 12
    bay = w.length/bays
    clear = lambda s: any(l+.6 < s < r-.6 for l, r in parts)
    # Slab edges.
    step = 1 if m.detail else 2
    for f in range(0, FLOORS+1, step):
        for l, r in parts:
            w.panel((l+r)/2, DECK+f*RISE-.16, r-l, .34 if m.detail else .5, SPANDREL, .1)
    # The same occupied rooms at both distances. Neighbors sometimes pair up.
    for f in range(FLOORS):
        if side == 0 and f == BAND:
            continue
        for i in range(bays):
            s = (i+.5)*bay
            if not (clear(s-bay*.42) and clear(s+bay*.42)):
                continue
            q = chance(side, f, i)
            busy = .19 if chance(side, f//3, i//2, 5) > .45 else .07
            if q < busy:
                w.panel(s, DECK+f*RISE+.42, bay*(.76 if q < busy*.6 else .4), RISE-.95, ROOM, .16)
            elif m.detail and q > .86:
                w.panel(s, DECK+f*RISE+.3, bay*.88, RISE-.62, DEEP, .14)
    if m.detail:
        for i in range(1, bays*2):
            s = i*bay/2
            if clear(s):
                w.panel(s, DECK, .09, ROOF-DECK, SPANDREL, .13)
    # Staggered light fins. A pair overlaps, the next column stands alone.
    for i in range(1, bays):
        s = i*bay
        if not clear(s) or (i*5+side) % 7 == 3:
            continue
        for k in range(-1, 8):
            low = k*7+(i*4+side*3) % 7-3
            for shift, up in ([(0, 0), (.62, 2.6)] if i % 2 else [(0, 1)]):
                p, q = max(-4.7, low+up), min(FLOORS+1.4, low+up+3.2)
                if q-p < 1:
                    continue
                z, h = DECK+p*RISE, (q-p)*RISE
                if m.detail:
                    w.box(s+shift, z, .22, .42, h, FIN, .28)
                else:
                    w.panel(s+shift, z, .26, h, FIN, .4)
    if side == 0:      # Tall dark openings, level with the terrace next door.
        z = DECK+BAND*RISE
        for i in range(8):
            w.panel(2.1+i*3.55, z+.3, 2.95, RISE+.3, DARK, .19)


def base(m, walls):
    # Pale plinth and garage levels below the garden.
    for side in range(4):
        w = walls[side]
        for l, r in spans(w, side):
            for z, h in ((11.1, .5), (15.7, .4), (20.4, .4), (24.5, .8)):
                w.panel((l+r)/2, z, r-l, h, GREY, .12)
        if side in (1, 2):
            w.panel(w.length/2 if side == 1 else (HX+a)/2, 0, w.length if side == 1 else HX+a, 7.2, PALE, .14)
        if m.detail and side in (0, 1):
            for i in range(1, 12):
                s = w.length*i/12
                if any(l+.3 < s < r-.3 for l, r in spans(w, side)):
                    w.panel(s, 11.6, .12, 12.9, SPANDREL, .14)
                    if side == 1:
                        w.panel(s, 0, .07, 7.2, GREY, .18)
    # Glazed retail front along 8th Street. It widens toward Francisco Street
    # and steps forward once beside the residents' lobby.
    for ring, top, bays, open_bays in (
            ([(-10.6, -21.8), (9.8, -19.75), (9.8, -HY), (-10.6, -HY)], 11.3, 6, (1, 2, 3)),
            ([(-57.3, -26.6), (-10.6, -20.9), (-10.6, -HY), (-57.3, -HY)], 11.1, 14, (2, 3, 7, 10, 11))):
        m.prism(ring, 0, top, DEEP, pavers("aaa89f"))
        w = m.wall(ring[0], ring[1])
        w.panel(w.length/2, top-1.4, w.length, 1.42, PALE, .12)
        w.panel(w.length/2, 5.2, w.length, .5, GREY, .12)
        step = w.length/bays
        for i in range(bays):
            s = step*(i+.5)
            if i in open_bays:
                w.panel(s, .5, step*.8, 3.7, ROOM, .1)
            elif i % 5 == 0:
                w.panel(s, 6, step*.8, 3.2, ROOM, .1)
        for i in range(bays+1 if m.detail else 0):
            w.box(.25+(w.length-.5)*i/bays, 0, .42, .5, top-1.4, PALE, .1)
        end = m.wall(ring[3], ring[0])
        end.panel(end.length/2, top-1.4, end.length, 1.42, PALE, .1)
    # Entrance canopy over the lobby doors.
    m.prism([(-8.7, -24.5), (4.8, -23.2), (4.8, -20), (-8.7, -21.4)], 4.3, 4.65, GREY, bottom=True)
    if m.detail:
        door = m.wall((-10.6, -21.8), (9.8, -19.75))
        for i in range(9):
            door.panel(4.2+i*1.3, .5, .1, 3.7, DARK, .15)
    m.light(-2, -23.4, 3.9, 9, "ffd49a")
    m.light(-34, -25.2, 4, 9, "ffd49a")


def roof(m):
    inner = [(-15.9, -13.3), (16.2, -13.3), (16.2, 12.8), (-15.9, 12.8)]
    m.cap(inner, ROOF, "747b7e")
    m.cap(PLAN, WALK, GRATE, holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], WALK, GREY)
    # Free-standing glass screen with sloping head, open at both slots.
    runs = [[(-b, HY), (-HX, HY), (-HX, -HY), (a, -HY)],
            [(b, -HY), (HX, -HY), (HX, HY), (-a, HY)]]
    t = .45
    for run in runs:
        for p, q in zip(run, run[1:]):
            dx, dy = q[0]-p[0], q[1]-p[1]
            n = (dx*dx+dy*dy)**.5
            ix, iy = -dy/n*t, dx/n*t
            zp, zq = crown(*p), crown(*q)
            p2, q2 = (p[0]+ix, p[1]+iy), (q[0]+ix, q[1]+iy)
            m.quad((*p, ROOF), (*q, ROOF), (*q, zq), (*p, zp), BLUE)
            m.quad((*q2, WALK), (*p2, WALK), (*p2, zp), (*q2, zq), GREY)
            m.quad((*p, zp), (*q, zq), (*q2, zq), (*p2, zp), FIN)
            if m.detail:       # Pale posts read through the glazed head.
                w = m.wall(p, q)
                k = max(2, round(n/3))
                for i in range(1, k):
                    s = n*i/k
                    top = zp+(zq-zp)*i/k
                    w.panel(s, WALK+.4, .16, top-WALK-.4, GREY, .14)
        for end, sign in ((run[0], 1), (run[-1], -1)):
            y2 = end[1]-t if end[1] > 0 else end[1]+t
            z = crown(*end)
            ring = [(*end, WALK), (*end, z), (end[0], y2, z), (end[0], y2, WALK)]
            m.quad(*ring, GREY)
            m.quad(*ring[::-1], GREY)
    # Penthouse, supports and helipad.
    m.box(-.8, .4, ROOF, 17.2, 16.4, PAD-.55-ROOF, PLANT)
    m.box(-.7, .4, PAD-.55, 19, 18.6, .55, "b9bdbc")
    if m.detail:
        outer, ring = [], []
        for i in range(32):
            c, s = cos(tau*i/32), sin(tau*i/32)
            outer.append((-.7+5.6*c, .4+5.6*s)); ring.append((-.7+5*c, .4+5*s))
        m.cap(outer, PAD+.06, RED, holes=[ring[::-1]])
        frame = rectangle(-.7, .4, 17.6, 17.2)
        for p, q in zip(frame, frame[1:]+frame[:1]):
            m.beam((*p, PAD+.04), (*q, PAD+.04), .1, "e8e7df", 4)
    # Cooling plant below the pad, west and east of the penthouse.
    for x, y, w, d, top in [(-13.9, 4.5, 3.8, 5.6, 184.4), (-13.9, -8.2, 3.8, 6, 184.4),
                            (13.8, -.3, 2.8, 8.1, 183), (-5.8, 11.1, 5.4, 2.6, 183.6)]:
        m.box(x, y, ROOF, w, d, top-ROOF, PLANT)
        if m.detail:
            k = 3 if d > 4 else 1
            for i in range(k):
                m.column(x, y+(i-(k-1)/2)*d/k, top, .8, .25, DARK, 10)
    # Parked facade maintenance carriage on the grating.
    m.box(-3.4, -14.9, WALK, 11.5, 1.8, 1.6, PLANT)
    m.box(-7.6, -14.9, WALK+1.6, 3, 1.8, 1.2, GREY)
    # Obstruction beacons on the crown corners.
    for x, y in ((HX, HY), (-HX, -HY), (HX, -HY), (-HX, HY)):
        x, y = x-.24*(1 if x > 0 else -1), y-.24*(1 if y > 0 else -1)
        z = crown(x, y)
        m.column(x, y, z, .09, 1.2, GREY, 5)
        m.column(x, y, z+1.2, .22, .42, washed("ff4a36"), 6)


def build(m):
    m.sides(PLAN, 0, PLAN, ROOF, BLUE)
    for i in (1, 2, 3, 7, 8, 9):       # Slot linings
        p, q = PLAN[i], PLAN[i+1]
        w = m.wall(p, q)
        w.panel(w.length/2, 0, w.length, WALK, SLOTGLASS, .04)
        if m.detail and i in (2, 8):
            for f in range(FLOORS):
                w.panel(w.length/2, DECK+f*RISE-.16, w.length, .3, SPANDREL, .1)
    walls = m.walls(rectangle(0, 0, 2*HX, 2*HY))
    for side, w in enumerate(walls):
        facade(m, w, side)
    base(m, walls)
    roof(m)
