"""605 Third Avenue, looking along the cross streets from Third."""
from art import glass, metal, warm, window

PLACE = dict(name="605 Third Avenue", at=[-73.975078224, 40.74894963],
             angle=-29, group="building", detail=110,
             replace=[[-2.4, .9, 6, 6]], anchor=[-7, 0, 166.5],
             view=[-6, 0, 81, 17.48, 54, 71])

FRAME = metal("252832")
EDGE = metal("666773")
SPANDREL = glass("273745")
ROOF = metal("858989")
PANES = [glass(c) for c in ("476178", "526b80", "41576a")]
LIGHTS = [window("64798a"), warm("827975")]


def facade(m, a, b, low, high, seed):
    wall = m.wall(a, b)
    length = wall.length
    middle = length / 2
    bays = round(length / 2.96)
    pitch = length / bays
    wall.panel(middle, low, length, high-low, SPANDREL, 0)
    if low == 0:
        wall.panel(middle, .18, length, 5.55, glass("27333a"), .06)
        for i in range(0, bays+1, 2):
            wall.box(i*pitch, 0, .46, .42, 6.05, FRAME, .14)
    for floor in range(1, 43):
        z = 6 + (floor-1)*3.6
        if z < low-.1 or z+3 > high:
            continue
        if floor == 27:
            for j in range(4 if m.detail else 1):
                wall.panel(middle, z+.35+j*.67, length, .34 if m.detail else 2.6, FRAME, .07)
            continue
        if not m.detail:
            wall.panel(middle, z+.23, length, 2.14, PANES[0], .055)
        for i in range(bays):
            code = (floor*571 + i*233 + seed*137 + i*floor*37) % 997
            lit = code % 17 < 3
            if lit or m.detail:
                tint = LIGHTS[code % 2] if lit else PANES[code % 3]
                wall.panel((i+.5)*pitch, z+.23, pitch-.16, 2.14, tint, .12 if lit else .055)
        if m.detail:
            wall.panel(middle, z+2.4, length, .09, EDGE, .09)
    base = max(6, low)
    for i in range(bays+1):
        if m.detail:
            wall.box(i*pitch, base, .17, .31, high-base, FRAME, .15)
            wall.panel(i*pitch, base, .085, high-base, EDGE, .32)
            if i < bays:
                wall.panel((i+.5)*pitch, base, .065, high-base, FRAME, .16)
        else:
            wall.panel(i*pitch, base, .17, high-base, FRAME, .2)
    wall.box(middle, high-.52, length, .45, .52, FRAME, .06)


def build(m):
    # Trace each exposed run from its adjoining terrace up to its own roof.
    south = [(-32.5,-14.8), (-25.2,-14.8), (-18.2,-14.8), (18,-14.8)]
    north = [(x,14.8) for x,y in south]
    runs = [
        (0,158.9,[north[0],south[0],south[1]]),
        (0,158.9,[north[1],north[0]]),
        (38.5,158.9,south[1:3]), (37.5,158.9,north[2:0:-1]),
        (46.2,158.9,[south[2],south[3],north[3],north[2]]),
        (0,38.5,[south[1],(-25.2,-29.3),(-3.4,-29.3)]),
        (23.1,38.5,[(-3.4,-29.3),(-3.4,-20.6)]),
        (0,23.1,[(-3.4,-29.3),(25.3,-29.3),(25.3,-20.6)]),
        (0,37.5,[(25.3,20.5),(25.3,29.5),(-25.2,29.5),north[1]]),
        (38.5,46.2,[south[2],(-18.2,-20.6),(-3.4,-20.6)]),
        (23.1,46.2,[(-3.4,-20.6),(25.3,-20.6)]),
        (0,46.2,[(25.3,-20.6),(25.3,20.5)]),
        (37.5,46.2,[(25.3,20.5),(-18.2,20.5),north[2]])]
    for seed, (low, high, points) in enumerate(runs):
        for i, (a,b) in enumerate(zip(points, points[1:])):
            facade(m, a, b, low, high, seed*7+i)
    terraces = [
        (23.1,[(-3.4,-29.3),(25.3,-29.3),(25.3,-20.6),(-3.4,-20.6)]),
        (38.5,[(-25.2,-29.3),(-3.4,-29.3),(-3.4,-20.6),(-18.2,-20.6),south[2],south[1]]),
        (37.5,[north[1],north[2],(-18.2,20.5),(25.3,20.5),(25.3,29.5),(-25.2,29.5)]),
        (46.2,[south[2],(-18.2,-20.6),(25.3,-20.6),(25.3,20.5),(-18.2,20.5),north[2],north[3],south[3]]),
        (158.9,[south[0],south[3],north[3],north[0]])]
    for z, ring in terraces:
        m.cap(ring, z, ROOF)
    # A screened plant room with blade vents and a narrow coping.
    m.box(-7.1,.1,158.9,22.4,15.8,7.3,metal("505964"),bottom=False)
    m.box(-7.1,.1,166.2,22.7,16.1,.3,EDGE)
    if m.detail:
        for w in m.walls([(-18.3,-7.8),(4.1,-7.8),(4.1,8),(-18.3,8)]):
            for i in range(10):
                w.panel(w.length/2,159.6+i*.57,w.length-.8,.28,FRAME,.08)
            for i in range(1,5):
                w.box(w.length*i/5,159,.21,.28,7.2,EDGE,.09)
        for x in (-13,-7,-1):
            m.column(x,0,166.5,2,.2,FRAME,16)
            m.column(x,0,166.7,1.6,.08,metal("606a70"),16)
    # Deep bronze portal around the glass doors.
    for y in (-3.6,3.6):
        m.box(-32.83,y,.12,.13,6.8,5.45,warm("b58c59"))
        if m.detail:
            for j in range(-2,3):
                m.box(-32.97,y+j*1.3,.1,.09,.07,5.5,metal("977a56"))
    for y in (-14.65,-7.2,0,7.2,14.65):
        m.box(-33,y,0,1.2,.82,6,FRAME)
    m.box(-33,0,5.65,1.6,29.9,.58,FRAME)
    m.box(-33.67,0,5.52,.16,14.2,.13,warm("ffe5af"))
