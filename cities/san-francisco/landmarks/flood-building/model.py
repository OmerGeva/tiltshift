"""Flood Building, 870 Market Street. A wedge around a light court with a round prow.

East and north metres from the survey point inside the light court. Heights are
above a 12.0 m street datum. See source.json for measurements and estimates.
"""
from math import atan2, ceil, cos, hypot, pi, radians, sin
from art import ashlar, glass, metal, warm, window

NE, NW = (14.43, 40.3), (-25.88, 33.82)          # Ellis Street
SW, SE = (-15.44, -34.98), (1.32, -40.51)        # ends of Powell and Market
EAST = (34.07, -7.76)
PARTY = [EAST, (20.19, 5.39), (17.71, 20.44), NE]
HUB, R = (-7.1, -38.4), 7.35
A0, A1 = radians(-209), radians(-9.5)            # the prow, from Powell to Market
COURT = [(-9.41, 19.81), (-2.44, -23.75), (10.36, -10.91), (4.87, 21.92)]
SHAFT = [(17.6, -.8), (18.3, -3.6), (23.0, 1.7), (21.9, 3.0)]

PLACE = dict(name="Flood Building", at=[-122.4074301, 37.7851178], angle=0,
             group="building", order=65, view=[-3, -8, 25, 18.15, 56, 22], detail=58,
             replace=[[NE, NW, SW, (-13.49, -34.92), (-14.54, -38.6), (-13.99, -41.23),
                       (-12.43, -43.57), (-10.08, -45.17), (-7.17, -45.72), (-4.62, -45.26),
                       (-2.02, -43.66), (-.48, -41.44), (.07, -39.61), SE]+PARTY[:3]])

STONE = ashlar("b8b19f")
FACE, PALE, SHADE = "b8b19f", "cbc4b2", "97907f"
WHITE, ROOF = "dcd8cc", "d5d3cd"
PANE, SHOP = glass("4a5860"), warm("5d6b70")
ROOM = window("5e6b70")
IRON, AWNING = "4c4a45", "a8383c"

DECK, TOP, CROWN = 52.6, 53.2, 55.5              # roof, cornice, parapet
PLAIN = [(13.6, 2.3), (17.0, 2.3), (21.2, 2.5), (24.9, 2.4), (28.4, 2.4),
         (32.95, 2.3), (36.35, 2.4), (39.9, 2.4)]


class Drum:
    """The prow with the same calls as a straight Wall. s runs along its arc."""
    length = R*(A1-A0)

    def __init__(self, m):
        self.model = m

    def xy(self, s, out=0):
        a = A0+s/R
        return HUB[0]+(R+out)*cos(a), HUB[1]+(R+out)*sin(a)

    def pt(self, s, z, out=0):
        return (*self.xy(s, out), z)

    def tangent(self, s):
        a, (x, y) = A0+s/R, self.xy(s)
        return self.model.wall((x+9*sin(a), y-9*cos(a)), (x-9*sin(a), y+9*cos(a)))

    def panel(self, s, z, w, h, tint, out=.035):
        self.tangent(s).panel(9, z, w, h, tint, out+.03)

    def box(self, s, z, w, depth, h, tint, out=0, top=None):
        self.tangent(s).box(9, z, w, depth, h, tint, out, top)

    def arch(self, s, z, w, h, tint, out=.05, n=10):
        self.tangent(s).arch(9, z, w, h, tint, out+.03, n)


def ledge(w, a, b, z, top, q, tint=PALE, back=0, ends=True, under=True, rear=False):
    """A projecting course from a to b. It bends with the prow."""
    m = w.model
    n = ceil((b-a)/(1.7 if m.detail else 3.3)) if isinstance(w, Drum) else 1
    under = under and m.detail
    cuts = [a+(b-a)*i/n for i in range(n+1)]
    for u, v in zip(cuts, cuts[1:]):
        m.quad(w.pt(u, z, q), w.pt(v, z, q), w.pt(v, top, q), w.pt(u, top, q), tint)
        m.quad(w.pt(u, top, q), w.pt(v, top, q), w.pt(v, top, back), w.pt(u, top, back), tint)
        if under:
            m.quad(w.pt(u, z, back), w.pt(v, z, back), w.pt(v, z, q), w.pt(u, z, q), tint)
        if rear:
            m.quad(w.pt(v, z, back), w.pt(u, z, back), w.pt(u, top, back), w.pt(v, top, back), tint)
    if ends:
        m.quad(w.pt(a, z, back), w.pt(a, z, q), w.pt(a, top, q), w.pt(a, top, back), tint)
        m.quad(w.pt(b, z, q), w.pt(b, z, back), w.pt(b, top, back), w.pt(b, top, q), tint)


def room(face, bay, row, k=0):
    """The same sparse occupied rooms at both levels of detail."""
    return ROOM if (bay*37+row*53+k*19+face*71+bay*row*7+row*row*3) % 19 < 4 else PANE


def sash(w, s, z, wide, high, tint):
    """A window, with its surround, sill and meeting rail up close."""
    if w.model.detail:
        w.panel(s, z-.12, wide+.42, high+.34, PALE, .05)
        w.panel(s, z+high*.5, wide, .09, IRON, .13)
    w.panel(s, z, wide, high, tint, .1)


def pavilion(w, s, wide, face, key):
    """A two-window bay between giant columns, repeated round the prow."""
    m, fine = w.model, w.model.detail
    round_ = isinstance(w, Drum)
    # Shop level, then a glazed or arched second floor.
    if round_:
        for k in range(-2, 3):
            w.panel(s+k*1.5, .2, 1.36, 3.7, SHOP if k else PANE, .06)
            w.panel(s+k*1.5, 5.9, 1.36, 3.6, SHOP if (k+key) % 3 else PANE, .06)
    else:
        w.panel(s, .2, 4.2, 4.3, SHOP, .06)
        w.arch(s, 5.8, 4.0, 4.4, SHOP if key % 2 else PANE, .06, 8 if fine else 4)
        for k in (-1, 1):
            w.box(s+k*3.05, -1.4, 1.5, .5, 13.2, FACE, .1, top=False)
            if fine:
                for i in range(8):
                    w.panel(s+k*3.05, .8+i*1.35, 1.52, .13, SHADE, .37)
                w.box(s+k*3.05, 10.2, .85, .9, 1.6, PALE, .5)
    for k in (-1, 1):
        # Rusticated third and fourth floors.
        for row in (0, 1):
            z, h = PLAIN[row]
            sash(w, s+k*1.12, z, 1.35, h, room(face, key, row, k))
        # Coupled windows of the eighth to tenth floors.
        for row in (5, 6, 7):
            z, h = PLAIN[row]
            sash(w, s+k*1.12, z, 1.4, h, room(face, key, row, k))
        # Eleventh floor and arched twelfth.
        w.panel(s+k*1.12, 44.35, 1.4, 1.95, room(face, key, 8, k), .1)
        w.arch(s+k*1.12, 47.35, 1.4, 2.95, room(face, key, 9, k), .1, 6 if fine else 3)
        # Giant order on brackets.
        at = w.xy(s+k*3.2, .62)
        m.column(*at, 22.0 if fine else 20.5, .49, 8.3 if fine else 10.6, PALE,
                 10 if fine else 5, .42, cap=False)
        if not fine:
            w.panel(s+k*2.75, 43.75, .72, 7.4, PALE, .25)
        else:
            w.box(s+k*3.2, 20.5, 1.35, 1.25, 1.5, PALE, .6)
            w.box(s+k*3.2, 30.2, 1.15, 1.15, .85, PALE, .6)
            w.box(s+k*2.75, 43.75, .72, .3, 7.4, PALE, .1, top=False)
            w.box(s+k*3.2, 18.0, .8, 1.0, 1.7, PALE, .5)
            m.column(*at, 22.0, .62, .35, PALE, 10)
            m.column(*at, 29.75, .44, .5, PALE, 10, .62)
            w.box(s+k*2.75, 50.2, .95, .5, .6, PALE, .16)
            # Plain oval and ribbon in place of the carved wreaths.
            for z, a, h in ((40.6, .8, 1.15), (39.3, .4, 1.2)):
                if not round_:
                    w.box(s+k*2.95, z, a, .22, h, PALE, .08)
                elif k > 0 and key < 31:             # one between each pair of prow bays
                    w.box(s+4.1, z, a, .22, h, PALE, .08)
    # The three storeys behind the columns.
    sash(w, s, 21.6, 2.5, 2.1, room(face, key, 2))
    if fine:
        w.arch(s, 24.6, 3.6, 4.35, PALE, .06, 9)
    w.arch(s, 24.95, 2.55, 3.3, room(face, key, 3), .12, 8 if fine else 4)
    for k in (-1, 0, 1):
        w.panel(s+k*1.36, 29.15, 1.0, 1.45, room(face, key, 4, k), .1)
    # Balconies and balustrades at the third, fifth and eighth floors.
    half = wide/2
    rails = [(20.5, 21.5, .92), (32.3, 33.7, .72)]
    if not round_:
        rails.append((12.75, 14.0, .9))
    for z, top, q in rails:
        if not fine:
            ledge(w, s-half, s+half, z, top, q, PALE, q-.3, True, False, True)
            continue
        ledge(w, s-half, s+half, top-.18, top, q+.03, PALE, q-.33, True, True, True)
        ledge(w, s-half, s+half, z, z+.2, q, PALE, q-.3, True, False, True)
        for i in range(7):
            u = s+(i-3)*.62
            m.box(*w.xy(u, q-.15), z+.2, .22, .22, top-z-.38, PALE,
                  w.tangent(u).angle if round_ else w.angle, top=False, bottom=False)
        for k in (-1, 1):
            w.box(s+k*(half+2.25)/2, z, half-2.25, .34, top-z, PALE, q-.17)


def middle(w, a, b, bays, face, awnings):
    """The regular bays between two pavilions."""
    fine, step = w.model.detail, (b-a)/bays
    for j in range(bays):
        s = a+(j+.5)*step
        w.panel(s, .2, step-.9, 4.3, SHOP if (j*5+face) % 7 < 5 else PANE, .06)
        w.panel(s, 5.9, step-.9, 3.6, SHOP if (j*3+face) % 5 < 2 else PANE, .06)
        for row, (z, h) in enumerate(PLAIN):
            sash(w, s, z, 1.62, h, room(face, j, row))
        w.panel(s, 44.35, 1.75, 1.95, room(face, j, 8), .1)
        w.arch(s, 47.35, 1.75, 3.0, room(face, j, 9), .1, 7 if fine else 3)
        if awnings[0] < s < awnings[1]:
            for z, rise, q in ((4.3, 1.3, 1.35), (9.5, .8, .92)):
                l, r = s-step/2+.35, s+step/2-.35
                w.model.quad(w.pt(l, z, q), w.pt(r, z, q), w.pt(r, z+rise, .08),
                             w.pt(l, z+rise, .08), AWNING)
                if fine:
                    w.model.quad(w.pt(l, z-.3, q), w.pt(r, z-.3, q), w.pt(r, z, q),
                                 w.pt(l, z, q), AWNING)
                    w.model.tri(w.pt(l, z, .08), w.pt(l, z, q), w.pt(l, z+rise, .08), AWNING)
                    w.model.tri(w.pt(r, z, q), w.pt(r, z, .08), w.pt(r, z+rise, .08), AWNING)
        if fine:
            w.panel(s, 4.65, step-.9, .5, IRON, .07)
            w.panel(s, 46.55, 1.75, .6, PALE, .08)
            for z in (24.35, 27.8, 35.75, 39.25):
                ledge(w, s-1.25, s+1.25, z, z+.26, .26)
            for u in (-.42, .42):
                w.panel(s+u*2.05, 5.9, .1, 3.6, IRON, .1)
    for j in range(bays+1):
        s = a+j*step
        if not fine:
            w.panel(s, -1.4, .82, 13.2, FACE, .2)
        if fine:
            w.box(s, -1.4, .82, .36, 13.2, FACE, .06, top=False)
            for z, h in ((20.9, 10.0), (32.6, 10.5)):
                w.panel(s, z, .62, h, PALE, .12)
            for i in range(7):
                w.panel(s, .9+i*1.4, .84, .12, SHADE, .26)
                w.panel(s, 13.3+i*.92, step-2.2, .1, SHADE, .06)
        if 0 < j < bays:
            if fine:
                w.model.column(*w.xy(s, .2), 44.0, .36, 6.1, PALE, 8, .31, cap=False)
                w.box(s, 50.1, .86, .7, .7, PALE, .16)
            else:
                w.panel(s, 43.75, .72, 7.4, PALE, .3)


def courses(w, spans, start, end, corner=0):
    """Cornices at measured levels. They step forward at pavilions and prow."""
    fine = w.model.detail
    for z, top, bold, flat in ((11.75, 12.75, .98, .6), (19.7, 20.5, 1.0, .4),
                               (31.05, 32.3, 1.2, .58), (43.1, 43.75, .55, .42)):
        for a, b, strong in spans:
            q = bold if strong else flat
            ledge(w, a, b+(q if corner and b == end else 0), z, top, q)
            if fine:
                ledge(w, a, b, z-.4, z, q*.4)
    far = end+(1.25 if corner else 0)
    ledge(w, start, far, 52.25, TOP, 1.25, back=-.35)
    ledge(w, start, end+(.4 if corner else 0), 51.1, 51.6, .4)
    if fine:
        n = round((end-start)/1.25)
        for i in range(n):
            w.box(start+(i+.5)*(end-start)/n, 51.72, .56, .95, .53, SHADE, .56, top=False)


def fire_escape(w, a, b):
    """Iron landings and stairs, seen by the laser on Powell and Ellis."""
    levels = (16.75, 20.75, 25.0, 28.5, 32.6, 36.5, 40.25, 44.25, 47.25)
    m = w.model
    for i, z in enumerate(levels):
        w.box((a+b)/2, z-.1, b-a, .9, .1, IRON, 1.15)
        for h in (.5, 1.0):
            m.beam(w.pt(a, z+h, 1.6), w.pt(b, z+h, 1.6), .035, IRON, 3)
        for k in range(3):
            m.beam(w.pt(a+(b-a)*k/2, z, 1.6), w.pt(a+(b-a)*k/2, z+1, 1.6), .03, IRON, 3)
        if i+1 < len(levels):
            u, v = (a+.6, b-.6) if i % 2 else (b-.6, a+.6)
            for q in (.95, 1.45):
                m.beam(w.pt(u, z, q), w.pt(v, levels[i+1], q), .05, IRON, 3)


def rooftop(m):
    screen, dark, steel = "c4beb0", "8a8983", metal("a2a5a3")
    turn = atan2(-68.79, 10.44)+pi/2             # square to Powell
    # Penthouse along the east edge, its lift room, plant and two stacks.
    m.prism([(3.7, 30.2), (7.6, 7.1), (19.5, 8.9), (17.5, 20.4), (15.3, 33.6),
             (15.0, 35.8), (10.5, 35.2), (11.1, 31.4)], DECK, 55.4, screen, cap=ROOF)
    m.box(10.3, 20.8, 55.4, 5.6, 4.3, 4.4, WHITE, turn, ROOF, bottom=False)
    m.box(8.9, 15.6, 55.4, 4.3, 4.6, 1.5, steel, turn, bottom=False)
    m.box(14.4, 15.8, 55.4, 2.6, 4.4, 1.5, steel, turn, bottom=False)
    for x, y in ((14.6, 30.1), (18.4, 7.8)):
        m.box(x, y, DECK, 1.9, 1.9, 5.7, SHADE, turn, dark, bottom=False)
    # Flagpole on the prow and the northwest mast with its broad head.
    m.column(-7.1, -38.7, DECK, .2, 16.1, "ece8dc", 7 if m.detail else 4, .09)
    m.column(-7.1, -38.7, 68.7, .2, .3, metal("d9b66a"), 6 if m.detail else 4)
    x, y = -20.8, 28.3
    m.column(x, y, DECK, .12, 10.8, steel, 6 if m.detail else 3, .07)
    m.column(x, y, 59.5, .85, 1.7, steel, 8 if m.detail else 5, .45)
    # Bars across the small eastern light shaft.
    if m.detail:
        for t in (.33, .67):
            p, q = [(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
                    for a, b in ((SHAFT[3], SHAFT[0]), (SHAFT[2], SHAFT[1]))]
            m.beam((*p, DECK+.1), (*q, DECK+.1), .25, WHITE, 4)
        for i in range(8):
            a = radians(-190+i*23)
            m.beam((-7.1, -38.7, 55.7), (HUB[0]+6.3*cos(a), HUB[1]+6.3*sin(a), 55.2), .06, steel, 3)
        for x, y in ((-18.3, 16), (-16.9, 7), (-15.5, -2), (-14.1, -11), (-12.7, -20),
                     (-10.5, -28), (4.5, -26), (13.5, -17), (17.7, -8.5), (-4, 28)):
            m.box(x, y, DECK, .7, .7, .9, steel, turn, bottom=False)
        for x, y in ((-14.5, 26.4), (-12.3, 26.9), (26, -4.5)):
            m.box(x, y, DECK, 1.5, 1.3, 1.1, steel, turn, bottom=False)


def court(m):
    """Pale light court with regular office windows above the shop roof."""
    ring = COURT[::-1]
    m.sides(ring, 12.5, ring, DECK, WHITE)
    m.cap(COURT, 12.5, "8b8c88")
    m.prism([(-6.8, 16.5), (-1.7, -15.5), (6.6, -7.2), (2.9, 18.0)], 12.5, 13.3, SHADE,
            cap=glass("71828a"), roof=[(-3.4, 14.0), (-1.0, -8.0), (3.0, -4.0), (.7, 14.7)])
    for face, w in enumerate(m.walls(ring)):
        n = round(w.length/2.75)
        ledge(w, 0, w.length, DECK, DECK+.75, 0, WHITE, -.45, False, False, True)
        for row in range(10):
            for j in range(n):
                tint = room(face+7, j, row)
                if m.detail or tint is ROOM or (row > 7 and face % 2):
                    w.panel((j+.5)*w.length/n, 14.4+row*3.8, 1.35, 2.15, tint, .07)
    ring = SHAFT[::-1]
    m.sides(ring, 42, ring, DECK, WHITE)
    m.cap(SHAFT, 42, "6d6e6b")
    for w in m.walls(ring):
        ledge(w, 0, w.length, DECK, DECK+.5, 0, WHITE, -.3, False, False, True)


def build(m):
    ellis, powell, market = m.wall(NE, NW), m.wall(NW, SW), m.wall(SE, EAST)
    prow = Drum(m)
    n = 24 if m.detail else 10
    arc = [prow.xy(prow.length*i/n) for i in range(n+1)]
    shape = [NE, NW, SW]+arc+[SE]+PARTY[:3]
    public = n+5
    for i, (a, b) in enumerate(zip(shape, shape[1:]+shape[:1])):
        tint = STONE if i < public-1 else "c5bfb0"
        m.quad((*a, -1.6), (*b, -1.6), (*b, TOP), (*a, TOP), tint)
    m.cap(shape, DECK, ROOF, [COURT, SHAFT])

    # Pavilion and middle widths follow the measured pier spacing.
    for face, (w, a, b, bays, awnings) in enumerate((
            (ellis, 8.1, 32.6, 7, (0, 0)), (powell, 8.25, 61.4, 14, (15.5, 54)),
            (market, 7.95, 37.5, 8, (8, 37.5)))):
        L = w.length
        middle(w, a, b, bays, face, awnings)
        pavilion(w, a/2, a-.35, face, 20)
        pavilion(w, (b+L)/2, L-b-.35, face, 21)
        courses(w, [(0, a, True), (a, b, False), (b, L, True)], 0, L, face == 0)
        # Parapet, a little taller over each pavilion.
        first, last = (1.2 if face == 1 else 0), L-(.25 if face == 0 else 0)
        for u, v, top in ((first, a, 56.0), (a, b, CROWN), (b, last, 56.0)):
            ledge(w, u, v, DECK, top, -.25, FACE, -1.15, True, False, True)
            if m.detail:
                ledge(w, u, v, top-.2, top+.02, -.15, PALE, -1.2, True, True, True)
    pitch = R*radians(64)
    for k in (-1, 0, 1):
        pavilion(prow, prow.length/2+k*pitch, 6.9, 3, k+30)
    over = 1.4                                   # run each course into the side walls
    courses(prow, [(-over, prow.length+over, True)], -over, prow.length+over)
    ledge(prow, -over, prow.length+over, DECK, 56.1, -.25, FACE, -1.1, True, False, True)
    ledge(prow, 0, prow.length, 4.35, 5.5, .55, "6b6a63")   # blank shop fascia
    if m.detail:
        ledge(prow, -over, prow.length+over, 55.9, 56.12, -.15, PALE, -1.15, True, True, True)
        fire_escape(powell, 9.0, 13.4)
        fire_escape(powell, 57.0, 61.2)
        fire_escape(ellis, 8.8, 13.0)

    # Party walls: the Market parapet returns, then a low coping. A few windows.
    for k, (a, b) in enumerate(zip(PARTY, PARTY[1:])):
        w = m.wall(a, b)
        if k == 0:
            ledge(w, 1.2, 5.5, DECK, CROWN, 0, FACE, -.8, True, False, True)
        ledge(w, 5.5 if k == 0 else 0, w.length, DECK, TOP+.1, 0, WHITE, -.4, False, False, True)
        count = round(w.length/4.4)
        for row in range(2, 10):
            for j in range(count):
                tint = room(k+12, j, row)
                if (j+k) % 2 == 0 and (m.detail or row > 3 or tint is ROOM):
                    w.panel((j+.5)*w.length/count, 14.4+row*3.8, 1.2, 1.9, tint, .07)
    court(m)
    rooftop(m)
