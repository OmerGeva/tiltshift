"""323-333 Sutter Street, a 1909 hotel over shops. Local metres, see source.json.

+Y faces Sutter Street, +X runs east toward Grant Avenue. Heights are written
as survey elevations and lowered by D, the map's ground at the origin.
"""
from art import ashlar, brick, glass, metal, warm, window

W, E, N = -7.88, 6.55, 19.05          # party walls and the Sutter Street wall
S, STEP, REAR = -17.6, -1.8, -22.95   # rear walls, notched on the west
OUTLINE = [(W, S), (STEP, S), (STEP, REAR), (E, REAR), (E, N), (W, N)]
PLACE = dict(name='323-333 Sutter Street', at=[-122.4058452, 37.7893112], angle=9.063,
             group='building', view=[-.5, 11, 10, 19.8, 50, 123], detail=48,
             replace=[[(-7.75, -17.2), (-1.8, -17.1), (-1.8, -22.6), (6.7, -22.5),
                       (6.95, -3.2), (6.9, 20.3), (-7.2, 20.3)]])

D, BASE = 20.97, -3.0
Z = lambda elevation: elevation-D
ROOF = Z(41.0)
WELLS = [(-7.3, -6.1, -10.1, 11.2, 11), (4.7, 5.95, .9, 8.8, 4)]   # x, x, y, y, struts

CREAM, TRIM, SHADE = ashlar('e4dfcf'), 'ece7d8', 'cbc4b2'
SIDE, BUFF = 'd3cdbf', brick('cfc3ad')
RUST, BLACK, CLOTH = '6f5450', '20242a', '262b35'
IRON = 'd8d3c6'
MEMBRANE, COPING = 'd9d9d6', 'e6e5e0'
PANE, ROOM, LAMP = glass('43535f'), window('6d7478'), warm('81766a')
SKYLIGHT = glass('5d6a68')

FLOORS = ((27.98, 2.0), (32.12, 1.8), (35.12, 1.8), (38.12, 1.8))   # sill, height
BAYS = (2.85, 7.2, 11.58)             # along the front from its east corner
# Occupied rooms as (floor, bay, light). The same ones glow at both scales.
LIT = {(0, 0, 1), (0, 2, 0), (1, 1, 2), (1, 2, 1), (2, 0, 0), (2, 0, 1), (3, 2, 2), (3, 1, 1)}
BACK = {(0, 0), (2, 2), (3, 1)}
LANE = {(0, 3), (1, 1), (2, 4), (3, 2)}


def shell(m):
    paints = (BUFF, BUFF, BUFF, BUFF, CREAM, SIDE)
    for (a, b), paint in zip(zip(OUTLINE, OUTLINE[1:]+OUTLINE[:1]), paints):
        m.quad((*a, BASE), (*b, BASE), (*b, ROOF), (*a, ROOF), paint)
    # Two open light wells pierce the roof beside the party walls.
    holes = [[(x0, y0), (x0, y1), (x1, y1), (x1, y0)] for x0, x1, y0, y1, _ in WELLS]
    m.cap(OUTLINE, ROOF, MEMBRANE, holes)
    for (x0, x1, y0, y1, struts), hole in zip(WELLS, holes):
        floor = Z(27.4)
        m.sides(hole, floor, hole, ROOF, '85817a')
        m.cap(hole[::-1], floor, '4d4c4a')
        inner = x1 if x0 < 0 else x0
        m.box(inner+(.12 if x0 < 0 else -.12), (y0+y1)/2, ROOF, .22, y1-y0+.4, .5, COPING, bottom=False)
        for y in (y0-.1, y1+.1):
            m.box((x0+x1)/2, y, ROOF, x1-x0, .2, .5, COPING, bottom=False)
        if m.detail:
            for i in range(struts):
                y = y0+(y1-y0)*(i+.5)/struts
                m.box((x0+x1)/2, y, ROOF-.25, x1-x0, .12, .16, IRON)
            w = m.wall(*((x1, y0), (x1, y1)) if x0 > 0 else ((x1, y1), (x1, y0)))
            if x0 < 0:
                for z, _ in FLOORS[1:]:
                    w.row(6, Z(z), 1.5, 1.0, PANE, .8)
            else:
                w = m.wall((x0, y0), (x0, y1))
                for z, _ in FLOORS[1:]:
                    w.row(3, Z(z), 1.5, 1.0, PANE, .5)

    def rim(x, y, w, d, top):
        m.box(x, y, ROOF, w, d, Z(top)-ROOF, SIDE, top=COPING, bottom=False)
    rim(W+.17, 15.0, .34, 7.4, 42.25)
    rim(W+.17, .6, .34, 21.4, 41.65)
    rim(W+.17, -13.85, .34, 7.5, 42.18)
    rim(E-.17, 14.55, .34, 8.3, 42.28)
    rim(E-.17, -.3, .34, 21.4, 41.85)
    rim(E-.17, -16.975, .34, 11.95, 42.2)
    rim((W+STEP)/2+.17, S+.17, STEP-W-.34, .34, 42.18)
    rim(STEP+.17, (S+REAR)/2, .34, S-REAR, 42.18)
    rim((STEP+E)/2, REAR+.17, E-STEP-.68, .34, 42.18)


def rooftop(m):
    def box(x0, x1, y0, y1, top, paint=COPING, cap=None):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, Z(top)-ROOF, paint, top=cap, bottom=False)
    def glazed(x0, x1, y0, y1, top, bars):
        m.box((x0+x1)/2, (y0+y1)/2, Z(top), x1-x0, y1-y0, .06, SKYLIGHT, bottom=False)
        if m.detail:
            for i in range(bars+1):
                m.box(x0+(x1-x0)*i/bars, (y0+y1)/2, Z(top), .07, y1-y0, .13, COPING, bottom=False)
    box(-2.45, .2, 10.15, 13.2, 43.8)
    glazed(-2.05, -.2, 10.6, 12.8, 43.8, 4)
    box(-1.5, .8, 8.1, 9.9, 41.4)
    glazed(-1.4, .7, 8.2, 9.8, 41.4, 5)
    for x0, x1, y0, y1, top in ((.95, 2.95, 8.95, 10.25, 42.05), (-1.92, .1, .3, 1.65, 41.95),
                                (1.05, 2.65, -2.25, -1.25, 41.75), (-1.75, .15, -6.05, -4.8, 41.95),
                                (-2.15, -.85, -13.15, -10.65, 42.15), (2.7, 4.25, -18.5, -17.2, 42.2)):
        box(x0, x1, y0, y1, top, 'c9c8c2', 'dcdbd6')
        if m.detail:
            w = m.wall((x1, y0), (x1, y1))
            w.panel(w.length/2, ROOF+.25, w.length-.25, Z(top)-ROOF-.4, '55585a', .03)
    # Bare flagpole behind the cornice
    m.column(-.6, 18.2, ROOF, .2, .5, COPING, 6)
    m.column(-.6, 18.2, ROOF+.5, .09, Z(50.9)-ROOF-.5, metal('d3d3cd'), 6, .05)
    if m.detail:
        glazed(.5, 1.3, -4.1, -3.3, 41.25, 3)
        box(-1.5, -.9, -1.0, -.5, 41.4)
        for x, y in ((-3.6, 4.6), (2.9, 5.4), (-4.2, -8.2), (3.4, -8.8), (.8, -15.2), (3.0, 14.8)):
            m.column(x, y, ROOF, .1, .75, metal('9b9d9b'), 6)
        # Sloping stays brace the front and rear parapets.
        for x in (-6.4, -4.4, -2.4, 1.4, 3.4, 5.4):
            m.beam((x, 18.55, Z(41.8)), (x, 17.0, ROOF), .035, IRON, 3)
        for x in (.3, 2.3, 4.3):
            m.beam((x, REAR+.4, Z(41.8)), (x, REAR+1.9, ROOF), .035, IRON, 3)


def triple(m, w, s, z, wide, high, on, room=ROOM):
    """Wide sash between two narrow ones, in a shallow stone frame."""
    parts = ((-.36, .25), (0, .42), (.36, .25))
    if m.detail:
        w.panel(s, z, wide, high, TRIM, .03)
        for i, (u, k) in enumerate(parts):
            w.panel(s+u*wide, z+.06, k*wide, high-.12, room if i in on else PANE, .06)
            w.box(s+u*wide, z+high*.5, k*wide, .05, .06, TRIM, .08)
        for u in (-.5, -.222, .222, .5):
            w.box(s+u*wide, z, .13, .12, high, TRIM, .07)
        w.box(s, z-.14, wide+.25, .2, .14, TRIM, .1)
        w.box(s, z+high, wide+.2, .1, .12, SHADE, .05)
    else:
        w.panel(s, z, wide, high, PANE, .04)
        for i in on:
            w.panel(s+parts[i][0]*wide, z+.06, parts[i][1]*wide, high-.12, room, .1)
        for u in (-.222, .222):
            w.panel(s+u*wide, z, .16, high, TRIM, .07)


def front(m, w):
    L = w.length
    for f, (sill, high) in enumerate(FLOORS):
        for b, s in enumerate(BAYS):
            on = {k for k in range(3) if (f, b, k) in LIT}
            triple(m, w, s, Z(sill), 3.0, high, on)
            if f in (1, 2) and m.detail:
                w.panel(s, Z(sill)+high+.32, 3.0, .68, TRIM, .05)      # spandrel
            if f == 0 and m.detail:
                w.box(s, Z(30.02), 3.1, .14, .3, TRIM, .07)
                for u in (-1.5, -.67, .67, 1.5):
                    w.box(s+u, Z(29.9), .2, .28, .36, TRIM, .14)
    # Wider ashlar piers stand slightly proud of the bays above the belt.
    edges = [0]+[v for s in BAYS for v in (s-1.62, s+1.62)]+[L]
    for a, b in zip(edges[::2], edges[1::2]):
        w.box((a+b)/2, Z(32.1), b-a, .14, 8.05, CREAM, .07)
    # Fluted belt, ledge over the shops, and square ornaments between them
    w.box(L/2, Z(31.62), L, .24, .34, RUST if not m.detail else TRIM, .12)
    w.box(L/2, Z(31.96), L+.1, .36, .13, TRIM, .18)
    w.box(L/2, Z(27.38), L+.1, .42, .2, TRIM, .21)
    w.box(L/2, Z(27.58), L+.2, .62, .17, TRIM, .31)
    if m.detail:
        for i in range(48):
            w.panel(L*(i+.5)/48, Z(31.66), .17, .26, RUST, .25)
    for s in (.72, 5.02, 9.4, 13.7):
        w.box(s, Z(30.45), .6, .12, .6, RUST, .06)
        w.panel(s, Z(30.6), .3, .3, TRIM, .14)
        if m.detail:
            for u in (-.36, .36):
                w.box(s+u, Z(30.75), .14, .1, .26, RUST, .05)
    # Main cornice
    w.box(L/2, Z(40.15), L, .24, .16, TRIM, .12)
    w.box(L/2, Z(40.85), L, .4, .2, TRIM, .2)
    w.box(L/2, Z(41.05), L+.1, .5, .42, SHADE, .25)
    w.box(L/2, Z(41.47), L+.5, 1.55, .3, TRIM, .29)
    w.box(L/2, Z(41.77), L+.64, 1.63, .3, TRIM, .335, top=COPING)
    if m.detail:
        for i in range(21):
            s = .35+(L-.7)*i/20
            w.box(s, Z(41.12), .3, .5, .35, TRIM, .72)
        for i in range(52):
            w.panel(L*(i+.5)/52, Z(40.88), .14, .13, RUST, .41)


def escape(m, w, decks, x0, x1, lean, depth=1.15):
    """Fire balconies as slatted decks with open railings."""
    for i, z in enumerate(decks):
        a, b = (x0, x1) if i or lean < 0 else (x0-.25, x1+1.1)
        c, wide = (a+b)/2, b-a
        w.box(c, Z(z)-.09, wide, depth, .1, IRON, depth/2+.08)
        for h in ((.5, 1.0) if m.detail else (.95,)):
            t = .05 if m.detail else .09
            w.box(c, Z(z)+h, wide, t, t, IRON, depth+.05)
            for s in (a, b):
                w.box(s, Z(z)+h, t, depth, t, IRON, depth/2+.08)
        if m.detail:
            n = round(wide/.28)
            for k in range(n+1):
                s = a+wide*k/n
                p = w.xy(s, depth+.05)
                m.beam((*p, Z(z)), (*p, Z(z)+1.0), .016, IRON, 3)
            for s in (a, b):
                for q in (.4, .8):
                    p = w.xy(s, q)
                    m.beam((*p, Z(z)), (*p, Z(z)+1.0), .016, IRON, 3)
                m.beam(w.pt(s, Z(z)-.75, .05), w.pt(s, Z(z)-.09, depth-.1), .03, IRON, 3)
    # Steep ladders zigzag between balconies.
    c = (x0+x1)/2
    for lo, hi in zip(decks, decks[1:]):
        a, b = (c-.55*lean, Z(lo)), (c+.6*lean, Z(hi)-.05)
        for q in ((.55, 1.0) if m.detail else (.78,)):
            r = .035 if m.detail else .07
            m.beam(w.pt(*a, q), w.pt(*b, q), r, IRON, 4)
        if m.detail:
            for k in range(1, 10):
                s, z = (a[j]+(b[j]-a[j])*k/10 for j in (0, 1))
                w.box(s, z, .16, .45, .035, IRON, .775)


def street(m, w):
    """Three shopfronts under one ledge. Every sign panel stays blank."""
    # East shop with an iron transom and a sloping awning
    w.panel(2.3, .3, 3.9, 3.2, PANE, .05)
    w.panel(2.3, 3.2, 3.5, .45, LAMP, .09)
    w.panel(2.3, Z(25.75), 3.7, .75, '4f5054', .05)
    a, b, hi, lo, out = .35, 4.15, Z(25.75), Z(24.15), 1.45
    q = [w.pt(b, lo, out), w.pt(a, lo, out), w.pt(a, hi, .1), w.pt(b, hi, .1)]
    m.quad(q[1], q[0], q[3], q[2], '565b66')
    m.quad(q[0], q[1], q[2], q[3], '3c4048')
    for s, flip in ((a, 0), (b, 1)):
        t = [w.pt(s, lo, .1), w.pt(s, lo, out), w.pt(s, hi, .1)]
        m.tri(*t, '4a4f59')
        m.tri(*t[::-1], '4a4f59')
    w.box((a+b)/2, lo-.28, b-a, .05, .28, '565b66', out)
    # Hotel entrance under a boxy black canopy with a blank face
    w.panel(6.45, .3, 4.0, 3.2, TRIM, .05)
    w.panel(5.5, 1.25, 1.1, 1.9, PANE, .09)
    w.panel(6.75, .75, .9, 2.45, LAMP, .09)
    w.panel(6.45, Z(25.8), 3.9, .8, '4b4350', .05)
    w.box(6.45, Z(24.45), 4.25, 3.0, 1.3, CLOTH, 1.55)
    # West shop in its black surround
    w.box(11.4, .2, 5.4, .22, Z(26.75)-.2, BLACK, .11)
    w.panel(11.4, Z(25.25), 4.9, 1.05, '4a5358', .25)
    w.panel(9.6, 1.55, 1.0, 2.45, PANE, .25)
    w.panel(10.75, 1.2, 1.0, 2.8, PANE, .24)
    w.panel(12.65, 1.75, 2.45, 2.25, LAMP, .25)
    if m.detail:
        for s in (.3, 4.22, 8.5):
            w.box(s, 0, .26, .2, Z(25.75), TRIM, .1)
        for k in range(1, 8):
            w.box(.45+k*.47, Z(25.75), .05, .05, .75, '24262a', .08)
        w.panel(4.5, Z(26.68), 8.2, .3, SHADE, .05)
        for i in range(27):
            w.panel(.55+i*.305, Z(26.74), .19, .18, TRIM, .08)
        w.box(7.45, .4, .1, .1, 2.9, SHADE, .1)
        for s in (5.0, 7.9):
            m.beam(w.pt(s, Z(25.75), 2.4), w.pt(s, Z(26.95), .1), .03, '6b6d6d', 3)
        w.box(4.35, Z(25.9), .6, .45, .5, 'a9a79f', .25)       # window air conditioner
        for s in (9.05, 11.35):
            w.box(s, .4, .12, .1, 3.7, '3a3f45', .27)
        # Drainpipe beside the fire escape, and the ladder over the cornice
        m.beam(w.pt(9.32, Z(27.8), .22), w.pt(9.32, Z(41.0), .22), .07, TRIM, 6)
        m.beam(w.pt(9.32, Z(27.8), .5), w.pt(8.3, Z(26.4), .2), .07, TRIM, 6)
        for u in (-.2, .2):
            m.beam(w.pt(5.7+u, Z(37.9), 1.22), w.pt(5.7+u, Z(42.8), 1.22), .025, IRON, 3)
            m.beam(w.pt(5.7+u, Z(42.8), 1.22), w.pt(5.7+u, Z(42.7), .2), .025, IRON, 3)
        for k in range(15):
            w.box(5.7, Z(38.2)+k*.31, .4, .03, .03, IRON, 1.22)
    m.light(*w.pt(6.75, 2.9, 1.5), 5, 'ffc88c')
    m.light(*w.pt(12.4, 2.8, 1.0), 4.5, 'ffc88c')


def sash(m, w, s, z, wide, high, on):
    w.panel(s, z, wide, high, ROOM if on else PANE, .06)
    if m.detail:
        w.panel(s, z-.08, wide+.2, high+.16, TRIM, .03)
        w.box(s, z+high*.5, wide, .05, .06, TRIM, .07)
        w.box(s, z-.17, wide+.3, .18, .12, TRIM, .09)


def others(m):
    # Campton Place end, with its own fire balconies
    back = m.wall((STEP, REAR), (E, REAR))
    for f, (z, high) in enumerate(FLOORS):
        for i, (s, wide) in enumerate(((1.6, 1.4), (4.15, 1.7), (6.55, 1.4))):
            sash(m, back, s, Z(z), wide, high-.1, (f, i) in BACK)
    back.box(back.length/2, Z(27.35), back.length, .3, .25, TRIM, .15)
    back.box(back.length/2, Z(41.5), back.length+.1, .4, .3, TRIM, .2)
    escape(m, back, (27.55, 31.65, 34.65, 37.75), 2.75, 5.55, -1, 1.0)
    notch = m.wall((W, S), (STEP, S))
    side = m.wall((STEP, S), (STEP, REAR))
    for w, stops in ((notch, (1.2, 3.0, 4.8)), (side, (1.7, 3.8))):
        w.box(w.length/2, Z(27.35), w.length, .24, .25, TRIM, .12)
        w.box(w.length/2, Z(41.5), w.length, .3, .3, TRIM, .15)
        for f, (z, high) in enumerate(FLOORS):
            for i, s in enumerate(stops):
                sash(m, w, s, Z(z), 1.1, high-.1, (f+i, w is side) in {(2, False), (4, True)})
    # Alley-level openings
    for w, stops in ((notch, (1.6, 4.4)), (side, (2.7,)), (back, (1.7, 4.2, 6.6))):
        for s in stops:
            w.panel(s, 1.1, 1.7, 3.2, PANE, .06)
            if m.detail:
                w.box(s, 1.1, .1, .1, 3.2, SHADE, .08)
                w.box(s, 4.3, 2.0, .22, .2, TRIM, .11)
    back.panel(4.2, 3.4, 1.4, .7, LAMP, .1)
    # Windows over Tillman Place and the lower roofs
    lane = m.wall((E, REAR), (E, N))
    for f, (z, high) in enumerate(FLOORS):
        for i, y in enumerate((-14.4, -12.0, -9.45, -6.45, -4.45)):
            sash(m, lane, y-REAR, Z(z), 1.1 if i in (2, 3) else .95, high-.15, (f, i) in LANE)
    for y in (-10.6, -6.6, -4.6):
        lane.panel(y-REAR, 1.6, 1.2, 2.9, PANE, .06)
    lane.panel(-8.7-REAR, -.4, 1.3, 2.7, '3a4048', .06)
    lane.panel(-8.7-REAR, 1.6, 1.0, .5, LAMP, .1)
    party = m.wall((W, N), (W, S))
    for i, y in enumerate((7.7, -.35, -6.8)):
        sash(m, party, N-y, Z(32.45), 1.35, 1.55, i == 1)


def build(m):
    shell(m)
    rooftop(m)
    w = m.wall((E, N), (W, N))
    front(m, w)
    street(m, w)
    escape(m, w, (27.85, 31.7, 34.7, 37.85), 5.25, 9.1, 1)
    others(m)
