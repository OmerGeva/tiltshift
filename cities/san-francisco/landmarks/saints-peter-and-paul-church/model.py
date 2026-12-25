"""Saints Peter and Paul Church. Local metres, +X north and +Y west. See source.json.

Heights are USGS lidar returns less the map ground at the anchor (23.3 m).
The front faces Filbert Street and Washington Square along -X.
"""
from math import cos, pi, sin, tau
from art import ashlar, circle, glass, metal, rectangle, window

PLACE = {'name': 'Saints Peter and Paul Church',
 'at': [-122.41030263, 37.80158548],
 'angle': 98.763,
 'group': 'attraction',
 'order': 35,
 'view': [-10, -4, 24, 18.35, 60, 24],
 'detail': 54,
 'replace': [[[24.45, -23.88], [24.36, 18.09], [14.3, 18.09], [14.3, 9.47], [-0.07, 9.47], [-0.07, 7.85],
              [-5.76, 7.89], [-5.35, 23.88], [-24.46, 23.8], [-24.39, 6.33], [-23.44, 6.33],
              [-23.49, -23.08]]]}

STONE = ashlar('d5c9b4')    # grey-buff lower walls
PIER = 'd9cdb6'
CREAM = 'f1e8d3'            # painted upper towers
SHADE = 'a99d8a'            # shadow under small arches
TRIM = 'e2d7c1'
SIDE = 'ddd2bd'
ROOF = 'c3bcae'
STUCCO = 'eadfc8'
DARK = glass('3a444d')
LEAD = glass('3b4a59')
GLOW = window('3a444d')
GOLD = metal('e0ac38')
TILE = 'a56a52'

BASE = -4
FRONT = -24.1
NAVE = -8.95                # centre line of the front
TOWERS = (-19.45, 1.4)
TX = -19.9


def arch(s, z0, spring, r, n):
    """Left jamb, arc and right jamb of an opening, from left to right."""
    return ([(s-r, z0)] + [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
            + [(s+r, z0)])


def reveal(m, w, path, front, back, tint):
    for a, b in zip(path, path[1:]):
        m.quad(w.pt(*a, front), w.pt(*a, back), w.pt(*b, back), w.pt(*b, front), tint)


def band(m, w, outer, inner, out, tint):
    for a, b, c, d in zip(outer, inner, inner[1:], outer[1:]):
        m.quad(w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), w.pt(*d, out), tint)


def rect(m, w, a, b, z, top, tint, out=0.):
    if b-a > .01:
        m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, top, out), w.pt(a, top, out), tint)


def pierced(m, w, a, b, z, top, path, tint, out=0., inside=False):
    """A wall around one arched opening. Its bottom is open to the sill."""
    pts = path[1:-1]
    faces = [((a, z), (pts[0][0], z), (pts[0][0], top), (a, top)),
             ((pts[-1][0], z), (b, z), (b, top), (pts[-1][0], top))]
    faces += [(p, q, (q[0], top), (p[0], top)) for p, q in zip(pts, pts[1:])]
    for f in faces:
        m.quad(*[w.pt(*p, out) for p in (f[::-1] if inside else f)], tint)


def disk(m, w, s, z, r, tint, out, n):
    ring = [w.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(ring[0], ring[i], ring[i+1], tint)


def hoop(m, w, s, z, r, inner, tint, out, n, a=0., b=tau):
    def at(q, i):
        t = a+(b-a)*i/n
        return w.pt(s+q*cos(t), z+q*sin(t), out)
    for i in range(n):
        m.quad(at(inner, i), at(r, i), at(r, i+1), at(inner, i+1), tint)


def rake(m, w, a, b, thick, depth, tint):
    """A sloping coping between two points on its upper edge."""
    lo_a, lo_b = (a[0], a[1]-thick), (b[0], b[1]-thick)
    m.quad(w.pt(*lo_a, depth), w.pt(*lo_b, depth), w.pt(*b, depth), w.pt(*a, depth), tint)
    m.quad(w.pt(*a, depth), w.pt(*b, depth), w.pt(*b, -.6), w.pt(*a, -.6), tint)
    m.quad(w.pt(*lo_a, 0), w.pt(*lo_b, 0), w.pt(*lo_b, depth), w.pt(*lo_a, depth), SHADE)


def gable(m, w, s, half, eave, apex, wall, count, thick=.34):
    """A front gable with a raking coping and a stepped row of small arches."""
    m.tri(w.pt(s-half, eave), w.pt(s+half, eave), w.pt(s, apex), wall)
    m.tri(w.pt(s+half, eave, -.6), w.pt(s-half, eave, -.6), w.pt(s, apex, -.6), wall)
    rake(m, w, (s-half, eave), (s, apex), thick, .3, TRIM)
    rake(m, w, (s, apex), (s+half, eave), thick, .3, TRIM)
    if m.detail:
        for side in (-1, 1):
            for i in range(count):
                t = (i+.5)/count
                corbel(m, w, s+side*half*t, apex-(apex-eave)*t-thick-1.02, half/count*.56, .72)


def corbel(m, w, s, z, width, h, out=.05):
    p = [(s-width/2, z), (s+width/2, z), (s+width/2, z+h*.72), (s, z+h), (s-width/2, z+h*.72)]
    p = [w.pt(*q, out) for q in p]
    for i in (1, 2, 3):
        m.tri(p[0], p[i], p[i+1], SHADE)


def cross(m, x, y, z, h, span, t):
    """Arms run east to west, parallel to the front."""
    m.box(x, y, z, t, t, h, GOLD, bottom=False)
    m.box(x, y, z+h*.62, t*.9, span, t, GOLD)


def pinnacle(m, x, y, z, eave, tip, w):
    """A small open aedicule with a steep eight-sided cap."""
    if m.detail:
        m.box(x, y, z, w, w, .9, CREAM, bottom=False)
        for a in (-1, 1):
            for b in (-1, 1):
                m.box(x+a*w*.36, y+b*w*.36, z+.9, w*.22, w*.22, eave-z-1.3, CREAM, top=False, bottom=False)
        m.box(x, y, z+.9, w*.3, w*.3, eave-z-1.3, SHADE, top=False, bottom=False)
    else:
        m.box(x, y, z, w, w, eave-z-.4, CREAM, top=False, bottom=False)
    m.box(x, y, eave-.4, w*1.16, w*1.16, .4, CREAM)
    m.column(x, y, eave, w*.52, tip-eave, CREAM, 8 if m.detail else 4, 0, phase=pi/8 if m.detail else pi/4)
    if m.detail:
        m.box(x, y, tip-.35, .16, .16, .75, SHADE, bottom=False)


def clock(m, w, s, z, r):
    ink = '2f3338'
    hoop(m, w, s, z, r, r*.86, ink, .16, 20)
    hoop(m, w, s, z, r*.6, r*.53, ink, .16, 12)
    def bar(t, a, b, q):
        c, d = sin(t), cos(t)
        m.quad(*[w.pt(s+c*l+d*k, z+d*l-c*k, .2) for l, k in ((a, -q), (b, -q), (b, q), (a, q))][::-1], ink)
    for i in range(12):
        bar(tau*i/12, r*.6, r*.88, r*.055)
    bar(tau*.84, -r*.1, r*.48, r*.05)
    bar(tau*.15, -r*.1, r*.76, r*.035)


def tower(m, cy, outer):
    """outer is +1 for the west tower with its clocks, -1 for the east."""
    near = m.detail
    # Lower shaft, with the front face left to facade().
    h = 4.45
    shaft = m.walls(rectangle(TX+.1, cy, 8.6, 2*h))
    for i, w in enumerate(shaft):
        if i != 3:
            rect(m, w, 0, w.length, BASE, 23.9, STONE)
    side = shaft[2 if outer > 0 else 0]
    for s in (.8, side.length-.8):
        side.box(s, BASE, 1.6, .5, 27.2, PIER, .1, False)
    gable(m, side, side.length/2, 2.8, 23.9, 26.8, STONE, 4)
    if near:
        for s in (-1.35, 0, 1.35):
            side.panel(side.length/2+s, 18.2, .8, 2.3, DARK)
        for i in range(5):
            side.arch(side.length/2+(i-2)*1.02, 12.9, .5, 1.9, LEAD, n=4)
    # Cornice and the deep parapet tier.
    m.box(TX, cy, 23.4, 9.2, 9.2, .65, TRIM)
    m.box(TX, cy, 24.05, 8.1, 8.1, 2.25, CREAM, bottom=False)
    m.box(TX, cy, 26.3, 8.0, 8.0, .12, ROOF, bottom=False)
    # Belfry. All four arches are open to the sky.
    r = 3.3
    z, top = 26.4, 35.3
    faces = m.walls(rectangle(TX, cy, 2*r, 2*r))
    for i, w in enumerate(faces):
        path = arch(r, z, 31.7, 1.45, 8 if near else 4)
        pierced(m, w, 0, 2*r, z, top, path, CREAM)
        if near:
            pierced(m, w, .5, 2*r-.5, z, top, path, SHADE, -.55, True)
            reveal(m, w, path, 0, -.55, CREAM)
            wide = arch(r, z, 31.7, 1.9, 8)
            band(m, w, wide, path, .12, TRIM)
            reveal(m, w, wide[::-1], .12, 0, TRIM)
            for s in (-.5, .5):
                w.box(r+s, z, .17, .17, 5.0, CREAM, -.3, False)
            for s, q in ((-.92, 31.75), (0, 32.35), (.92, 31.75)):
                hoop(m, w, r+s, q, .5, .27, CREAM, -.28, 8)
            rect(m, w, r-1.45, r+1.45, z, z+.95, CREAM, -.12)
        # Cross gables above each face.
        gable(m, w, r, 2.05, top, 37.15, CREAM, 3, .24)
        m.quad(w.pt(r-2.05, top, -.6), w.pt(r, 37.15, -.6), w.pt(r, 37.15, -r), w.pt(r-2.05, top, -r), CREAM)
        m.quad(w.pt(r, 37.15, -.6), w.pt(r+2.05, top, -.6), w.pt(r+2.05, top, -r), w.pt(r, 37.15, -r), CREAM)
        if near and outer > 0 and i in (2, 3):
            clock(m, w, r, 34.55, 1.12)
        elif near:
            for s in (-1.2, -.6, 0, .6, 1.2):
                corbel(m, w, r+s, 33.95-.2*abs(s), .36, 1.05)
    m.box(TX, cy, top-.02, 2*r+.3, 2*r+.3, .2, TRIM)
    for a in (-1, 1):
        for b in (-1, 1):
            pinnacle(m, TX+a*3.75, cy+b*3.75, 26.3, 29.5, 33.3, 1.35)
            pinnacle(m, TX+a*2.65, cy+b*2.65, 35.3, 39.3, 42.9, 1.25)
    # Octagonal drum, corbelled gallery, open lantern and spire.
    turn = pi/8
    def stage(z, r, h, tint=CREAM, upper=None, cap=None):
        m.column(TX, cy, z, r, h, tint, 8, upper, cap, turn)
    stage(35.3, 2.15, 4.2, cap=False)
    stage(39.5, 2.15, .8, SHADE, 2.5, False)
    stage(40.3, 2.55, .35)
    stage(40.65, 2.3, 1.0)
    if near:
        for x, y in circle(TX, cy, 2.42, 16, turn):
            m.box(x, y, 39.45, .2, .2, .9, CREAM, top=False, bottom=False)
        for x, y in circle(TX, cy, 1.68, 8, turn):
            m.column(x, y, 41.65, .25, 4.3, CREAM, 5, cap=False)
        for w in m.walls(circle(TX, cy, 1.85, 8, turn)):
            q = w.length/2
            path = arch(q, 41.65, 45.3, .5, 4)
            pierced(m, w, .02, w.length-.02, 45.2, 46.3, path, CREAM)
    else:
        stage(41.65, 1.75, 4.4, SHADE, cap=False)
    stage(46.05, 1.9, .5, TRIM, 2.2)
    stage(46.55, 2.2, .65)
    if near:
        for x, y in circle(TX, cy, 1.85, 8, turn):
            m.column(x, y, 47.2, .27, 1.35, CREAM, 5, .1)
    stage(47.2, 1.62, 5.3, upper=.82, cap=False)
    stage(52.5, .95, .2)
    stage(52.7, .8, 3.3, upper=.22)
    if near:
        m.column(TX, cy, 55.9, .38, .35, GOLD, 8)
    cross(m, TX, cy, 56.1, 3.4, 2.2, .36)


def arcade(m, w, s, count, pitch):
    """A row of small round windows between colonnettes."""
    half = count*pitch/2
    w.box(s, 12.2, 2*half, .35, .5, TRIM, .12)
    w.box(s, 15.35, 2*half, .3, .25, TRIM, .1)
    if not m.detail:
        rect(m, w, s-half+.1, s+half-.1, 12.8, 15.2, SHADE, .05)
        return
    for i in range(int(2*half/.5)):
        w.panel(s-half+.25+i*.5, 11.85, .25, .33, SHADE)
    for i in range(count):
        x = s+(i+.5-count/2)*pitch
        w.arch(x, 12.8, pitch*.78, 2.4, SHADE, .04, 6)
        # A few occupied panes. The rest remain dark after sunset.
        w.arch(x, 13.0, pitch*.4, 1.75, GLOW if (i*5+count) % 7 == 3 else LEAD, .08, 4)
    for i in range(count+1):
        w.box(s+(i-count/2)*pitch, 12.75, .16, .18, 1.75, PIER, .14, False)


def rose(m, w, s, z):
    n = 24 if m.detail else 12
    hoop(m, w, s, z, 2.75, 2.2, TRIM, .2, n)
    disk(m, w, s, z, 2.25, GLOW, .08, n)
    if not m.detail:
        return
    hoop(m, w, s, z, .46, .24, CREAM, .17, 12)
    for i in range(12):
        t = tau*i/12
        c, d = cos(t), sin(t)
        m.quad(*[w.pt(s+c*l-d*k, z+d*l+c*k, .15) for l, k in ((.42, -.045), (1.72, -.045), (1.72, .045), (.42, .045))], CREAM)
        t += tau/24
        hoop(m, w, s+1.72*cos(t), z+1.72*sin(t), .47, .37, CREAM, .16, 5, t-pi/2, t+pi/2)


def portal(m, w, s):
    """Four receding orders around the central doors."""
    near = m.detail
    n = 12 if near else 6
    floor, spring = 2.3, 7.7
    radii = (3.9, 3.35, 2.8, 2.25) if near else (3.9, 2.25)
    paths = [arch(s, floor, spring, r, n) for r in radii]
    pierced(m, w, 0, w.length, floor, 24, paths[0], STONE)
    rect(m, w, 0, w.length, BASE, floor, STONE)
    step = 1.5/len(radii)
    if near:
        lip = arch(s, floor, spring, 4.35, n)
        band(m, w, lip, paths[0], .16, TRIM)
        reveal(m, w, lip[::-1], .16, 0, TRIM)
    for k, path in enumerate(paths):
        reveal(m, w, path, .16 if near and not k else -k*step, -(k+1)*step, SHADE if k % 2 else TRIM)
        if k+1 < len(paths):
            band(m, w, path, paths[k+1], -(k+1)*step, PIER)
            if near:
                for q in (-1, 1):
                    r = (radii[k]+radii[k+1])/2
                    m.column(*w.xy(s+q*r, -(k+1)*step+.17), floor, .19, 5.2, TRIM, 6, cap=False)
                    w.box(s+q*r, 7.45, .52, .45, .35, TRIM, -(k+1)*step+.17)
    back = -1.5
    disk_path = paths[-1][1:-1]
    for a, b in zip(disk_path[1:], disk_path[2:]):
        m.tri(w.pt(*disk_path[0], back), w.pt(*b, back), w.pt(*a, back), TRIM)
    rect(m, w, s-2.25, s+2.25, floor, spring, PIER, back)
    rect(m, w, s-1.55, s+1.55, floor, 6.9, glass('4b3a30'), back+.06)
    m.quad(w.pt(s-3.9, floor, 0), w.pt(s+3.9, floor, 0), w.pt(s+3.9, floor, back), w.pt(s-3.9, floor, back), 'c9c4ba')
    if near:
        w.box(s, 7.05, 4.4, .2, .5, TRIM, back+.12)
        for i in range(7):
            t = pi*(i+.5)/7
            disk(m, w, s+1.62*cos(t), 7.9+1.62*sin(t), .2, LEAD, back+.05, 6)
        rect(m, w, s-.05, s+.05, floor, 6.9, SHADE, back+.1)
    for i in range(6 if near else 2):
        h = 1.9 if not near else 2.3-.25*(i+1)
        if near or not i:
            w.box(s, BASE, 6.2, .32*(i+1), h-BASE, 'c9c4ba', .16*(i+1))


def facade(m):
    near = m.detail
    # A front wall runs from west on the left to east on the right.
    def span(west, east, x=FRONT):
        return m.wall((x, west), (x, east))
    middle = span(-3.05, -15.0)
    s = middle.length/2
    portal(m, middle, s)
    arcade(m, middle, s, 12, .84)
    rose(m, middle, s, 19.2)
    gable(m, middle, s, middle.length/2, 24, 29.6, STONE, 11, .42)
    cross(m, FRONT+.3, NAVE, 29.5, 3.7, 2.5, .42)
    if near:
        for q in (-4.95, 4.95):
            middle.arch(s+q, 3.5, .62, 3.0, LEAD, n=6)
            middle.box(s+q, 3.2, 1.0, .3, .25, TRIM, .1)
    # The narrow masonry brace visible behind the gable.
    m.prism([(-23.5, NAVE-.5), (-16.2, NAVE-.5), (-16.2, NAVE+.5), (-23.5, NAVE+.5)], 23.8, 24.1, SIDE, cap=False)
    for a, b in ((-.5, 1), (.5, -1)):
        tri = [(-23.5, NAVE+a, 24.1), (-16.2, NAVE+a, 24.1), (-23.5, NAVE+a, 28.5)]
        m.tri(*(tri if b > 0 else tri[::-1]), SIDE)
    m.quad((-23.5, NAVE-.5, 28.5), (-16.2, NAVE-.5, 24.1), (-16.2, NAVE+.5, 24.1), (-23.5, NAVE+.5, 28.5), ROOF)
    for cy in TOWERS:
        w = span(cy+4.45, cy-4.45)
        s = w.length/2
        rect(m, w, 0, w.length, BASE, 24, STONE)
        gable(m, w, s, 2.85, 23.9, 26.85, STONE, 5)
        arcade(m, w, s, 5, 1.0)
        for q in (-3.6, 3.6):
            w.box(s+q, BASE, 1.65, .55, 27.4, PIER, .12, False)
            w.box(s+q, 23.35, 1.85, .7, .75, TRIM, .15)
            if near:
                for i in (-1, 0, 1):
                    corbel(m, w, s+q+i*.52, 22.25, .32, .8, .42)
                # Plain brackets, without the carved figures they support.
                w.box(s+q, 6.9, 1.1, .8, 1.1, TRIM, .55)
        # Plain medallion, side door and its gabled hood.
        hoop(m, w, s, 10.0, 1.75, 1.25, TRIM, .12, 20 if near else 10)
        if near:
            hoop(m, w, s, 10.0, .95, .8, TRIM, .1, 14)
            for q, z in ((-2.15, 18.4), (2.15, 18.4), (2.15, 21.1)):
                w.panel(s+q, z, .4, 1.0, DARK)
            for q in (-2.2, 2.2):
                w.panel(s+q, 8.2, .42, 1.5, LEAD)
            for q in (-1, 1):
                w.box(s+q*1.5, BASE, .5, .5, 9.1, TRIM, .2)
            rake(m, w, (s-1.95, 5.1), (s, 6.95), .32, .45, TRIM)
            rake(m, w, (s, 6.95), (s+1.95, 5.1), .32, .45, TRIM)
            w.arch(s, 3.7, 2.2, 1.5, SHADE, .1, 8)
        rect(m, w, s-1.05, s+1.05, .2 if cy > 0 else 1.4, 3.7, glass('8b7a63'), .1)
    # String course and the blank inscription band.
    for a, b in ((5.85, -3.05), (-15., -23.9)):
        span(a, b).box((a-b)/2, 7.35, a-b, .3, .55, TRIM, .1)
    for a, b in ((-3.05, -4.6), (-13.3, -15.)):
        span(a, b).box((a-b)/2, 7.35, a-b, .3, .55, TRIM, .1)


def parapet(m, ring, top, roof, wall, t=.35):
    """An axis-aligned roof edge. The roof sits below its coping."""
    n = len(ring)
    inner = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, d) = ring[i-1], ring[(i+1) % n]
        # Left normals of the two edges meeting here.
        nx = -((y-b) or (d-y))
        ny = (x-a) or (c-x)
        inner.append((x+(t if nx > 0 else -t), y+(t if ny > 0 else -t)))
    m.sides(ring, BASE, ring, top, wall)
    m.cap(ring, top, TRIM, [inner])
    m.sides(inner[::-1], roof, inner[::-1], top, wall)
    m.cap(inner, roof, ROOF)


def body(m):
    near = m.detail
    ring = [(-22.2, -23.6), (0, -23.6), (0, -24.35), (24.3, -24.35), (24.3, 7.4), (0, 7.4), (0, 5.75), (-22.2, 5.75)]
    parapet(m, ring, 23, 22, SIDE)
    # The raised centre roof, a shallow ridge inside a low curb.
    m.prism([(-22.2, -15.5), (14.3, -15.5), (14.3, -2.2), (-22.2, -2.2)], 22, 24.25, SIDE, cap=ROOF)
    for side in (-15.2, -2.5):
        m.box(-3.95, side, 24.25, 36.5, .55, .2, TRIM, bottom=False)
    # Two low planes meet at the measured centre ridge.
    for y, flip in ((-14.9, 1), (-2.8, -1)):
        q = [(-15.5, y, 24.27), (14.1, y, 24.27), (14.1, NAVE, 24.55), (-15.5, NAVE, 24.55)]
        m.quad(*(q if flip > 0 else q[::-1]), ROOF)
    m.box(14.1, NAVE, 24.2, .5, 13.2, .35, TRIM, bottom=False)
    m.box(21.1, -2.15, 22, 6.3, 5.6, 5.2, SIDE, bottom=False, top=ROOF)
    m.box(16.3, -8.7, 22, 2, 1.8, 1.35, TRIM, top=DARK, bottom=False)
    if near:
        m.box(20.5, -14.4, 22, 1.1, 1.1, 1.05, metal('9da09c'), bottom=False)
        m.box(21.1, -2.15, 27.2, 6.5, 5.8, .22, TRIM)
        for w, first, last, count in ((m.wall((-15, -23.6), (0, -23.6)), 1, 14, 3),
                                      (m.wall((0, -24.35), (24.3, -24.35)), 1, 23, 5),
                                      (m.wall((24.3, 7.4), (0, 7.4)), 11, 23.5, 3),
                                      (m.wall((0, 5.75), (-15, 5.75)), 1, 14, 3)):
            for i in range(count):
                s = first+(last-first)*(i+.5)/count
                w.arch(s, 14.2, 1.7, 4.4, TRIM, .05, 6)
                w.arch(s, 14.5, 1.2, 3.8, GLOW if i == 1 else LEAD, .09, 6)
            for i in range(count+1):
                w.box(first+(last-first)*i/count, BASE, .6, .3, 26, SIDE, .1, False)
        rear = m.wall((24.3, -24.35), (24.3, 7.4))
        for i in range(6):
            for z in (9, 14.5):
                rear.panel(4+i*4.7, z, 1.1, 2.2, GLOW if (i*3+int(z)) % 7 == 2 else DARK)


def rectory(m):
    near = m.detail
    x0, x1, y0, y1 = -24.4, -5.9, 9.4, 23.75
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    walls = m.walls(ring)
    m.sides(ring, BASE, ring, 12.3, STUCCO)
    # A Mission-tile hip roof with broad eaves.
    lip = [(x0-.75, y0-.5), (x1+.5, y0-.5), (x1+.5, y1+.5), (x0-.75, y1+.5)]
    top = [(-18.6, 16.1), (-12.3, 16.1), (-12.3, 17.1), (-18.6, 17.1)]
    m.prism(lip, 12.2, 12.5, TRIM, cap=False, bottom=True)
    m.prism(lip, 12.5, 14.9, TILE, roof=top)
    m.box(-21.3, 19.6, 12.6, 1, 1.5, 3.7, STUCCO, bottom=False)
    # The link beside the west tower, then a low side passage.
    m.box(-22.6, 7.3, BASE, 3.6, 3.1, 16.8, STUCCO, top=ROOF, bottom=False)
    m.box(-22.6, 9.12, BASE, 3.6, .56, 16.1, STUCCO, top=False, bottom=False)
    m.box(-10.35, 7.4, BASE, 20.7, 3.2, 11.3, STUCCO, top=ROOF, bottom=False)
    m.box(6.85, 8.35, BASE, 13.7, 1.9, 11.3, STUCCO, top=ROOF, bottom=False)
    # Three storeys. Openings vary by floor and only some rooms are occupied.
    for k, (w, count) in enumerate(zip(walls, (0, 5, 6, 5))):
        if k == 0:
            continue
        for floor, z in enumerate((1.6, 5.4, 9.1)):
            for i in range(count):
                s = w.length*(i+.5)/count
                on = (i*3+floor*5+k*2) % 8 == 1
                if near or on:
                    tint = GLOW if on else DARK
                    if near and k == 3 and floor == 0:
                        w.arch(s, z, 1.35, 2.5, tint, .06, 6)
                    else:
                        w.panel(s, z, 1.15, 1.9, tint, .06)
        if near:
            w.box(w.length/2, 4.6, w.length, .25, .22, TRIM, .08)
            if k == 3:
                w.row(20, 11.2, .55, .36, SHADE, .3)
    # Rear wing beyond the courtyard.
    wing = [(14.2, 7.35), (24.2, 7.35), (24.2, 18.1), (14.2, 18.1)]
    parapet(m, wing, 14.1, 13.2, STUCCO)
    m.box(21.1, 9.1, 13.2, 6, 3.4, 4.7, STUCCO, top=ROOF, bottom=False)
    for k, w in enumerate(m.walls(wing)):
        if k == 0:
            continue
        count = 4
        for floor, z in enumerate((2.0, 5.8, 9.6)):
            for i in range(count):
                on = (i*5+floor*3+k) % 7 == 2
                if near or on:
                    w.panel(w.length*(i+.5)/count, z, 1.5, 1.9, GLOW if on else DARK, .06)


def build(m):
    body(m)
    facade(m)
    for cy, outer in zip(TOWERS, (-1, 1)):
        tower(m, cy, outer)
    rectory(m)
