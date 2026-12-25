"""Shreve Building, 201 Grant Avenue and 210 Post Street. Original geometry.

Local metres. +X faces Grant Avenue, -Y faces Post Street, +Y Campton Place.
Heights are above a survey datum at the Post and Grant corner. See source.json.
"""
from math import cos, pi, sin
from art import ashlar, glass, metal, warm, window

PLACE = dict(name="Shreve Building", at=[-122.4055139, 37.7889283], angle=8.95,
             group="building", order=98, view=[1, 0, 23, 19.0, 56, -62], detail=54,
             replace=[[[-11.9, -19.2], [9.4, -19.2], [9.4, 19], [-11.9, 19]]])

DATUM = -.7                                 # survey datum relative to the map ground at `at`
W, E, S, N = -12.0, 8.8, -18.75, 18.65
PLAIN = 18.3                                # brick part of the Campton Place wall
ROOF = 50.0
BACK = .34                                  # glass sits this far behind the pavilions
MID = -.14                                  # the wall between pavilions stands back a little

STONE = ashlar("ddd7cc")
FACE = "e0dace"
TRIM = "eee9df"
SHADE = "c8c1b5"
PARTY = "d2cbbf"
DECK = "c3c4c1"
FRAME = metal("2b3338")
DARK = glass("3d4a52")
PALE = glass("77807e")                      # drawn shades
ROOM = window("5c5f59")
AWNING = "333d52"
IRON = "aeaaa1"

SILLS = (17.95, 21.95, 26.0, 30.1, 34.1)    # floors four to eight
# Bay boundaries along each street wall, then the window centre of each pavilion.
POST = ([5.6, 10.45, 15.3], [(0, 5.6, 2.75), (15.3, 20.8, 18.25)])
GRANT = ([6.3, 11.1, 16.05, 20.95, 25.9, 30.7], [(0, 6.3, 2.95), (30.7, 37.4, 34.1)])
CAMPTON = ([], [(0, 5.6, 2.7)])


def bar(w, a, b, z, top, front, paint, back=-BACK, ends=True, under=True, lid=True, turn=(0, 0)):
    """A straight band or pier. `turn` mitres an end around a street corner."""
    m = w.model
    a1, b1 = a-turn[0]*front, b+turn[1]*front
    a0, b0 = a-turn[0]*back, b+turn[1]*back
    p = [w.pt(a1, z, front), w.pt(b1, z, front), w.pt(b1, top, front), w.pt(a1, top, front)]
    q = [w.pt(a0, z, back), w.pt(b0, z, back), w.pt(b0, top, back), w.pt(a0, top, back)]
    m.quad(*p, paint)
    if lid:
        m.quad(p[3], p[2], q[2], q[3], paint)
    if under:
        m.quad(q[0], q[1], p[1], p[0], paint)
    if ends and not turn[0]:
        m.quad(q[0], p[0], p[3], q[3], paint)
    if ends and not turn[1]:
        m.quad(p[1], q[1], q[2], p[2], paint)


def occupied(face, floor, k):
    """One fixed set of lit rooms, shared by both levels of detail."""
    return (face*31+floor*floor*7+k*19+floor*k*5) % 17 < 3


def pane(w, s, z, width, h, paint, out=.04):
    w.panel(s, z, width, h, paint, out-BACK)


def sash(w, face, floor, k, s, z, width, h):
    """A double-hung window. The far model keeps the pane and drops the bars."""
    lit = occupied(face, floor, k)
    pane(w, s, z, width, h, ROOM if lit else DARK)
    if w.model.detail:
        if not lit and (floor*3+k*5+face) % 4 < 2:
            pane(w, s, z+h*.5, width, h*.5, PALE, .06)
        pane(w, s, z+h*.5-.05, width, .1, FRAME, .09)


def surround(w, s, z, width, h, front=.09):
    """Raised trim beside and above a pavilion window."""
    if w.model.detail:
        r = width/2
        for a, b in ((s-r-.38, s-r), (s+r, s+r+.38)):
            bar(w, a, b, z-.1, z+h+.36, front, TRIM, back=0, under=False)
        bar(w, s-r, s+r, z+h, z+h+.36, front, TRIM, back=-.02, ends=False)
        bar(w, s-r-.5, s+r+.5, z-.32, z-.1, .24, TRIM, back=0)


def punched(w, a, b, s, width, z, top, sill, head, front):
    """Solid wall from a to b with one square opening."""
    r = width/2
    bar(w, a, s-r, z, top, front, STONE, under=False, lid=False)
    bar(w, s+r, b, z, top, front, STONE, under=False, lid=False)
    bar(w, s-r, s+r, z, sill, front, STONE, ends=False, under=False)
    bar(w, s-r, s+r, head, top, front, STONE, ends=False, lid=False)


def arched(w, a, b, s, width, z, top, sill, crown):
    """Solid wall around a round-headed opening, with a trimmed arch."""
    m, r, n = w.model, width/2, 10 if w.model.detail else 6
    spring = crown-r
    bar(w, a, s-r, z, top, 0, STONE, under=False, lid=False)
    bar(w, s+r, b, z, top, 0, STONE, under=False, lid=False)
    bar(w, s-r, s+r, z, sill, 0, STONE, ends=False, under=False)
    arc = [(cos(pi*i/n), sin(pi*i/n)) for i in range(n+1)]
    for (c, d), (e, f) in zip(arc, arc[1:]):
        p, q = (s+r*c, spring+r*d), (s+r*e, spring+r*f)
        m.quad(w.pt(*q, 0), w.pt(*p, 0), w.pt(p[0], top, 0), w.pt(q[0], top, 0), STONE)
        m.quad(w.pt(*p, 0), w.pt(*q, 0), w.pt(*q, -BACK), w.pt(*p, -BACK), SHADE)
        if m.detail:
            k = r+.32
            u, v = (s+k*c, spring+k*d), (s+k*e, spring+k*f)
            m.quad(w.pt(*q, .1), w.pt(*p, .1), w.pt(*u, .1), w.pt(*v, .1), TRIM)
    if m.detail:
        bar(w, s-.2, s+.2, crown-.1, crown+.55, .28, TRIM, back=0)


def pavilion(w, face, a, b, s, door):
    """A solid end bay with one window to each floor."""
    detail = w.model.detail
    k = 20+round(s)
    # Street opening, 3 m wide under a bracketed hood.
    punched(w, a, b, s, 2.95, -3, 7.0, -2, 4.15, 0)
    pane(w, s, -2, 2.95, 6.15, DARK)
    if door:
        pane(w, s, 2.9, 2.5, 1.05, warm("a07c50"), .07)
    bar(w, s-2.15, s+2.15, 5.5, 5.95, .62, TRIM, back=0)
    if detail:
        bar(w, a-.0, b, -2, .95, .1, TRIM, back=0)
        pane(w, s, -2, 2.95, 2.95, DARK, BACK+.13)
        for x in (-1.75, 1.75):
            bar(w, s+x-.2, s+x+.2, .95, 4.6, .1, TRIM, back=0)
            bar(w, s+x-.2, s+x+.2, 4.5, 5.5, .42, TRIM, back=0)
        w.panel(s, 4.6, 2.9, .7, SHADE, .04)
        for x in (-.5, .5) if door else (0,):
            pane(w, s+x, .95, .1, 1.9, FRAME, .1)
        pane(w, s, 2.75, 2.95, .13, FRAME, .11)
        for i in range(9):
            bar(w, s-1.9+i*.475-.09, s-1.9+i*.475+.09, 5.32, 5.5, .5, TRIM, back=0, lid=False)

    # Second floor below a pediment, then the third floor and its frieze.
    punched(w, a, b, s, 1.8, 7.7, 13.35, 8.35, 11.9, 0)
    sash(w, face, 2, k, s, 8.35, 1.8, 3.55)
    bar(w, s-1.95, s+1.95, 12.3, 12.55, .6, TRIM, back=0)
    m = w.model
    tip, left, right = [[w.pt(s+x, z, o) for o in (.6, 0)] for x, z in ((0, 13.3), (-1.95, 12.55), (1.95, 12.55))]
    m.tri(left[0], right[0], tip[0], SHADE if detail else TRIM)
    m.quad(left[1], left[0], tip[0], tip[1], TRIM)
    m.quad(tip[1], tip[0], right[0], right[1], TRIM)
    if detail:
        for x in (-1, 1):
            m.quad(*[w.pt(s+x*u, z, .66) for u, z in
                     (((1.95, 12.55), (0, 13.3), (0, 13.08), (1.5, 12.55)) if x < 0 else
                      ((1.95, 12.55), (1.5, 12.55), (0, 13.08), (0, 13.3)))][::x], TRIM)
            bar(w, s+x*1.5-.19, s+x*1.5+.19, 11.3, 12.3, .42, TRIM, back=0)
            bar(w, s+x*1.12-.19, s+x*1.12+.19, 7.8, 12.0, .09, TRIM, back=0)
    punched(w, a, b, s, 1.8, 13.35, 17.4, 13.6, 16.05, 0)
    sash(w, face, 3, k, s, 13.6, 1.8, 2.45)
    surround(w, s, 13.6, 1.8, 2.45)

    # Five plain office floors.
    for f, z in enumerate(SILLS):
        low = 17.4 if f == 0 else z-.6
        high = SILLS[f+1]-.6 if f < 4 else 38.1
        punched(w, a, b, s, 1.8, low, high, z, z+2.75, 0)
        sash(w, face, f+4, k, s, z, 1.8, 2.75)
        surround(w, s, z, 1.8, 2.75)

    # Two upper floors read as one arched bay. A short attic follows.
    punched(w, a, b, s, 2.3, 38.1, 41.7, 38.8, 41.15, 0)
    sash(w, face, 9, k, s, 38.8, 2.3, 2.35)
    arched(w, a, b, s, 2.3, 41.7, 45.75, 42.45, 45.4)
    pane(w, s, 42.45, 2.3, 2.95, ROOM if occupied(face, 10, k) else DARK)
    punched(w, a, b, s, 2.3, 45.75, 49.5, 46.6, 48.05, 0)
    sash(w, face, 11, k, s, 46.6, 2.3, 1.45)
    if detail:
        pane(w, s, 43.85, 2.3, .1, FRAME, .09)
        bar(w, s-1.35, s+1.35, 41.85, 42.15, .16, TRIM, back=0)
        # Large consoles hold the cornice at each side of the pavilion.
        for x in (a+.55, b-.55):
            for d in (-.3, .3):
                bar(w, x+d-.2, x+d+.2, 37.0, 38.0, .62, TRIM, back=0)


def middle(w, face, stops):
    """The recessed bays between pavilions."""
    m, detail = w.model, w.model.detail
    a, b = stops[0], stops[-1]
    c = (a+b)/2

    # Shopfront in a dark frame, with plain awnings and no lettering.
    pane(w, c, -2, b-a, 9.0, DARK)
    bar(w, a, b, 3.35, 3.85, -.12, FRAME, ends=False)
    for i, (p, q) in enumerate(zip(stops, stops[1:])):
        s, wide = (p+q)/2, q-p-.5
        if (face, i) in {(0, 0), (1, 1), (1, 3)}:
            pane(w, s, 4.15, wide*.62, 2.1, warm("8f7450"), .07)
        if (face, i) in {(0, 1), (1, 0), (1, 2)}:
            pane(w, s-wide*.2, 1.0, wide*.36, 2.1, warm("6f6150"), .07)
        if (face, i) != (1, 4):
            m.quad(w.pt(p+.15, 3.05, .85), w.pt(q-.15, 3.05, .85),
                   w.pt(q-.15, 3.6, -.1), w.pt(p+.15, 3.6, -.1), AWNING)
            m.quad(w.pt(p+.15, 2.85, .85), w.pt(q-.15, 2.85, .85),
                   w.pt(q-.15, 3.05, .85), w.pt(p+.15, 3.05, .85), AWNING)
            for u in (p+.15, q-.15):        # closed ends, seen from both sides
                e = [w.pt(u, 3.6, -.1), w.pt(u, 3.05, .85), w.pt(u, 3.05, -.1)]
                m.tri(*e, AWNING)
                m.tri(*e[::-1], AWNING)
        if detail:
            for x in (-wide*.32, wide*.32):
                pane(w, s+x, 3.85, .09, 3.15, FRAME, .1)
            pane(w, s, 6.25, wide, .1, FRAME, .1)
            pane(w, s, 3.85, wide, .35, FRAME, .09)
            pane(w, s, -2, wide, 2.75, FRAME, .09)
            pane(w, s, .75, .1, 2.6, FRAME, .1)
    for p in stops:
        bar(w, max(a, p-.24), min(b, p+.24), -2, 7.0, -.06, FRAME, under=False, lid=False)

    # Piers run the full height behind the belts.
    piers = [(max(a, p-.48), min(b, p+.48)) for p in stops]
    for p, q in piers:
        bar(w, p, q, 7.0, 49.5, MID+.04, STONE, under=False, lid=False)
    solid = [(7.0, 8.3), (12.0, 13.5), (16.1, 17.95)]
    solid += [(z+2.8, SILLS[f+1]) for f, z in enumerate(SILLS[:4])]
    solid += [(36.9, 38.75), (41.1, 42.5), (45.15, 46.6), (48.05, 49.5)]
    for z, top in solid:
        bar(w, a, b, z, top, MID-.03, FACE, ends=False)

    for i, (p, q) in enumerate(zip(stops, stops[1:])):
        s = (p+q)/2
        # Broad three-part window on the second floor.
        wide = q-p-.96
        pane(w, s, 8.3, wide, 3.7, DARK)
        if occupied(face, 2, i):
            pane(w, s-wide*.27, 8.5, wide*.4, 2.5, ROOM, .07)
        if detail:
            for x in (-.5, -.23, .23, .5):
                pane(w, s+x*wide*.96, 8.3, .13, 3.7, FRAME, .1)
            for z in (8.3, 11.05, 11.87):
                pane(w, s, z, wide, .13, FRAME, .11)
            bar(w, p+.48, q-.48, 12.75, 12.95, .03, TRIM, back=MID, ends=False)
            bar(w, p+.48, q-.48, 13.3, 13.5, .06, TRIM, back=MID, ends=False)
        rows = [(3, 13.5, 2.6)]+[(f+4, z, 2.8) for f, z in enumerate(SILLS)]
        rows += [(9, 38.75, 2.35), (10, 42.5, 2.65), (11, 46.6, 1.45)]
        for floor, z, h in rows:
            for k, x in enumerate((-.98, .98)):
                sash(w, face, floor, i*2+k, s+x, z, 1.5, h)
            t = s-1.73, s-.23, s+.23, s+1.73
            for u, v in ((p+.48, t[0]), (t[1], t[2]), (t[3], q-.48)):
                if detail or u == t[1]:
                    bar(w, u, v, z, z+h, MID-.06, FACE, under=False, lid=False, ends=detail)
                else:
                    pane(w, (u+v)/2, z, v-u, h, FACE, .06)
            if detail and 4 < floor < 9:
                bar(w, p+.48, q-.48, z-.22, z, .06, TRIM, back=MID, ends=False)
                bar(w, p+.48, q-.48, z-.95, z-.78, 0, TRIM, back=MID, ends=False)
        if detail:
            bar(w, p+.48, q-.48, 42.2, 42.45, .05, TRIM, back=MID, ends=False)
            bar(w, p+.48, q-.48, 41.15, 41.35, 0, TRIM, back=MID, ends=False)

    # Capitals below the third-floor frieze and round columns on the upper floors.
    for p, (u, v) in zip(stops, piers):
        if detail:
            bar(w, u, v, 15.85, 16.3, .08, TRIM, back=MID)
        if a < p < b:
            n = 6 if detail else 3
            r = .42
            arc = [(-r*cos(pi*j/n), MID+.04+r*1.1*sin(pi*j/n)) for j in range(n+1)]
            for (x, o), (y, e) in zip(arc, arc[1:]):
                m.quad(w.pt(p+x, 38.3, o), w.pt(p+y, 38.3, e), w.pt(p+y, 45.3, e), w.pt(p+x, 45.3, o), TRIM)
            if detail:
                bar(w, p-.55, p+.55, 44.75, 45.3, .5, TRIM, back=MID)
                bar(w, p-.52, p+.52, 38.35, 38.9, .46, TRIM, back=MID)


def belts(w, turn):
    """Continuous mouldings that tie each street wall together."""
    detail, size = w.model.detail, w.length

    def band(z, top, out, paint=TRIM):
        bar(w, 0, size, z, top, out, paint, back=MID, turn=turn)

    def teeth(pitch, width, z, top, out, back=0):
        n = round(size/pitch)
        for i in range(n):
            s = size*(i+.5)/n
            bar(w, s-width/2, s+width/2, z, top, out, TRIM, back=back, lid=False)

    band(7.0, 7.4, .14, FACE)
    band(7.4, 7.75, .55)
    band(17.05, 17.35, .16, FACE)
    band(17.35, 17.65, .58)
    band(37.05, 37.45, .16, FACE)
    band(38.0, 38.35, .8)
    band(45.3, 45.8, .14, FACE)
    band(45.8, 46.15, .4)
    band(48.2, 48.75, .2, FACE)
    band(49.35, 49.75, 1.3, FACE)
    band(49.75, 50.17, 1.5)
    if detail:
        teeth(.42, .2, 17.15, 17.35, .36)
        teeth(.86, .34, 37.5, 38.0, .62)
        teeth(.5, .24, 48.55, 48.75, .38, .2)
        teeth(1.02, .44, 48.8, 49.35, 1.16)
        n = round(size/1.22)                # roundels in the lower frieze
        for i in range(n):
            s = size*(i+.5)/n
            ring = [w.pt(s+.21*cos(pi*j/4), 16.73+.21*sin(pi*j/4), .05) for j in range(8)]
            for j in range(1, 7):
                w.model.tri(ring[0], ring[j], ring[j+1], TRIM)


def fire_escape(m):
    """Balconies and stairs on the northern bay of Grant Avenue."""
    y0, y1, x0, x1 = 7.7, 11.9, 8.62, 9.85
    levels = [7.85, 13.2, 17.75, 21.7, 25.85, 30.0, 34.0, 38.45, 42.2, 45.9]
    for i, z in enumerate(levels):
        m.box((x0+x1)/2, (y0+y1)/2, z-.13, x1-x0, y1-y0, .13, IRON)
        if m.detail:
            for h in (.5, 1.0):
                m.rail([(x0, y0, z+h), (x1, y0, z+h), (x1, y1, z+h), (x0, y1, z+h)], .03, IRON, 3)
            for y in (y0, 8.75, 9.8, 10.85, y1):
                m.beam((x1, y, z), (x1, y, z+1), .03, IRON, 3)
        if i:
            low = levels[i-1]
            for x in ((9.2, 9.7) if m.detail else (9.45,)):
                m.beam((x, 10.35, low), (x, 9.2, z), .055 if m.detail else .09, IRON, 3)
    if m.detail:
        for y in (9.9, 10.35):              # gooseneck ladder over the cornice
            m.rail([(9.7, y, 45.9), (10.42, y, 49.2), (10.42, y, 50.9), (9.6, y, 50.9)], .035, IRON, 3)


def plain_wall(m):
    """Campton Place beyond the stone pavilion. Three wide bays, partly service."""
    w = m.wall((3.2, PLAIN), (W, PLAIN))
    w.panel(w.length/2, -3, w.length, 53, PARTY, 0)
    for z, top, out in ((7.4, 7.75, .3), (17.35, 17.65, .3), (37.0, 37.3, .28), (38.0, 38.35, .32),
                        (49.3, 49.86, .95)):
        bar(w, 0, w.length, z, top, out, TRIM, back=0)
    # Bay centre and width, with the third bay lit by a stair at raised levels.
    for i, (s, wide, lift) in enumerate(((2.2, 3.4, 0), (7.4, 3.8, 0), (12.3, 3.5, .6))):
        rows = [(2, 8.3, 3.7), (3, 13.4, 2.6)]+[(f+4, z, 2.6) for f, z in enumerate(SILLS)]
        rows += [(9, 38.8, 2.2), (10, 42.5, 2.6), (11, 46.7, 1.4)]
        for floor, z, h in rows:
            z += lift if 3 < floor < 9 else 0
            for k, x in enumerate((-wide*.25, wide*.25)):
                on = occupied(2, floor, i*2+k)
                w.panel(s+x, z, wide*.5-.25, h, ROOM if on else DARK, .04)
                if m.detail:
                    w.panel(s+x, z+h*.5-.05, wide*.5-.25, .1, FRAME, .08)
            if m.detail:
                bar(w, s-wide/2, s+wide/2, z-.2, z, .18, TRIM, back=0)
        w.panel(s, -2, wide*.8, 6.3 if i < 2 else 5.8, FRAME, .04)
        if m.detail:                        # service doors, arrangement estimated
            for k in (-1, 0, 1):
                w.panel(s+k*wide*.26, 1.7, wide*.2, 1.9, DARK, .07)


def shell(m):
    """Recessed core, party walls, light court and roof."""
    k = BACK
    court = [(W, 6.95), (-2.0, 6.95), (-2.75, 5.9), (-2.75, 3.7), (-2.0, 3.0), (-2.0, 1.6),
             (-2.75, .95), (-2.75, -1.3), (-2.2, -2.3), (W, -2.3)]
    m.wall((W, S+k), (E-k, S+k)).panel((E-k-W)/2, -3, E-k-W, 53, SHADE, 0)
    m.wall((E-k, S+k), (E-k, N-k)).panel((N-S)/2-k, -3, N-S-2*k, 53, SHADE, 0)
    m.wall((E-k, N-k), (3.2, N-k)).panel((E-k-3.2)/2, -3, E-k-3.2, 53, SHADE, 0)
    m.quad((3.2, N, -3), (3.2, PLAIN, -3), (3.2, PLAIN, 50), (3.2, N, 50), STONE)

    # Party walls rise as a low parapet around the west side and the court.
    for a, b in (((W, PLAIN), (W, 6.95)), ((W, -2.3), (W, S))):
        w = m.wall(a, b)
        w.panel(w.length/2, -3, w.length, 53.95, PARTY, 0)
        if a[1] < 0:                        # five floors of small windows, as surveyed
            for f, z in enumerate((30.2, 34.3, 38.5, 42.7, 46.75)):
                for i, y in enumerate((-9.15, -11.4, -13.85)):
                    on = occupied(3, f+7, i)
                    w.panel(a[1]-y, z, 1.15, 2.1, ROOM if on else DARK, .04)
                    if m.detail:
                        bar(w, a[1]-y-.7, a[1]-y+.7, z-.16, z, .1, TRIM, back=0)
    for j, (a, b) in enumerate(zip(court, court[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 14, w.length, 36.95, PARTY, 0)
        spots = {0: (2.05, 6.6), 2: (1.1,), 6: (1.12,), 8: (3.2, 7.75)}.get(j, ())
        for i, s in enumerate(spots):
            for f in range(8):
                z = 17.7+4.05*f
                on = occupied(4, f+3, j+i)
                if m.detail or on or j in (0, 8):
                    w.panel(s, z, 1.45, 2.3, ROOM if on else DARK, .04)
    m.cap(court[::-1], 14, "a3a39d")
    m.quad((W, 6.95, -3), (W, -2.3, -3), (W, -2.3, 14), (W, 6.95, 14), PARTY)

    floor = [(W, S), (E, S), (E, PLAIN), (W, PLAIN)]+court
    m.cap(floor, ROOF, DECK)

    def coping(x0, x1, y0, y1):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, .95, PARTY, top=TRIM, bottom=False)
    coping(W+.01, W+.5, 6.96, 17.6)
    coping(W+.5, -1.35, 6.96, 7.65)
    coping(-1.99, -1.35, -2.95, 6.96)
    coping(W+.5, -1.99, -2.95, -2.31)
    coping(W+.01, W+.5, -6.85, -2.31)


def roof(m):
    """Street parapet, penthouse, tanks and small equipment from the laser survey."""
    outer = [(W-.2, S-.35), (E+.4, S-.35), (E+.4, N+.25), (W-.2, N+.25)]
    inner = [(W-.2, 17.6), (7.95, 17.6), (7.95, -17.75), (W-.2, -17.75)]
    ring = outer+inner
    m.sides(ring, 49.8, ring, 51.65, TRIM)
    m.cap(ring, 51.65, "e6e2d9")
    if m.detail:                            # low piers divide the parapet
        for a, b, n in ((outer[0], outer[1], 9), (outer[1], outer[2], 16)):
            w = m.wall(a, b)
            for i in range(n):
                s = .35+(w.length-.7)*i/(n-1)
                bar(w, s-.32, s+.32, 50.1, 51.72, .16, TRIM, back=-.3, under=False)
    # Machine room on the Post Street party wall, with a raised rim.
    x0, x1, y0, y1 = -12.2, -6.05, -17.35, -6.9
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    rim = [(x0+.7, y0+.7), (x1-.7, y0+.7), (x1-.7, y1-.7), (x0+.7, y1-.7)]
    m.sides(ring, 49.9, ring, 56.45, "d8d2c7")
    m.cap(ring, 56.45, "e2ddd3", [rim])
    m.sides(rim[::-1], 55.6, rim[::-1], 56.45, "cbc5ba")
    m.cap(rim, 55.6, "a79f94")
    if m.detail:
        w = m.wall((x1, y0), (x1, y1))
        w.panel(2.4, 50.05, 1, 2.1, metal("7d8383"), .04)
        for s in (5.2, 8):
            w.panel(s, 52.6, 1.3, 1.5, DARK, .04)
    # Stair bulkhead with a sloping top.
    a, b, c, d = -3.65, 1.95, -9.85, -7.25
    m.quad((a, c, 50.75), (b, c, 52.75), (b, d, 52.75), (a, d, 50.75), "b9bab5")
    m.quad((a, c, 50), (b, c, 50), (b, c, 52.75), (a, c, 50.75), "d0ccc3")
    m.quad((b, d, 50), (a, d, 50), (a, d, 50.75), (b, d, 52.75), "d0ccc3")
    m.quad((b, c, 50), (b, d, 50), (b, d, 52.75), (b, c, 52.75), "d0ccc3")
    m.quad((a, d, 50), (a, c, 50), (a, c, 50.75), (a, d, 50.75), "d0ccc3")
    # Three round tanks beside the court.
    for x, y, r, top in ((-10, 10.25, 1.6, 52.45), (-7.4, 8.8, 1.1, 52.45), (-7.4, 11.1, .85, 52.1)):
        m.column(x, y, 50, r, top-50, metal("a9aeab"), 16 if m.detail else 8, cap="b9bdba")
    for x, y, wide, deep, h in ((6.9, -8.4, 1.3, 1.9, 1.2), (6.3, -6.2, .9, 1, .9)):
        m.box(x, y, 50, wide, deep, h, "aab0af", bottom=False)
    if m.detail:
        for x, y, wide, deep, h in ((2.6, 14, 1, .9, 1), (-2.5, 11.7, 1.1, 1.2, .5), (7, 6.9, 1, 1, .7),
                                    (1.8, -10.4, .9, .7, 1), (-10.4, 12.7, .9, .6, 1.4)):
            m.box(x, y, 50, wide, deep, h, "b2b6b3", bottom=False)
        for x, y in ((-4.2, 13.2), (3.4, 5), (3.8, -3.4), (-1.8, -13.5)):
            m.column(x, y, 50, .16, .8, "8d9493", 8)


def build(m):
    shell(m)
    for face, (a, b, (stops, ends), turn) in enumerate((
            ((W, S), (E, S), POST, (0, 1)),
            ((E, S), (E, N), GRANT, (1, 1)),
            ((E, N), (3.2, N), CAMPTON, (1, 0)))):
        w = m.wall(a, b)
        for i, (p, q, s) in enumerate(ends):
            pavilion(w, face, p, q, s, (face, i) in {(0, 0), (1, 1)})
        if stops:
            middle(w, face, stops)
        belts(w, turn)
    plain_wall(m)
    fire_escape(m)
    roof(m)
    # Move everything from the survey datum to the smoothed map ground.
    m.faces = [(*[(x, y, z+DATUM) for x, y, z in f[:3]], f[3]) for f in m.faces]
