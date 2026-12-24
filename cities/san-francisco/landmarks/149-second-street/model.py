"""149 Second Street, San Francisco. Local metres. See source.json.

Local -X is the Second Street front and -Y is the short Natoma Street front.
"""
from art import glass, lit, metal, warm, window

# DataSF outline, counterclockwise. The survey's 35 cm corner notch is squared.
PLAN = [(-15.5, -5.62), (6.76, -5.62), (6.97, -14.75), (12.88, -14.7),
        (12.76, 8.37), (-15.5, 8.37)]

PLACE = dict(name='149 Second Street', at=[-122.3987339, 37.7875261], angle=44.8,
             group='building', view=[-5, -1, 8, 19.45, 40, 26], detail=52,
             replace=[PLAN])

STUCCO = 'bdb6ae'
SIDE = 'b1aaa3'
TRIM = 'c6b8b0'
COPING = 'cdc5bd'
ROOF = 'c3c5c2'
FRAME = metal('74858f')
DARK = glass('33434f')
SHOP = glass('27333c')
ALUMINUM = metal('b9bfc1')
UNIT = metal('a7adad')
SCREEN = 'b5b7b3'

BASE = -1.0
# Sill and head of the upper window bands, then the street-level opening.
FLOORS = [(5.55, 7.95), (9.3, 11.7), (13.05, 15.45)]
STREET = (.12, 4.35)
RECESS = .24
# Occupied rooms: floor, bay, sash. The same rooms glow at both scales.
FRONT_LIT = {(0, 1, 1), (0, 1, 2), (1, 0, 3), (1, 1, 0), (2, 0, 1)}
NATOMA_LIT = {(1, 0, 2)}


def opened(m, w, bays, openings, top, paint):
    """A wall with real recesses. All bays share the same vertical openings."""
    stops = [0] + [s for bay in bays for s in bay] + [w.length]
    for a, b in zip(stops[::2], stops[1::2]):
        m.quad(w.pt(a, BASE), w.pt(b, BASE), w.pt(b, top), w.pt(a, top), paint)
    for a, b in bays:
        z = BASE
        for lo, hi in openings:
            m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, lo), w.pt(a, lo), paint)
            i = -RECESS
            m.quad(w.pt(a, lo), w.pt(b, lo), w.pt(b, lo, i), w.pt(a, lo, i), TRIM)
            m.quad(w.pt(a, hi, i), w.pt(b, hi, i), w.pt(b, hi), w.pt(a, hi), SIDE)
            m.quad(w.pt(a, lo), w.pt(a, lo, i), w.pt(a, hi, i), w.pt(a, hi), SIDE)
            m.quad(w.pt(b, lo, i), w.pt(b, lo), w.pt(b, hi), w.pt(b, hi, i), SIDE)
            z = hi
        m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, top), w.pt(a, top), paint)


def sashes(m, w, floor, k, bay, count, occupied):
    """A band of double-hung windows inside one opening."""
    a, b = bay
    lo, hi = FLOORS[floor]
    mid, step = (a+b)/2, (b-a)/count
    w.panel(mid, lo, b-a, hi-lo, DARK, -RECESS)
    for i in range(count):
        s = a+step*(i+.5)
        if (floor, k, i) in occupied:
            tint = warm('cdb492') if (floor+i) % 2 else window('c8b598')
            w.panel(s, lo+.12, step-.26, hi-lo-.24, tint, -RECESS+.035)
        if m.detail:
            # Pale roller shades in some of the unlit upper sashes.
            shaded = (floor*5+k*3+i*2) % 3 == 0
            if shaded and (floor, k, i) not in occupied:
                w.panel(s, lo+(hi-lo)*.52, step-.26, (hi-lo)*.42, '9ca5a8', -RECESS+.035)
            w.panel(s, lo+(hi-lo)*.49, step, .09, FRAME, -RECESS+.09)
    for i in range(count+1):
        s = min(max(a+step*i, a+.08), b-.08)
        w.panel(s, lo, .17, hi-lo, FRAME, -RECESS+.12)
    if m.detail:
        for z in (lo, hi-.12):
            w.panel(mid, z, b-a, .12, FRAME, -RECESS+.13)
    # The projecting sills are the strongest horizontal lines on the front.
    w.box(mid, lo-.26, b-a+.5, .3, .2, TRIM, .15)


def front(m):
    w = m.wall(PLAN[5], PLAN[0])
    L = w.length
    bays = [(1.2, 6.45), (7.6, 12.85)]
    opened(m, w, bays, [STREET]+FLOORS, 16.0, STUCCO)
    for floor in range(3):
        for k, bay in enumerate(bays):
            sashes(m, w, floor, k, bay, 4, FRONT_LIT)

    # Gabled parapet with a small raised block at each corner.
    line = [(0, 16.8), (1.15, 16.8), (1.15, 16.62), (2.75, 16.62), (2.75, 16.76),
            (L/2, 17.1), (L-2.75, 16.76), (L-2.75, 16.62), (L-1.15, 16.62),
            (L-1.15, 16.8), (L, 16.8)]
    t = -.34
    for (a, p), (b, q) in zip(line, line[1:]):
        if a == b:
            c, d = min(p, q), max(p, q)
            if q > p:
                m.quad(w.pt(a, c, t), w.pt(a, c), w.pt(a, d), w.pt(a, d, t), COPING)
            else:
                m.quad(w.pt(a, c), w.pt(a, c, t), w.pt(a, d, t), w.pt(a, d), COPING)
            continue
        m.quad(w.pt(a, 16.0), w.pt(b, 16.0), w.pt(b, q), w.pt(a, p), STUCCO)
        m.quad(w.pt(b, 15.9, t), w.pt(a, 15.9, t), w.pt(a, p, t), w.pt(b, q, t), SIDE)
        m.quad(w.pt(a, p), w.pt(b, q), w.pt(b, q, t), w.pt(a, p, t), COPING)
        if m.detail:
            m.quad(w.pt(a, p-.13, .06), w.pt(b, q-.13, .06), w.pt(b, q, .06),
                   w.pt(a, p, .06), COPING)
            m.quad(w.pt(a, p, .06), w.pt(b, q, .06), w.pt(b, q), w.pt(a, p), COPING)
    # Surviving end brackets of the lost cornice.
    for s in (.62, L-.62):
        w.box(s, 15.86, .42, .5, .42, 'cbbcae', .25)
        if m.detail:
            w.box(s, 15.62, .26, .28, .24, 'bcada0', .14)

    # The intermediate cornice crosses the whole front, above a plain fascia.
    w.box(L/2, 5.0, L, .34, .2, TRIM, .17)
    if m.detail:
        w.box(L/2, 4.86, L, .16, .14, SIDE, .08)
        for z in (8.65, 12.4):
            for s in (.62, L/2, L-.62):
                w.box(s, z, .2, .07, .2, '77736f', .035)

    # Two aluminum shopfronts. Each has its entrance toward the outer corner.
    lo, hi = STREET
    back = -RECESS
    for k, (a, b) in enumerate(bays):
        w.panel((a+b)/2, lo, b-a, hi-lo, SHOP, back)
        inner, outer = (b, a) if k == 0 else (a, b)
        sign = 1 if inner > outer else -1
        door = outer+sign*1.8
        pane = (inner-door)/2
        # One occupied room behind each shopfront, below the transom.
        s = door+pane*(1.5 if k else .5)
        w.panel(s, .95, abs(pane)-.2, 1.7, warm('bd9a72'), back+.035)
        for s in (door, inner-sign*.05, outer+sign*.05):
            w.panel(s, lo, .11, hi-lo, ALUMINUM, back+.1)
        w.panel((door+inner)/2, hi-.1, abs(inner-door), .1, ALUMINUM, back+.105)
        if m.detail:
            w.panel(door+pane, lo, .08, hi-lo, ALUMINUM, back+.09)
            for z in (.55, 1.65, 2.8, 3.55):
                w.panel((door+inner)/2, z, abs(inner-door), .06, ALUMINUM, back+.08)
            w.panel((outer+door)/2, 2.65, 1.7, .12, FRAME, back+.09)
            for f in (.27, .73):
                s = outer+(door-outer)*f
                w.panel(s, lo+.1, .72, 2.35, glass('41525c'), back+.06)
                w.panel(s+(.3 if f < .5 else -.3)*sign, 1.0, .05, .5, ALUMINUM, back+.1)
            w.panel((outer+door)/2, .12, 1.7, .12, FRAME, back+.08)

    # Cylindrical wall lamps on the three piers.
    for s in (.6, 7.02, L-.6):
        x, y = w.xy(s, .16)
        m.box(x, y, 2.95, .2, .2, .56, lit('ffdca6'))
        if m.detail:
            m.light(x-.25, y, 2.9, 2.1, 'ffc27c')


def natoma(m):
    w = m.wall(PLAN[2], PLAN[3])
    L = w.length
    bay = (1.0, L-1.0)
    opened(m, w, [bay], [STREET]+FLOORS, 16.95, STUCCO)
    for floor in range(3):
        sashes(m, w, floor, 0, bay, 3, NATOMA_LIT)
    w.box(L/2, 5.0, L, .3, .2, TRIM, .15)
    lo, hi = STREET
    w.panel(L/2, lo, L-2, hi-lo, SHOP, -RECESS)
    for s in (1.06, 2.75, L-1.06):
        w.panel(s, lo, .12, hi-lo, FRAME, -RECESS+.1)
    if m.detail:
        w.panel(L/2, 2.7, L-2, .12, FRAME, -RECESS+.09)
        w.panel(1.9, lo, 1.35, 2.5, metal('56636b'), -RECESS+.05)
        w.box(.5, 2.7, .18, .2, .3, lit('ffd49a'), .1)


def roof(m):
    # Shallow slopes either side of the ridge behind the front gable.
    x0, x1, ridge = -15.2, 12.6, 1.35
    m.quad((x0, -5.65, 16.35), (x1, -5.65, 16.35), (x1, ridge, 16.8), (x0, ridge, 16.8), ROOF)
    m.quad((x0, ridge, 16.8), (x1, ridge, 16.8), (x1, 8.4, 16.35), (x0, 8.4, 16.35), ROOF)
    m.cap([(6.8, -14.7), (12.8, -14.7), (12.8, -5.65), (6.8, -5.65)], 16.2, ROOF)
    m.quad((6.8, -5.65, 16.2), (12.6, -5.65, 16.2), (12.6, -5.65, 16.35), (6.8, -5.65, 16.35), SIDE)

    # Blank side walls. Neighbors cover most of them.
    for i, top in ((0, 16.7), (1, 16.7), (3, 16.7), (4, 16.35)):
        w = m.wall(PLAN[i], PLAN[(i+1) % 6])
        L = w.length
        m.quad(w.pt(0, BASE), w.pt(L, BASE), w.pt(L, top), w.pt(0, top), SIDE)
        if i == 4:
            continue
        m.quad(w.pt(L, 15.9, -.3), w.pt(0, 15.9, -.3), w.pt(0, top, -.3), w.pt(L, top, -.3), SIDE)
        m.quad(w.pt(0, top), w.pt(L, top), w.pt(L, top, -.3), w.pt(0, top, -.3), COPING)
    w = m.wall(PLAN[2], PLAN[3])
    L = w.length
    m.quad(w.pt(L, 15.9, -.3), w.pt(0, 15.9, -.3), w.pt(0, 16.95, -.3), w.pt(L, 16.95, -.3), SIDE)
    m.quad(w.pt(0, 16.95), w.pt(L, 16.95), w.pt(L, 16.95, -.3), w.pt(0, 16.95, -.3), COPING)
    for s, flip in ((0, 1), (L, -1)):
        p = [w.pt(s, 16.7), w.pt(s, 16.95), w.pt(s, 16.95, -.3), w.pt(s, 16.7, -.3)]
        m.quad(*p[::flip], SIDE)

    # Stair bulkhead with a sloping top, against the taller Rincon Building.
    a, b, c, y0, y1 = -9, -4.6, -2.1, 6.3, 8.3
    lo, hi = 16.3, 19.3
    m.quad((a, y0, 16.5), (b, y0, hi), (b, y1, hi), (a, y1, 16.5), 'bbbdb9')
    m.quad((b, y0, hi), (c, y0, hi), (c, y1, hi), (b, y1, hi), 'bbbdb9')
    m.quad((a, y0, lo), (b, y0, lo), (b, y0, hi), (a, y0, 16.5), SCREEN)
    m.quad((b, y0, lo), (c, y0, lo), (c, y0, hi), (b, y0, hi), SCREEN)
    m.quad((c, y0, lo), (c, y1, lo), (c, y1, hi), (c, y0, hi), SCREEN)

    # Raised housings enclose a small equipment court on three sides.
    def block(x0, x1, y0, y1, top, paint, cap=None):
        m.box((x0+x1)/2, (y0+y1)/2, 16.1, x1-x0, y1-y0, top-16.1, paint, top=cap, bottom=False)
    block(-1.5, 12, 5.6, 7.8, 18.8, SCREEN, 'cbccc8')
    block(-1.5, .5, 3, 5.6, 18.8, SCREEN, 'cbccc8')
    block(10.6, 12, .8, 5.6, 18.45, SCREEN, 'cbccc8')
    block(-1.9, 4.3, -.3, 3, 19.2, 'adb0ac', 'c7c9c5')
    # Air handlers and the ducts beside them.
    block(1, 2.7, 3.35, 5.2, 18.2, UNIT)
    block(5, 9, 3.9, 5.1, 17.95, UNIT)
    block(3.2, 4.3, -2.6, -1.3, 18.7, UNIT)
    block(5.8, 7.6, -3.3, -1.2, 19.2, UNIT)
    block(8.9, 9.7, -5.2, 1.4, 17.5, metal('b9bdbc'))
    block(10.1, 11.3, -5.4, -3.6, 18.45, UNIT)
    if m.detail:
        block(6.6, 8.8, 1.7, 3.1, 18.05, UNIT)
        block(5.2, 7.4, -5, -3.8, 17.1, metal('b9bdbc'))
        for x, y, z, r in ((6.7, -2.25, 19.2, .62), (1.85, 4.3, 18.2, .55),
                           (7.2, 2.4, 18.05, .48), (8.2, 2.4, 18.05, .48),
                           (10.7, -4.5, 18.45, .45)):
            m.column(x, y, z, r, .07, metal('6b7678'), 12)
        # Louvers and a door on the penthouse, facing the open roof.
        w = m.wall((-1.9, -.3), (4.3, -.3))
        w.panel(1.1, 16.75, .95, 2.05, '6f7a7d', .04)
        for i in range(5):
            w.panel(4.1, 17.2+i*.3, 2.2, .14, '7f898a', .04)
        for x, y in ((-12, -1.5), (-6.5, -3.4), (-7.5, 3.2)):
            m.column(x, y, 16.35, .13, .85, metal('8d9698'), 7)


def build(m):
    front(m)
    natoma(m)
    roof(m)
