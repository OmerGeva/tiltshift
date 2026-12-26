"""Lauderdale Tower. Three concrete wings turning around one lift core.

Local +Y faces Beech Street. Each wing ends in a stack of upswept balconies,
and the piers stop at different heights, stepping down toward the south.
"""
from math import hypot
from shapely.geometry import Point, Polygon, box
from art import Wall, brick, glass, metal, pavers, warm

# Pier faces, counterclockwise from the northwest corner.
OUTLINE = [(-11, 12.7), (-11, -13), (-12.2, -14.6), (-2.6, -19), (13.8, 3.3),
           (16.6, 3.3), (22.1, 11.3), (-2, 11.3), (-2, 12.7)]
PLACE = dict(name="Lauderdale Tower", at=[-0.096761111, 51.519888889], angle=16.2,
             group="attraction", view=[2, -1, 58, 17.72, 60, 142], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[(-11.4, 13.1), (-11.4, -12.9), (-12.8, -14.8), (-2.5, -19.5), (14, 2.9),
                              (16.8, 2.9), (22.9, 11.7), (-1.6, 11.7), (-1.6, 13.1)], surface="plaza"))

PIER = "aa9c86"
BEAM = "9a8c77"
SWEPT = "8f826f"
SHADE = "6f6558"
ROOF = "8b877d"
PANE = glass("3a444b")
TIMBER = "644632"
RAIL = metal("8199a4")
FIRST, STOREY = 8.9, 2.7
DEPTH = 1.5

# Start, end, pier positions, and the top of each pier.
FACES = [
    ((-11, 12.7), (-11, -13), (.6, 6.72, 12.85, 18.97, 25.1), (121.6, 119.9, 118.2, 116.5, 114.8)),
    ((-2.6, -19), (13.8, 3.3), (.6, 5.75, 10.9, 16.05, 21.2, 27.35), (105.6, 106.7, 107.8, 108.9, 110, 112.6)),
    ((22.1, 11.3), (-2, 11.3), (.6, 6.3, 12, 17.7, 23.4), (115.6, 116.3, 117, 117.8, 118.6)),
]
# Balcony stacks at the outer end of each wing, with their highest storey.
ENDS = [((-2, 12.7), (-11, 12.7), 118.4), ((-12.2, -14.6), (-2.6, -19), 103.3), ((16.6, 3.3), (22.1, 11.3), 112.4)]


def storeys(top):
    k = 0
    while FIRST+k*STOREY+1.6 <= top:
        yield k, FIRST+k*STOREY
        k += 1


def ring(shape):
    return [tuple(p) for p in shape.exterior.coords][:-1][::1 if shape.exterior.is_ccw else -1]


def wings(m):
    """Dark glazing behind the frame, closed by three roof terraces."""
    inner = Polygon(OUTLINE).buffer(-DEPTH, join_style=2)
    west = inner.intersection(box(-20, -11.9, -2.5, 30))
    north = inner.intersection(box(-20, 1.2, 40, 30)).union(west)
    frame = Polygon(OUTLINE).exterior
    lower = 0
    for shape, top in ((inner, 103.6), (north, 113.1), (west, 116.6)):
        for a, b in zip(ring(shape), ring(shape)[1:]+ring(shape)[:1]):
            # Short returns and the walls above a lower terrace are solid.
            middle = Point((a[0]+b[0])/2, (a[1]+b[1])/2)
            glazed = hypot(b[0]-a[0], b[1]-a[1]) > 4 and frame.distance(middle) < DEPTH+.1
            m.quad((*a, lower), (*b, lower), (*b, top), (*a, top), PANE if glazed else BEAM)
        m.cap(ring(shape), top, ROOF)
        lower = top


def ledge(m, w, s, e, z, high):
    """A deep concrete tray and its upstand, seen from the street and above."""
    front, back = -.12, -DEPTH
    m.quad(w.pt(s, z-.3, front), w.pt(e, z-.3, front), w.pt(e, z+high, front), w.pt(s, z+high, front), BEAM)
    m.quad(w.pt(s, z-.3, back), w.pt(e, z-.3, back), w.pt(e, z-.3, front), w.pt(s, z-.3, front), SHADE)
    if m.detail:
        m.quad(w.pt(s, z+high, front), w.pt(e, z+high, front), w.pt(e, z+high, front-.3), w.pt(s, z+high, front-.3), PIER)
        m.quad(w.pt(e, z+.02, front-.3), w.pt(s, z+.02, front-.3), w.pt(s, z+high, front-.3), w.pt(e, z+high, front-.3), SHADE)
        m.quad(w.pt(s, z+.02, front-.3), w.pt(e, z+.02, front-.3), w.pt(e, z+.02, back), w.pt(s, z+.02, back), SHADE)


def facade(m, side, a, b, piers, tops):
    w = Wall(m, a, b)
    bays = list(zip(piers, piers[1:], tops, tops[1:]))
    heads = [min(p, q)-1.1 for _, _, p, q in bays]
    for s, top in zip(piers, tops):
        w.box(s, 0, 1.2, 1.7, top, PIER, -.85)
        w.box(s, 0, 1.6, 1.9, 5.7, PIER, -.75)
        if m.detail:                       # paired vents near the pier heads
            for z in (top-1.5, top-3.6):
                w.panel(s, z, .32, .42, SHADE, .02)
    # A tray runs behind the piers wherever neighboring bays share a storey.
    for k, z in storeys(max(heads)):
        run = [i for i, head in enumerate(heads) if z+1.6 <= head]
        start = run[0]
        for i, following in zip(run, run[1:]+[None]):
            if following != i+1:
                ledge(m, w, piers[start], piers[i+1], z, .72)
                if m.detail:
                    w.panel((piers[start]+piers[i+1])/2, z+1.0, piers[i+1]-piers[start], .07, RAIL, -.2)
                start = following
    for i, ((s, e, _, _), head) in enumerate(zip(bays, heads)):
        last = max(z for _, z in storeys(head))+STOREY-.3
        w.box((s+e)/2, last, e-s, 1.2, head-last, BEAM, -.72)
        if m.detail:
            for t in (.34, .66):
                w.panel(s+(e-s)*t, FIRST, .13, last-FIRST, TIMBER, -DEPTH+.06)
        for k, z in storeys(head):
            if (k*7+i*5+side*11+k*i*3) % 23 < 3:
                t = .5 if (k+i) % 2 else .2
                w.panel(s+(e-s)*t, z+.75, (e-s)*.29, 1.58, warm("8b7b67"), -DEPTH+.09)


def balcony(m, w, z, last=False):
    """One upswept balustrade. Its curve throws wind away from the terrace."""
    s, e = -.05, w.length+.05
    curve = [(-.15, -.3), (.55, -.2), (1, .16), (1.18, .72), (1.2, 1.25)] if m.detail else [(-.15, -.3), (1, .1), (1.2, 1.25)]
    for (o, h), (p, i) in zip(curve, curve[1:]):
        m.quad(w.pt(s, z+h, o), w.pt(e, z+h, o), w.pt(e, z+i, p), w.pt(s, z+i, p), SWEPT)
    if m.detail or last:
        m.quad(w.pt(s, z+1.25, 1.2), w.pt(e, z+1.25, 1.2), w.pt(e, z+1.25, .86), w.pt(s, z+1.25, .86), PIER)
    if not m.detail:
        return
    m.quad(w.pt(s, z-.3, -DEPTH), w.pt(e, z-.3, -DEPTH), w.pt(e, z-.3, -.15), w.pt(s, z-.3, -.15), SHADE)
    m.quad(w.pt(e, z+.02, .8), w.pt(s, z+.02, .8), w.pt(s, z+1.25, .86), w.pt(e, z+1.25, .86), SHADE)
    m.quad(w.pt(s, z+.02, .8), w.pt(e, z+.02, .8), w.pt(e, z+.02, -DEPTH), w.pt(s, z+.02, -DEPTH), SHADE)
    for edge, order in ((s, 1), (e, -1)):
        fan = [w.pt(edge, z+h, o) for o, h in curve]
        centre = w.pt(edge, z+.02, -.15)
        for p, q in zip(fan, fan[1:]):
            m.tri(*((centre, q, p) if order > 0 else (centre, p, q)), SWEPT)


def end(m, side, a, b, top):
    w = Wall(m, a, b)
    floors = list(storeys(top))
    for k, z in floors:
        balcony(m, w, z, k == floors[-1][0])
        if (k*5+side*8) % 19 < 3:
            w.panel(w.length*(.32 if k % 2 else .66), z+.55, w.length*.22, 1.72, warm("8b7b67"), -DEPTH+.09)
    # Slim return piers hold both edges of the stack.
    for s in (.25, w.length-.25):
        w.box(s, 0, .5, 1.45, top+1.5, PIER, -.8)
    w.box(w.length/2, floors[-1][1]+2.2, w.length, .8, top+1.1-floors[-1][1]-2.2, BEAM, -.5)


def base(m):
    """Double-height lobby below the first flats, set behind the pier line."""
    shell = Polygon(OUTLINE).buffer(-.35, join_style=2)
    m.prism(ring(shell), 5.7, 6.5, BEAM, bottom=True)
    m.prism(ring(shell), 0, .35, SHADE)
    for side, (a, b, piers, _) in enumerate(FACES):
        w = Wall(m, a, b)
        for i, (s, e) in enumerate(zip(piers, piers[1:])):
            if side == 1 and i == 4:       # main doors from Lauderdale Place
                w.panel((s+e)/2, .35, 3.1, 2.7, warm("a08a6a"), -DEPTH+.1)
                w.box((s+e)/2, 3.2, 4.4, 2.2, .32, PIER, -.2)
                m.light(*w.xy((s+e)/2, .3), 2.6, 5.5, "ffd19a")
            elif m.detail:
                w.panel((s+e)/2, .35, .16, 5.3, TIMBER, -DEPTH+.08)
                w.panel((s+e)/2, 3, e-s, .18, TIMBER, -DEPTH+.07)


def lantern(m):
    """Plant room over the lift core, the highest part of the tower."""
    room = [(-6.6, 7.6), (-7.4, .6), (-3.8, -3.4), (3.8, 1.2), (5.2, 7.8)]
    eave = [(-7.2, 8.3), (-8.1, .4), (-4, -4.2), (4.5, .8), (6, 8.5)]
    m.prism(room, 103.6, 120.7, BEAM, cap=False)
    m.prism(eave, 120.7, 121.8, SHADE, cap=ROOF, bottom=True)
    corners = eave+eave[:1]
    for p, q in zip(corners, corners[1:]):
        m.wire((*p, 122.95), (*q, 122.95), .035, RAIL)
        m.wire((*p, 121.8), (*p, 122.95), .035, RAIL)
        if m.detail:
            m.wire((*p, 122.4), (*q, 122.4), .025, RAIL)
    m.box(-1.2, 4.2, 121.8, 3.6, 2.6, .9, metal("7c8180"), .2)
    if m.detail:
        for x, y in ((-7.01, 4.1), (.9, -.5)):
            m.box(x, y, 116.6 if x < -5 else 113.1, .95, .95, 2.15, brick("a5552f"))
        # Low planters on the penthouse terraces.
        for x, y, z, l in ((-6.4, -8, 116.6, 3.4), (9.5, 8.2, 113.1, 4.2), (1.5, -8.5, 103.6, 3.8)):
            m.box(x, y, z, l, .9, .55, SHADE)
            m.box(x, y, z+.55, l-.2, .7, .45, "61734a")


def build(m):
    m.cap(ring(Polygon(PLACE["lot"]["ground"])), .06, pavers("8a6a5a"))
    wings(m)
    base(m)
    for side, face in enumerate(FACES):
        facade(m, side, *face)
    for side, stack in enumerate(ENDS):
        end(m, side, *stack)
    lantern(m)
