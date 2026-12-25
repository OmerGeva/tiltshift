"""50 Beale Street, the former Bechtel headquarters. Metres. See source.json.

+X faces Market Street, -Y Beale Street, -X Mission Street and +Y the
backs of 45 Fremont Street and 350 Mission Street.
"""
from art import ashlar, glass, metal, rectangle, warm

PLACE = {'name': '50 Beale Street',
 'at': [-122.39647089, 37.79125445],
 'angle': 134.746,
 'group': 'building',
 'order': 80,
 'view': [0, 0, 50, 17.95, 53, 284],
 'detail': 54,
 'replace': [[(-35.08, 18.5), (-34.89, -20.5), (36.26, -19.26), (35.89, 18.5)]]}

X, Y = 35.65, 19.65                         # curtain wall, from laser returns
SOFFIT, SILL, ROOF, TOP = 5.0, 6.9, 90.3, 91.5
FLOORS = 22                                 # office storeys above the lobby
STOREY = (ROOF-SILL)/FLOORS
CORNER = .85
DECK, SCREEN = 97.6, 98.5                   # the set-back plant storey

BRONZE = metal('6a5e54')
FIN = metal('4b423b')
TRIM = metal('857769')
LOUVRE = metal('2d2a29')
PANES = glass('5f6d78'), glass('566470'), glass('67747d')
MIRROR = glass('5c6a75')
LIT = warm('77736a'), warm('6d6e6d'), warm('807a6e')
SHOP = warm('8a7355')
GRAVEL = metal('aeaaa3')
PALE = metal('c1beb7')
STEEL = metal('979a99')
DARK = metal('555b5e')
RUST = metal('a68c6c')

# Eight windows, a louvre, six blank core bays, a louvre and eight windows.
END = 'w'*8 + 'v' + '.'*6 + 'v' + 'w'*8
LONG = 'w'*42


def room(face, floor, bay):
    """A paint for an occupied office of two to four bays, else None."""
    k = bay + 2*(floor % 2) + face
    seed = (k//4*7919 + floor*104729 + face*1299709) * 2654435761 % 2**32 >> 8
    if seed % 100 > 19 or k % 4 > 1 + seed//100 % 3:
        return None
    return LIT[seed//300 % 3]


def curtain_wall(m, w, face, plan):
    n = len(plan)
    step = (w.length-2*CORNER)/n
    middle = w.length/2

    def at(i):
        return CORNER+(i+.5)*step
    w.panel(middle, SOFFIT, w.length, TOP-SOFFIT, BRONZE, 0)
    if not m.detail:
        # Broad dark strips and floor bands carry the same grid from afar.
        for a, b in ((0, n),) if face in (0, 2) else ((0, 8), (16, 24)):
            s, width = CORNER+(a+b)*step/2, (b-a)*step
            w.panel(s, SILL+.75, width, ROOF-SILL-1.2, MIRROR, .06)
            for f in range(1, FLOORS):
                w.panel(s, SILL+f*STOREY-.45, width, 1.2, BRONZE, .12)
    for i, kind in enumerate(plan):
        s = at(i)
        for f in range(FLOORS):
            z = SILL+f*STOREY
            lit = room(face, f, i) if kind == 'w' else None
            if kind == 'w' and (m.detail or lit):
                pane = lit or PANES[(i*5+f*3+(i*f) % 7) % 3]
                w.panel(s, z+.75, step-.44, STOREY-1.2, pane, .05 if m.detail else .18)
            if kind == 'v' and m.detail:
                w.panel(s, z+.6, step-.4, STOREY-.8, LOUVRE, .05)
    if m.detail:
        # The low transom in every window, then panel joints on the core.
        for a, b in ((0, n),) if face in (0, 2) else ((0, 8), (16, 24)):
            for f in range(FLOORS):
                w.panel(CORNER+(a+b)*step/2, SILL+f*STOREY+1.42, (b-a)*step, .1, FIN, .09)
        if face in (1, 3):
            for f in range(FLOORS):
                w.panel(middle, SILL+f*STOREY+.3, 6*step, .09, FIN, .05)
    elif face in (1, 3):
        for i in (8, 15):
            w.panel(at(i), SILL+.6, step-.3, ROOF-SILL-.8, LOUVRE, .06)
    # Slender projecting mullions run unbroken from the apron to the roof.
    for i in range(n+1):
        s = CORNER+i*step
        if m.detail:
            r, out = .11, .24
            for p, q in (((s-r, 0), (s-r, out)), ((s-r, out), (s+r, out)), ((s+r, out), (s+r, 0))):
                m.quad(w.pt(p[0], 6.1, p[1]), w.pt(q[0], 6.1, q[1]),
                       w.pt(q[0], TOP-.75, q[1]), w.pt(p[0], TOP-.75, p[1]), FIN)
        else:
            w.panel(s, 6.1, .4, TOP-6.85, FIN, .24)


def street(m):
    """Deep square piers in front of a recessed lobby and shops."""
    core = [(-X+2.6, -Y+3), (X-2.6, -Y+3), (X-2.6, Y-.4), (-X+2.6, Y-.4)]
    m.sides(core, -3, core, SOFFIT, FIN)
    m.quad(*[(x, y, SOFFIT) for x, y in rectangle(0, 0, 2*X, 2*Y)][::-1], TRIM)
    for i in range(11):
        x = -X+.65+i*(2*X-1.3)/10
        for y in (-Y+.85, Y-.85) if i in (0, 10) or m.detail else (-Y+.85,):
            m.box(x, y, -3, 1.3, 1.7, SOFFIT+3, BRONZE, top=False, bottom=False)
    for x in (-X+.85, X-.85):
        for y in (-Y/3, Y/3):
            m.box(x, y, -3, 1.7, 1.3, SOFFIT+3, BRONZE, top=False, bottom=False)
    beale, market, _, mission = m.walls(core)
    bay = (2*X-1.3)/10
    for i in range(10):
        s = (i+.5)*bay-1.95
        s = min(max(s, 1.8), beale.length-1.8)
        # Restaurant at Mission, bright lobby at the canopy, quieter shops.
        beale.panel(s, .5, 3.4 if i in (0, 9) else 5.4, 4.1,
                    SHOP if i in (0, 3, 5, 6, 8) else glass('4d555a'), .06)
        if m.detail:
            for k in (-1.7, 0, 1.7):
                beale.panel(s+k, .5, .13, 4.1, FIN, .12)
            beale.panel(s, 3.4, 3.4 if i in (0, 9) else 5.4, .13, FIN, .12)
    for w, near in ((mission, w_end(mission)), (market, 5.5)):
        for s, shop in ((near, True), (w.length-near, False)):
            w.panel(s, .5, 8.5, 4.1, SHOP if shop else glass('4d555a'), .06)
            if m.detail:
                for k in (-2.1, 0, 2.1):
                    w.panel(s+k, .5, .13, 4.1, FIN, .12)
    # Thin entrance canopy, left blank, over the middle of the Beale side.
    m.box(9.8, -Y-1.1, 5.35, 14.4, 2.4, .32, TRIM)
    if m.detail:
        for i in (0, 1, 2, 3):              # board-marked planters by the shops
            m.box(-X+.65+(i+.5)*bay, -Y+.7, -1, bay-1.5, .9, 1.95, ashlar('98958f'),
                  top='607653', bottom=False)


def w_end(w):
    """The Mission Street restaurant fills the end nearest Beale Street."""
    return w.length-5.5


def roof(m):
    outer = rectangle(0, 0, 2*X+.3, 2*Y+.3)
    inner = rectangle(0, 0, 2*X-1.1, 2*Y-1.1)
    m.sides(outer, TOP-.75, outer, TOP, TRIM)
    m.cap(outer, TOP, TRIM, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, BRONZE)
    m.cap(inner, ROOF, GRAVEL)
    # Plant storey and its parapet, all heights from laser returns.
    a, b, c, d = -28.1, 28.1, -11.7, 12.0
    plan = [(a, c), (11.2, c), (11.2, c+1), (b, c+1), (b, d), (a, d)]
    well = [(a+.7, c+.7), (10.5, c+.7), (10.5, c+1.7), (b-.7, c+1.7), (b-.7, d-.7), (a+.7, d-.7)]
    m.sides(plan, ROOF, plan, SCREEN, PALE)
    m.cap(plan, SCREEN, PALE, [well])
    m.sides(well[::-1], DECK, well[::-1], SCREEN, STEEL)
    m.cap(well, DECK, metal('a29f99'))
    # Pale raised roof in the middle, and the long coil unit beside it.
    m.box(2.8, -.2, DECK, 14.8, 15, 1.6, STEEL, top=PALE, bottom=False)
    m.box(-14.6, -2, DECK, 18.6, 11.4, 1.4, STEEL, bottom=False)
    m.box(-12.4, -4.3, DECK+1.4, 14.6, 3.2, 2.5, DARK, top=RUST, bottom=False)
    m.box(-9.2, .8, DECK+1.4, 9, 3.4, 1.3, STEEL, bottom=False)
    m.box(-14.4, 6.8, DECK, 3.6, 1.8, 1.3, STEEL, bottom=False)
    m.box(-29, .8, ROOF, 1.8, 4, 7.9, PALE, bottom=False)
    # Twin cooling cells in an open steel frame at the Market Street end.
    m.box(19.8, -5.8, DECK, 13.6, 7.6, .9, DARK, bottom=False)
    for x in (16.4, 23.2):
        m.column(x, -5.8, DECK+.9, 2.7, .5, STEEL, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            m.column(x, -5.8, DECK+1.4, .6, .15, PALE, 8)
            for r in (0, 1.5708):
                m.box(x, -5.8, DECK+1.41, 4.8, .3, .08, PALE, r, bottom=False)
    # The frame steps down over the parapet toward Beale Street.
    m.box(18.7, -11.7, ROOF, 14.2, 1.8, 4.5, STEEL, bottom=False)
    # White tanks and small plant on the Fremont side.
    m.box(14.5, 6.9, DECK, 3.8, 3.4, 3.4, PALE, bottom=False)
    m.box(22, 6.6, DECK, 2, 2, 3, PALE, bottom=False)
    m.box(24.2, 3.4, DECK, 1.8, 2.2, 2.5, STEEL, bottom=False)
    m.box(16.6, 2.6, DECK, 6, 1, 1.1, STEEL, bottom=False)
    m.box(30.4, 3.1, ROOF, 3.2, 2.8, 1.5, STEEL, bottom=False)
    # Two whip masts, both 108.1 m above the street.
    for x, y in ((27, .5), (-26.8, -.5)):
        m.box(x, y, DECK, .8, .8, 2, STEEL, bottom=False)
        m.beam((x, y, DECK+2), (x, y, 108.1), .13 if m.detail else .17, PALE, 4)
    if not m.detail:
        return
    for i in range(6):
        m.box(-18.4+i*2.4, -4.3, DECK+3.9, 1.5, 2.3, .12, DARK, bottom=False)
    for x in (13.1, 19.8, 26.5):
        for y in (-9.5, -2.1):
            m.box(x, y, DECK, .25, .25, 2.9, PALE, bottom=False)
    for y in (-9.5, -2.1):
        m.box(19.8, y, DECK+2.7, 13.6, .22, .22, PALE)
    for x in (13.1, 19.8, 26.5):
        m.box(x, -5.8, DECK+2.7, .22, 7.4, .22, PALE)
    for x, y, h in ((-18.5, 9.4, 1.8), (-12, 4.6, 1.3), (-22, 4.8, 1.2), (3, 9.6, .8),
                    (-7, -8.7, .7), (20.5, 9.4, .9)):
        m.box(x, y, DECK, 1.6, 1.2, h, STEEL, bottom=False)
    for x in (-24, -8, 8, 24):              # roof drains and curbs in the open walk
        m.box(x, -15.4, ROOF, 1, .8, .5, PALE, bottom=False)
        m.box(x+3, 15.7, ROOF, 1, .8, .5, PALE, bottom=False)


def build(m):
    street(m)
    walls = m.walls([(-X, -Y), (X, -Y), (X, Y), (-X, Y)])
    for face, w in enumerate(walls):
        curtain_wall(m, w, face, LONG if face in (0, 2) else END)
        # Smooth corner posts frame each face.
        for s in (CORNER/2, w.length-CORNER/2):
            w.panel(s, SOFFIT, CORNER-.12, TOP-SOFFIT-.75, TRIM, .07)
    roof(m)
