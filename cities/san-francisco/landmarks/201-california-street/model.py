"""201 California Street, San Francisco. Seventeen floors, 1980.

Original geometry in metres. After PLACE.angle, +Y faces California Street
and +X faces Front Street. See source.json for measured and estimated parts.
"""
from art import glass, metal, pavers, warm, window

PLACE = dict(name='201 California Street', at=[-122.3990264, 37.7930220], angle=9.1,
             group='building', order=89, view=[0, 0, 34, 18.7, 46, 236], detail=52,
             anchor=[0, 0, 79],
             replace=[[[-15.8, -20.7], [16.4, -20.7], [16.2, 22.2], [-15.9, 22.3]]])

# Tower faces, setback of the street floor and survey levels.
X, Y, BACK = 16.22, 21.61, 3.0
SOFFIT, TERRACE, LEDGE, SHAFT = 5.0, 5.8, 8.9, 10.65
HEAD, SILL, LINTEL, RIM = 59.5, 60.8, 67.3, 69.95
DECK, PLANT = 68.47, 74.0
SLAB, FLOOR, ROWS, PANE = 14.05, 3.87, 13, 2.62

GRANITE = 'b48b77'
SEAM = '8c6b62'
RETURN = '9d7a6d'
LIP = 'c4a294'
CONCRETE = 'b9b2a6'
DARK = glass('263039')
SPANDREL = glass('1d252c')
FOLD = [glass('41525f'), glass('344450')]
FRAME = metal('30363b')
ROOF = 'cfc8b6'


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def occupied(face, floor, bay):
    """Stable groups of rooms. Neighbouring windows often share one."""
    room = (bay+floor*3+face*5) // 2
    return ((face*7919+floor*3571+room*1237+29)*2654435761 >> 13) % 100 < 24


def room(floor, bay):
    return warm('8b7a5c') if (floor*2+bay//2) % 5 < 2 else window('6d6a5c')


def row(k):
    """Glass from the slab to the head, then a dark spandrel to the next slab."""
    z = SLAB+(k-1)*FLOOR
    return max(SHAFT, z), min(HEAD, z+PANE), min(HEAD, z+FLOOR)


def reveal(m, w, a, b, z, top, depth):
    """Granite returns around one recessed opening."""
    p = w.pt
    m.quad(p(a, z, 0), p(a, z, -depth), p(a, top, -depth), p(a, top, 0), RETURN)
    m.quad(p(b, z, -depth), p(b, z, 0), p(b, top, 0), p(b, top, -depth), RETURN)
    m.quad(p(a, z, 0), p(b, z, 0), p(b, z, -depth), p(a, z, -depth), LIP)
    m.quad(p(a, top, -depth), p(b, top, -depth), p(b, top, 0), p(a, top, 0), RETURN)


def slit(m, w, face, n, s):
    wide, inset = 1.0, .30 if m.detail else .08
    if m.detail:
        reveal(m, w, s-wide/2, s+wide/2, SHAFT, HEAD, inset)
    else:
        w.panel(s, SHAFT, wide, HEAD-SHAFT, DARK, -inset)
    for k in range(ROWS):
        z, head, top = row(k)
        on = occupied(face, k, n)
        if m.detail:
            w.panel(s, z, wide, head-z, room(k, n) if on else DARK, -inset)
            if top > head:
                w.panel(s, head, wide, top-head, SPANDREL, -inset)
        elif on:
            w.panel(s, z, wide, head-z, room(k, n), -.03)


def fold(m, w, a, b, z, top, edge, peak, tint):
    """Two flat panes that meet at a shallow point in front of the wall."""
    c = (a+b)/2
    for i, (s, t, o, q) in enumerate(((a, c, edge, peak), (c, b, peak, edge))):
        m.quad(w.pt(s, z, o), w.pt(t, z, q), w.pt(t, top, q), w.pt(s, top, o),
               tint[i] if isinstance(tint, list) else tint)


def corner_bay(m, w, face, n, a, b):
    c, edge, peak = (a+b)/2, -.13, .65
    if m.detail:
        for k in range(ROWS):
            z, head, top = row(k)
            fold(m, w, a, b, z, head, edge, peak, room(k, n) if occupied(face, k, n) else FOLD)
            if top > head:
                fold(m, w, a, b, head, top, edge, peak, SPANDREL)
    else:
        fold(m, w, a, b, SHAFT, HEAD, edge, peak, FOLD)
        for k in range(ROWS):
            z, head, _ = row(k)
            if occupied(face, k, n):
                fold(m, w, a, b, z, head, edge+.05, peak+.05, room(k, n))
    m.tri(w.pt(a, HEAD, edge), w.pt(c, HEAD, peak), w.pt(b, HEAD, edge), LIP)
    m.tri(w.pt(a, SHAFT, edge), w.pt(b, SHAFT, edge), w.pt(c, SHAFT, peak), RETURN)


def crown_window(m, w, face, n, a, b):
    c, wide, inset = (a+b)/2, b-a, .5 if m.detail else .1
    if m.detail:
        reveal(m, w, a, b, SILL, LINTEL, inset)
    w.panel(c, SILL, wide, LINTEL-SILL, DARK, -inset)
    for k, (z, h) in enumerate(((SILL+.1, 2.1), (64.25, 2.95))):
        if occupied(face, 14+k, n):
            w.panel(c, z, wide-.1, h, room(k, n), -inset+.04)
    if m.detail:
        for i in (1, 2, 3):
            w.panel(a+i*wide/4, SILL, .09, LINTEL-SILL, metal('77736d'), -inset+.09)
        for z in (62.95, 64.2, 65.75):
            w.panel(c, z, wide, .09, metal('77736d'), -inset+.10)


def second_floor(m, w, a, b):
    """Folded glass above the street arcade, capped by a pointed ledge."""
    c, peak = (a+b)/2, .84
    fold(m, w, a, b, SOFFIT, LEDGE, 0, peak, FOLD)
    m.tri(w.pt(a, LEDGE, 0), w.pt(c, LEDGE, peak), w.pt(b, LEDGE, 0), LIP)
    m.tri(w.pt(a, SOFFIT, 0), w.pt(b, SOFFIT, 0), w.pt(c, SOFFIT, peak), CONCRETE)
    if m.detail:
        fold(m, w, a, b, 5.65, 5.77, .03, peak+.03, FRAME)
        w.box(c, SOFFIT, .09, .09, LEDGE-SOFFIT, FRAME, peak, top=False)


def tower(m):
    for face, w in enumerate(m.walls(rect(-X, X, -Y, Y))):       # south, east, north, west
        long = face % 2 == 1
        mid, count = w.length/2, 7 if long else 5
        step = 5.9 if long else 6.04
        bays = [(mid+(i-(count-1)/2)*step-1.98, mid+(i-(count-1)/2)*step+1.98) for i in range(count)]
        # Continuous granite belts, then the piers between the openings.
        for z, top in ((LEDGE, SHAFT), (HEAD, SILL), (LINTEL, RIM)):
            w.panel(mid, z, w.length, top-z, GRANITE, 0)
        marks = [0]+[s for bay in bays for s in bay]+[w.length]
        for i in range(0, len(marks), 2):
            a, b = marks[i], marks[i+1]
            w.panel((a+b)/2, SILL, b-a, LINTEL-SILL, GRANITE, 0)
            if 0 < i < len(marks)-2:                             # columns on the open floors
                w.box((a+b)/2, -1, b-a, 1.9, LEDGE+1, GRANITE, -.95, top=False)
            if m.detail:
                for k in range(0, ROWS, 2):
                    if i in (0, 2, len(marks)-4, len(marks)-2):
                        w.panel((a+b)/2, SLAB+k*FLOOR, b-a, .06, SEAM, .02)
        slits = []
        for i in range(1, count-1):
            a, b = bays[i]
            pitch = step/2
            c = (a+b)/2
            slits += [c-pitch/2, c+pitch/2]
        at = [0]
        for a, b in [bays[0]]+[(s-.5, s+.5) for s in slits]+[bays[-1]]:
            at += [a, b]
        at.append(w.length)
        for i in range(0, len(at), 2):
            w.panel((at[i]+at[i+1])/2, SHAFT, at[i+1]-at[i], HEAD-SHAFT, GRANITE, 0)
        for n, s in enumerate(slits):
            slit(m, w, face, n, s)
        corner_bay(m, w, face, 20, *bays[0])
        corner_bay(m, w, face, 24, *bays[-1])
        for n, (a, b) in enumerate(bays):
            crown_window(m, w, face, n, a, b)
            if face in (1, 2):
                second_floor(m, w, a, b)
    for x in (-X+1, X-1):
        for y in (-Y+1, Y-1):
            m.box(x, y, -1, 2, 2, LEDGE+1, GRANITE, top=False, bottom=False)


def open_floors(m):
    """Street arcade on two sides and the covered terrace walk on the others."""
    ix, iy = X-BACK, Y-BACK
    m.prism(rect(-X, X, -Y, Y), -1, .12, CONCRETE, cap=pavers('b7aea2'))
    street = [(ix, -Y), (X, -Y), (X, Y), (-X, Y), (-X, iy), (ix, iy)]
    garden = [(-X, -Y), (ix, -Y), (ix, -iy), (-ix, -iy), (-ix, iy), (-X, iy)]
    m.cap(street[::-1], SOFFIT, 'cfc6b8')
    m.cap(garden[::-1], LEDGE, 'c8bfb1')
    m.sides(rect(-ix, ix, -iy, iy), .12, rect(-ix, ix, -iy, iy), LEDGE, DARK)
    # Close the ends of the enclosed second floor beside the terrace.
    m.wall((ix, -iy), (ix, -Y)).panel(BACK/2, TERRACE, BACK, LEDGE-TERRACE, DARK, 0)
    m.wall((-X, iy), (-ix, iy)).panel(BACK/2, TERRACE, BACK, LEDGE-TERRACE, DARK, 0)
    # Separate lobby and shop panes. Only some of them are occupied at night.
    for face, w in enumerate(m.walls(rect(-ix, ix, -iy, iy))):
        long = face % 2 == 1
        count, step = (7, 5.9) if long else (5, 6.04)
        low, high = (.2, 4.35) if face in (1, 2) else (TERRACE+.1, LEDGE-.25)
        for i in range(count):
            s = w.length/2+(i-(count-1)/2)*step
            if not 2 < s < w.length-2:
                continue
            if (i+face*2) % 3 == 1:
                w.panel(s, low, 3.5, high-low, warm('a88f69'), .05)
            if m.detail:
                for t in (-1.8, 0, 1.8):
                    w.panel(s+t, low, .1, high-low, FRAME, .09)
    # Blank blade sign at the west end of the California Street front.
    m.box(-15.3, Y+.42, 4.2, .28, .8, 4.9, 'd9d7d0')
    for i in range(5):
        m.light((i-2)*6.04, Y-1.5, 2.6, 4.8, 'e0b070')
    for i in range(7):
        m.light(X-1.5, (i-3)*5.9, 2.6, 4.8, 'e0b070')


def terrace(m):
    ix, iy = X-BACK, Y-BACK
    deck = [(-25, -23.85), (14.8, -23.85), (14.8, -iy), (-ix, -iy), (-ix, 20), (-17.0, 20),
            (-17.0, -6.85), (-25, -6.85)]
    m.prism(deck, -1, TERRACE, CONCRETE, cap=pavers('aaa294'))
    # Long planters separate this deck from the garden next door.
    for x0, x1, y0, y1 in ((-24.6, -17.6, -7.9, -7.0), (-20.5, -18.6, -21.6, -9.3), (-20.5, -16.6, -23.6, -22.9)):
        m.prism(rect(x0, x1, y0, y1), TERRACE, 6.45, CONCRETE, cap='5f7850')
        if m.detail:
            m.prism(rect(x0+.2, x1-.2, y0+.2, y1-.2), 6.45, 7.0, '58724b', cap='6b8759')
    if m.detail:
        w = m.wall((-17.0, -23.7), (14.65, -23.7))
        w.box(w.length/2, 6.85, w.length, .08, .07, FRAME)
        for k in range(17):
            w.panel(k*w.length/16, TERRACE, .08, 1.05, FRAME, .05)


def roof(m):
    outer, inner = rect(-X, X, -Y, Y), rect(-X+.72, X-.72, -Y+.72, Y-.72)
    m.cap(outer, RIM, LIP, [inner])
    m.sides(inner[::-1], DECK, inner[::-1], RIM, RETURN)
    m.cap(inner, DECK, ROOF)
    # One broad plant block with a north step, an open well and a sunken bay.
    block = [(-11.65, -17.0), (11.5, -17.0), (11.5, 5.95), (4.8, 5.95), (4.8, 8.4), (-4.7, 8.4),
             (-4.7, 5.95), (-11.65, 5.95)]
    well, bay = rect(-11.05, -5.0, 1.5, 5.5), rect(4.9, 11.1, -16.5, -11.9)
    m.sides(block, DECK, block, PLANT, 'b8ab98')
    m.cap(block, PLANT, 'ddd6c4', [well, bay])
    for hole, z, tint in ((well, 68.6, '676763'), (bay, 73.2, 'c4bdad')):
        m.sides(hole[::-1], z, hole[::-1], PLANT, '8f8a80')
        m.cap(hole, z, tint)
    m.box(4.9+3.1, -12.15, 73.2, 5.8, .4, .06, '55585a', bottom=False)
    for x in (-9.7, -6.1):
        m.box(x, 3.5, 68.6, 1.6, 3.3, 1.9, metal('8d9392'), bottom=False)
    m.box(.2, 2.8, PLANT, 3.6, 6.1, 2.95, 'c2b7a4', top='ded8c8', bottom=False)
    for x in (4.98, 8.04):
        # The pair of cooling units beside the lift housing.
        m.box(x, 1.85, PLANT, 1.7, 3.1, 2.6, metal('9aa19f'), bottom=False)
        for y in (1.1, 2.6):
            m.column(x, y, PLANT+2.6, .6, .4, metal('7a8180'), 10 if m.detail else 6, cap='34393b')
    m.box(9.1, -3.9, PLANT, .8, 2.6, 1.1, metal('9aa19f'), bottom=False)
    m.box(-1.9, -9.3, PLANT, 3.6, 1.4, .35, '8c8a83', top='4c5051', bottom=False)
    # Low plant and the raised tracks around the north roof.
    for x, y, a, b, h in ((-1.3, 9.3, 5.0, 1.2, 1.3), (8.9, 7.1, 3.9, 1.3, 1.9)):
        m.box(x, y, DECK, a, b, h, metal('a6aaa5'), bottom=False)
    for a, b in (((-9.4, 20.1), (-2.3, 20.1)), ((-4.1, 15.95), (1.9, 15.95)),
                 ((-9.6, 16.5), (-12.6, 12.1)), ((9.4, 16.5), (12.5, 12.0))):
        w = m.wall(a, b)
        w.box(w.length/2, DECK+.75, w.length, .55, .4, metal('a7a69e'))
        for s in (.4, w.length-.4):
            w.box(s, DECK, .3, .3, .75, '777a78', top=False)
    if m.detail:
        for wall, s, wide in ((0, 6, 3.2), (0, 15, 3.2), (1, 8, 4.2), (7, 13, 4.2)):
            w = m.walls(block)[wall]
            w.panel(s, 69.6, wide, 2.6, metal('858580'), .04)
            for k in range(6):
                w.panel(s, 69.8+k*.4, wide-.2, .1, '565957', .08)
        w = m.walls(block)[4]
        w.panel(3, DECK+.02, 1.0, 2.1, '6d706d', .05)


def build(m):
    open_floors(m)
    terrace(m)
    tower(m)
    roof(m)
