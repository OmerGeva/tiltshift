"""Necco Street Garage, 10 Necco Street, Fort Point, Boston.

A 1994 precast parking structure in rose aggregate and pale concrete. The
outline, roof ramps, stair tower and low north deck come from Boston's 3D
survey. Bay rhythm, panels, rails, cars and lamps are drawn for this map.
"""
from art import ashlar, glass, lit, metal, window

PLACE = dict(name="Necco Street Garage", at=[-71.0506977, 42.348858], angle=-29.85,
             group="building", view=[0, -12, 10, 18.6, 58, 12], detail=52,
             # One tight outline, clear of the alley warehouses and 15 Necco Street.
             replace=[[(-19.2, -37.1), (19.5, -37.1), (20.3, 23), (20.3, 33), (1.3, 33),
                       (1.3, 39.9), (-19.4, 39.9), (-19.4, 13)]])

ROSE = "bd9385"
PANEL = "b08477"
PALE = "d6c8b8"
JOINT = "dccfc2"
DECK = "b0aa9e"
FLOOR = "77736b"
SOFFIT = "5b5954"
CORE = "34363a"
ROOF = "62666a"
GREEN = metal("47796b")
LAMP = lit("f3e6c0")
PANE = glass("33464a")
ROOM = window("e9c98c")
CARS = ("e6e7e6", "33383f", "8d949a", "50616f", "f0f0ec", "8f4a45", "25282d", "b9bdbf")

STOREY = 3.1
SOUTH, NORTH = -22.8, 23.34     # the two ends of the sloping aisles
LOW, TURN, HIGH = 18.1, 19.57, 21.5


def ramp(y, end):
    t = min(1, max(0, (y-SOUTH)/(NORTH-SOUTH)))
    return TURN+(end-TURN)*t


def west(x, y): return ramp(y, LOW)
def east(x, y): return ramp(y, HIGH)
def north(x, y): return LOW


def strip(w, s0, s1, z0, z1, lo, hi, tint, out=0.):
    """A facade rectangle whose long edges follow the parking ramp."""
    w.model.quad(w.pt(s0, z0+lo, out), w.pt(s1, z1+lo, out),
                 w.pt(s1, z1+hi, out), w.pt(s0, z0+hi, out), tint)


def shelf(w, s0, s1, z0, z1, near, far, tint, up=True):
    p = [w.pt(s0, z0, near), w.pt(s1, z1, near), w.pt(s1, z1, far), w.pt(s0, z0, far)]
    w.model.quad(*(p if up else p[::-1]), tint)


def bay(w, s0, s1, top, squares, base, seed):
    """Open parking floors behind six precast spandrels."""
    m = w.model
    # Spandrels break where the roof ramp becomes a level turn.
    z0, z1 = top(*w.xy(s0)), top(*w.xy(s1))
    for k in range(6):
        a, b = z0-k*STOREY, z1-k*STOREY
        strip(w, s0, s1, a, b, -.65, .85, PALE)
        shelf(w, s0, s1, a+.85, b+.85, 0, -.28, PALE)
        shelf(w, s0, s1, a-.65, b-.65, 0, -2.2, SOFFIT, False)
        if k:
            shelf(w, s0, s1, a, b, -.28, -2.2, FLOOR)
            # Rose aggregate fields. The parapet above them is plain.
            edges = [s0+.25]+[q for s in squares for q in (s-.68, s+.68)]+[s1-.25]
            for i in range(0, len(edges), 2):
                if edges[i+1]-edges[i] > 1.2:
                    strip(w, edges[i]+.12, edges[i+1]-.12, *(a+(b-a)*(q-s0)/(s1-s0) for q in edges[i:i+2]),
                          -.42, .6, PANEL, .035)
            if m.detail:
                for s in squares:
                    z = a+(b-a)*(s-s0)/(s1-s0)
                    w.panel(s, z-.42, 1.1, 1.02, PANEL, .035)
                    w.panel(s, z-.2, .56, .58, PALE, .06)
        else:
            m.quad(w.pt(s1, b, -.28), w.pt(s0, a, -.28), w.pt(s0, a+.85, -.28), w.pt(s1, b+.85, -.28), PALE)
        if m.detail:
            for h in ((1.12, 1.42, 1.72) if not k else (1.02,)):
                m.beam(w.pt(s0, a+h, -.14), w.pt(s1, b+h, -.14), .05, GREEN, 4)
            if not k:
                for i in range(5):
                    t = (i+.5)/5
                    w.box(s0+(s1-s0)*t, a+(b-a)*t+.85, .08, .08, .9, GREEN, -.14)
        # Small fluorescent fixtures. Dark gaps keep each bay separate at night.
        if k and (seed*5+k*3) % 7 not in (1, 4):
            s = s0+(s1-s0)*(.32 if (seed+k) % 2 else .66)
            z = a+1.2+(b-a)*(s-s0)/(s1-s0)
            w.panel(s, z, 1.35, .13, LAMP, -2.12)
    if base:
        a, b = z0-5*STOREY-.65, z1-5*STOREY-.65
        strip(w, s0, s1, 0, 0, 0, base, ROSE)
        shelf(w, s0, s1, base, base, 0, -.3, PALE)
        shelf(w, s0, s1, base, base, -.3, -2.2, FLOOR)
        if m.detail:
            for z in (.45, .8, 1.15):
                if z < base-.15:
                    w.panel((s0+s1)/2, z, s1-s0, .07, JOINT, .03)


def block(m, x0, x1, y0, y1, h, cap, sides, floor=None, thick=.35):
    """Solid rose masonry with pale joints and a stepped cornice."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, 0, w, d, floor or h, ROSE, top=cap, bottom=False)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    walls = m.walls(ring)
    for i in sides:
        a = walls[i]
        if floor:
            a.box(a.length/2, floor, a.length, thick, h-floor, ROSE, -thick/2, top=PALE)
        a.box(a.length/2, h-.85, a.length+.24, .26, .24, PALE, -.01)
        a.box(a.length/2, h-.22, a.length+.36, .34, .3, PALE, -.01)
        if m.detail:
            for z in (.55, .95, 1.8, 2.2, 3.05, 3.45, 4.3):
                a.panel(a.length/2, z, a.length, .075, JOINT, .03)
            for z in (7.4, 10.5, 13.6, 16.7):
                if z < h-1.4:
                    a.panel(a.length/2, z, a.length, .055, JOINT, .03)
    return walls


def opening(w, s, z, k, width=.95):
    if w.model.detail:
        w.panel(s, z-.12, width+.24, 1.54, PALE, .045)
    w.panel(s, z, width, 1.3, ROOM if k % 7 == 2 else PANE, .07)


def parapet(m, a, b, z0, z1, h=.95):
    """An inward-facing wall behind a solid outer block."""
    w = m.wall(a, b)
    strip(w, 0, w.length, z0, z1, 0, h, PALE)


def car(m, x, y, z, i):
    tint = CARS[i*37 % 101 % len(CARS)]
    m.box(x, y, z+.22, 4.35, 1.8, .66, tint, bottom=False)
    if m.detail:
        m.box(x-.2, y, z+.88, 2.25, 1.58, .5, glass("2c3a43"), top=tint, bottom=False)


def build(m):
    # The dark interior reads through every open floor without a solid facade.
    core = [(-15.9, -33.7, TURN), (17.02, -33.7, TURN), (17.02, SOUTH, TURN),
            (17.02, NORTH, HIGH), (17.02, NORTH, LOW), (17.02, 30.5, LOW),
            (-15.9, 30.5, LOW), (-15.9, NORTH, LOW), (-15.9, SOUTH, TURN)]
    for (x, y, h), (u, v, j) in zip(core, core[1:]+core[:1]):
        if (x, y) != (u, v):
            m.quad((x, y, 0), (u, v, 0), (u, v, j-.05), (x, y, h-.05), CORE)

    # Roof: a level south turn, two opposed ramps and a lower north crossing.
    m.quad((-18.2, -35.65, TURN), (18.98, -35.65, TURN), (18.98, SOUTH, TURN), (-18.2, SOUTH, TURN), DECK)
    m.quad((-18.0, SOUTH, TURN), (.45, SOUTH, TURN), (.45, NORTH, LOW), (-18.0, NORTH, LOW), DECK)
    m.quad((.45, SOUTH, TURN), (18.98, SOUTH, TURN), (18.98, NORTH, HIGH), (.45, NORTH, HIGH), DECK)
    m.quad((-17.98, NORTH, LOW), (19.7, NORTH, LOW), (19.7, 32.45, LOW), (-17.98, 32.45, LOW), DECK)
    # The exposed curb between the aisles grows toward the high end.
    m.quad((.45, NORTH, LOW), (.45, SOUTH, TURN), (.45, SOUTH, TURN+.12), (.45, NORTH, HIGH+.75), PALE)
    m.quad((.65, SOUTH, TURN), (.65, NORTH, HIGH), (.65, NORTH, HIGH+.75), (.65, SOUTH, TURN+.12), PALE)
    m.quad((.45, SOUTH, TURN+.12), (.65, SOUTH, TURN+.12), (.65, NORTH, HIGH+.75), (.45, NORTH, HIGH+.75), PALE)
    m.box(9.85, NORTH+.12, LOW, 18.8, .24, HIGH-LOW+.85, PALE, bottom=False)

    # South elevation: solid stair block, wide vehicle portal and corner screen.
    sw = block(m, -18.85, .94, -36.8, -30.93, TURN, DECK, ())
    for a, b in (((-18.85, -36.8), (.94, -36.8)), ((.94, -36.8), (.94, -35.65)),
                 ((-18.85, -30.93), (-18.85, -36.8))):
        w = m.wall(a, b)
        w.box(w.length/2, TURN, w.length, .32, 1.15, ROSE, -.16, top=PALE)
        w.box(w.length/2, TURN+.3, w.length+.2, .3, .2, PALE, .02)
        w.box(w.length/2, TURN+.92, w.length+.3, .4, .26, PALE, .02)
        if m.detail:
            for z in (.55, .95, 1.8, 2.2, 3.05, 3.45, 4.3):
                w.panel(w.length/2, z, w.length, .075, JOINT, .03)
            for z in (7.4, 10.5, 13.6, 16.7):
                w.panel(w.length/2, z, w.length, .055, JOINT, .03)
    for k in range(6):
        opening(sw[0], 2.0, 1.25+k*STOREY, k+1)
        opening(sw[3], 2.9, 1.25+k*STOREY, k+3)
    opening(sw[0], 14.4, 1.25, 4, 1.25)
    m.box(-13.62, -34.02, TURN, 7.9, 3.65, 2.53, ROSE, top=ROOF, bottom=False)
    block(m, 18.0, 19.23, -35.92, -30.9, 21.75, PALE, (0, 1, 2))

    s = m.wall((.94, -35.9), (18.0, -35.9))
    bay(s, 0, s.length, lambda x, y: TURN, (.95, 7.0, s.length-.95), 0, 2)
    for i in range(1, 4):
        s.box(s.length*i/4, 0, .5, .5, 3.42, GREEN, -.4)
        s.panel(s.length*(i-.5)/4, 3.05, 1.2, .13, LAMP, -2.1)
        if m.detail:
            for d in (-.75, .75):
                m.column(*s.xy(s.length*i/4+d, .35), 0, .13, 1.05, "e3b52f", 8)

    # Long west and east sides, divided by pale full-height precast piers.
    for a, b, n, top, base, seed in (
            ((-18.09, 13.5), (-18.09, -30.93), 5, west, 1.75, 1),
            ((19.23, -30.9), (19.23, NORTH), 6, east, 1.55, 4)):
        w = m.wall(a, b)
        # Shared ramp breaks keep the rail and the deck on the same line.
        step = w.length/n
        for i in range(n):
            bay(w, i*step, (i+1)*step, top, (i*step+1.15, (i+1)*step-1.15), base, seed+i*2)
            if i:
                h = top(*w.xy(i*step))+1.0
                w.box(i*step, 0, .72, .62, h, PALE, -.12)

    # Survey offsets at the north become closed end bays with three small lights.
    nw = block(m, -18.8, -15.9, 13.5, 28.5, LOW+1.28, DECK, (3,), LOW-.15, .85)
    m.box(-17.0, 29.9, 0, 2.1, 2.85, LOW-.15, ROSE, top=DECK, bottom=False)
    m.box(-17.88, 29.9, LOW-.15, .34, 2.85, 1.1, ROSE, top=PALE, bottom=False)
    ne = block(m, 17.0, 19.98, NORTH, 32.69, LOW+1.1, DECK, (1,), LOW-.15)
    for w, places in ((nw[3], (3.2, 7.5, 11.8)), (ne[1], (2.0, 4.7, 7.4))):
        for k in range(5):
            for i, q in enumerate(places):
                opening(w, q, 2.75+k*STOREY, k*3+i*5, 1.25)
    back = m.wall((17.0, 32.69), (1.0, 32.69))
    for i in range(2):
        bay(back, i*8, i*8+8, north, (i*8+1.15, i*8+6.85), 1.2, 7+i)
    m.box(18.4, 32.52, LOW-.15, 3.1, .34, 1.1, ROSE, top=PALE, bottom=False)
    back.box(8, 0, .72, .62, LOW+1, PALE, -.12)

    # A lower parking apron nests between the north wall and the stair tower.
    m.box(-3.5, 33.8, 0, 9, 7.5, 15.9, ROSE, top=DECK, bottom=False)
    m.box(-3.5, 32.5, 15.9, 9, .38, LOW+.95-15.9, PALE, bottom=False)
    m.box(-3.5, 37.4, 15.9, 9, .28, .95, PALE, bottom=False)
    m.box(.86, 35.05, 15.9, .28, 4.42, .95, PALE, bottom=False)

    # Necco Court stair and elevator tower.
    tower = block(m, -19.15, -8.0, 31.27, 39.65, 24.1, ROOF, (0, 1, 2, 3))
    m.box(-13.62, 35.39, 24.1, 9.6, 6.6, 1.8, ROSE, top=ROOF, bottom=False)
    m.box(-13.62, 35.39, 25.72, 9.9, 6.9, .22, PALE, top=False)
    m.box(-13.62, 35.39, 25.9, 9.3, 6.3, .05, ROOF, bottom=False)
    for k in range(7):
        opening(tower[3], 4.2, 1.4+k*STOREY, k+4)
        opening(tower[2], 2.8, 1.4+k*STOREY, k+2)
    if m.detail:
        for x, y in ((-16, 36), (-11.4, 34.2)):
            m.box(x, y, 25.95, .9, .9, .55, metal("c2c8c9"))

    # Green stair hood at the middle of the deck, stepping down to the west.
    for x, w, h in ((.36, 4.75, 23.8), (-2.82, 1.61, 23.0), (-4.42, 1.58, 21.9)):
        z = LOW+.15
        m.box(x, 20.28, z, w, 2.18, h-z, GREEN, top=metal("6b8a80"), bottom=False)
    if m.detail:
        w = m.wall((-2.0, 19.19), (2.73, 19.19))
        w.row(3, 21.7, 1.5, 1.2, PANE, .25)

    # Parked cars and stall lines show that the whole roof is a working deck.
    i = 0
    for x, top in ((-15.35, west), (-2.35, west), (3.45, east), (16.35, east)):
        for j in range(18):
            y = -27.8+j*2.72
            i += 1
            inner = abs(x) < 5
            if (inner and (y < -20 or y > 17.5)) or y > 21.5:
                continue
            z = top(x, y)
            if (i*7+j) % 9 not in (0, 4):
                car(m, x, y, z, i)
            if m.detail:
                a, b = x-2.5, x+2.5
                q = y+1.36
                m.quad((a, q-.05, top(a, q-.05)+.035), (b, q-.05, top(b, q-.05)+.035),
                       (b, q+.05, top(b, q+.05)+.035), (a, q+.05, top(a, q+.05)+.035), "eee9da")
