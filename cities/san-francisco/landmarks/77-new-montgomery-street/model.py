"""77 New Montgomery Street, San Francisco. Local metres. See source.json.

Local -X is the New Montgomery Street front, -Y is Mission and +Y is Jessie.
"""
from zlib import crc32
from art import glass, metal, warm, window

# DataSF outline, counterclockwise from the Mission Street corner.
OUTLINE = [(-22.71, -25.31), (22.05, -25.02), (21.73, 25.44), (-21.13, 24.97)]

PLACE = dict(name='77 New Montgomery', at=[-122.4005418, 37.7878996], angle=44.5,
             group='building', view=[-3, -3, 11, 18.7, 50, -14], detail=54,
             replace=[OUTLINE])

A, B, C, D = (-21.5, -24.65), (21.95, -24.65), (21.95, -18.2), (19.9, -18.2)
E, F, G, H = (19.9, 17.7), (21.95, 17.7), (21.95, 24.45), (-20.0, 24.45)
RING = [A, B, C, D, E, F, G, H]
STREET = [G, H, A, B]          # Jessie, New Montgomery and Mission fronts
COURT = [(-6.4, -10.6), (6.6, -10.6), (6.6, 10.4), (-6.4, 10.4)]
ATTIC = [(-14.1, -18.9), (7.4, -18.9), (7.4, -10.6), (-6.4, -10.6),
         (-6.4, 10.4), (2.6, 10.4), (2.6, 18.2), (-14.1, 18.2)]

BASE, BELT, ROOF, LIP, PARAPET = -1.2, 10.75, 22.3, 23.0, 23.55
COURT_FLOOR, ATTIC_ROOF = 10.7, 26.1
# Sill and head of each row of windows, second to fifth floor.
FLOORS = [(7.2, 9.6), (11.65, 13.95), (15.45, 17.75), (19.2, 21.35)]
RECESS = .28
MARGIN = .95

WHITE = 'e2dfd6'
SHADE = 'c6c4bc'
PANEL = 'd3d0c7'
TRIM = 'ece9e0'
SASH = 'd9d9d2'
STEEL = metal('525e66')
DARK = glass('43535f')
SHOP = glass('29343c')
MARBLE = '6e5546'
AWNING = '34383b'
IRON = metal('d0d0ca')
PALE = 'cbccc7'
SLATE = '8d969b'
UNIT = metal('aeb4b4')
SKY = glass('7f98a5')
GLOW = [window('c9bfa5'), warm('cdb18a'), window('b9bba9')]


def room(face, floor, i):
    """The same occupied rooms at both scales, in pairs of windows."""
    k = crc32(f'{face}/{floor}/{i//2}'.encode()) % 100
    if k < 15 and (k % 3 or i % 2):
        return GLOW[k % 3]


def slots(w, bays, count, width):
    """Bay boundaries and window centres along a street front."""
    step = (w.length-2*MARGIN)/bays
    pitch = (step-.62)/count
    return step, [MARGIN+step*b+.31+pitch*(i+.5) for b in range(bays) for i in range(count)]


def strip(m, path, lo, hi, out, paint, back=0):
    """A moulding with mitred corners along an open run of walls."""
    walls = [m.wall(a, b) for a, b in zip(path, path[1:])]

    def offset(d):
        p = [walls[0].xy(0, d)]
        for a, b in zip(walls, walls[1:]):
            k = (a.cs*b.cs+a.sn*b.sn)+1
            x, y = b.a
            p.append((x+d*(a.sn+b.sn)/k, y-d*(a.cs+b.cs)/k))
        return p+[walls[-1].xy(walls[-1].length, d)]
    f, r = offset(out), offset(back)
    for i in range(len(path)-1):
        a, b, c, d = f[i], f[i+1], r[i+1], r[i]
        m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), paint)
        m.quad((*a, hi), (*b, hi), (*c, hi), (*d, hi), paint)
        if back >= 0:
            m.quad((*d, lo), (*c, lo), (*b, lo), (*a, lo), paint)
        else:
            m.quad((*c, lo), (*d, lo), (*d, hi), (*c, hi), paint)
    for a, d in ((r[0], f[0]), (f[-1], r[-1])):
        m.quad((*a, lo), (*d, lo), (*d, hi), (*a, hi), paint)


def sheet(m, w, a, b, lo, hi, paint, out=0.):
    m.quad(w.pt(a, lo, out), w.pt(b, lo, out), w.pt(b, hi, out), w.pt(a, hi, out), paint)


def opening(m, w, s, width, lo, hi, tint, arch=0., sash=SASH):
    """One recessed double-hung window and its reveals."""
    a, b, i = s-width/2, s+width/2, -RECESS
    sheet(m, w, a, b, lo, hi, tint, i)
    m.quad(w.pt(a, lo), w.pt(b, lo), w.pt(b, lo, i), w.pt(a, lo, i), TRIM)
    top = hi-arch
    m.quad(w.pt(a, lo), w.pt(a, lo, i), w.pt(a, top, i), w.pt(a, top), SHADE)
    m.quad(w.pt(b, lo, i), w.pt(b, lo), w.pt(b, top), w.pt(b, top, i), SHADE)
    if not arch:
        m.quad(w.pt(a, hi, i), w.pt(b, hi, i), w.pt(b, hi), w.pt(a, hi), SHADE)
    else:
        # Segmental head: the wall fills the corners above a shallow curve.
        n = 6
        curve = [(a+width*j/n, hi-arch*(2*j/n-1)**2) for j in range(n+1)]
        for (p, y), (q, z) in zip(curve, curve[1:]):
            m.quad(w.pt(p, y), w.pt(q, z), w.pt(q, hi+.001), w.pt(p, hi+.001), WHITE)
            m.quad(w.pt(p, y, i), w.pt(q, z, i), w.pt(q, z), w.pt(p, y), SHADE)
    sheet(m, w, a, b, (lo+hi)/2-.05, (lo+hi)/2+.05, sash, i+.05)


def facade(m, face, w, bays, count, width):
    L = w.length
    step, centres = slots(w, bays, count, width)
    if m.detail:
        z = 6.75
        for lo, hi in FLOORS:
            sheet(m, w, 0, L, z, lo, WHITE)
            s = 0
            for c in centres:
                sheet(m, w, s, c-width/2, lo, hi, WHITE)
                s = c+width/2
            sheet(m, w, s, L, lo, hi, WHITE)
            z = hi
        sheet(m, w, 0, L, z, LIP, WHITE)
    else:
        sheet(m, w, 0, L, 6.75, LIP, WHITE)
    for f, (lo, hi) in enumerate(FLOORS):
        for i, c in enumerate(centres):
            tint = room(face, f, i) or DARK
            if m.detail:
                opening(m, w, c, width, lo, hi, tint, .3 if f == 3 else 0)
                if f == 3:
                    w.panel(c, hi-.12, .24, .5, TRIM, .06)
            else:
                w.panel(c, lo, width, hi-lo, tint, .04)

    if m.detail:
        pitch = (step-.62)/count
        for i, c in enumerate(centres):
            # A small raised lozenge in each spandrel panel.
            for z in (14.72, 18.45):
                m.quad(w.pt(c, z-.2, .03), w.pt(c+.2, z, .03), w.pt(c, z+.2, .03),
                       w.pt(c-.2, z, .03), SHADE)
        for b in range(bays):
            a = MARGIN+step*b+.31
            # Toothed brick strips tie the third and fourth floors together.
            for i in range(count+1):
                s = a+pitch*i
                for k in range(9):
                    w.panel(s, 11.7+k*.69, .3 if i in (0, count) else .22, .3, SHADE, .025)
            w.panel(a+pitch*count/2, 18.0, pitch*count, .09, SHADE, .03)
            w.panel(a+pitch*count/2, 14.12, pitch*count, .07, SHADE, .03)
        # Dentils below the cornice.
        n = round(L/.95)
        for i in range(n):
            w.panel(L*(i+.5)/n, 21.92, .42, .26, SHADE, .15)
        # Low cresting along the top of the cornice.
        n = bays*5
        for i in range(n+1):
            s = .3+(L-.6)*i/n
            m.column(*w.xy(s, .5), LIP, .32, .62, TRIM, 4, upper=.1, cap=False, phase=w.angle)
    ground(m, face, w, bays, step)


def ground(m, face, w, bays, step):
    """Shopfront openings between plain piers, below blank wall panels."""
    L, lo, hi, back = w.length, .35, 4.05, -.45
    ends = [0]
    for b in range(bays):
        a, z = MARGIN+step*b+.42, MARGIN+step*(b+1)-.42
        entry = face == 'west' and b == 3
        top = 6.45 if entry else hi
        ends += [a, z]
        sheet(m, w, a, z, top, 6.75, WHITE)
        # Service bays and filled openings toward the east end of Jessie Street.
        if face == 'north' and b < 2:
            sheet(m, w, a, z, BASE, top, PANEL, -.12)
            if b == 1:
                w.panel((a+z)/2, BASE, 3.7, 4.6, metal('9aa0a1'), -.08)
            if not m.detail:
                continue
            for s, d in ((a, 1), (z, -1)):
                p = [w.pt(s, BASE), w.pt(s, BASE, -.12), w.pt(s, top, -.12), w.pt(s, top)]
                m.quad(*p[::d], SHADE)
            m.quad(w.pt(a, top, -.12), w.pt(z, top, -.12), w.pt(z, top), w.pt(a, top), SHADE)
            continue
        deep = -2.2 if entry else back
        sheet(m, w, a, z, BASE, top, MARBLE if entry else SHOP, deep)
        for s, d in ((a, 1), (z, -1)):
            p = [w.pt(s, BASE), w.pt(s, BASE, deep), w.pt(s, top, deep), w.pt(s, top)]
            m.quad(*p[::d], MARBLE if entry else SHADE)
        m.quad(w.pt(a, top, deep), w.pt(z, top, deep), w.pt(z, top), w.pt(a, top), SHADE)
        mid, wide = (a+z)/2, z-a
        if entry:
            m.quad(w.pt(a, .12), w.pt(z, .12), w.pt(z, .12, deep), w.pt(a, .12, deep), 'b8afa4')
            w.panel(mid, .12, 4.2, 3.2, warm('b99a75'), deep+.05)
            if m.detail:
                for s in (-2.1, -.02, 2.1):
                    w.panel(mid+s, .12, .1, 3.2, metal('b8bcbc'), deep+.09)
                w.panel(mid, 2.55, 4.2, .1, metal('b8bcbc'), deep+.09)
                m.light(*w.pt(mid, 3.4, -.3), 4.5, 'ffc78c')
            continue
        # Part of each lit display. Others stay dark.
        k = crc32(f'{face}/shop/{b}'.encode()) % 5
        if k < 3:
            w.panel(a+wide*(.25+.25*k), .75, wide*.25-.2, 2.3, warm('b48a66'), back+.05)
        if m.detail:
            for i in range(5):
                w.panel(a+.05+(wide-.1)*i/4, lo, .09, top-lo, STEEL, back+.1)
            w.panel(mid, 3.15, wide, .09, STEEL, back+.1)
            sheet(m, w, a, z, BASE, lo+.1, '5a5f60', back+.12)
            # Recessed wall panel over the shopfront.
            w.panel(mid, 6.38, wide-.3, .1, SHADE, .02)
            for s in (a+.2, z-.2):
                w.panel(s, 4.6, .08, 1.8, SHADE, .02)
            if face == 'west' and b in (4, 6):
                w.panel(mid, 5.0, 1.6, .95, metal('858b8c'), .03)
        # Slim sloping awning, blank.
        p = [w.pt(a, 4.1, .02), w.pt(z, 4.1, .02), w.pt(z, 3.6, 1.25), w.pt(a, 3.6, 1.25)]
        m.quad(p[3], p[2], p[1], p[0], AWNING)
        m.quad(*p, AWNING)
        m.quad(w.pt(a, 3.42, 1.25), w.pt(z, 3.42, 1.25), p[2], p[3], AWNING)
    ends.append(L)
    for a, b in zip(ends[::2], ends[1::2]):
        sheet(m, w, a, b, BASE, 6.75, WHITE)


def escape(m, w, s, top):
    """A painted iron fire escape with four landings."""
    deck = [6.95, 11.4, 15.2, 18.95]
    for i, z in enumerate(deck):
        w.box(s, z, 3.3, 1.05, .09, IRON, .58)
        if m.detail:
            for h in (.5, .98):
                m.wire(w.pt(s-1.65, z+h, 1.1), w.pt(s+1.65, z+h, 1.1), .03, IRON.color)
            for d in (-1.65, 1.65):
                m.wire(w.pt(s+d, z+.98, .05), w.pt(s+d, z+.98, 1.1), .03, IRON.color)
            for k in range(7):
                q = s-1.65+k*.55
                m.wire(w.pt(q, z, 1.1), w.pt(q, z+.98, 1.1), .02, IRON.color)
        if i:
            d = 1 if i % 2 else -1
            for o in (.45, .95):
                m.beam(w.pt(s-d*1.2, deck[i-1]+.09, o), w.pt(s+d*1.1, z, o), .05, IRON, 3)
    for d in (-.25, .25):
        m.beam(w.pt(s+d, deck[-1], 1.0), w.pt(s+d, top, 1.0), .045, IRON, 3)
    m.beam(w.pt(s, top, 1.0), w.pt(s, top, -.8), .06, IRON, 3)


def rear(m):
    """White rear wall and its steel windows above the Second Street roofs."""
    for a, b in ((B, C), (C, D), (D, E), (E, F), (F, G)):
        w = m.wall(a, b)
        sheet(m, w, 0, w.length, BASE, PARAPET-.3, WHITE)
        m.quad(w.pt(0, PARAPET-.3), w.pt(w.length, PARAPET-.3),
               w.pt(w.length, PARAPET-.3, -.3), w.pt(0, PARAPET-.3, -.3), TRIM)
        m.quad(w.pt(w.length, ROOF, -.3), w.pt(0, ROOF, -.3),
               w.pt(0, PARAPET-.3, -.3), w.pt(w.length, PARAPET-.3, -.3), WHITE)
    w = m.wall(D, E)
    step = w.length/6
    for f, z in enumerate((11.9, 15.7, 19.5)):
        for b in range(6):
            for i in range(4):
                s = step*(b+.5)+(i-1.5)*1.32
                w.panel(s, z, 1.06, 1.75, room('rear', f, b*4+i) or DARK, .04)
                if m.detail:
                    w.panel(s, z+.84, 1.06, .07, STEEL, .06)
                    w.panel(s, z, .06, 1.75, STEEL, .07)
    if m.detail:
        for b in range(1, 6):
            w.box(step*b, 10.6, .5, .22, 11.9, TRIM, .11)
    # Low ledge in the narrow gap behind the neighbors.
    m.box(20.92, -.25, BASE, 2.04, 35.8, 10.5-BASE, PALE, bottom=False)


def block(m, x0, x1, y0, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def sawtooth(m, x0, x1, y0, y1):
    """A sloped skylight with its upright side toward Jessie Street."""
    lo, hi = 22.45, 24.1
    m.quad((x0, y0, lo), (x1, y0, lo), (x1, y1, hi), (x0, y1, hi), PALE)
    m.quad((x1, y1, ROOF), (x0, y1, ROOF), (x0, y1, hi), (x1, y1, hi), SKY)
    m.quad((x0, y0, ROOF), (x1, y0, ROOF), (x1, y0, lo), (x0, y0, lo), PALE)
    m.quad((x1, y0, ROOF), (x1, y1, ROOF), (x1, y1, hi), (x1, y0, lo), PALE)
    m.quad((x0, y1, ROOF), (x0, y0, ROOF), (x0, y0, lo), (x0, y1, hi), PALE)
    if m.detail:
        n = round((x1-x0)/1.3)
        for i in range(1, n):
            x = x0+(x1-x0)*i/n
            m.quad((x+.05, y1+.04, ROOF), (x-.05, y1+.04, ROOF), (x-.05, y1+.04, hi),
                   (x+.05, y1+.04, hi), STEEL)


def roof(m):
    m.cap(RING, ROOF, 'c4c6c3', [COURT[::-1]])
    # The light court goes down to the roof of the second floor.
    for k, (a, b) in enumerate(zip(COURT, COURT[1:]+COURT[:1])):
        w = m.wall(b, a)
        L = w.length
        sheet(m, w, 0, L, COURT_FLOOR, 23.1 if k == 1 else ROOF, SHADE)
        n = 7 if k % 2 else 4
        for f, z in enumerate((11.7, 15.5, 19.3)):
            for i in range(n):
                s = L*(i+.5)/n
                w.panel(s, z, 1.9, 1.8, room(f'court{k}', f, i) or DARK, .04)
                if m.detail:
                    w.panel(s, z, .07, 1.8, SASH, .06)
                    w.panel(s, z+.87, 1.9, .07, SASH, .06)
    m.cap(COURT, COURT_FLOOR, 'a6a9a7')
    block(m, 6.6, 6.95, -10.6, 10.6, ROOF, 23.1, WHITE)
    block(m, 2.6, 6.6, 10.4, 10.7, ROOF, 23.1, WHITE)
    for x0, x1, y0, y1, z in ((-6.1, -3, -.8, 7.6, 11.4), (-5.8, -4.1, 3.6, 5.4, 12.6),
                              (-5.8, -4.1, .4, 2.4, 12.6), (-2, 0, 6, 8, 11.15),
                              (1.4, 4, -4, .4, 11.1)):
        block(m, x0, x1, y0, y1, COURT_FLOOR, z, UNIT)

    # Set-back sixth story around three sides of the court.
    for ring in (ATTIC, [(14.2, -12.7), (19.95, -12.7), (19.95, 12.5), (14.2, 12.5)]):
        m.prism(ring, ROOF, ATTIC_ROOF+.3, 'd6d5ce', cap=False)
        m.cap(ring, ATTIC_ROOF, SLATE if ring is ATTIC else PALE)
        n = len(ring)
        for i in range(n):
            w = m.wall(ring[i], ring[(i+1) % n])
            L = w.length
            m.quad(w.pt(0, ATTIC_ROOF+.3), w.pt(L, ATTIC_ROOF+.3),
                   w.pt(L, ATTIC_ROOF+.3, -.25), w.pt(0, ATTIC_ROOF+.3, -.25), TRIM)
            m.quad(w.pt(L, ATTIC_ROOF, -.25), w.pt(0, ATTIC_ROOF, -.25),
                   w.pt(0, ATTIC_ROOF+.3, -.25), w.pt(L, ATTIC_ROOF+.3, -.25), 'd6d5ce')
            count = int(L/3.6)
            for j in range(count):
                w.panel(L*(j+.5)/count, 23.5, 1.9, 1.5,
                        room(f'attic{n}{i}', 5, j) or DARK, .04)

    # Elevator housing with a raised ridge.
    block(m, -12, -6.45, -1.1, 6.8, ATTIC_ROOF, 29.9, 'dedcd4', PALE)
    block(m, -9.1, -7, -1.05, 6.75, 29.9, 31.1, 'd2d1ca', PALE)
    if m.detail:
        w = m.wall((-12, 6.8), (-12, -1.1))
        w.panel(3.95, 26.6, 7.3, .75, '596267', .04)

    sawtooth(m, -.3, 4.7, 19, 22.1)
    sawtooth(m, 6.8, 14.7, 19, 22.1)
    sawtooth(m, 6.8, 14.7, 14.4, 17.9)
    sawtooth(m, 8.3, 12.1, -11.4, -8.4)
    n = 14 if m.detail else 8
    for y in (22.45, 19.5):
        m.column(20.4, y, ROOF, 1.4, 3.05, UNIT, n)
        if m.detail:
            m.column(20.4, y, 25.35, 1.0, .06, metal('687275'), n)
    block(m, 14.9, 16.8, 21.1, 23.4, ROOF, 25.05, UNIT)
    block(m, 14.9, 16.8, 18.5, 20.8, ROOF, 24.9, UNIT)
    block(m, 16.8, 18.6, 15.9, 18.2, ROOF, 24.9, UNIT)
    # Tall flue, rear stack and the pole at the middle of the main front.
    m.column(6.2, 18.5, ROOF, .38, 10.8, metal('9da3a3'), 8 if m.detail else 5)
    m.column(19, 2, ATTIC_ROOF, .55, 3.0, metal('9da3a3'), 8 if m.detail else 5)
    m.column(-20.05, -.3, ROOF, .09, 11.0, 'e0dfd8', 5, upper=.05)
    if m.detail:
        for x, y, z, r, h in ((-5.7, 12.1, ATTIC_ROOF, .5, .8), (-1.1, 12.1, ATTIC_ROOF, .5, .8),
                              (4.2, -16.2, ATTIC_ROOF, .4, 1.8), (-8.4, -5.5, ATTIC_ROOF, .4, 1.0),
                              (-17.1, -16.1, ROOF, .5, .5), (-.6, -22.4, ROOF, .5, .5),
                              (14.5, -20.6, ROOF, .5, .5), (7.7, .8, ROOF, .5, .9),
                              (7.7, -1.5, ROOF, .5, .9)):
            m.column(x, y, z, r, h, UNIT, 8)


def build(m):
    south, west, north = m.wall(A, B), m.wall(H, A), m.wall(G, H)
    facade(m, 'south', south, 6, 4, 1.22)
    facade(m, 'west', west, 8, 3, 1.32)
    facade(m, 'north', north, 6, 4, 1.18)

    strip(m, STREET, BELT-.3, BELT+.12, .42, TRIM)
    strip(m, STREET, 22.3, LIP, .9, TRIM)
    strip(m, STREET, ROOF, PARAPET, .02, WHITE, -.65)
    if m.detail:
        strip(m, STREET, BELT-.55, BELT-.3, .2, PANEL)
        strip(m, STREET, 21.6, 21.8, .16, TRIM)
        strip(m, STREET, 22.18, 22.3, .5, PANEL)
        strip(m, STREET, 18.72, 18.86, .1, TRIM)
        strip(m, STREET, 6.62, 6.78, .1, TRIM)
    for x, y in (A, H):
        m.column(x, y, LIP, .32, 1.15, TRIM, 6, upper=.08)

    escape(m, south, 28.0, 24.5)
    escape(m, north, 21.5, 24.3)
    # Blank projecting sign panels near the corners.
    for w, s, z in ((west, west.length-.75, 6.7), (south, 42.6, 4.9), (west, .8, 4.9)):
        w.box(s, z, .22, 1.35, 2.5 if z < 6 else 3.6, '3b3e42', .85)

    rear(m)
    roof(m)
