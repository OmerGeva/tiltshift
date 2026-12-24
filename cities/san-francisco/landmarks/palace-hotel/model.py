"""Palace Hotel. Local metres: +x is Market Street, -y is New Montgomery. See source.json."""
from math import cos, pi, radians, sin
from art import ashlar, brick, edges, glass, lit, metal, window

PLACE = {'name': 'Palace Hotel',
 'at': [-122.40192613, 37.78796385],
 'angle': 134.759,
 'group': 'building',
 'order': 48,
 'view': [0, 0, 17, 17.85, 50, 292],
 'detail': 54,
 'replace': [[[50.69, -40.69], [52.81, -39.15], [52.4, 40.55], [-51.91, 40.13], [-52.6, 37.93],
              [-52.81, -22.85], [-52.78, -38.85], [-51.81, -39.94], [-50.41, -40.69]]]}

X0, X1, Y0, Y1 = -52.3, 51.7, -40.0, 40.4      # street walls, inside the cornice
TOP, RIM, BASE = 38.2, 39.4, 7.9                # surveyed roof, parapet and base ledge
COURT = [(-7.6, 24.6), (13, 24.6), (13, -22.5)]
SLOT = [(28.8, -22), (39.2, -22), (39.2, 24.2), (28.8, 24.2)]
SILLS = [8.75, 13.0, 17.05, 21.1, 25.15, 29.3, 33.15]

BRICK, YARD = brick('cbb28c'), brick('d3c6ae')
STONE, TRIM, CREST = ashlar('ded5c3'), ashlar('d6c8ac'), 'c2af90'
ROOF, DECK, PALE = metal('a9a59c'), metal('b5b1a8'), metal('cbc7bc')
PANE, SHOP, IRON = glass('41535d'), glass('34444d'), metal('343a3d')
SKY, BAR = glass('7f999e'), metal('d5d9d3')


def turn(x, y, start, off):
    """A rounded street corner. The middle facet is wide enough for its curved window."""
    r = 2.4
    return [(x+(r+off)*cos(radians(start+a)), y+(r+off)*sin(radians(start+a))) for a in (0, 22, 68, 90)]


def street(off=0):
    k = 2.4
    return ([(X0-off, -22.5)] + turn(X0+k, Y0+k, 180, off) + turn(X1-k, Y0+k, 270, off)
            + turn(X1-k, Y1-k, 0, off) + [(-7.6, Y1+off)])


def occupied(*key):
    n = 17
    for k in key:
        n = (n*73 + int(k)*37 + 11) % 1009
    return n % 100 < 17


def box(m, x0, x1, y0, y1, z, top, paint, roof=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=roof, bottom=False)


def ledge(m, profile, paint):
    """Carry one moulding around the three street fronts and close both ends."""
    rings = [street(off) for off, _ in profile]
    for (p, (_, z)), (q, (_, h)) in zip(zip(rings, profile), zip(rings[1:], profile[1:])):
        for a, b, c, d in zip(p, p[1:], q[1:], q):
            m.quad((*a, z), (*b, z), (*c, h), (*d, h), paint)
    for end in (0, -1):
        pts = [(*r[end], z) for r, (_, z) in zip(rings, profile)]
        for b, c in zip(pts[1:], pts[2:]):
            m.tri(*((pts[0], c, b) if end else (pts[0], b, c)), paint)


def opening(m, w, s, row, wide, seed):
    z, h = SILLS[row], 2.05 if row == 5 else 2.4
    paint = window('4f6068') if occupied(seed, row, s*3) else PANE
    if not m.detail:
        w.panel(s, z, wide, h, paint, .1)
        return
    if row == 6:
        w.arch(s, z-.12, wide+.42, h+.36, TRIM, .06, 5)
        w.arch(s, z, wide, h+.1, paint, .11, 5)
    else:
        w.panel(s, z-.2, wide+.34, h+.36, TRIM, .06)
        w.panel(s, z, wide, h, paint, .11)
    w.panel(s, z+h*.52, wide, .1, TRIM, .15)
    if row:
        w.panel(s, z, wide+.1, .52, IRON, .19)
    if row in (4, 6):
        w.box(s, z+h+.18, .42, .5, .5, CREST, .2)


def front(m, a, b, middle, seed):
    """Three bays between rusticated piers at each end, then the long middle rhythm."""
    w = m.wall(a, b)
    n = w.length
    piers = (.75, 11.35, n-11.35, n-.75)
    bays = [3.15, 6.05, 8.95] + middle + [n-8.95, n-6.05, n-3.15]
    for s in piers:
        w.panel(s, 8.35, 1.45, 19.95, TRIM, .09)
        if m.detail:
            for i in range(20):
                w.panel(s, 8.72+i*.98, 1.45, .2, CREST, .13)
    for s in bays:
        for row in range(7):
            opening(m, w, s, row, 1.5, seed)
    if m.detail:
        for p, q in zip(bays, bays[1:]):      # framed panels between the attic windows
            if q-p > 3.2:
                size = min(1.5, q-p-2.5)
                w.panel((p+q)/2, 29.55, size, 1.6, CREST, .07)
                w.panel((p+q)/2, 29.8, size-.45, 1.1, TRIM, .11)
    return w


def shops(m, w, spans, grade, seed):
    """Tall storefronts sit between plain stone piers and follow the pavement."""
    for i, (s, wide) in enumerate(spans):
        z = grade(s)+.35
        on = occupied(seed, i, 4) or i % 4 == 1
        w.panel(s, z, wide+.6, 6.25-z, IRON, .4)
        n = max(2, round(wide/2.4))
        for j in range(n):
            t = s+wide*((j+.5)/n-.5)
            w.panel(t, z+.45, wide/n-.22, 3.35-z*.5, window('4b5a60') if on and j % 3 != 2 else SHOP, .46)
            if m.detail:
                w.panel(t, z+4.05-z*.5, wide/n-.22, 1.75-z*.5, SHOP, .46)


def grid(m, a, b, rows, seed, step=4.3, wide=1.4):
    """Plain sash windows on the light courts."""
    w = m.wall(a, b)
    n = max(1, round((w.length-1.6)/step))
    for i in range(n):
        s = .8+(w.length-1.6)*(i+.5)/n
        for row in rows:
            z = SILLS[row]
            if m.detail:
                w.panel(s, z-.16, wide+.28, 2.5, STONE, .05)
            w.panel(s, z, wide, 2.2, window('4f6068') if occupied(seed, i, row) else PANE, .1)


def vault(m, along_x, lo, hi, mid, half, z, rise, bands):
    """A segmental glass vault. Alternate bands may be solid."""
    n = 8 if m.detail else 5
    def at(t, i, out=0):
        u = mid-(half+out)*cos(pi*i/n)
        v = z+(rise+out)*sin(pi*i/n)
        return (t, u, v) if along_x else (u, t, v)
    def face(a, b, c, d, paint):
        m.quad(*((a, b, c, d) if along_x else (d, c, b, a)), paint)
    for t, end, paint in bands:
        for i in range(n):
            face(at(t, i), at(end, i), at(end, i+1), at(t, i+1), paint)
            if m.detail and paint is SKY and i:
                face(at(t, i-.05, .05), at(end, i-.05, .05), at(end, i+.05, .05), at(t, i+.05, .05), BAR)
        if m.detail and paint is SKY:
            count = max(2, round((end-t)/1.9))
            for j in range(count+1):
                s = t+(end-t)*j/count
                for i in range(n):
                    face(at(s-.06, i, .06), at(s+.06, i, .06), at(s+.06, i+1, .06), at(s-.06, i+1, .06), BAR)
    for t, last in ((lo, False), (hi, True)):
        for i in range(1, n-1):
            tri = (at(t, 0), at(t, i), at(t, i+1))
            m.tri(*(tri if last != along_x else tri[::-1]), SKY)


def garden_court(m):
    box(m, -8.6, 9.3, -21, 17.6, 7.3, 12.2, YARD, DECK)
    steps = [((-7.8, 8.4), (-15.3, 16.8), 12.2), ((-7.7, 8.3), (-15.1, 16.6), 13.1),
             ((-4.7, 5.3), (-11.2, 13), 16.15), ((.29, .31), (-7.5, 9.3), 16.65)]
    rings = [([(x[0], y[0]), (x[1], y[0]), (x[1], y[1]), (x[0], y[1])], z) for x, y, z in steps]
    for i, ((p, z), (q, h)) in enumerate(zip(rings, rings[1:])):
        m.sides(p, z, q, h, SKY if i else PALE)
        for k, ((a, b), (c, d)) in enumerate(zip(edges(p), edges(q))):
            if i and (m.detail or i == 1):
                m.beam((*a, z), (*c, h), .11, BAR, 3)
            if i and m.detail:
                count = 11 if k % 2 else 5
                for j in range(1, count):
                    t = j/count
                    m.beam((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z+.03),
                           (c[0]+(d[0]-c[0])*t, c[1]+(d[1]-c[1])*t, h+.03), .055, BAR, 3)
    m.beam((.3, -7.5, 16.65), (.3, 9.3, 16.65), .15, BAR, 3)
    if m.detail:
        m.edge(rings[2][0], 16.15, .08, BAR, 3)


def lattice(m, a, b, z, top, bays, back):
    """Open steel sign framing, without a sign face."""
    r = .1 if m.detail else .14
    if not m.detail:
        bays = max(2, bays//2)
    def at(t, h, d=0):
        return (a[0]+(b[0]-a[0])*t+back[0]*d, a[1]+(b[1]-a[1])*t+back[1]*d, h)
    levels = [z+(top-r-z)*i/(4 if m.detail else 2) for i in range(5 if m.detail else 3)]
    for h in levels[1:]:
        m.beam(at(0, h), at(1, h), r, IRON, 3)
    for i in range(bays+1):
        t = i/bays
        m.beam(at(t, z), at(t, top-r), r, IRON, 3)
        if m.detail:
            m.beam(at(t, z, 1), at(t, levels[-2]), r, IRON, 3)
        if m.detail and i < bays:
            for lo, hi in zip(levels[::2], levels[2::2]):
                p, q = (t, t+1/bays) if i % 2 else (t+1/bays, t)
                m.beam(at(p, lo), at(q, hi), .07, IRON, 3)


def crest(m):
    """Palmettes give the parapet its toothed outline at both scales."""
    path = street(.62)
    for (a, b) in ((path[4], path[5]), (path[8], path[9]), (path[12], path[13])):
        w = m.wall(a, b)
        n = round(w.length/3.4)
        for i in range(n):
            s = w.length*(i+.5)/n
            shape = [(-.3, 0), (.3, 0), (.78, .5), (.48, .88), (0, 1.05), (-.48, .88), (-.78, .5)] if m.detail else [(-.8, 0), (.8, 0), (0, 1.05)]
            fan = [w.pt(s+u, RIM-.05+v) for u, v in shape]
            for p, q in zip(fan[1:], fan[2:]):
                m.tri(fan[0], p, q, CREST)
                m.tri(fan[0], q, p, CREST)
            if m.detail and i < n-1:       # small scrolls link the palmettes
                t = s+w.length/n/2
                p, q, u, v = w.pt(t-.75, RIM-.05), w.pt(t+.75, RIM-.05), w.pt(t+.22, RIM+.5), w.pt(t-.22, RIM+.5)
                m.quad(p, q, u, v, CREST)
                m.quad(v, u, q, p, CREST)


def roofscape(m):
    # Raised attic deck, then the surveyed lift and plant rooms.
    ring = [(-14, -37.5), (44.5, -37.5), (44.5, -25), (27.3, -25), (27.3, 25.4), (44.5, 25.4),
            (44.5, 37.5), (-5, 37.5), (-5, 25.6), (14.3, 25.6), (14.3, -25), (-14, -25)]
    m.prism(ring, TOP, 40.25, PALE, DECK)
    box(m, -41, -13.6, -30.2, -22.9, TOP, 41.8, YARD, DECK)
    for x0, x1, y0, y1, z, top in ((13.5, 22.3, -30.6, -22.9, TOP, 46.8), (22.3, 27.8, -30.2, -22.9, TOP, 41.5),
                                   (13.6, 20.4, 24.8, 29.4, TOP, 47), (20.4, 28.2, 24.6, 30, TOP, 45),
                                   (22.2, 26.6, 15.6, 24.6, 40.2, 46)):
        box(m, x0, x1, y0, y1, z, top, YARD, PALE)
    lattice(m, (-10.4, -29.2), (10.4, -36.8), 40.2, 50.9, 8, (.7, 1.9))
    lattice(m, (45.2, 39.2), (51, 31.8), TOP, 46, 4, (-1.5, -1.2))
    if m.detail:
        for x, y, w, d, h in ((43, -31, 2.6, 3, 1.8), (2, 32, 3, 2, 1.1), (37, -31, 3.2, 2.2, 1.2), (36, 31, 2.4, 2.4, 1),
                              (20.5, -8, 2, 4.4, 1.2), (20.5, 5, 2, 2.4, .9), (-22, -26.6, 4.5, 2.2, 1.1),
                              (-34, -26.6, 3, 2.2, .9), (45.5, 6, 2, 3, 1), (45.5, -12, 1.8, 1.8, .9)):
            z = 41.8 if x < -14 else TOP if x > 45 else 40.25
            m.box(x, y, z, w, d, h, PALE, bottom=False)


def entrance(m, w, mid):
    """Three arched marquees, with plain cloth flags beside them."""
    z, rise = 2.9, 1.25
    for k in (-1, 0, 1):
        s = mid+k*4.9
        w.panel(s, -.95, 3.7, 4.3, IRON, .4)
        w.panel(s, -.9, 2.5, 3.1, lit('d6a565'), .46)
        n = 6 if m.detail else 3
        for i in range(n):
            u, v = (s-2.4*cos(pi*j/n) for j in (i, i+1))
            p, q = (z+rise*sin(pi*j/n) for j in (i, i+1))
            top = [w.pt(u, p, 3.4), w.pt(v, q, 3.4), w.pt(v, q+.35, .4), w.pt(u, p+.35, .4)]
            m.quad(*top, SKY)
            m.quad(*top[::-1], SKY)
            m.quad(w.pt(u, p-.3, 3.45), w.pt(v, q-.3, 3.45), w.pt(v, q+.1, 3.45), w.pt(u, p+.1, 3.45), IRON)
        if m.detail:
            for i in range(1, 6):
                u, p = s-2.4*cos(pi*i/6), z+rise*sin(pi*i/6)
                m.beam(w.pt(u, p+.04, 3.4), w.pt(u, p+.39, .4), .05, IRON, 3)
    for side, cloth in ((-1, 'b5453f'), (1, 'e9e6db')):
        s = mid+side*8.6
        a, b = w.pt(s, 4.2, .4), w.pt(s, 7.4, 3.2)
        if m.detail:
            m.beam(a, b, .07, 'e5e1d5', 3)
        flag = [w.pt(s, 5.4, 3), w.pt(s+1.5, 5.1, 3), w.pt(s+1.5, 6.6, 3), w.pt(s, 7.1, 3)]
        m.quad(*flag, cloth)
        m.quad(*flag[::-1], cloth)
    m.light(*w.xy(mid, 3), 2.7, 9, 'ffc27c')


def build(m):
    path = street()
    tall = path + COURT
    # Eight-storey street wings around the open light court and the narrow Market court.
    for a, b in zip(path, path[1:]):
        m.quad((*a, 7), (*b, 7), (*b, TOP), (*a, TOP), BRICK)
    for a, b in zip([path[-1]] + COURT, COURT + path[:1]):
        m.quad((*a, 7), (*b, 7), (*b, TOP), (*a, TOP), YARD)
    m.cap(tall, TOP, ROOF, [SLOT[::-1]])
    m.sides(SLOT[::-1], 7.4, SLOT[::-1], TOP, YARD)
    m.cap(SLOT, 7.4, DECK)

    ledge(m, [(.35, -4), (.35, 6.9), (.85, 7.45), (.85, BASE), (0, 8.35)], STONE)
    ledge(m, [(0, 28.1), (.35, 28.45), (.35, 28.9)] + ([(0, 28.95)] if m.detail else []), TRIM)
    ledge(m, [(0, 31.8), (.5, 32.25), (.5, 32.6)] + ([(0, 32.7)] if m.detail else []), TRIM)
    ledge(m, ([(0, 36.45), (.25, 36.6), (.25, 37.35)] if m.detail else [(0, 37.1)]) + [(.85, 37.9), (.85, 38.55), (.62, RIM), (-.35, RIM), (-.35, TOP)], TRIM)
    crest(m)

    # New Montgomery alternates pairs with groups of three single windows.
    south = []
    slots = 'PSSSPSSSPSSSP'
    length = path[5][0]-path[4][0]
    pitch = (length-26)/len(slots)
    for i, kind in enumerate(slots):
        s = 13+pitch*(i+.5)
        south += [s-1.05, s+1.05] if kind == 'P' else [s]
    w = front(m, path[4], path[5], south, 1)
    mid = length/2
    grade = lambda s: -1.9+.021*s
    shops(m, w, [(6.05, 8)] + [(13+pitch*k, pitch*1.55) for k in (1, 3)]
          + [(length-13-pitch*k, pitch*1.55) for k in (3, 1)] + [(length-6.05, 8)], grade, 5)
    entrance(m, w, mid)

    length = path[9][1]-path[8][1]
    market = [13+(length-26)*(i+.5)/13 for i in range(13)]
    w = front(m, path[8], path[9], market, 2)
    shops(m, w, [(6.05, 8)] + [(13+(length-26)*(i+.5)/5, 7.6) for i in range(5)] + [(length-6.05, 8)],
          lambda s: 1.15, 6)

    w = front(m, path[12], path[13], [13+(path[12][0]-path[13][0]-26)*(i+.5)/7 for i in range(7)], 3)
    shops(m, w, [(s, 4.6) for s in (6, 18, 29, 40, 51)], lambda s: 1.2-.045*s, 7)

    # One curved window per floor turns each street corner.
    for i in (2, 6, 10):
        w = m.wall(path[i], path[i+1])
        for row in range(7):
            opening(m, w, w.length/2, row, 1.3, i)
        if i < 10:
            w.panel(w.length/2, .2 if i == 2 else 1.3, 1.5, 4.4, SHOP, .42)
    w = m.wall(path[0], path[1])
    for i in range(4):
        for row in range(7):
            opening(m, w, w.length*(i+.5)/4, row, 1.5, 9)

    upper = range(2, 7)
    grid(m, COURT[2], path[0], upper, 11)
    grid(m, COURT[1], COURT[2], upper, 12)
    grid(m, COURT[0], COURT[1], upper, 13)
    grid(m, path[-1], COURT[0], range(3, 7), 14, 5)
    for i, (a, b) in enumerate(edges(SLOT[::-1])):
        grid(m, a, b, range(4 if m.detail else 5, 7), 20+i)

    # Low Jessie Street buildings and the roofs inside the block.
    m.cap([(-12, -22.5), (13, -22.5), (13, 24.6), (-12, 24.6)], 7.4, DECK)
    box(m, X0, -12, -22.5, 24.4, -4, 12.3, STONE, DECK)
    box(m, X0, -40.4, -16.8, 24.4, 12.3, 16, STONE, DECK)
    box(m, X0, -7.6, 24.4, Y1, -4, 20.1, STONE, DECK)
    garden_court(m)
    marks = [-16.8 + 34.6*i/14 for i in range(15)]
    bands = []
    cuts = [0, 1, 3, 4, 6, 7, 8, 10, 11, 13, 14]
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        bands.append((marks[a], marks[b], SKY if i % 2 else PALE))
    vault(m, False, -16.8, 17.8, -33, 5.25, 12.3, 3, bands)
    vault(m, True, X0+.2, -27.4, 32.45, 5.95, 20.1, 4.35, [(X0+.2, -27.4, SKY)])

    # The rear fronts stay deliberately plain.
    for a, b, rows, seed in (((X0, 24.4), (X0, -22.5), (3.3, 8.2), 31), ((X0, Y1), (X0, 24.4), (3.3, 8.2, 14.2), 32),
                             ((-7.6, Y1), (X0, Y1), (3.3, 8.2, 14.2), 33)):
        w = m.wall(a, b)
        n = round(w.length/4.7)
        for i in range(n):
            s = w.length*(i+.5)/n
            for row, z in enumerate(rows):
                w.panel(s, z, 2.3, 2.9, window('4f6068') if occupied(seed, i, row) else PANE, .1)
        for z in (7.2,) if seed == 31 else (7.2, 19.4):
            if m.detail:
                w.box(w.length/2, z, w.length, .5, .7, TRIM, .2)
            else:
                w.panel(w.length/2, z, w.length, .7, TRIM, .3)
    roofscape(m)
