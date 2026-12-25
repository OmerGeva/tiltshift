"""A cream-painted walk-up on the 43rd Street corner, red ironwork and a crowded roof."""
from art import brick, glass, metal, warm, washed, window

PLACE = dict(name="684 Third Avenue", at=[-73.9741977, 40.7516821], angle=-29.04,
             group="building", view=[2, -1, 8.5, 19.95, 53, -28], detail=70,
             anchor=[2, 0, 22], replace=[[0, 0, 12, 4]])

# Local x runs along East 43rd Street towards Third Avenue.
W, E, S, N = -15.2, 15.2, -3.84, 3.84
COURT = (-5.1, -3.5, 1.0)
FLOORS = (5.6, 8.75, 11.75, 14.75)
SHOP, ROOF, TOP = 5.6, 17.6, 18.6

CREAM = brick("d9d2bd")
TRIM = "c9c1ab"
OXIDE = "7c3029"
IRON = "8f3528"
FRAME = "43403d"
PANE = glass("3f4d56")
ROOM = window("8a775c")
STEEL = metal("7f8a8d")
CABINET = "d5d8d4"
DECK = "55544f"


def opening(m, w, s, z, seed, width=1.02, height=1.75):
    """One sash window below a shallow segmental arch."""
    pane = ROOM if seed % 11 in (2, 7) else PANE
    if not m.detail:
        w.panel(s, z, width, height+.08, pane, .06)
        return
    a, rise = width/2+.07, .17
    # The arched frame stands in for the dark reveal.
    w.panel(s, z-.05, 2*a, height+.05, FRAME, .035)
    arc = [(a, 0), (a*.5, rise*.75), (0, rise), (-a*.5, rise*.75), (-a, 0)]
    for (p, h), (q, k) in zip(arc[1:-1], arc[2:]):
        m.tri(w.pt(s+a, z+height, .035), w.pt(s+p, z+height+h, .035),
              w.pt(s+q, z+height+k, .035), FRAME)
    w.panel(s, z+.04, width-.08, height*.47, pane, .065)
    w.panel(s, z+height*.53, width-.08, height*.47, pane, .065)
    w.box(s, z-.17, width+.3, .22, .12, TRIM, .11)


def balcony(m, w, a, b, z, depth=1.05):
    mid, length = (a+b)/2, b-a
    w.box(mid, z-.1, length, depth, .1, IRON, depth/2)
    path = [w.pt(a, z+.95, .05), w.pt(a, z+.95, depth), w.pt(b, z+.95, depth), w.pt(b, z+.95, .05)]
    if not m.detail:
        w.box(mid, z+.9, length, .07, .07, IRON, depth)
        return
    m.rail(path, .035, IRON, 4)
    m.rail([(x, y, h-.5) for x, y, h in path], .022, IRON, 3)
    n = max(2, round(length/.42))
    for i in range(n+1):
        w.panel(a+length*i/n, z, .035, .95, IRON, depth+.01)
    for s in (a, b):
        m.beam(w.pt(s, z-.75, .04), w.pt(s, z-.08, depth*.8), .035, IRON, 3)


def escape(m, w, a, b, levels=FLOORS):
    """Balconies joined by stairs that reverse on alternate floors."""
    for i, z in enumerate(levels):
        balcony(m, w, a, b, z)
        if i+1 == len(levels):
            continue
        lo, hi = (a+.35, b-.75) if i % 2 else (b-.35, a+.75)
        for out in ((.42, .86) if m.detail else (.64,)):
            m.beam(w.pt(lo, z, out), w.pt(hi, levels[i+1], out), .045, IRON, 4)
        if m.detail:
            for j in range(1, 11):
                t = j/11
                w.panel(lo+(hi-lo)*t, z+(levels[i+1]-z)*t, .24, .05, IRON, .64)
    if m.detail:
        for d in (0, .42):
            m.beam(w.pt(a+.5+d, levels[0]-2.1, .95), w.pt(a+.5+d, levels[0], .95), .03, IRON, 3)
        for j in range(6):
            w.panel(a+.71, levels[0]-1.95+j*.34, .42, .04, IRON, .95)


def cornice(m, w, a, b):
    """Painted cornice. Its projection comes from the roof-edge returns."""
    mid, length = (a+b)/2, b-a
    w.box(mid, 17.25, length, .16, .95, OXIDE, .08)
    w.box(mid, 18.2, length+.1, .56, .4, "853a30", .22, top="6b2c27")
    if m.detail:
        n = max(2, round(length/1.25))
        for i in range(n+1):
            w.box(a+.18+(length-.36)*i/n, 17.5, .2, .34, .7, OXIDE, .22)


def shops(m, w, a, b, n, phase):
    step = (b-a)/n
    for i in range(n):
        s = a+step*(i+.5)
        lit = (i+phase) % 3 == 1
        w.panel(s, .55, step-.42, 2.2, warm("b98e5b") if lit else glass("36444c"), .05)
        if m.detail:
            w.panel(s, .1, step-.42, .42, "4d4a46", .06)
            w.panel(s+step*.16, .55, .07, 2.2, STEEL, .08)
            w.box(a+step*i, 0, .3, .16, 3.1, "8d8678", .08)


def awning(w, a, b, high, low, reach, color):
    m = w.model
    p, q = w.pt(a, high, .06), w.pt(b, high, .06)
    r, s = w.pt(b, low, reach), w.pt(a, low, reach)
    m.quad(s, r, q, p, color)
    # Underside, front valance and two cheeks.
    m.quad(p, q, r, s, color)
    m.quad(w.pt(a, low-.24, reach), w.pt(b, low-.24, reach), r, s, color)
    m.tri(p, w.pt(a, low, .06), s, color)
    m.tri(w.pt(b, low, .06), q, r, color)


def antenna(m, x, y, base, top, a=0):
    m.box(x, y, top-1.75, .34, .17, 1.75, CABINET, a)
    if m.detail:
        m.beam((x, y, base), (x, y, top-1.7), .045, STEEL, 4)


def platform(m, x0, x1, y0, y1, z):
    x, y = (x0+x1)/2, (y0+y1)/2
    m.box(x, y, z-.18, x1-x0, y1-y0, .18, STEEL)
    if m.detail:
        for u in (x0+.2, x1-.2):
            for v in (y0+.2, y1-.2):
                m.box(u, v, ROOF, .14, .14, z-.18-ROOF, STEEL, top=False, bottom=False)


def roof(m):
    # Low light-coloured cable trays follow both sides of the front wing.
    m.box(5.9, 3.05, ROOF, 6.5, .4, .75, "d8d8d0", bottom=False)
    m.box(5.9, -2.9, ROOF, 6.3, .4, .75, "d8d8d0", bottom=False)
    # Sloping stair bulkhead, with a brick chimney at each high corner.
    x0, x1, y0, y1 = 2.85, 6.3, -1.15, 1.05
    m.quad((x0, y0, 18.9), (x1, y0, 20.35), (x1, y1, 20.35), (x0, y1, 18.9), "70463f")
    m.quad((x0, y0, ROOF), (x1, y0, ROOF), (x1, y0, 20.35), (x0, y0, 18.9), "7a4c43")
    m.quad((x1, y1, ROOF), (x0, y1, ROOF), (x0, y1, 18.9), (x1, y1, 20.35), "7a4c43")
    m.quad((x1, y0, ROOF), (x1, y1, ROOF), (x1, y1, 20.35), (x1, y0, 20.35), "7a4c43")
    m.quad((x0, y1, ROOF), (x0, y0, ROOF), (x0, y0, 18.9), (x0, y1, 18.9), "7a4c43")
    for y in (-1.5, 1.4):
        m.box(5.9, y, ROOF, .7, .65, 1.9, brick("8f5a4d"), bottom=False)
    # Air-conditioning units cross the roof on their own steel frame.
    platform(m, .6, 2.6, -3.35, 3.5, 18.6)
    for y, d in ((3.0, .9), (.85, 1.2), (-.95, 1.4), (-2.5, 1.4)):
        m.box(1.4, y, 18.6, 1.05, d, 2.35, CABINET, bottom=False)
        if m.detail:
            m.column(1.4, y, 20.95, .34, .12, "5f686a", 8)
            for j in range(4):
                m.box(1.94, y, 19.05+j*.4, .03, d-.2, .1, "9da4a3")
    m.box(-2.2, -2.65, ROOF, 1.5, 1.1, 1.95, CABINET, bottom=False)
    # Telephone equipment deck at the Third Avenue end.
    platform(m, 9.2, 14.5, -3.3, 3.3, 18.8)
    for x, y, w, d, h in ((10.9, .45, 1.4, 1.1, 2.15), (10.7, -.75, 1.0, .8, 2.1),
                          (11.9, 2.4, 2.8, 1.4, .45), (14.1, -2.2, .9, 2.0, 2.3)):
        m.box(x, y, 18.8, w, d, h, CABINET, bottom=False)
        if m.detail:
            m.box(x, y-d/2-.015, 18.9, w-.16, .03, h-.2, "a8aeab")
    for x in (10.1, 11.1, 12.1, 13.1, 14.1):
        antenna(m, x, -3.35, ROOF, 20.95)
    for y in (3.25, 2.55, 1.85, -.2, -2.55):
        antenna(m, 14.82, y, ROOF, 21.1, 1.5708)
    if m.detail:
        m.rail([(9.25, -3.25, 19.85), (9.25, 3.2, 19.85), (14.4, 3.2, 19.85)], .03, STEEL, 4)
        for x, y in ((9.25, -3.25), (9.25, 0), (9.25, 3.2), (12, 3.2), (14.4, 3.2)):
            m.beam((x, y, 18.8), (x, y, 19.85), .03, STEEL, 3)
    # Rear wing: skylit bulkhead and bright kitchen-exhaust ducts.
    m.box(-10.35, -.95, ROOF, 2.0, 3.0, 2.65, "777a74", top="a9b0ac", bottom=False)
    if m.detail:
        m.box(-10.35, -.95, 20.25, .9, 1.7, .22, glass("8ba1a5"), bottom=False)
    duct = metal("d0d2cc")
    n = 7 if m.detail else 4
    m.rail([(-5.6, 3.1, 18.1), (-8.1, 3.1, 18.1), (-8.6, 2.6, 18.1), (-8.6, 1.4, 18.1),
            (-9.1, .95, 18.1), (-14.1, .95, 18.1), (-14.4, .5, 18.5), (-14.4, 0, 19.8),
            (-14.4, -2.2, 19.8)], .27, duct, n)
    m.rail([(-9.4, 3.1, 18.05), (-10.9, 3.1, 18.05), (-11.3, 2.7, 18.05), (-11.3, 1.3, 18.05)],
           .27, duct, n)
    m.column(-11.62, -.85, ROOF, .24, 3.85, duct, 8 if m.detail else 5)
    if m.detail:
        m.box(-14.4, -2.0, ROOF, .1, .5, 2.0, STEEL, top=False, bottom=False)


def build(m):
    a, b, back = COURT
    m.prism([(W, S), (E, S), (E, N), (W, N)], -.8, SHOP, washed("beb6a2"), cap=False)
    m.cap([(a, S), (b, S), (b, back), (a, back)], SHOP, DECK)
    plan = [(W, S), (a, S), (a, back), (b, back), (b, S), (E, S), (E, N), (W, N)]
    m.prism(plan, SHOP, ROOF, CREAM, DECK)

    # Parapets enclose a recessed roof. The court has a broad pale coping.
    coping = "b9b7ad"
    for x0, x1, y0, y1 in ((W, a, S, S+.3), (b, E, S, S+.3), (E-.3, E, S+.3, N), (W, W+.3, S+.3, N),
                           (W+.3, E-.3, N-.25, N), (a-.42, a, S+.3, back), (b, b+.3, S+.3, back)):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, TOP-ROOF if y0 < 3 else .6,
              CREAM, top=coping, bottom=False)

    south = m.wall((W, S), (E, S))
    east = m.wall((E, S), (E, N))
    north = m.wall((E, N), (W, N))
    rear, front = a-W, b-W          # distances along the south wall

    for i, z in enumerate(FLOORS):
        sill = z+.55
        for j in range(4):
            opening(m, east, .98+j*1.91, sill, i*7+j*5+3)
        for j in range(4):
            opening(m, south, 1.35+j*2.47, sill, i*5+j*3+1)
        for j in range(8):
            opening(m, south, front+1.2+j*2.33, sill, i*13+j*7+4)
        # Only the middle of the party wall overlooks the neighbours' yard.
        for j in range(4):
            opening(m, north, 9.4+j*2.2, sill, i*3+j*8+5, .9, 1.6)
        for w in (m.wall((a, S), (a, back)), m.wall((b, back), (b, S))):
            opening(m, w, 2.7, sill, i*9+6, .85, 1.6)

    if m.detail:
        south.box(rear/2, SHOP-.28, rear, .2, .22, TRIM, .1)
        south.box((front+E-W)/2, SHOP-.28, E-W-front, .2, .22, TRIM, .1)
        east.box(east.length/2, SHOP-.28, east.length, .2, .22, TRIM, .1)
    cornice(m, south, 0, rear)
    cornice(m, south, front, E-W)
    cornice(m, east, 0, east.length)

    escape(m, east, 1.2, 4.85)
    escape(m, south, 2.5, 7.7)
    # Red landings turn into the court beside the front wing.
    side = m.wall((b, back), (b, S))
    for z in FLOORS[1:]:
        balcony(m, side, 2.0, 4.5, z, .8)

    shops(m, south, .35, 30.05, 12, 0)
    shops(m, east, .35, 7.35, 3, 1)
    for s0, s1, high, low, reach, tint in (
            (.6, 5.0, 4.6, 3.9, 1.0, "78382f"), (5.2, 8.0, 4.4, 3.7, 1.1, "c0a35c"),
            (8.3, 11.5, 4.4, 3.7, 1.2, "858983"), (11.7, 18.3, 4.4, 3.65, 1.2, "46618a"),
            (18.7, 30.1, 3.35, 2.85, 1.2, "893a30")):
        awning(south, s0, s1, high, low, reach, tint)
    east.box(3.84, 3.15, 7.3, .2, .85, "dfe3e1", .1)     # blank shop sign
    roof(m)
