"""475 Sansome Street. Local measurements in metres. See source.json."""
from zlib import crc32
from art import edges, glass, metal, warm, window

PLACE = {'name': '475 Sansome Street',
 'at': [-122.4019232, 37.7945777],
 'angle': 9.15,
 'group': 'building',
 'order': 99,
 'view': [0, 0, 42, 17.75, 57, -35],
 'detail': 54,
 'replace': [[[26.38, 17.64], [26.28, 14.52], [30.87, 14.69], [30.93, -15.7], [-30.65, -15.71],
              [-30.6, 14.77], [-26.33, 14.89], [-26.11, 17.49]]]}

# Long axis runs along Clay and Commercial streets. +X faces Sansome.
# The wall sits behind the piers, whose faces lie on the surveyed envelope.
SET = .4
W, E, S, SHOULDER, N, NX = -31.05, 31.05, -17.2, 14.2, 17.1, 26.5
BASE, SILL, PITCH, PANE, ROWS = 11.6, 14.45, 3.95, 1.75, 16
CROWN, DECK, TOP = 76.2, 82.15, 83.2

SPANDREL, PIER, ROD = 'c0ad9b', 'dedad0', metal('5c554f')
DARK, FRAME, ROOF = glass('303a42'), metal('77716a'), 'c4c2bc'
LOUVER, FIN = 'b5a08f', '93806f'


def outline(d):
    """The tower plan inset by d, counterclockwise from the southwest."""
    return [(W+d, S+d), (E-d, S+d), (E-d, SHOULDER-d), (NX-d, SHOULDER-d), (NX-d, N-d),
            (-NX+d, N-d), (-NX+d, SHOULDER-d), (W+d, SHOULDER-d)]


def occupied(face, bay, row):
    """A fixed scatter of occupied rooms. The same rooms stay lit far away."""
    n = crc32(f'{face}/{bay}/{row}'.encode())
    return n % 100 < 15, n // 100 % 3


def bays(wall, face):
    """Pier and slim rod positions along each wall, in metres from its start."""
    if face in (0, 4):
        half = wall.length/2
        piers = [half + i*8.4 for i in range(-3, 4)]
        rods = [half + (i+.5)*8.4 for i in range(-3, 3)]
    elif face in (1, 7):
        third = 10.45
        piers = [third, wall.length-third]
        rods = [third/2, wall.length-third/2]
    else:
        piers = rods = []
    return piers, rods


def tower(m):
    plan = outline(SET)
    m.sides(plan, BASE, plan, TOP, SPANDREL)
    # Clay Street upper floors project over the sidewalk.
    m.quad((-NX+SET, SHOULDER-SET, BASE), (-NX+SET, N-SET, BASE), (NX-SET, N-SET, BASE),
           (NX-SET, SHOULDER-SET, BASE), '8d7d70')
    for face, wall in enumerate(m.walls(plan)):
        piers, rods = bays(wall, face)
        long = wall.length
        stops = [(0, 0)]
        for s in sorted(piers):
            stops.append((s, .6))
        for s in rods:
            stops.append((s, .13))
        stops = sorted(stops) + [(long, 0)]
        lead = {0: (1.1, 1.1), 1: (1.1, 1.1), 7: (1.1, 1.1), 2: (1.1, .15), 6: (.15, 1.1)}.get(face, (.15, .15))
        spans = []
        for i, ((a, p), (b, q)) in enumerate(zip(stops, stops[1:])):
            lo = a + (lead[0] if i == 0 else p) + .1
            hi = b - (lead[1] if i == len(stops)-2 else q) - .1
            if hi-lo > .7:
                spans.append((lo, hi))
        for row in range(ROWS):
            z = SILL + row*PITCH
            if not m.detail:
                m.panel_row(wall, spans[0][0], spans[-1][1], z, PANE, DARK, .05)
            for bay, (lo, hi) in enumerate(spans):
                panes = max(2, round((hi-lo)/1.25))
                step = (hi-lo)/panes
                if m.detail:
                    m.panel_row(wall, lo, hi, z, PANE, DARK, .05)
                    for k in range(1, panes):
                        m.panel_row(wall, lo+k*step-.045, lo+k*step+.045, z, PANE, FRAME, .15)
                on, side = occupied(face, bay, row)
                if on:
                    # Half a bay or a whole room, never the whole floor.
                    half = panes//2
                    a, b = ((0, half), (panes-half, panes), (0, panes))[side if panes < 6 else side % 2]
                    tint = window('6b655c') if (row+bay) % 3 else warm('6d5f50')
                    m.panel_row(wall, lo+a*step+.06, lo+b*step-.06, z+.06, PANE-.12, tint, .1)
        for s in piers:
            foot = -1 if face != 4 else BASE
            wall.box(s, foot, 1.2, 2*SET, TOP-foot+.12, PIER)
        for s in rods:
            wall.box(s, BASE+.7, .26, .56, TOP-BASE-.6, ROD, .02)
        # Mechanical crown, a panelled band with projecting fins and a dark reveal.
        for lo, hi in spans:
            m.panel_row(wall, lo, hi, CROWN, TOP-CROWN-.5, LOUVER, .06)
            if m.detail:
                n = max(1, round((hi-lo)/1.3))
                for k in range(n+1):
                    wall.box(lo+(hi-lo)*k/n, CROWN-.35, .2, .5, TOP-CROWN+.3, FIN, .1)
    # Four square corner piers reach the street.
    for x, y in ((W, S), (E, S), (E, SHOULDER), (W, SHOULDER)):
        m.box(x-.75*(1 if x > 0 else -1), y-.75*(1 if y > 0 else -1), -1, 1.5, 1.5, TOP+1.12, PIER)


def base(m):
    d = .75
    ring = [(W+d, S+d), (E-d, S+d), (E-d, SHOULDER-d), (W+d, SHOULDER-d)]
    m.sides(ring, -1.5, ring, BASE, '9b8a7b')
    # Close the narrow ledge between the recessed base and the wall above.
    o = SET
    outer = [(W+o, S+o), (E-o, S+o), (E-o, SHOULDER-o), (W+o, SHOULDER-o)]
    for (a, b), (c, e) in zip(edges(ring), edges(outer)):
        m.quad((*a, BASE), (*b, BASE), (*e, BASE), (*c, BASE), '8d7d70')
    for face, wall in enumerate(m.walls(ring)):
        long = wall.length
        if face in (0, 2):
            cuts = [0] + [long/2+i*8.4 for i in range(-3, 4)] + [long]
        else:
            cuts = [0, 10.1, long-10.1, long]
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            lo, hi = a+(1.0 if i == 0 else .75), b-(1.0 if i == len(cuts)-2 else .75)
            m.panel_row(wall, lo, hi, 5.4, BASE-6.0, LOUVER, .06)
            if m.detail:
                n = round((hi-lo)/1.3)
                for k in range(n+1):
                    wall.box(lo+(hi-lo)*k/n, 5.4, .14, .2, BASE-6.0, FIN, .1)
            garage = face == 3 and i == 1
            m.panel_row(wall, lo, hi, .15, 3.4 if garage else 4.2,
                        '2b2c2e' if garage else DARK, .06)
            if garage:
                continue
            # Sansome lobby plus a few separate storefront panes.
            n = max(2, round((hi-lo)/1.9))
            step = (hi-lo)/n
            for k in range(n):
                if (face == 1 and i == 1 and k % 2 == 0) or (face != 1 and (i*3+k*5+face) % 11 == 0):
                    m.panel_row(wall, lo+k*step+.08, lo+(k+1)*step-.08, .5, 3.1, warm('6f6354'), .12)
                if m.detail and k:
                    m.panel_row(wall, lo+k*step-.05, lo+k*step+.05, .15, 4.2, FRAME, .17)
        if face == 2:
            for s in cuts[1:-1]:
                wall.box(s, -1, 1.2, .5, BASE+1, PIER, .1)
    # A plain entrance canopy facing Sansome.
    m.box(E-.1, -1.5, 4.45, 1.9, 7.6, .3, metal('8d8981'))


def tray(m, x0, x1, y0, y1, z, rim, paint, cap, bottom, sides=(1, 1, 1, 1)):
    """A rooftop block with a real raised rim."""
    t = .4
    a = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    b = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    for keep, (p, q) in zip(sides, edges(a)):
        if keep:
            m.quad((*p, bottom), (*q, bottom), (*q, rim), (*p, rim), paint)
    m.cap(a, rim, cap, [b[::-1]])
    m.sides(b[::-1], z, b[::-1], rim, paint)
    m.cap(b, z, cap)


def roof(m):
    outer, inner = outline(SET), outline(1.0)
    m.cap(outer, TOP, 'cbc6bb', [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, 'b7b1a6')
    wells = [[(.55, -13.6), (8.05, -13.6), (8.05, -7.0), (.55, -7.0)],
             [(8.7, -13.6), (16.05, -13.6), (16.05, -7.0), (8.7, -7.0)]]
    pit = [(-19.15, -5.7), (-16.4, -5.7), (-16.4, -2.6), (-19.15, -2.6)]
    holes = wells + [pit]
    m.cap(inner, DECK, ROOF, [h[::-1] for h in holes])
    for h in wells:
        m.sides(h[::-1], DECK-4.8, h[::-1], DECK, '88877f')
        m.cap(h, DECK-4.8, '6c6d6a')
        # Paired cooling cells inside each surveyed roof well.
        x, y = (h[0][0]+h[1][0])/2, -11.0
        m.box(x, y, DECK-4.8, 5.6, 4.0, 4.95, metal('8e9b9b'), bottom=False)
        if m.detail:
            for s in (-1, 1):
                m.column(x+s*1.4, y, DECK+.15, 1.2, .25, metal('5d6869'), 14, cap=metal('3f484b'))
    m.sides(pit[::-1], DECK-5, pit[::-1], DECK, '77756f')
    m.cap(pit, DECK-5, '4a4b4a')
    # Elevator and mechanical penthouse, its north bump and the taller core box.
    wall, cap = 'bdb9b0', 'cbc9c3'
    tray(m, -14.6, 21.4, -6.75, 3.7, 86.25, 87.35, wall, cap, DECK)
    tray(m, -14.6, -1.85, 3.72, 6.9, 86.05, 87.4, wall, cap, DECK)
    tray(m, 2.35, 8.9, -6.7, -1.3, 89.2, 90.2, wall, cap, 86.25)
    m.box(-22.3, -4.3, DECK, 5.9, 2.2, .87, metal('a7aaa8'), bottom=False)
    m.box(-14.95, -10.9, DECK, 2.1, 4.1, .85, metal('a2a5a3'), bottom=False)
    if not m.detail:
        return
    m.box(-24.55, -4.3, DECK+.87, 1.3, 2.2, .95, metal('949a99'), bottom=False)
    m.box(8.85, 6.1, DECK, 1.6, 1.4, .75, metal('9a9f9e'), bottom=False)
    m.box(8.85, 7.8, DECK, 1.4, 1.2, .95, metal('a8aba8'), bottom=False)
    m.box(17.05, 4.95, DECK, 2.1, 1.3, .8, metal('9a9f9e'), bottom=False)
    m.beam((12.8, 3.7, DECK+3), (12.8, 8.2, DECK+3), .2, metal('8d9290'))
    m.beam((12.8, 8.2, DECK), (12.8, 8.2, DECK+3), .2, metal('8d9290'))
    # The west roof frame seen in the laser survey.
    pts = [(-28.8, 1.4, DECK+4), (-28.8, 8.8, DECK+4), (-25.9, 5.1, DECK+3.9)]
    for a, b in edges(pts):
        m.beam(a, b, .2, metal('777d7c'))
    for x, y, z in pts:
        m.beam((x, y, DECK), (x, y, z), .13, metal('777d7c'))


def panel_row(m):
    """Attach a small start, end panel helper to this model instance."""
    def draw(wall, a, b, z, h, tint, out):
        wall.panel((a+b)/2, z, b-a, h, tint, out)
    m.panel_row = draw


def build(m):
    panel_row(m)
    base(m)
    tower(m)
    roof(m)
