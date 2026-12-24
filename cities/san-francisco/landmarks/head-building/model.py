"""Head Building, 201 Post Street. Original geometry in metres. See source.json."""
from math import cos, pi, sin
from art import ashlar, curtain, glass, metal, warm, window

PLACE = dict(name="Head Building", at=[-122.4054068, 37.7884209], angle=8.97,
             group="building", order=98, view=[-1, 0, 29, 18.85, 60, 214], detail=54,
             replace=[[[-11.6, -19.4], [9.8, -19.4], [9.8, 19.4], [-10.5, 19.4],
                       [-10.5, 2.3], [-8.3, 2.3], [-8.3, -7.1], [-11.3, -7.1]]])

# Laser survey planes. The street faces stand behind a deep cornice.
E, N, S = 8.45, 17.85, -18.95
WN, WS = -10.7, -11.9                       # party walls beside 225 Post and 120 Maiden
NOTCH = (-8.3, -7.05, 2.2)                  # open slot on the west side
COURT = (-6.9, -2.2, -7.05, 2.2)            # inner light court
FLOOR = 21.5
ROOF = 55.9
BACK = .32                                  # glass sits this far behind the piers

STONE = ashlar("e6dcc3")
FACE = "e9dfc7"
TRIM = "f1e8d3"
SHADE = "d2c6aa"
MARBLE = "dedad3"
STEEL = metal("8b9c95")
COPPER = metal("7c9d8c")
DARK = glass("44535b")
SHADED = glass("5b676a")
BAND = glass("506468")
ROOM = window("5f625c")
DECK = "a9a9a4"


def bar(w, a, b, z, top, front, paint, back=-BACK, ends=True, under=True, lid=True, turn=(0, 0)):
    """A straight moulding or pier. 'turn' mitres an end around a street corner."""
    m = w.model
    a1, b1 = a-turn[0]*front, b+turn[1]*front
    p = [w.pt(a1, z, front), w.pt(b1, z, front), w.pt(b1, top, front), w.pt(a1, top, front)]
    q = [w.pt(a, z, back), w.pt(b, z, back), w.pt(b, top, back), w.pt(a, top, back)]
    m.quad(*p, paint)
    if lid:
        m.quad(p[3], p[2], q[2], q[3], paint)
    if under:
        m.quad(q[0], q[1], p[1], p[0], paint)
    if ends and not turn[0]:
        m.quad(q[0], p[0], p[3], q[3], paint)
    if ends and not turn[1]:
        m.quad(p[1], q[1], q[2], p[2], paint)


def occupied(face, floor, bay, side):
    """One fixed set of lit rooms, shared by both levels of detail."""
    return (face*37+floor*floor*11+bay*23+side*7+floor*bay*3) % 13 < 2


def arch(w, s, z, width, top, crown, detail):
    """Fill the wall above a round opening and show the thickness of its edge."""
    m, r, n = w.model, width/2, 10 if detail else 6
    spring = top-r
    pts = [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, c), (b, d) in zip(pts, pts[1:]):
        m.quad(w.pt(b, d), w.pt(a, c), w.pt(a, crown), w.pt(b, crown), FACE)
        m.quad(w.pt(a, c, -BACK), w.pt(a, c), w.pt(b, d), w.pt(b, d, -BACK), SHADE)
        if detail:
            k = (r+.26)/r
            a2, b2 = s+(a-s)*k, s+(b-s)*k
            c2, d2 = spring+(c-spring)*k, spring+(d-spring)*k
            m.quad(w.pt(b, d, .1), w.pt(a, c, .1), w.pt(a2, c2, .1), w.pt(b2, d2, .1), TRIM)


def pane(w, s, z, width, height, paint):
    w.panel(s, z, width, height, paint, .05-BACK)


def pair(w, face, floor, s, z, h, width, gap, detail):
    """Two sashes. Far away the dark pair shares one pane and lit rooms stay separate."""
    lit = [occupied(face, floor, round(s), k) for k in (0, 1)]
    if not detail:
        pane(w, s, z, 2*width+gap, h, DARK)
    for k, on in enumerate(lit):
        x = s+(2*k-1)*(width+gap)/2
        if detail:
            pane(w, x, z, width, h, ROOM if on else (SHADED if (floor+k+round(s)) % 4 == 0 else DARK))
            w.panel(x, z+h*.5-.05, width, .1, "535850", .1-BACK)
        elif on:
            w.panel(x, z, width, h, ROOM, .12-BACK)
    bar(w, s-gap/2, s+gap/2, z, z+h, -.1, FACE, under=False, lid=False)


def shopfront(w, face, centres, opening, foot, edge, detail):
    """The pale 1959 base, amber upper lights and marble street door on Post."""
    for i, s in enumerate(centres):
        entry = face == 1 and i == len(centres)-1
        arched = face == 0 and i < 2
        if entry:
            r = 1.36
            bar(w, s-opening/2, s-r, foot, 6.6, .06, MARBLE)
            bar(w, s+r, s+opening/2, foot, 6.6, .06, MARBLE)
            arch(w, s, foot, 2*r, 5.2, 6.6, detail)
            pane(w, s, foot, 2*r, 5.2-foot, warm("705d45"))
            if detail:
                w.arch(s, foot, 2.35, 4.85-foot, DARK, .1-BACK, 10)
                w.panel(s, 2.95, 2.4, .16, "5d4a3b", .15-BACK)
                for x in (-.52, .52):
                    w.panel(s+x, foot, .1, 3, "5d4a3b", .16-BACK)
                bar(w, s-.24, s+.24, 5.25, 6.15, .28, MARBLE)
            continue
        if face == 2:                       # Maiden Lane. Arrangement estimated.
            pane(w, s, foot+.1, opening, 6.1-foot, DARK)
            bar(w, s-opening/2, s+opening/2, 3.5, 4.2, -.05, FACE)
            if i == 2:
                pane(w, s, 4.3, opening*.5, 1.6, warm("8f6a48"))
        else:
            glow = i in ((2, 3, 5) if face == 0 else (0, 1))
            pane(w, s, foot+.5, opening, 3.2-foot, SHADED)
            if arched:
                arch(w, s, 4.15, opening*.8, 6.15, 6.6, detail)
                for a, b in ((s-opening/2, s-opening*.4), (s+opening*.4, s+opening/2)):
                    bar(w, a, b, 4.2, 6.6, 0, FACE)
                pane(w, s, 4.2, opening*.8, 2.0, DARK)
            else:
                pane(w, s, 4.2, opening, 2.1, warm("9a7048") if glow else glass("7a5d45"))
            bar(w, s-opening/2, s+opening/2, 3.4, 4.2, -.02, MARBLE)
            bar(w, s-opening/2, s+opening/2, foot, foot+.55, -.04, MARBLE)
            if face == 0 and i == 3:        # recessed shop door
                w.panel(s, foot, 1.9, 3.35-foot, glass("393632"), .02)


def facade(m, face, w, centres, single, gap):
    detail = m.detail
    size = w.length
    turn = ((1, 1), (1, 0), (0, 1))[face]   # Grant, Post, Maiden Lane
    foot = (-.62, .27, -.5)[face]
    opening = 2*single+gap                  # clear width between piers
    stops = [0] + [x for s in centres for x in (s-opening/2, s+opening/2)] + [size]
    piers = list(zip(stops[::2], stops[1::2]))

    # Piers run in tiers so the glazed second floor reads as one light band.
    for i, (a, b) in enumerate(piers):
        corner = i in (0, len(piers)-1)
        bar(w, a, b, -3, 6.6, 0, FACE if corner else MARBLE, under=False, lid=False)
        if corner:
            bar(w, a, b, 6.6, 12.1, 0, STONE, under=False, lid=False)
        else:
            c = (a+b)/2
            bar(w, c-.27, c+.27, 7.4, 12.1, -.06, STEEL, under=False, lid=False)
        bar(w, a, b, 12.1, 54.2, 0, STONE, under=False, lid=False)
        if detail and not corner:           # capitals between the upper arches
            bar(w, a+.27, b-.27, 52.1, 53.1, .17, TRIM, back=0)
    inner = (piers[0][1], piers[-1][0])

    shopfront(w, face, centres, opening, foot, inner, detail)
    bar(w, 0, size, 6.6, 7.3, .1, FACE, back=0, turn=turn)
    if detail:
        bar(w, 0, size, 7.3, 7.5, .26, TRIM, back=0, turn=turn)

    # Second floor. A continuous row of steel lights with a high transom.
    a, b = inner
    w.panel((a+b)/2, 7.4, b-a, 4.7, BAND, .05-BACK)
    for i, s in enumerate(centres):
        for k in range(3):
            if occupied(face, 2, i*3+k, 0):
                w.panel(s+(k-1)*opening/3, 7.6, opening/3-.1, 2.7, ROOM, .11-BACK)
        if detail:
            for x in (-opening/6, opening/6):
                w.panel(s+x, 7.4, .12, 4.7, STEEL, .16-BACK)
    bar(w, a, b, 10.3, 10.5, .22-BACK, STEEL, ends=False)

    # Main belt, third floor display windows and the belt below the shaft.
    bar(w, 0, size, 12.1, 12.65, .2, FACE, back=0, turn=turn)
    bar(w, 0, size, 12.65, 13.0, .65, TRIM, back=0, turn=turn)
    for i, s in enumerate(centres):
        pane(w, s, 13.45, opening, 3.1, DARK)
        if occupied(face, 3, i, 1):
            w.panel(s, 13.5, opening*.48, 2.1, ROOM, .12-BACK)
        if detail:
            for x in (-opening*.24, opening*.24):
                w.panel(s+x, 13.45, .13, 3.1, STEEL, .17-BACK)
            w.panel(s, 15.65, opening, .13, STEEL, .18-BACK)
    bar(w, a, b, 13.0, 13.45, -.04, FACE, ends=False)
    bar(w, a, b, 16.55, 17.4, -.04, FACE, ends=False)
    bar(w, 0, size, 17.4, 17.85, .5, TRIM, back=0, turn=turn)

    # Six matching office floors at the surveyed four metre rhythm.
    for floor in range(6):
        z = 17.95+4*floor
        for s in centres:
            pair(w, face, floor+4, s, z, 2.75, single, gap, detail)
        bar(w, a, b, z+2.75, z+4 if floor < 5 else 41, -.09, FACE, ends=False)
        if detail:
            for s in centres:
                bar(w, s-opening/2, s+opening/2, z+2.85, z+3.05, .05, TRIM, back=-.09)
                if floor < 5:
                    bar(w, s-opening/2, s+opening/2, z+3.78, z+3.98, .08, TRIM, back=-.09)

    # Bracketed belt and the short tenth floor.
    bar(w, 0, size, 41.0, 41.9, .22, FACE, back=0, turn=turn)
    bar(w, 0, size, 41.9, 42.4, .85, TRIM, back=0, turn=turn)
    if detail:
        count = round(size/1.24)
        for i in range(count):
            s = size*(i+.5)/count
            bar(w, s-.17, s+.17, 41.3, 41.9, .68, TRIM, back=.22, lid=False)
    for s in centres:
        pair(w, face, 10, s, 42.75, 2.25, single, gap, detail)
    bar(w, a, b, 42.4, 42.75, -.09, FACE, ends=False)
    bar(w, a, b, 45.0, 45.4, -.09, FACE, ends=False)
    bar(w, 0, size, 45.4, 45.8, .38, TRIM, back=0, turn=turn)

    # Paired sashes and a green arched light share each two-storey opening.
    for i, s in enumerate(centres):
        pair(w, face, 11, s, 46.05, 2.75, single, gap, detail)
        pane(w, s, 49.45, opening, 3.0, DARK)
        if occupied(face, 12, i, 0):
            w.panel(s, 49.5, opening*.3, 2.55, ROOM, .12-BACK)
        arch(w, s, 49.45, opening, 52.45, 53.1, detail)
        if detail:
            for x in (-opening*.18, opening*.18):
                w.panel(s+x, 49.45, .13, 2.8, COPPER, .17-BACK)
            w.panel(s, 50.75, opening, .12, COPPER, .18-BACK)
            bar(w, s-.2, s+.2, 52.35, 53.1, .22, TRIM, back=0)
    bar(w, a, b, 45.8, 46.05, -.09, FACE, ends=False)
    bar(w, a, b, 48.8, 49.45, -.05, FACE, ends=False)

    # Entablature. The cornice slabs are added once in build().
    bar(w, 0, size, 53.1, 53.9, .14, FACE, back=0, turn=turn)
    if detail:
        bar(w, 0, size, 53.9, 54.15, .34, TRIM, back=0, turn=turn)
        count = round(size/.52)
        for i in range(count):
            s = size*(i+.5)/count
            w.panel(s, 54.15, .28, .24, TRIM, .36)
        count = round(size/1.06)
        for i in range(count):
            s = size*(i+.5)/count
            bar(w, s-.21, s+.21, 54.68, 55.25, 1.22, TRIM, back=.3, lid=False)
        for s in centres:                   # low cresting on the cornice lip
            for x in (-.25, .25):
                c = s+x*(opening+gap+1)
                bar(w, c-.24, c+.24, 56.5, 56.9, 1.45, TRIM, back=1.2)


def shelf(m, z, top, out, paint):
    """A mitred U-shaped slab around Post, Grant and Maiden Lane."""
    ring = [(WS, S), (WS-.3, S-out), (E+out, S-out), (E+out, N+out), (WN, N+out), (WN, N), (E, N), (E, S)]
    m.prism(ring, z, top, paint, bottom=True)


def court_wall(m, a, b, z, top, count, start, face, tint):
    """Pale utility walls with modest dark windows, estimated below the parapet."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, top-z, tint, 0)
    if count:
        for floor in range(start, 11):
            for i in range(count):
                s = w.length*(i+.5)/count
                on = occupied(face, floor, i, 0)
                if m.detail or on:
                    w.panel(s, 18.6+4*(floor-4), 1.1, 1.9, ROOM if on else DARK, .06)


def rooftop(m):
    rim = "c4c4bc"
    # Closed cornice attic. It rises above the main roof along all street sides.
    outer = [(WS, S-.35), (E+.75, S-.35), (E+.75, N+.3), (WN, N+.3)]
    inside = [(WN, 15.75), (6.85, 15.75), (6.85, -16.4), (WS, -16.4)]
    ring = outer+inside
    m.sides(ring, 56.0, ring, 58.65, "c9cbbd")
    m.cap(ring, 58.65, "b4b6b0")
    if m.detail:
        for p, q in zip(outer, outer[1:]):
            m.wall(p, q).panel(m.wall(p, q).length/2, 58.42, m.wall(p, q).length, .23, metal("5f8b78"), .05)

    # Main machine room, neighbouring housings and the broad raised roof slab.
    m.prism([(-10.68, 5.75), (-3.7, 5.75), (-3.7, 15.35), (-10.68, 15.35)], 55.3, 60.55, "cfcabd", DECK)
    if m.detail:
        for x, y, wide, deep in ((-7.19, 5.95, 6.98, .4), (-7.19, 15.15, 6.98, .4),
                                 (-3.9, 10.55, .4, 8.8), (-10.48, 10.55, .4, 8.8)):
            m.box(x, y, 60.55, wide, deep, .65, rim, bottom=False)
    m.box(-2.55, 9.2, 55.5, 2.1, 5, 4.3, "bfc0ba", bottom=False)
    m.box(1.25, 9.6, 55.5, 2.5, 5.2, 4.3, "c3c6c3", bottom=False)
    m.box(5.3, 10.5, 55.5, 3.0, 7.2, 3.05, "a9b0b1", bottom=False)
    m.box(2.95, -.6, 55.5, 7.7, 5.7, 1.4, "bfc2bf", top="adb3b2", bottom=False)
    # Long pale housings behind the Maiden Lane side.
    for x, wide in ((-7.55, 4.2), (-1.65, 5.1)):
        m.box(x, -12.05, 55.5, wide, 3.0, 2.3, "d8d8d0", top="e1e1d9", bottom=False)
    if m.detail:
        for x, y, wide, deep, h in ((-6.9, -8.8, 2.0, 1.1, 2.6), (-4.35, -8.9, 1.5, 1.0, 2.7),
                                    (5.0, -7.4, 1.2, 3.2, 1.35), (-5.2, 5.0, 4.8, 1.0, 1.6)):
            m.box(x, y, 55.5, wide, deep, h, "babdb8", bottom=False)
        for x in (-8.7, -6.4, -3.2, -.2):   # vents, positions simplified
            m.box(x, -12.05, 57.8, .85, 1.1, .28, "8f9999", bottom=False)
        for x, y in ((4.6, 8.8), (4.6, 12.1), (6.0, 8.8), (6.0, 12.1)):
            m.column(x, y, 58.55, .5, .22, "6f7b7e", 10)
        for y in (-1.95, -.6, .75):
            m.box(2.95, y, 56.9, 7.1, .1, .1, rim, bottom=False)


def build(m):
    nx, n0, n1 = NOTCH
    x0, x1, y0, y1 = COURT
    e, n, s = E-BACK, N-BACK, S+BACK

    # Recessed core. The street piers and floor bands fill out to the wall plane.
    for p, q in (((WS, s), (e, s)), ((e, s), (e, n)), ((e, n), (WN, n))):
        w = m.wall(p, q)
        w.panel(w.length/2, -3, w.length, 59, SHADE, 0)
    party = "d9d2c2"
    for p, q in (((WN, N), (WN, n1)), ((WS, n0), (WS, S))):
        w = m.wall(p, q)
        w.panel(w.length/2, -3, w.length, 59, party, 0)
    # Exposed west walls and the deep slot beside 225 Post.
    court_wall(m, (WN, n1), (nx, n1), 24, ROOF, 0, 6, 3, party)
    court_wall(m, (nx, n1), (nx, n0), 24, ROOF, 2, 6, 3, party)
    court_wall(m, (nx, n0), (WS, n0), -3, ROOF, 1, 6, 4, party)
    m.box((WN+nx)/2, (n0+n1)/2, -3, nx-WN, n1-n0, 27, party, top=DECK, bottom=False)

    hole = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
    top = [(WS, S), (E, S), (E, N), (WN, N), (WN, n1), (nx, n1), (nx, n0), (WS, n0)]
    m.cap(top, ROOF, DECK, [hole])
    for i in range(4):
        court_wall(m, hole[i], hole[(i+1) % 4], FLOOR, ROOF, (2, 1, 2, 1)[i], 5, 5+i, "d7d3c8")
    m.cap(hole[::-1], FLOOR, "8b8d8a")
    if m.detail:                            # open landings suggested by repeated returns
        for floor in range(7):
            m.box(-5.0, (y0+y1)/2, 25.4+4.05*floor, .8, y1-y0-.1, .12, metal("858b88"))

    facade(m, 0, m.wall((E, S), (E, N)), [18.3+4.97*k for k in range(-3, 4)], 1.42, .55)
    facade(m, 1, m.wall((E, N), (WN, N)), [3.15, 7.42, 11.68, 15.95], 1.32, .55)
    facade(m, 2, m.wall((WS, S), (E, S)), [3.35, 8.0, 12.65, 17.3], 1.55, .55)

    shelf(m, 54.4, 54.7, .55, FACE)
    shelf(m, 55.25, 56.5, 1.5, TRIM)
    rooftop(m)
