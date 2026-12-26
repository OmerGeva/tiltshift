"""632 Commercial Street, 1907. Metres, see source.json.

Local -Y faces Commercial Street. Local -X overlooks the garden next door.
"""
from math import cos, pi, sin
from art import brick, glass, metal, shingle, warm, window

PLACE = dict(name="632 Commercial Street", at=[-122.4037191, 37.7942762], angle=8.94,
             group="building", order=90, view=[0, -3, 11, 20.2, 48, -3], detail=60,
             replace=[[0, 1.4, 9.6, 14.6]],
             clear=[[2.4, -10.2, 2.4, 2.2]])    # one map lamp inside the fire balcony

W, E, S, N = -5.4, 5.4, -9.0, 9.0
BACK = S+.25                                # glazing plane behind the piers
EAVE, ROOF, RIM = 16.3, 20.9, 21.8
CREST, INNER = -7.8, -7.5                   # top of the mansard, roof side of its rim
WELL = (-1.35, .2, 8.1)                     # rear lightwell: west, east, south

STUCCO, TRIM, PARTY = "d3c8b0", "ded5c1", "cfc5b0"
PLINTH, IRON = "25272a", metal("2c2f33")
FRAME, PANE = "24272a", glass("34424b")
SLATE, LEAD = shingle("666a6c"), metal("4a4b4c")
COPPER, ROOFING = metal("6f5145"), "c6c9c7"

BAYS = (-3.97, -1.52, .98, 3.55)            # window and dormer centres
HALF = .875
FLOORS = ((4.95, 7.85), (8.7, 11.6), (12.5, 15.2))
LANDINGS = (4.8, 8.55, 12.45, 17.05)
LIT = {(0, 2), (1, 0), (2, 1)}              # occupied rooms, by floor and bay


def shell(m):
    """Walls by exposure, the flat roof and its parapets."""
    a, b, c = WELL
    body = [(W, BACK), (E, BACK), (E, N), (b, N), (b, c), (a, c), (a, N), (W, N)]
    tints = (STUCCO, brick("8b776a"), PARTY, PARTY, PARTY, PARTY, PARTY, STUCCO)
    for (p, q), tint in zip(zip(body, body[1:]+body[:1]), tints):
        side = p[0] == q[0] and abs(p[0]) == E
        p, q = [(x, INNER if side and y == BACK else y) for x, y in (p, q)]
        top = EAVE if p[1] == q[1] == BACK else RIM
        m.quad((*p, -1.2), (*q, -1.2), (*q, top), (*p, top), tint)
    for x, tint in ((W, STUCCO), (E, brick("8b776a"))):        # raked ends of the mansard
        ring = [(BACK, -1.2), (INNER, -1.2), (INNER, RIM), (CREST, RIM), (S, EAVE), (BACK, EAVE)]
        pts = [(x, y, z) for y, z in ring]
        tris = ((0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5))
        for i, j, k in tris:
            m.tri(*((pts[i], pts[j], pts[k]) if x > 0 else (pts[i], pts[k], pts[j])), tint)
    m.quad((W, S, EAVE), (E, S, EAVE), (E, CREST, RIM), (W, CREST, RIM), SLATE)
    m.box(0, (CREST+INNER)/2, RIM, E-W, INNER-CREST, .06, LEAD, bottom=False)
    m.quad((E, INNER, ROOF), (W, INNER, ROOF), (W, INNER, RIM), (E, INNER, RIM), PARTY)
    m.cap([(W, INNER), (E, INNER), (E, N), (b, N), (b, c), (a, c), (a, N), (W, N)], ROOF, ROOFING)
    # Parapets: an inner face and a coping, since the outer face is the wall itself.
    t = .28
    inner = [(W+t, INNER), (E-t, INNER), (E-t, N-t), (b+t, N-t), (b+t, c-t),
             (a-t, c-t), (a-t, N-t), (W+t, N-t)]
    outer = [(W, INNER), (E, INNER), (E, N), (b, N), (b, c), (a, c), (a, N), (W, N)]
    for i in range(1, 8):
        j = (i+1) % 8
        p, q, r, s = outer[i], outer[j], inner[j], inner[i]
        m.quad((*p, RIM), (*q, RIM), (*r, RIM), (*s, RIM), TRIM)
        m.quad((*r, ROOF), (*s, ROOF), (*s, RIM), (*r, RIM), PARTY)


def casement(m, wall, s, z, top, lit):
    """French doors under a transom, with a pierced iron guard."""
    w, h = 2*HALF, top-z
    wall.panel(s, z, w, h, PANE, .03)
    if lit:
        wall.panel(s+w/4, z+.1, w/2-.16, h*.7-.1, window("a5865e"), .06)
    if m.detail:
        for d in (-1, 1):
            wall.panel(s+d*(HALF-.05), z, .1, h, FRAME, .08)
        wall.panel(s, z, .13, h*.72, FRAME, .08)
        wall.panel(s, z+h*.7, w, .13, FRAME, .09)
        wall.panel(s, top-.1, w, .1, FRAME, .08)
        for i in range(9):
            wall.panel(s-w/2+.1+i*(w-.2)/8, z+.1, .035, .85, IRON, .29)
        wall.panel(s, z+.3, w, .1, IRON, .295)
        wall.panel(s, z+.62, w, .1, IRON, .295)
    wall.box(s, z+.92, w+.04, .06, .07, IRON, .3)
    wall.box(s, z+.05, w+.04, .06, .07, IRON, .3)


def front(m):
    wall = m.wall((W, BACK), (E, BACK))
    at = lambda x: x-W
    length = wall.length

    def raised(x0, x1, z0, z1, tint=STUCCO, depth=.25):
        wall.box(at((x0+x1)/2), z0, x1-x0, depth, z1-z0, tint, depth/2)

    edges = [W]+[v for c in BAYS for v in (c-HALF, c+HALF)]+[E]
    for i, (a, b) in enumerate(zip(edges[::2], edges[1::2])):
        raised(a, b, 3.95, 15.2)
        if i == 2 and m.detail:                                 # downpipe on the wide pier
            m.column((a+b)/2, S-.06, 4, .06, 12, metal("a9a596"), 5)
    for a, b in ((W, BAYS[0]-HALF), (BAYS[1]+HALF, BAYS[2]-HALF), (4.3, E)):
        raised(a, b, -1.2, 1.0, PLINTH, .28)
        raised(a, b, 1.0, 3.95)
    spandrels = ((3.95, 4.95), (7.85, 8.7), (11.6, 12.5))
    for x in BAYS:
        for z0, z1 in spandrels:
            raised(x-HALF, x+HALF, z0, z1)
    raised(W, E, 15.2, 16.0)
    wall.box(length/2, 16.0, length+.02, .5, .3, TRIM, .25)     # cornice
    if m.detail:                                                # framed frieze
        for z in (15.28, 15.82):
            wall.box(length/2, z, length-.9, .08, .1, TRIM, .29)
    for f, (z, top) in enumerate(FLOORS):
        for i, x in enumerate(BAYS):
            casement(m, wall, at(x), z, top, (f, i) in LIT)
            if f == 2:                                          # shallow arched heads
                n = 6 if m.detail else 2
                arc = [(-HALF+2*HALF*j/n, top-.42*(2*j/n-1)**2) for j in range(n+1)]
                for (p, u), (q, v) in zip(arc, arc[1:]):
                    m.quad((x+p, S, u), (x+q, S, v), (x+q, S, top), (x+p, S, top), STUCCO)
    # Two shopfronts. The left one holds the entrance.
    for k, (a, b) in enumerate(((BAYS[0]-HALF, BAYS[1]+HALF), (BAYS[2]-HALF, 4.3))):
        c, w = at((a+b)/2), b-a
        wall.panel(c, .1, w, 3.85, glass("55646a" if k == 0 else "4b5254"), .03)
        wall.box(c, -1.2, w, .22, 1.3, "8c8a84", .11)
        if k:
            wall.panel(c-w/6, 1.0, w*.3, 2.75, warm("a98a62"), .06)
            wall.panel(c+w/3, 1.0, w*.3, 2.75, warm("93764f"), .06)
        else:
            wall.panel(c+w*.12, 1.15, w*.22, 2.3, warm("8c7a60"), .06)
            wall.panel(at(a)+.55, .12, .95, 2.35, glass("1d2327"), .07)
        bars = 5 if k == 0 else 4
        for j in range(bars):
            wall.panel(at(a)+.05+j*(w-.1)/(bars-1), .1, .11, 3.85, FRAME, .1)
        for z in (.1, .92, 3.84) if k else (.1, 2.5, 3.84):
            wall.panel(c, z, w, .11, FRAME, .11)


def dormer(m, x, i):
    """Round-headed lead dormer standing on the cornice."""
    n = 8 if m.detail else 4
    h, spring, rise = .825, 19.88, .47
    arc = [(h*cos(pi*j/n), spring+rise*sin(pi*j/n)) for j in range(n+1)]
    ring = [(-h, EAVE), (h, EAVE)]+arc
    y0, y1 = S-.02, CREST+.1
    for (a, u), (b, v) in zip(ring[1:], ring[2:]+ring[:1]):
        if (a, u) != (b, v):
            m.quad((x+a, y0, u), (x+a, y1, u), (x+b, y1, v), (x+b, y0, v), LEAD)
    door = i == 3                                              # opens on the top landing
    foot = EAVE if door else 17.05
    if not door:
        m.quad((x-h, y0, EAVE), (x+h, y0, EAVE), (x+h, y0, foot), (x-h, y0, foot), COPPER)

    def face(k, base, y, tint):
        pts = [(x+a*k, y, base if u < spring else spring-.1*(1-k)+(u-spring)*k) for a, u in arc]
        pts = [(x+h*k, y, base)]+pts+[(x-h*k, y, base)]
        for p, q in zip(pts[1:], pts[2:]):
            m.tri(pts[0], p, q, tint)
    face(1, foot, y0, metal("9b9d9c") if door else metal("323538"))
    face(.8, foot+.2, y0-.03, PANE)
    if i == 1:
        m.quad(*[(x+a, y0-.06, z) for a, z in ((.06, 17.35), (.6, 17.35), (.6, 19.7), (.06, 19.7))],
               window("a5865e"))
    if m.detail:
        m.box(x, y0-.05, foot+.2, .1, .06, spring+rise*.8-foot-.25,
              "b9bab7" if door else FRAME, bottom=False)
        m.rail([(x+a*1.04, y0-.02, u+.03) for a, u in arc], .06, LEAD, 4)


def escape(m):
    """Fire balconies at four floors and the ladders joining them."""
    x0, x1, y0, y1 = 2.1, 5.1, -10.35, S-.03
    cx, cy = (x0+x1)/2, (y0+y1)/2
    for f, z in enumerate(LANDINGS):
        m.box(cx, cy, z, x1-x0, y1-y0, .08, IRON)
        for h in (.55, 1.03) if m.detail else (1.0,):
            m.box(cx, y0, z+h, x1-x0, .06, .07, IRON)
            for x in (x0, x1):
                m.box(x, cy, z+h, .06, y1-y0, .07, IRON)
        for x in (x0, x1):
            m.box(x, y0, z, .08, .08, 1.12, IRON)
        if m.detail:
            for i in range(1, 15):                              # pickets
                x = x0+i*(x1-x0)/15
                m.quad((x-.02, y0, z+.08), (x+.02, y0, z+.08), (x+.02, y0, z+1.03), (x-.02, y0, z+1.03), IRON)
            for i in range(1, 6):
                y = y0+i*(y1-y0)/6
                for x in (x0, x1):
                    m.box(x, y, z+.08, .03, .03, .95, IRON, top=False, bottom=False)
            for x in (x0+.3, x1-.3):                            # brackets
                m.beam((x, S, z-.8), (x, y0+.2, z), .04, IRON, 4)
        if f:
            low = LANDINGS[f-1]+.08
            for y in (-10.12, -9.62):
                m.beam((2.75, y, low), (4.55, y, z+.05), .045, IRON, 4 if m.detail else 3)
            if m.detail:
                for i in range(1, 11):
                    t = i/11
                    m.box(2.75+1.8*t, -9.87, low+(z-low)*t, .2, .5, .03, IRON)


def gable(m, x0, x1, y0, y1, ridge, along, lit=()):
    """Glazed gable on a low curb. `along` names the axis of the ridge."""
    base = ROOF+.22
    m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, .22, "dcdedb", bottom=False)
    pane, bar = glass("7790a0"), metal("d5d9d8")
    if along == "x":
        spot = lambda u, v, z: (x0+u*(x1-x0), y0+v*(y1-y0), z)
    else:
        spot = lambda u, v, z: (x1-v*(x1-x0), y0+u*(y1-y0), z)
    m.quad(spot(0, 0, base), spot(1, 0, base), spot(1, .5, ridge), spot(0, .5, ridge), pane)
    m.quad(spot(1, 1, base), spot(0, 1, base), spot(0, .5, ridge), spot(1, .5, ridge), pane)
    m.tri(spot(1, 0, base), spot(1, 1, base), spot(1, .5, ridge), pane)
    m.tri(spot(0, 1, base), spot(0, 0, base), spot(0, .5, ridge), pane)
    n = max(4, round((x1-x0 if along == "x" else y1-y0)/.95))
    for k in lit:
        g = lambda t: base+(ridge-base)*t+.03
        m.quad(spot((k+.12)/n, .06, g(.12)), spot((k+.88)/n, .06, g(.12)),
               spot((k+.88)/n, .44, g(.88)), spot((k+.12)/n, .44, g(.88)), window("9aa09a"))
    if m.detail:
        for i in range(n+1):
            u = i/n
            for v in (0, 1):
                m.beam(spot(u, v, base+.03), spot(u, .5, ridge+.03), .04, bar, 3)
        m.beam(spot(0, .5, ridge+.03), spot(1, .5, ridge+.03), .06, bar, 4)


def roof(m):
    gable(m, .5, 5.0, -4.9, -.7, 21.75, "x", (1,))
    gable(m, -1.55, 1.15, -.5, 7.0, 21.5, "y", (2, 5))
    # Lift and stair head on the west wall, stepped down toward the rear.
    x, w = -4.0, 2.8
    m.box(x, -3.8, ROOF, w, 5.0, 23.7-ROOF, STUCCO, top=ROOFING, bottom=False)
    m.box(x, -.85, ROOF, w, .9, 23.15-ROOF, STUCCO, top=ROOFING, bottom=False)
    m.box(x, .85, ROOF, w, 2.5, 22.3-ROOF, STUCCO, top=ROOFING, bottom=False)
    fan = metal("7b6a5d")
    for dx in (-.52, .52):                                      # paired condensers
        m.box(x+dx, -5.05, 23.7, .92, .95, 1.0, fan, bottom=False)
        if m.detail:
            m.column(x+dx, -5.05, 24.7, .36, .05, "3d3b39", 8)
            for z in (23.9, 24.15, 24.4):
                m.box(x+dx, -5.05, z, .95, .98, .05, "54483f", top=False, bottom=False)
    grey = metal("9ba09f")
    for x, y, w, d, top in ((-4.05, 7.2, .8, 2.3, 21.9), (-2.5, 6.8, .7, 1.6, 21.95),
                            (2.95, 6.3, .8, 1.5, 22.05)):
        m.box(x, y, ROOF, w, d, top-ROOF, grey, bottom=False)
    if m.detail:
        m.column(-3.6, -7.05, ROOF, .04, 1.5, "8d9190", 5)      # dish on the front rim
        m.column(-3.6, -7.15, 22.2, .1, .14, "c9cccb", 10, .36)
        for x, y in ((3.9, 2.5), (2.4, 4.0), (-3.2, 4.2)):
            m.column(x, y, ROOF, .1, .55, "8d9190", 6)


def sides(m):
    """The sparse openings of the party walls and the rear."""
    west = m.wall((W, N), (W, BACK))
    for s, z, w, h, lit in ((16.4, 5.3, .7, 1.9, False), (3.6, 5.5, 1.1, 1.5, True),
                            (3.6, 9.2, 1.1, 1.5, False)):
        west.panel(s, z, w, h, PANE, .03)
        if lit:
            west.panel(s+.26, z+.1, .42, h-.2, window("a5865e"), .05)
        if m.detail:
            west.panel(s, z, .06, h, FRAME, .07)
            west.box(s, z-.12, w+.16, .12, .12, TRIM, .06)
    rear = m.wall((E, N), (W, N))
    for s, z in ((2.6, 17.6), (9.0, 17.6), (2.6, 13.8), (9.0, 13.8)):
        rear.panel(s, z, 1.2, 1.7, PANE, .03)
        if m.detail:
            rear.panel(s, z, .07, 1.7, FRAME, .07)
            rear.box(s, z-.12, 1.4, .12, .12, TRIM, .06)


def build(m):
    shell(m)
    front(m)
    for i, x in enumerate(BAYS):
        dormer(m, x, i)
    escape(m)
    roof(m)
    sides(m)
