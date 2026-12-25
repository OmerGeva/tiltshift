"""The main building of Mantralaya on Madam Cama Road, Mumbai.

Four wings around a covered court. The finned street front looks southwest,
on the negative Y side. Storeys and roof heights are estimates.
"""
from art import ashlar, glass, metal, rectangle, standing_seam, warm


PLACE = dict(name="Mantralaya Main Building", at=[72.8270833, 18.9273464], angle=-31.2,
             group="attraction", view=[0, -4, 13, 18.35, 57, 8], detail=60,
             replace=[[(-50.1, -28.1), (50.1, -28.1), (50.1, -7.9), (40.7, -7.9),
                       (40.7, 15.6), (47.4, 15.6), (47.4, 26.2), (40.7, 26.2),
                       (40.7, 28.4), (-35.9, 28.4), (-35.9, 26.2), (-50.1, 26.2)]],
             lot=dict(ground=[(-51.2, -29.4), (-13.4, -29.4), (-13.4, -43.4), (13.4, -43.4),
                              (13.4, -29.4), (51.2, -29.4), (51.2, -6.9), (48.4, -6.9),
                              (48.4, 27.2), (41.4, 27.2), (41.4, 28.5), (-38.4, 28.5),
                              (-38.4, 27.2), (-51.2, 27.2)], surface="plaza"))

G, F = 4.2, 3.8                 # ground storey and typical storey
SLAB = G + 5*F                  # the long canopy under the top storey
ROOF = SLAB + F + .35
WHITE = "ebe7da"
SHADE = "d0cbbb"        # recessed wall behind the fins
TRIM = "f5f2e8"
STONE = ashlar("c4a67c")
GRANITE = ashlar("9c8f86")
STEP = "87706a"
DECK = "c9c5b8"
PANE = glass("3f5c69")
BLUE = glass("47809a")
ROOM = warm("93866e")
ALUMINIUM = standing_seam("98a5a8")
FASCIA = metal("6f797d")
PLANT = "a4a7a3"
TANK = "25282b"

WINGS = [  # outer rings, counterclockwise
    rectangle(0, -18, 100.2, 20.2),       # street front
    rectangle(-43, 9.15, 14.2, 34.1),     # west
    rectangle(33.9, 10.25, 13.6, 36.3),    # east
    rectangle(-4.4, 22.4, 63.0, 12.0),    # rear
]


def occupied(face, floor, bay):
    return (face*7 + floor*11 + bay*5 + floor*bay*3 + bay*bay) % 19 < 3


def window(m, w, s, z, wide, high, key, out=.05):
    on = occupied(*key)
    w.panel(s, z, wide, high, ROOM if on else BLUE if sum(key) % 3 == 0 else PANE, out)
    if m.detail:
        w.panel(s, z, .09, high, TRIM, out+.05)


def fins(m, w, start, end, n, face, key=0):
    """Deep vertical fins over four storeys, with a thin shelf at each floor."""
    z0, z1, pitch = G, G+4*F, (end-start)/n
    mid, width = (start+end)/2, end-start
    w.panel(mid, z0, width, z1-z0, SHADE, .02)
    for k in range(4):
        for i in range(n):
            window(m, w, start+pitch*(i+.5), G+k*F+1.25, 1.02, 1.95, (face, k+1, i+key), .06)
            if m.detail:
                w.panel(start+pitch*(i+.5), G+k*F+.35, 1.15, .62, TRIM, .055)
        if k:
            w.box(mid, G+k*F-.08, width, .62, .16, TRIM, .31)
    for i in range(n+1):
        w.box(start+pitch*i, z0-.05, .22, 1.02, z1-z0+.05, TRIM, .51, top=False)
    w.box(mid, z1, width+.24, 1.12, .28, TRIM, .55)
    w.box(mid, z0-.75, width+.24, 1.2, .75, TRIM, .6)


def body(m):
    for i, r in enumerate(WINGS):
        if i:
            m.prism(r, 0, G-.1, STONE, cap=False)
            m.prism(r, G-.1, SLAB, WHITE, cap=False)
            m.prism(r, SLAB, ROOF, WHITE, cap=DECK)
        else:
            m.prism(r, 0, G-.1, STONE, cap=False)
            m.prism(r, G-.1, SLAB, WHITE, cap=False)
    # Stair block on the east side.
    m.box(44, 20.9, 0, 6.8, 10.4, SLAB-.2, WHITE, top=DECK, bottom=False)
    # The continuous canopy, deepest along the street.
    m.box(0, -18.45, SLAB, 103.4, 23.4, .3, TRIM)
    m.box(0, -14, SLAB+.3, 11.1, 11.4, ROOF-SLAB-.3, WHITE, top=DECK, bottom=False)
    # Top storey. The bays beside the tower sit back and lower.
    for t in (-1, 1):
        m.box(t*33.3, -18.1, SLAB+.3, 33.4, 19.6, ROOF-SLAB+.85, WHITE, top=DECK, bottom=False)
        m.box(t*11.1, -17.3, SLAB+.3, 11.1, 18, ROOF-SLAB-.3, WHITE, top=DECK, bottom=False)


def street(m):
    w = m.wall((-50.1, -28.1), (50.1, -28.1))
    c = w.length/2
    for t in (-1, 1):
        a, b = (c-42.6, c-6.1) if t < 0 else (c+6.1, c+42.6)
        fins(m, w, a, b, 18, 0, 0 if t < 0 else 23)
        pitch = 36.5/18
        for i in range(18):
            s = a+pitch*(i+.5)
            window(m, w, s, G+4*F+1.25, 1.02, 1.85, (0, 5, i+(t > 0)*23))
            window(m, w, s, 1.3, 1.05, 1.95, (0, 0, i+(t > 0)*23))
        for k in range(1, 6):          # single window at each blank end
            window(m, w, c+t*46.4, G+(k-1)*F+1.25, 1.15, 1.95, (0, k, 50+t))
        top = m.wall((-50.1, -27.9), (50.1, -27.9))
        for i in range(12):
            window(m, top, c+t*(18.2+i*2.62), SLAB+1.2, 1.12, 1.95, (0, 6, 20+t*(i+1)))
        top.box(c+t*33.3, SLAB+3.3, 33.4, .75, .13, TRIM, .37)
        back = m.wall((-50.1, -26.3), (50.1, -26.3))
        for i in range(5):
            window(m, back, c+t*(6.9+i*2.13), SLAB+1.05, .92, 1.8, (0, 7, 20+t*(i+1)))
        back.box(c+t*11.1, SLAB+3.05, 11.1, .7, .13, TRIM, .35)


def tower(m):
    y = -28.45
    m.box(0, y+4, 0, 11.6, 9.6, SLAB, WHITE, top=False, bottom=False)
    m.box(0, y+4, SLAB+.3, 10.8, 9.2, 5.35, WHITE, top=DECK, bottom=False)
    w = m.wall((-5.8, y-.8), (5.8, y-.8))
    c = w.length/2
    # Entrance and five narrow slots, set in a raised central frame.
    w.panel(c, G, 5.2, 3.15, glass("4b5a5d"), .05)
    w.box(c, G+3.2, 6.1, .8, .22, TRIM, .4)
    for u in (-3.0, 3.0):
        w.box(c+u, G, .36, .5, 5*F, TRIM, .2, top=False)
    for k in range(1, 5):
        for i in range(5):
            window(m, w, c+(i-2)*1.08, G+k*F+.75, .58, 2.2, (4, k, i), .04)
    if m.detail:
        for i in range(6):
            w.box(c+(i-2.5)*1.08, G+F+.3, .22, .34, 4*F-.3, TRIM, .15, top=False)
    head = m.wall((-5.4, y-.6), (5.4, y-.6))
    for i in range(5):
        window(m, head, 5.4+(i-2)*.86, SLAB+1.05, .5, 1.85, (4, 6, i), .06)
    if m.detail:
        head.box(5.4, SLAB+.72, 5, .34, .16, TRIM, .17)
        head.box(5.4, SLAB+3.05, 5, .34, .16, TRIM, .17)
    # Open balustrade of small piers.
    z = SLAB+5.65
    ring = rectangle(0, y+4, 10.8, 9.2)
    for w in m.walls(ring):
        if m.detail:
            n = 9
            for i in range(n):
                w.box(w.length*(i+.5)/n, z, .24, .24, .8, TRIM, -.15, top=False)
        w.box(w.length/2, z+.8, w.length, .34, .2, TRIM, -.17)
    # Upper stage with a blank sign panel, railing and flag.
    top = z+4.6
    m.box(0, y+3.9, z-.02, 6.0, 5.8, 4.62, WHITE, top=DECK, bottom=False)
    m.box(-5.7, y+9.6, z-1.2, 6.6, 6.2, 4.9, WHITE, top=DECK, bottom=False)
    m.box(4.6, y+9.6, z-1.2, 4.2, 6.2, 4.9, WHITE, top=DECK, bottom=False)
    sign = m.wall((-3, y+1), (3, y+1))
    sign.box(3, top-1.65, 4.4, .16, 1.15, metal("a7aaa7"), .1)
    rail = rectangle(0, y+3.9, 5.7, 5.5)
    for a, b in zip(rail, rail[1:]+rail[:1]):
        for h in (.55, 1.1):
            m.wire((*a, top+h), (*b, top+h), .035, TRIM)
        for i in range(5 if m.detail else 1):
            p = [a[k]+(b[k]-a[k])*i/(5 if m.detail else 1) for k in (0, 1)]
            m.wire((*p, top), (*p, top+1.1), .035, TRIM)
    px, py = 0, y+3.9
    m.column(px, py, top, .13, 10.6, "eceae4", 6, .08)
    for i, color in enumerate(("2d7a45", "f4f2ea", "e98a3c")):
        zz = top+7.15+i*.95
        for a, b in (((.12, 0), (2.2, -.28)), ((2.2, -.28), (4.2, .1))):
            q = [(px+a[0], py+a[1], zz-a[0]*.13), (px+b[0], py+b[1], zz-b[0]*.13)]
            up = [(p[0], p[1], p[2]+.95) for p in q]
            m.quad(q[0], q[1], up[1], up[0], color)
            m.quad(q[1], q[0], up[0], up[1], color)


def sides(m):
    """Plainer regular bays on the other elevations. Counts are estimates."""
    runs = [((-50.1, -7.9), (-50.1, -28.1), 7, 1), ((-50.1, 26.2), (-50.1, -7.9), 14, 2),
            ((50.1, -28.1), (50.1, -7.9), 7, 3), ((40.7, -7.9), (40.7, 15.7), 9, 5),
            ((40.7, 28.4), (-35.9, 28.4), 30, 6), ((-35.9, 26.2), (-50.1, 26.2), 5, 7)]
    for a, b, n, face in runs:
        w = m.wall(a, b)
        pitch = w.length/n
        for k in range(7):
            z = 1.3 if k == 0 else G+(k-1)*F+1.25
            if k == 6 and face in (1, 3):
                continue
            for i in range(n):
                window(m, w, pitch*(i+.5), z, 1.15, 1.9, (face, k, i))
        if m.detail:
            for k in range(1, 6):
                w.box(w.length/2, G+(k-1)*F+3.25, w.length-1.2, .4, .12, TRIM, .2)
        if face not in (1, 3):
            w.box(w.length/2, SLAB, w.length, 1.0, .25, TRIM, .5)
    for x, flip, face in ((-50, 0, 1), (50, 1, 3)):
        a, b = (x, -8.3), (x, -27.9)
        w = m.wall(b, a) if flip else m.wall(a, b)
        for i in range(6):
            window(m, w, w.length*(i+.5)/6, SLAB+1.2, 1.12, 1.95, (face, 6, i))
    w = m.wall((47.4, 15.7), (47.4, 26.1))
    for k in range(5):
        window(m, w, w.length/2, G+(k-.5)*F+1.2, 1.5, 1.4, (8, k, 1))


def court_roof(m):
    """A shallow metal gable lifted over the court on a banded fascia."""
    x0, x1, y0, y1, ridge = -38.2, 29.4, -10.4, 18.6, 4.1
    low, high = ROOF+4.4, ROOF+8.6
    m.prism([(x0+1.2, y0+1.2), (x1-1.2, y0+1.2), (x1-1.2, y1-1.2), (x0+1.2, y1-1.2)],
            ROOF-1, low-.9, glass("5b686c"), cap=False)
    m.prism([(x0+.6, y0+.6), (x1-.6, y0+.6), (x1-.6, y1-.6), (x0+.6, y1-.6)],
            low-1.6, low-.75, PLANT, cap=False, bottom=True)
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], low-.75, low, FASCIA, cap=False, bottom=True)
    a, b, c, d = (x0, y0, low), (x1, y0, low), (x1, y1, low), (x0, y1, low)
    e, f = (x0, ridge, high), (x1, ridge, high)
    m.quad(a, b, f, e, ALUMINIUM)
    m.quad(c, d, e, f, ALUMINIUM)
    m.tri(b, c, f, PLANT)
    m.tri(d, a, e, PLANT)
    if m.detail:
        for i in range(1, 22):
            x = x0+(x1-x0)*i/22
            m.wire((x, y0, low+.04), (x, ridge, high+.04), .04, "b9c3c5")
            m.wire((x, y1, low+.04), (x, ridge, high+.04), .04, "b9c3c5")


def rooftop(m):
    # Open white frame in front of the cooling plant.
    z = ROOF
    for t in (-1, 1):
        a, b = 9.2, 29.5
        mid, width = t*(a+b)/2, b-a
        m.box(mid, -14.2, z+2.75, width, .5, .75, TRIM)
        for i in range(9):
            m.box(t*(a+width*i/8), -14.2, z, .55, .5, 2.75, TRIM, top=False, bottom=False)
        for i in range(8 if m.detail else 4):
            step = width/(8 if m.detail else 4)
            m.box(t*(a+step*(i+.5)), -12.6, z, 1.65 if m.detail else 3.4, .9, 1.75, PLANT, bottom=False)
        # Lift and stair houses at both ends of the court.
        m.box(t*33.8, -13.2, z, 8.2, 7.2, 6.5, WHITE, top=DECK, bottom=False)
        m.box(t*31.9, -12.4, z+6.5, 3.6, 4.2, 1.2, WHITE, top=DECK, bottom=False)
        m.box(t*39.4, -13.2, z, 3.1, 5.2, 3.2, WHITE, top=DECK, bottom=False)
        w = m.wall((t*33.8-4.1, -16.8), (t*33.8+4.1, -16.8))
        w.panel(6.1, z+3.7, 1, .7, PANE)
    m.box(25.5, 22.2, z, 6, 5, 6.2, WHITE, top=DECK, bottom=False)
    top = z+.85
    for i in range(8):
        m.column(-47.6+(i % 4)*2.3, -14.6-(i//4)*2.4, top, .98, 2.3, TANK, 10 if m.detail else 6, .9)
    for x, y, w, d, h in ((-41.4, -23, 2.6, 2.1, 1.6), (-31.6, -24, 2, 1.7, 1.5),
                          (40.8, -22, 2.8, 2, 1.7), (44.7, -14.8, 3.4, 1.3, 1.3)):
        m.box(x, y, top, w, d, h, PLANT, bottom=False)
    m.box(35.2, 6, z, 1.2, 18, 1.1, PLANT, bottom=False)
    m.box(-42.2, 8, z, 1.2, 15, 1.1, PLANT, bottom=False)
    for i in range(3 if m.detail else 0):
        m.box(-45.6, 1+i*7, z, 2.2, 2.4, 1.5, PLANT, bottom=False)
        m.box(-17+i*13, 23.6, z, 3, 2, 1.5, PLANT, bottom=False)


def stairs(m):
    """The broad stone flight and landing at the raised entrance."""
    front = -29.25
    m.box(0, front-2.6, 0, 12.4, 5.2, G, GRANITE, top=STEP, bottom=False)
    n = 14 if m.detail else 5
    y0, run = front-5.2, 8.4
    for i in range(n):
        h = G*(n-i)/(n+1)
        d = run/n
        y = y0-d*(i+.5)
        m.box(0, y, 0, 24, d, h, STEP, bottom=False)
    for t in (-1, 1):
        m.box(t*9.1, front-4.5, 0, 5.8, 1.4, G+.8, GRANITE, bottom=False)
        m.box(t*6.45, front-2.1, G-.05, .5, 4.1, .9, GRANITE, bottom=False)
        # Sloping side wall of the flight.
        x0, x1 = sorted((t*12, t*12.6))
        near, far = y0-run, y0+.2
        lo, hi = .6, G+.8
        ring = [(x0, near), (x1, near), (x1, far), (x0, far)]
        cap = [(*p, h) for p, h in zip(ring, (lo, lo, hi, hi))]
        for i in range(4):
            j = (i+1) % 4
            m.quad((*ring[i], 0), (*ring[j], 0), cap[j], cap[i], GRANITE)
        m.quad(*cap, GRANITE)
        m.light(t*7.4, -30.2, 5.2, 7.5, "ffe2b4")
        for x in (17, 27, 37):
            m.light(t*x, -30.6, 5.4, 8.5, "fff0d2")


def build(m):
    body(m)
    street(m)
    tower(m)
    sides(m)
    court_roof(m)
    rooftop(m)
    stairs(m)
