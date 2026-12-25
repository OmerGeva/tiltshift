"""500 Sutter Street, the Physicians Building, 1914 with a 1932 top floor.

Local metres. +X runs east along Sutter, +Y runs up Powell. Zero is the map's
ground at the origin, 35.78 m NAVD88. See source.json for measured dimensions.
"""
from math import cos, hypot, pi, sin
from art import ashlar, brick, glass, metal, warm, window

# Survey outline with the court closed, since the old building's centre lies in it.
MASK = [(-11.90, -16.03), (12.27, -16.03), (12.41, 17.02), (6.37, 17.02), (6.37, 15.84), (-11.80, 15.86)]
PLACE = dict(name='500 Sutter Street', at=[-122.4089022, 37.7894322], angle=9.07,
             group='building', view=[3, -3, 12, 19.75, 52, -27], detail=52,
             replace=[[list(p) for p in MASK]])

W, E, S, N = -12.0, 11.55, -15.78, 15.35      # wall faces
C0, C1, BACK = -2.8, 2.6, -3.8                # Powell Street court
IN = .28                                      # glass line behind the street piers
FOOT, BASE, BELT, SHELF, ROOF, TOP = -4.4, 2.0, 18.35, 26.9, 31.45, 32.05
RETURN = 5.8                                  # terra cotta turns the corner this far
SILL, STEP, HIGH = 2.7, 3.33, 2.1             # floors two to six

BUFF, RED = brick('c0b59d'), brick('94614e')
CREAM, SHADE = ashlar('ddd2b8'), 'c3b594'
TRIM, STONE = 'e2d8c0', ashlar('c9bea6')
PANE, FRAME, IRON = glass('38454e'), metal('4a4d4c'), metal('3b3f41')
ROOFING, COPING, STEEL = '646a70', 'd5d0c2', metal('c3c7c7')
ROOM = window('6b747a')

# wall: {(row, bay, half)}. Row 0 is floor two. The same rooms glow at both scales.
LIT = {
    'sutter': {(0, 1, 0), (0, 4, 1), (1, 3, 0), (1, 3, 1), (2, 0, 1), (2, 5, 0), (3, 2, 1),
               (4, 4, 0), (4, 1, 0), (5, 2, 0), (6, 4, 0), (7, 0, 1), (7, 3, 0)},
    'south': {(0, 2, 0), (1, 0, 1), (2, 1, 0), (2, 1, 1), (4, 2, 1), (5, 0, 0), (7, 1, 1)},
    'north': {(0, 0, 1), (1, 2, 0), (3, 1, 1), (4, 0, 0), (6, 2, 0), (7, 2, 1)},
    'rear': {(1, 4, 0), (2, 1, 1), (3, 3, 0), (4, 0, 1), (6, 2, 0), (7, 4, 0)},
    'court-n': {(1, 1, 0), (3, 2, 1), (5, 0, 0), (7, 3, 0)},
    'court-s': {(0, 2, 1), (2, 0, 0), (4, 3, 1), (7, 1, 0)},
    'end': {(2, 0, 0), (5, 1, 0)},
}


def ground(x, y):
    """Map ground beside the building, rounded from the packed terrain."""
    return -.5 - .037*x + .132*y


def offset(path, d):
    """Mitred copy of an open path, d metres to its right."""
    out = []
    for i, p in enumerate(path):
        ns = []
        for a, b in ((path[i-1], p) if i else (None, None),
                     (p, path[i+1]) if i+1 < len(path) else (None, None)):
            if a:
                k = hypot(b[0]-a[0], b[1]-a[1])
                ns.append(((b[1]-a[1])/k, (a[0]-b[0])/k))
        n = ns[0] if len(ns) == 1 or ns[0] == ns[-1] else (ns[0][0]+ns[1][0], ns[0][1]+ns[1][1])
        out.append((p[0]+d*n[0], p[1]+d*n[1]))
    return out


def moulding(m, path, z, h, d, tint, flare=0, top=None):
    """One continuous belt around corners, with closed ends."""
    lo, hi = offset(path, d), offset(path, d+flare)
    for i in range(len(path)-1):
        a, b, c, e = lo[i], lo[i+1], hi[i+1], hi[i]
        m.quad((*a, z), (*b, z), (*c, z+h), (*e, z+h), tint)
        m.quad((*e, z+h), (*c, z+h), (*path[i+1], z+h), (*path[i], z+h), top or tint)
        m.quad((*path[i], z), (*path[i+1], z), (*b, z), (*a, z), tint)
    m.quad((*path[0], z), (*lo[0], z), (*hi[0], z+h), (*path[0], z+h), tint)
    m.quad((*lo[-1], z), (*path[-1], z), (*path[-1], z+h), (*hi[-1], z+h), tint)


STREET = [[(W, S), (E, S), (E, C0), (E-RETURN, C0)],
          [(E-RETURN, C1), (E, C1), (E, N), (E-RETURN, N)]]


def shell(m):
    ring = [(W, S+IN), (E-IN, S+IN), (E-IN, C0), (BACK, C0), (BACK, C1), (E-IN, C1), (E-IN, N), (W, N)]
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        street = i in (0, 1, 5)
        m.quad((*a, FOOT), (*b, FOOT), (*b, BASE), (*a, BASE), STONE if street else BUFF)
        paint = RED if i == 7 else BUFF
        m.quad((*a, BASE), (*b, BASE), (*b, BELT), (*a, BELT), paint)
        m.quad((*a, BELT), (*b, BELT), (*b, ROOF), (*a, ROOF), CREAM if street else paint)
    m.cap(ring, ROOF, ROOFING)
    # Low parapet all round
    outer = [(W, S), (E, S), (E, C0), (BACK, C0), (BACK, C1), (E, C1), (E, N), (W, N)]
    loop = offset(outer+outer[:2], -.3)[1:-1]
    inner = [loop[-1]]+loop[:-1]
    for i in range(8):
        a, b, c, d = outer[i], outer[(i+1) % 8], inner[(i+1) % 8], inner[i]
        paint = RED if i == 7 else CREAM if i in (0, 1, 5) else BUFF
        z = ROOF if i in (2, 3, 4, 6, 7) else ROOF-.4
        m.quad((*a, z), (*b, z), (*b, TOP), (*a, TOP), paint)
        m.quad((*c, ROOF), (*d, ROOF), (*d, TOP), (*c, TOP), 'a9a698')
        m.quad((*a, TOP), (*b, TOP), (*c, TOP), (*d, TOP), COPING)
    # One-storey base across the mouth of the court
    m.quad((E, C0, FOOT), (E, C1, FOOT), (E, C1, 2.95), (E, C0, 2.95), STONE)
    m.quad((E-.3, C1, 2.5), (E-.3, C0, 2.5), (E-.3, C0, 2.95), (E-.3, C1, 2.95), STONE)
    m.quad((E-.3, C0, 2.95), (E, C0, 2.95), (E, C1, 2.95), (E-.3, C1, 2.95), COPING)
    m.quad((BACK, C0, 2.5), (E-.3, C0, 2.5), (E-.3, C1, 2.5), (BACK, C1, 2.5), '8c8f8d')


def pair(m, w, key, row, bay, s, z, wide, high, out, gap=.16):
    """Two sashes. A dark bay is one face in the overview."""
    half = (wide-gap)/2
    on = [(row, bay, k) in LIT[key] for k in (0, 1)]
    if m.detail or any(on):
        for k in (0, 1):
            w.panel(s+(k-.5)*(half+gap), z, half, high, ROOM if on[k] else PANE, out)
    else:
        w.panel(s, z, wide, high, PANE, out)
    if m.detail:
        for k in (0, 1):
            w.panel(s+(k-.5)*(half+gap), z+high*.5, half, .07, FRAME, out+.02)


def arched(m, w, key, row, bay, s, z, wide, high, out):
    on = any((row, bay, k) in LIT[key] for k in (0, 1))
    w.arch(s, z, wide, high, ROOM if on else PANE, out, 10 if m.detail else 6)
    if m.detail:
        w.panel(s, z, .09, high-.03, FRAME, out+.02)
        w.panel(s, z+high-wide/2-.05, wide, .09, FRAME, out+.03)


def arcade(m, w, s, pitch, z, r, top, tint):
    """The pier face around one half-round opening, with a true reveal."""
    n = 10 if m.detail else 6
    pts = [(s-r*cos(pi*i/n), z+r*sin(pi*i/n)) for i in range(n+1)]
    at = lambda p, o=IN: w.pt(p[0], p[1], o)
    for side in (-1, 1):
        a, b = sorted((s+side*r, s+side*pitch/2))
        m.quad(at((a, z)), at((b, z)), at((b, top)), at((a, top)), tint)
    for p, q in zip(pts, pts[1:]):
        m.quad(at(p), at(q), at((q[0], top)), at((p[0], top)), tint)
        m.quad(at(p, 0), at(q, 0), at(q), at(p), SHADE)
        if m.detail:                          # raised archivolt
            k = lambda p, f, o: w.pt(s+(p[0]-s)*f, z+(p[1]-z)*f, o)
            m.quad(k(p, 1.0, IN+.07), k(q, 1.0, IN+.07), k(q, 1.13, IN+.07), k(p, 1.13, IN+.07), TRIM)
            m.quad(k(p, 1.13, IN+.07), k(q, 1.13, IN+.07), k(q, 1.13, IN), k(p, 1.13, IN), SHADE)


def street(m, key, a, b, count, corner, start=0, end=0):
    """A decorated street front. start and end extend its corner piers sideways."""
    w = m.wall(a, b)
    L = w.length+start+end
    pitch = (L-2*corner)/count
    bays = [corner-start+pitch*(i+.5) for i in range(count)]
    wide = 2.55
    piers = [((-start+bays[0]-wide/2)/2, bays[0]-wide/2+start)]
    piers += [((p+q)/2, pitch-wide) for p, q in zip(bays, bays[1:])]
    piers += [((bays[-1]+wide/2+w.length+end)/2, w.length+end-bays[-1]-wide/2)]

    def post(s, z, width, h, tint, d=IN):
        """A pier with no hidden back, top or foot."""
        l, r = s-width/2, s+width/2
        m.quad(w.pt(l, z, d), w.pt(r, z, d), w.pt(r, z+h, d), w.pt(l, z+h, d), tint)
        m.quad(w.pt(l, z, 0), w.pt(l, z, d), w.pt(l, z+h, d), w.pt(l, z+h, 0), tint)
        m.quad(w.pt(r, z, d), w.pt(r, z, 0), w.pt(r, z+h, 0), w.pt(r, z+h, d), tint)

    # Ground floor: glazed shopfronts under a plain fascia
    for i, (s, width) in enumerate(piers):
        post(s, FOOT, width, 5.3, STONE)
    for i, s in enumerate(bays):
        g = max(ground(*w.xy(s-1.2)), ground(*w.xy(s+1.2)))
        if g < -.2:
            shop = (key, i) in {('sutter', 1), ('sutter', 5), ('south', 0)}
            w.panel(s, g+.35, wide, .9-g-.35, warm('c39a68') if shop else PANE, .04)
            if m.detail:
                for u in (-.42, .42):
                    w.box(s+u, g+.35, .07, .1, .9-g-.35, FRAME, .07)
                w.box(s, -.3, wide, .1, .08, FRAME, .07)
        elif g < 1:
            w.panel(s, g+.25, wide, .9-g-.25, PANE, .04)
    m.quad(w.pt(-start, .9, IN), w.pt(w.length+end, .9, IN), w.pt(w.length+end, BASE, IN),
           w.pt(-start, BASE, IN), STONE)
    m.quad(w.pt(-start, .9, 0), w.pt(w.length+end, .9, 0), w.pt(w.length+end, .9, IN),
           w.pt(-start, .9, IN), SHADE)

    # Floors two to six: brick piers edged with terra cotta, ornamented spandrels
    for i, (s, width) in enumerate(piers):
        post(s, BASE, width, BELT-BASE, BUFF)
    for s in bays:
        for u in (-1, 1):
            w.panel(s+u*(wide/2+.11), BASE+.4, .2, BELT-BASE-.4, TRIM, IN+.03)
    for i, s in enumerate(bays):
        for row in range(5):
            z = SILL+STEP*row
            pair(m, w, key, row, i, s, z, wide, HIGH, .03)
            if row < 4:
                w.panel(s, z+HIGH, wide, STEP-HIGH, CREAM, .09)
                if m.detail:
                    w.box(s, z+STEP-.12, wide, .22, .12, TRIM, .11)
                    for u in (-.93, -.31, .31, .93):
                        w.panel(s+u, z+HIGH+.3, .46, .5, SHADE, .12)
                        w.panel(s+u, z+HIGH+.42, .22, .26, TRIM, .15)

    # Floors seven and eight: two-storey arcade
    r, spring = 1.17, 23.3
    for i, (s, width) in enumerate(piers):
        post(s, BELT, width, spring-BELT, CREAM)
    for i, s in enumerate(bays):
        pair(m, w, key, 5, i, s, 19.6, 2.34, 1.6, .03)
        w.panel(s, 21.2, wide, .72, CREAM, .12)
        arched(m, w, key, 6, i, s, 21.92, 2.34, 2.55, .03)
        arcade(m, w, s, pitch, spring, r, 25.2, CREAM)
        if m.detail:
            w.box(s, 21.82, wide, .24, .12, TRIM, .12)
            for u in (-.8, 0, .8):
                w.panel(s+u, 21.36, .5, .34, SHADE, .15)
            w.box(s, spring+r-.12, .34, .2, .5, TRIM, IN+.08)
    for s, width in ((( -start+bays[0]-pitch/2)/2, bays[0]-pitch/2+start),
                     ((bays[-1]+pitch/2+w.length+end)/2, w.length+end-bays[-1]-pitch/2)):
        w.panel(s, spring, width, 25.2-spring, CREAM, IN)
    if m.detail:
        for s, width in piers:                # capitals under the frieze
            wd = min(width-.1, .72)
            w.box(s, 24.3, wd, .16, .7, TRIM, IN+.07)
            w.box(s, 24.95, wd+.12, .24, .14, TRIM, IN+.1)

    # The 1932 floor
    for s, width in piers:
        post(s, SHELF, width, 3.1, CREAM)
    for i, s in enumerate(bays):
        pair(m, w, key, 7, i, s, 27.9, wide, 1.95, .03)
        if m.detail:
            w.box(s, 27.78, wide+.2, .4, .13, TRIM, .18)
    m.quad(w.pt(-start, 29.9, IN), w.pt(w.length+end, 29.9, IN), w.pt(w.length+end, 31.1, IN),
           w.pt(-start, 31.1, IN), CREAM)
    m.quad(w.pt(-start, 29.9, 0), w.pt(w.length+end, 29.9, 0), w.pt(w.length+end, 29.9, IN),
           w.pt(-start, 29.9, IN), SHADE)


def belts(m):
    moulding(m, [(W, S), (E, S), (E, C0)], BASE, .4, .16, TRIM, .06)
    moulding(m, [(E, C1), (E, N)], BASE, .4, .16, TRIM, .06)
    for path in STREET:
        moulding(m, path, BELT, .5, .1, CREAM)
        moulding(m, path, BELT+.5, .2, .2, TRIM, .06)
        moulding(m, path, 25.2, .6, .08, CREAM)
        moulding(m, path, 25.8, .55, .22, SHADE)
        moulding(m, path, 26.35, .3, .82, TRIM, .06)
        moulding(m, path, 26.65, SHELF-26.65, .92, TRIM, .1)
        moulding(m, path, 31.1, .2, .12, TRIM, .08)
        moulding(m, path, 31.3, .25, .28, TRIM, .1)
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            count = round(w.length/(.62 if m.detail else 1.7))
            for i in range(count):            # modillions beneath the shelf
                s = w.length*(i+.5)/count
                if m.detail:
                    w.box(s, 25.95, .26, .56, .4, TRIM, .5)
                else:
                    w.panel(s, 25.95, .5, .4, TRIM, .5)
            if m.detail:
                count = round(w.length/1.72)
                for i in range(count):        # rosettes on the seventh-floor belt
                    w.panel(w.length*(i+.5)/count, BELT+.12, .34, .28, TRIM, .13)


def plain(m, key, a, b, bays, first, turn=None):
    """Simpler brick side walls. The street treatment returns over one bay."""
    w = m.wall(a, b)
    if turn is not None:
        s = RETURN/2 if turn == 0 else w.length-RETURN/2
        w.panel(s, BELT+.7, RETURN, 25.2-BELT-.7, CREAM, .03)
        w.panel(s, SHELF, RETURN, 31.1-SHELF, CREAM, .03)
        for z, top in ((BELT+.7, 25.2), (SHELF, 31.1)):    # close the panel's street edge
            p, q = (.03, 0) if turn == 0 else (0, .03)
            e = 0 if turn == 0 else w.length
            m.quad(w.pt(e, z, p), w.pt(e, z, q), w.pt(e, top, q), w.pt(e, top, p), CREAM)
    for i, s in enumerate(bays):
        for row in range(first, 5):
            z = SILL+STEP*row
            pair(m, w, key, row, i, s, z, 2.45, HIGH, .06, .42)
            if m.detail:
                w.box(s, z-.12, 2.7, .14, .12, TRIM, .07)
        pair(m, w, key, 5, i, s, 19.6, 2.2, 1.6, .06)
        arched(m, w, key, 6, i, s, 21.92, 2.2, 2.45, .06)
        pair(m, w, key, 7, i, s, 27.9, 2.4, 1.85, .06)
        if m.detail:
            w.box(s, 27.78, 2.6, .14, .12, TRIM, .07)
            w.box(s, 19.48, 2.4, .14, .12, TRIM, .07)
    return w


def court(m):
    w = m.wall((BACK, C0), (BACK, C1))
    for row in range(8):
        z = SILL+STEP*row if row < 5 else (19.6, 21.92, 27.9)[row-5]
        for bay, s in enumerate((1.4, 4.0)):
            tint = ROOM if (row, bay, 0) in LIT['end'] else PANE
            if row == 6:
                w.arch(s, z, 1.35, 2.3, tint, .05, 8 if m.detail else 4)
            else:
                w.panel(s, z, 1.35, 1.6 if row == 5 else 1.9, tint, .05)
    levels = [5.8+STEP*i for i in range(4)]+[19.2, 22.6, 27.4]
    for i, z in enumerate(levels):            # fire escape
        w.box(2.7, z, 3.5, .95, .1, IRON, .5)
        if m.detail:
            for h in (.5, 1.0):
                w.box(2.7, z+h, 3.5, .05, .05, IRON, .96)
            for s in (.97, 2.1, 3.3, 4.43):
                w.box(s, z+.1, .05, .05, .95, IRON, .96)
            if i:
                lo, side = levels[i-1], 1 if i % 2 else -1
                m.beam(w.pt(2.7-side*1.3, lo+.1, .7), w.pt(2.7+side*1.3, z, .7), .07, IRON, 4)
    front = m.wall((E, C0), (E, C1))
    for s in (1.0, 2.7, 4.4):
        front.panel(s, .75, 1.35, 1.35, PANE, .04)


def roof(m):
    grey, pale = 'aeb0ab', 'd8d6cd'
    m.box(-5.75, 6.95, ROOF, 4.7, 3.0, 2.5, BUFF, top='4c5257', bottom=False)    # stair house
    m.box(-10.9, 5.45, ROOF, 1.5, 1.4, 4.1, BUFF, top=pale, bottom=False)        # flue
    m.box(-10.4, 10.2, ROOF, 1.3, 1.2, 1.7, grey, bottom=False)
    # Raised plant deck beside the west wall
    m.box(-10.35, -7.4, 32.0, 2.6, 9.4, .22, STEEL)
    for y in (-11.4, -7.4, -3.4):
        m.box(-10.35, y, ROOF, 2.4, .3, .55, STEEL, top=False, bottom=False)
    for y, d in ((-10.6, 2.3), (-7.7, 2.5), (-4.5, 2.6)):
        m.box(-10.35, y, 32.22, 2.1, d, 2.1, pale, top=grey, bottom=False)
        if m.detail:
            m.column(-10.35, y, 34.32, .65, .1, FRAME, 10)
            m.box(-10.35, y, 32.7, 2.16, d-.5, 1.1, 'a3a7a3', top=False, bottom=False)
    m.box(-4.7, -7.0, ROOF, 2.0, 1.7, .6, '4c5257', bottom=False)
    for y in (-9.3, 9.3):
        m.box(8.7, y, ROOF, 1.8, 1.7, .75, pale, top=glass('8f9c9f'), bottom=False)
        m.column(.5, y, ROOF, .28, 1.0, STEEL, 8 if m.detail else 5)
    m.box(5.7, -9.3, ROOF, 1.8, 1.6, .5, pale, top=glass('7f9298'), bottom=False)
    # Kitchen duct on the rear wall, turning onto the roof, and two round stacks
    m.box(3.45, N+.42, 2.4, 1.05, .8, 33.2-2.4, STEEL)
    m.box(3.45, 14.4, 32.2, 1.05, 2.05, 1.0, STEEL)
    m.box(3.3, 13.0, ROOF, 1.3, 1.5, 2.1, grey, bottom=False)
    n = 10 if m.detail else 5
    m.column(-3.75, N+.38, 4.5, .27, 32.6-4.5, STEEL, n)
    m.column(-11.1, N+.38, 9.5, .22, 36.5-9.5, STEEL, n)
    if m.detail:
        for y in (-9.3, 9.3):
            m.column(.5, y, ROOF+1.0, .45, .14, STEEL, 10)
        for z in (8, 13, 18, 23, 28):
            m.box(3.45, N+.42, z, 1.13, .88, .08, 'a9adad', top=None)
        m.column(-3.75, N+.38, 32.6, .4, .12, STEEL, 10)
        m.column(-11.1, N+.38, 36.5, .33, .12, STEEL, 10)


def awnings(m):
    """Flat entrance canopy at the west end, sloped shop awnings near the corner."""
    w = m.wall((W, S), (E, S))
    w.box(2.2, .28, 4.3, 1.55, .2, IRON, .8, top='7c8182')
    c = m.wall((E, S), (E, C0))
    for wall, s, wide in ((w, 20.65, 3.1), (c, 3.05, 2.7)):
        lo, hi = [wall.pt(s+k*wide/2, -.55, .95) for k in (-1, 1)], [wall.pt(s+k*wide/2, .65, .05) for k in (-1, 1)]
        m.quad(*lo, hi[1], hi[0], '59615f')
        m.quad(lo[1], lo[0], hi[0], hi[1], '434a49')
        m.tri(lo[0], hi[0], wall.pt(s-wide/2, -.55, .05), '4d5553')
        m.tri(lo[1], wall.pt(s+wide/2, -.55, .05), hi[1], '4d5553')


def west(m):
    """Red party wall. Terra cotta quoins return from Sutter Street."""
    w = m.wall((W, N), (W, S))
    L = w.length
    z, i = BELT, 0
    if m.detail:
        while z < 31:
            wd = 1.25 if i % 2 else .8
            w.panel(L-wd/2, z, wd, .62, CREAM, .03)
            z, i = z+.62, i+1
    else:
        w.panel(L-.5, BELT, 1.0, 31.1-BELT, CREAM, .03)


def build(m):
    shell(m)
    belts(m)
    street(m, 'sutter', (W, S+IN), (E-IN, S+IN), 6, 1.5, end=IN)
    street(m, 'south', (E-IN, S+IN), (E-IN, C0), 3, 1.3, start=IN-.0001)
    street(m, 'north', (E-IN, C1), (E-IN, N), 3, 1.2)
    plain(m, 'rear', (E, N), (W, N), [3.1+3.4*i for i in range(6)], 1, 0)
    plain(m, 'court-n', (BACK, C1), (E, C1), [15.35-3.1-3.35*i for i in range(4)], 0, 1)
    plain(m, 'court-s', (E, C0), (BACK, C0), [3.1+3.35*i for i in range(4)], 0, 0)
    west(m)
    awnings(m)
    court(m)
    roof(m)
    m.light(-6, S-1.2, ground(-6, S)+2.4, 5, 'ffc78a')
    m.light(9, S-1.2, ground(9, S)+2.4, 5, 'ffc78a')
