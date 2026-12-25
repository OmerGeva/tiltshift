"""Amazon re:Invent, 2121 8th Avenue, Seattle. A dark glass slab between two lower bays."""
from random import Random
from art import glass, metal, pavers, rectangle, warm, window

# Metres from the centre of the main shaft. +X east, +Y north.
# Zero is mid slope, 27.5 m above the survey datum.
PODIUM = [(-26.75, -25.4), (-19.65, -24.4), (-19.05, -30.8), (21.85, -25.4), (25.15, -21.2),
          (35.95, -8), (32.85, 15.6), (21.35, 25.5), (18.6, 20.3), (13.6, 20.3),
          (12.15, 34.3), (-16.65, 30.5), (-16.65, 25.8), (-32.65, 25)]

PLACE = dict(name="Amazon re:Invent", at=[-122.33873307, 47.61642664], group="building", angle=0,
             view=[0, 0, 74, 17.3, 60, 212], detail=60, anchor=[0, 0, 162],
             replace=[[(-26.75, -25.4), (-19.05, -30.8), (21.85, -25.4), (25.15, -21.2), (35.95, -8),
                       (32.85, 15.6), (21.35, 25.5), (12.15, 34.3), (-16.65, 30.5), (-32.65, 25)]],
             lot=dict(ground=[(-27.6, -26.3), (-19.3, -32), (22.4, -26.5), (26.1, -21.8), (37.05, -8.2),
                              (33.8, 16.1), (21.9, 26.7), (12.8, 35.5), (-17.4, 31.5), (-33.9, 26)],
                      surface="plaza"))

HX, HY = 20.75, 25.3                  # main shaft
SOFFIT, DECK, CROWN = 22., 149.8, 158.55
FLOORS = 31
RISE = (DECK-SOFFIT)/FLOORS
DECK_LOW, PARAPET = 15., 15.9         # podium roof
BAY = 25.3                            # outer face of the two side bays
BAYS = dict(east=137.6, west=145.85)

NIGHT = glass("394a57")
PANE = glass("3d4e5a")
WEST = glass("566975")
SEAM = metal("52626d")
FRAME = metal("20272c")
BRONZE = metal("66584c")
WHITE = metal("e3e6e3")
SILVER = metal("a9b2b4")
REDS = [metal(c) for c in ("7a302c", "8d3b32", "64282a", "9a4a3b")]
ROOF = "d3d5d0"
UNIT = "e3e4df"


def occupancy():
    """Scattered rooms on each face, never more than two together on a floor."""
    rng, rooms = Random(520), set()
    for k in range(4):
        for i in range(40):
            busy = rng.choice((.08, .16, .22, .3))
            for j in range(13):
                pair = (k, i, j-1) in rooms and (k, i, j-2) in rooms
                if rng.random() < busy and not pair:
                    rooms.add((k, i, j))
    return rooms


OCCUPIED = occupancy()


def room(j, i, k):
    """The same occupied bays at both levels of detail."""
    return (k, i, j) in OCCUPIED


def shade(j, i):
    return warm("5b5648") if (j+i) % 3 else window("4d5353")


def finned_face(m, w, k):
    """North and south. White fins beside narrow vents, staggered by floor."""
    n = 13
    step = w.length/n
    for i in range(FLOORS):
        z = SOFFIT+i*RISE
        shift = (0, .5, .22, .72)[i % 4]
        for j in range(n):
            s = (j+.5)*step
            if room(j, i, k):
                w.panel(s, z+.95, step-.5, RISE-1.35, shade(j, i), .05)
            t = (j+.12+shift*.8)*step
            if i < FLOORS-1:
                w.panel(t, z+.55, .42, RISE-1.1, WHITE, .16)
                if m.detail:
                    w.panel(t+.48, z+.55, .46, RISE-1.1, FRAME, .1)
        if m.detail:
            w.panel(w.length/2, z, w.length, .13, SEAM, .08)
    if m.detail:
        for j in range(1, n):
            w.panel(j*step, SOFFIT, .1, CROWN-1-SOFFIT, SEAM, .07)


def shaft(m):
    main = rectangle(0, 0, HX*2, HY*2)
    m.prism(main, SOFFIT, CROWN, NIGHT, cap=False)
    m.cap(main[::-1], SOFFIT, metal("4a5052"))
    m.cap(rectangle(0, 0, HX*2-.5, HY*2-.5), DECK, ROOF)
    inner = rectangle(0, 0, HX*2-.5, HY*2-.5)
    m.sides(inner[::-1], DECK, inner[::-1], CROWN, metal("6d7a80"))
    for a, b, c, d in zip(main, main[1:]+main[:1], inner, inner[1:]+inner[:1]):
        m.quad((*a, CROWN), (*b, CROWN), (*d, CROWN), (*c, CROWN), "b9cdca")
    walls = m.walls(main)
    for k, w in enumerate(walls):
        # Pale glass lip, continuous at the skyline.
        w.panel(w.length/2, CROWN-1.05, w.length, 1.05, glass("91b0ae"), .06)
        if k % 2 == 0:
            finned_face(m, w, k)
        else:
            shoulders(m, w, k)


def shoulders(m, w, k):
    """The parts of the main shaft visible past and above a side bay."""
    top = BAYS["east" if k == 1 else "west"]
    side = HY-20.7
    for edge in (side/2, w.length-side/2):
        for i in range(FLOORS):
            z = SOFFIT+i*RISE
            w.panel(edge, z+.55, .42, RISE-1.1, WHITE, .16)
            if m.detail:
                w.panel(edge, z, side, .13, SEAM, .08)
        # Bronze reveal in each recessed corner.
        s = side-.4 if edge < side else w.length-side+.4
        w.panel(s, SOFFIT, .75, top-SOFFIT, BRONZE, .12)
        if m.detail:
            for d in (-1.55, -.85, .85, 1.55):
                w.panel(edge+d, SOFFIT, .12, CROWN-1.1-SOFFIT, SILVER, .14)
    # Mechanical levels over the lower shoulder.
    for i in range(FLOORS):
        z = SOFFIT+i*RISE
        if z < top:
            continue
        w.panel(w.length/2, z, 41.4, .16, SEAM, .08)
        for j in range(13):
            if room(j, i, k):
                w.panel(side+(j+.5)*41.4/13, z+.95, 2.6, RISE-1.35, shade(j, i), .06)


def side_bay(m, name):
    east = name == "east"
    top = BAYS[name]
    x = (HX+BAY)/2*(1 if east else -1)
    ring = rectangle(x, 0, BAY-HX, 41.4)
    m.prism(ring, DECK_LOW, top, PANE if east else WEST, cap=ROOF)
    walls = m.walls(ring)
    face = walls[1 if east else 3]
    n = 26
    step = face.length/n
    floors = int((top-DECK_LOW)/RISE)
    rise = (top-1.1-DECK_LOW)/floors
    for i in range(floors):
        z = DECK_LOW+i*rise
        for j in range(n//2):
            if room(j, i, 1 if east else 3):
                face.panel((2*j+1)*step, z+.85, step*(1.1 if east else 1.75), rise-1.2, shade(j, i), .05)
        if m.detail:
            face.panel(face.length/2, z, face.length, .13, SEAM, .07)
    if east:
        maroon(m, face, n, step, rise, floors, top)
    else:
        for i in range(floors):
            z = DECK_LOW+i*rise
            for j in range(n):
                if ((j*2654435 ^ i*40503) >> 3) % 13 == 0:
                    face.panel(j*step+.35, z+.5, .22, rise-1, SILVER, .12)
        if m.detail:
            for j in range(1, n):
                face.panel(j*step, DECK_LOW, .1, top-DECK_LOW, SEAM, .08)
    face.panel(face.length/2, top-1.1, face.length, 1.1, REDS[2] if east else SEAM, .1)
    # Narrow glass returns with a bronze strip against the shaft.
    for r in (walls[0], walls[2]):
        for i in range(floors):
            z = DECK_LOW+i*rise
            if m.detail:
                r.panel(r.length/2, z, r.length, .2, SEAM, .06)
            if (i*7+(0 if r is walls[0] else 3)) % 11 < 2:
                r.panel(r.length/2, z+.7, 2.2, rise-1.1, shade(1, i), .05)
        inner = (r is walls[0]) == east
        r.panel(.55 if inner else r.length-.55, DECK_LOW, 1.1, top-DECK_LOW, BRONZE, .09)


def maroon(m, face, n, step, rise, floors, top):
    """Metal panels in broken vertical runs with glass slots between them."""
    rng = Random(2121)
    for j in range(n):
        i = -rng.randrange(0, 3)
        while i < floors:
            run = rng.choice((2, 3, 3, 4, 5))
            a, b = max(i, 0), min(i+run, floors)
            if b > a:
                z = DECK_LOW+a*rise
                wide = .86 if j % 2 else .66
                s = j*step+wide/2
                paint = REDS[rng.randrange(4)]
                h = (b-a)*rise-.18
                face.panel(s, z, wide, h, paint, .16)
                if m.detail:
                    p, q = face.pt(s+wide/2, z, .16), face.pt(s+wide/2, z, .5)
                    m.quad(p, q, (q[0], q[1], z+h), (p[0], p[1], z+h), REDS[1])
                    m.quad(q, p, (p[0], p[1], z+h), (q[0], q[1], z+h), REDS[2])
            i += run+rng.choice((0, 0, 1, 1, 2))


def under_shaft(m):
    """Open level between podium terraces and the raised shaft."""
    m.prism(rectangle(0, 0, 36, 43.5), DECK_LOW, SOFFIT, glass("2c3a40"), cap=False)
    for y in (-HY+.8, HY-.8):
        for x in (-19.4, -6.6, 6.6, 19.4):
            m.box(x, y, DECK_LOW, .8, .8, SOFFIT-DECK_LOW, WHITE, top=False, bottom=False)
    for k, w in enumerate(m.walls(rectangle(0, 0, 36, 43.5))):
        if k % 2:
            continue
        for j in range(9):
            if (j*4+k) % 9 in (0, 2, 5):
                w.panel((j+.5)*4, DECK_LOW+.5, 3.2, 4.4, warm("7a6a50"), .06)
        if m.detail:
            for j in range(10):
                w.panel(min(max(j*4, .1), 35.9), DECK_LOW, .16, SOFFIT-DECK_LOW, FRAME, .1)


def podium(m):
    m.prism(PODIUM, 0, PARAPET, glass("3d5158"), cap=False)
    m.cap(PODIUM, DECK_LOW, pavers("b9b6ad"))
    rng = Random(20)
    for k, w in enumerate(m.walls(PODIUM)):
        L = w.length
        inner = k in (7, 8, 9)
        if m.detail:
            w.box(L/2, PARAPET-.75, L, .5, .8, WHITE, -.05)
            w.box(L/2, 5.9, L, .5, .5, WHITE, -.05)
        else:
            w.panel(L/2, PARAPET-.75, L, .8, WHITE, .2)
            w.panel(L/2, 5.9, L, .5, WHITE, .2)
        w.panel(L/2, 0, L, 5.9, metal("353a3a"), .05)
        bays = max(1, round(L/5.2))
        for j in range(bays):
            s = (j+.5)*L/bays
            on = (j*5+k*3) % 7 in (0, 2, 5)
            w.panel(s, .45, L/bays-1.1, 4.3, warm("776750") if on else glass("4a5c60"), .1)
            if not inner and (j*3+k) % 5 in (1, 4):
                w.panel(s, 7.1, L/bays*.72, 6.6, warm("5f5b4e"), .07)
            if m.detail:
                for t in (-.25, 0, .25):
                    w.panel(s+t*(L/bays-1.1), .45, .1, 4.3, FRAME, .15)
                if on and L > 9:
                    m.light(*w.pt(s, 4.6, .9), 4.6, "ffd2a0")
        # Uneven white blades, close together in places.
        s = .2
        while s < L-.1:
            if m.detail:
                w.box(s, 6.4, .2, .5, PARAPET-7.1, WHITE, .22, top=False)
            else:
                w.panel(s, 6.4, .34, PARAPET-7.1, WHITE, .3)
            s += (1 if m.detail else 1.6)* rng.choice((.85, 1.25, 1.6, 2.1))
    # Open frame across the north-east notch.
    a, b = (21.35, 25.5), (13.05, 25.6)
    for z in (PARAPET-.35, 6.1):
        m.beam((*a, z), (*b, z), .28, WHITE, 4)
    for t in (.25, .5, .75):
        x, y = a[0]+(b[0]-a[0])*t, a[1]
        m.beam((x, y, PARAPET-.35), (x, 20.3, PARAPET-.35), .18, WHITE, 4)
        if m.detail:
            m.beam((x, y, 6.1), (x, y, PARAPET-.35), .1, WHITE, 4)


def canopy_and_bridge(m):
    # Thin canopy above the garden walk on the west.
    p, q = (-32.05, 20.7), (-28.15, -17.4)
    ring = [p, (p[0]-2.5, p[1]-.25), (q[0]-2.5, q[1]-.25), q]
    m.prism(ring, 6.25, 6.6, SILVER, cap="aeb8b6", bottom=True)
    # Short bridge toward the separate low building.
    a, b = (-30.2, 25.1), (-37.2, 31)
    w = m.wall(a, b)
    s = w.length/2
    w.box(s, 6.9, w.length, 3.3, .35, SILVER, 0)
    w.box(s, 7.25, w.length, 3, 2.6, glass("60777c"), 0, top=False)
    w.box(s, 9.85, w.length, 3.3, .35, WHITE, 0)
    if m.detail:
        for j in range(6):
            for out in (-1.53, 1.53):
                w.box(.2+j*(w.length-.4)/5, 7.25, .14, .08, 2.6, WHITE, out)


def terrace(m):
    """Seats and planting on the broad eastern podium roof."""
    if not m.detail:
        return
    green = "667f4e"
    for x, y, w, d in [(28.2, 14.8, 4.6, 1.3), (32.2, -6.5, 1.2, 7), (28, -14.2, 1.2, 4.5),
                       (31.8, 8, 1.1, 6), (-28.6, 14, 1.1, 9), (-26.8, -4, 1.1, 9), (-4, 29.2, 9, 1)]:
        m.box(x, y, DECK_LOW, w, d, .55, "8d8a80", top=green, bottom=False)
    for i in range(5):
        x, y = 28.4+(i % 2)*1.9, -9.6+i*4.6
        m.column(x, y, DECK_LOW, .5, .72, "e7e3d8", 7)
        m.box(x-.95, y, DECK_LOW, .45, .45, .45, "9a5a42", bottom=False)
        m.box(x+.95, y, DECK_LOW, .45, .45, .45, "9a5a42", bottom=False)


def well(m, x0, x1, y0, y1, top, sunk):
    """Screened equipment enclosure with a dark open centre."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    ring, hole = rectangle(x, y, w, d), rectangle(x, y, w-1, d-1)
    m.sides(ring, DECK, ring, top, UNIT)
    m.cap(ring, top, "f0f0eb", [hole[::-1]])
    m.sides(hole[::-1], top-sunk, hole[::-1], top, "8b9495")
    m.cap(hole, top-sunk, "59656a")
    if m.detail:
        for j in range(1, 6):
            m.box(x, y0+j*d/6, top-sunk, w-1.4, .3, .5, "8f999b", bottom=False)


def plant(m):
    # Outlines and tops follow the 2021 survey.
    well(m, -15.55, -4.55, -11.6, -.6, 159.27, 1.5)
    well(m, -.05, 9.15, .2, 11.2, 157.57, 1.5)
    m.box(-2.9, 5.7, DECK, 5.7, 11, 4.1, "c6c9c4", top=UNIT, bottom=False)
    m.box(2.35, -5.45, DECK, 13.6, 11.3, 4.6, "cfd1cc", top="dedfda", bottom=False)
    m.box(-18.4, -15.75, DECK, 3.3, 10.7, 4.3, "bdc2bf", top=UNIT, bottom=False)
    m.box(-15, -19.3, DECK, 3.5, 2.4, 1.85, "a9afad", top=UNIT, bottom=False)
    # Two round cooling fans in the south-east unit.
    cx, cy, top = 10.75, -17.65, 157.2
    m.box(cx, cy, DECK, 9, 8.9, top-DECK, "d8dad5", top="eceeea", bottom=False)
    for dx in (-2.15, 2.15):
        m.column(cx+dx, cy, top, 1.8, .4, "a8afad", 14 if m.detail else 8, cap="4b565a")
        if m.detail:
            m.box(cx+dx, cy, top+.4, 3, .3, .08, "9da5a4", bottom=False)
            m.box(cx+dx, cy, top+.4, .3, 3, .08, "9da5a4", bottom=False)
    # Long pipe rack to the east.
    duct = metal("a3abab")
    m.rail([(9.2, -1.6, 152.8), (13.5, -1.6, 152.8), (13.5, -9.5, 152.8)], .4, duct, 5)
    if m.detail:
        for x, y in [(-14.5, 8), (-11.8, 13), (-7.3, 15), (13, 6.2), (15.8, 13), (-3, -17), (2.5, -20)]:
            m.box(x, y, DECK, 1.7, 1.4, 1.2, "a4aba9", top="d0d3cf", bottom=False)
    crane(m)


def crane(m):
    """Parked window-washing crane, the slim diagonal seen from above."""
    pale = metal("dfe2df")
    foot, head = (1.25, -6.4), (-13.05, 13.9)
    m.column(*foot, 154.4, .9, 4.1, pale, 8)
    m.beam((*foot, 158.95), (*head, 158.4), .42, pale, 5)
    m.beam((*foot, 158.95), (2.4, -8, 158.95), .7, metal("8f9998"), 5)
    m.beam((*head, 158.4), (*head, 151.1), .1, pale, 4)
    m.box(*head, 150.2, 2.6, 1, 1.1, SILVER, .95)


def build(m):
    podium(m)
    under_shaft(m)
    shaft(m)
    side_bay(m, "east")
    side_bay(m, "west")
    canopy_and_bridge(m)
    terrace(m)
    plant(m)
