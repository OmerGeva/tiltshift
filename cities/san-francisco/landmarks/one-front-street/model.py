"""One Front Street. Local measurements in metres. See source.json.

A chamfered main block with four rounded bays stepping back to the east.
Each bay ends in a planted terrace, one storey lower than the last.
"""
from math import atan2, cos, hypot, pi, sin

from art import clear_glass, edges, glass, leaf, metal, rectangle, warm, window

PLACE = {'name': 'One Front Street',
 'at': [-122.39892739, 37.79176862],
 'angle': 9.387,
 'group': 'building',
 'order': 63,
 'view': [6, 0, 88.0, 17.45, 43, 280],
 'detail': 54,
 'replace': [[[17.39, -11.96], [22.45, -11.79], [23.62, -10.46], [23.58, -7.44], [28.76, -7.44],
              [29.5, -6.73], [29.78, 27.74], [-12.16, 27.74], [-11.82, -0.13], [-29.03, 0.04],
              [-29.78, -27.74], [-26.04, -24.5], [-25.92, -18.02], [-12.21, -8.59], [-10.31, -11.26],
              [-12.59, -14.61], [-12.12, -17.68], [-8.46, -20.38], [-4.56, -19.32], [-0.76, -24.64],
              [4.26, -24.59], [5.02, -20.47], [10.33, -20.47], [11.27, -19.35], [11.28, -16.05],
              [17.0, -15.82]]]}

# Survey: east side, south side and deck of the main block, then the four bays.
BAYS = [(5.0, -25.5, 164.35), (11.2, -21.2, 151.6), (17.4, -17.25, 147.35),
        (23.6, -12.6, 143.1), (29.5, -8.2, 138.85)]
WEST, NORTH, STRIP = -12.75, 27.2, 25.1
FLOOR, BASE, CROWN = 4.25, 7.1, 165.3
SILL, HEAD = .85, 1.0            # White metal above and below each floor line
RADIUS, SCREEN = 1.8, 2.9

WHITE, NAVY = 'e6e9e8', glass('3a5063')
SOLID, DECK = 'd9dddb', 'b9b5aa'


def corner(bay, n):
    """South face of a bay and its rounded south-east corner."""
    x, y, _ = BAYS[bay]
    return [(x-RADIUS+RADIUS*sin(pi/2*i/n), y+RADIUS-RADIUS*cos(pi/2*i/n))
            for i in range(n+1)]


def front(last, n):
    """Glazed outline, west face round to the solid strip on the east face."""
    path = [(WEST, NORTH), (WEST, -9.7), (-.9, -25.5)]
    for bay in range(last+1):
        if bay:
            path.append((BAYS[bay-1][0], BAYS[bay][1]))
        path += corner(bay, n)
    return path + [(BAYS[last][0], STRIP)]


def build(m):
    n = 4 if m.detail else 2
    # From afar each band is under a pixel. Closer tones blend without sparkle.
    band = WHITE if m.detail else 'bfc7cb'
    pane = NAVY if m.detail else glass('75858f')

    def strip(path, lo, hi, paint, out=0.):
        for (x, y), (u, v) in zip(path, path[1:]):
            k = out/hypot(u-x, v-y)
            a, b = (v-y)*k, (x-u)*k
            m.quad((x+a, y+b, lo), (u+a, v+b, lo), (u+a, v+b, hi), (x+a, y+b, hi), paint)

    def tier(z):
        return max(i for i, bay in enumerate(BAYS) if bay[2] > z+.1)

    def rooms(path, floor, lo, hi):
        """A few occupied rooms. Identical at both scales."""
        for e, (a, b) in enumerate(zip(path, path[1:])):
            length = hypot(b[0]-a[0], b[1]-a[1])
            if length < 2.2:
                continue
            count = max(1, round(length/3.05))
            for i in range(count):
                # Stable whichever tier the wall belongs to.
                key = round(10*(a[0]+(b[0]-a[0])*(i+.5)/count))*73
                key += round(10*(a[1]+(b[1]-a[1])*(i+.5)/count))*151
                h = abs(sin(key*.0137+floor*78.233)*43758.5453) % 1
                if h > .15:
                    continue
                s, t = (i+.04)/count, (i+.96)/count
                at = lambda q: (a[0]+(b[0]-a[0])*q, a[1]+(b[1]-a[1])*q)
                tint = (window if h < .085 else warm)('3a5063') if m.detail else warm('75858f')
                strip([at(s), at(t)], lo+.12, hi-.1,
                      tint, .1)

    # Flush curtain wall. Every visible strip has one owner.
    whole = front(4, n)
    straight = front(4, 1)
    if m.detail:
        strip(whole, -3, .5, SOLID)
    strip(whole, .5 if m.detail else -3, BASE-HEAD, glass('46606d'))
    for a, b in zip(straight, straight[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        if length > 3:                      # Lit shopfronts between dark ones
            q = lambda s: (a[0]+(b[0]-a[0])*s, a[1]+(b[1]-a[1])*s)
            strip([q(.14), q(.52)], .8, 4.7, window('46606d'), .1)
    for f in range(37):
        z = BASE + f*FLOOR
        k = tier(z)
        path = front(k, n)
        below = z-HEAD
        if f and tier(z-FLOOR) != k:
            strip(front(k+1, n), below, z, band)
            below = z
        if f == 36:                         # Tall metal crown, no windows
            strip(path, below, CROWN, WHITE)
            break
        strip(path, below, z+SILL, band)
        strip(path, z+SILL, z+FLOOR-HEAD, pane)
        rooms(path, f, z+SILL, z+FLOOR-HEAD)

    # Solid party wall and its return onto Front Street.
    for k, (x, _, deck) in enumerate(BAYS):
        inner = BAYS[k-1][0] if k else WEST
        top = deck+SCREEN if k else CROWN
        low = BAYS[k+1][2] if k < 4 else -3
        strip([(x, STRIP), (x, NORTH)], low, top, SOLID)
        strip([(x, NORTH), (inner, NORTH)], -3, top, SOLID)
        if k:
            strip([(inner, NORTH-.25), (x-.25, NORTH-.25), (x-.25, STRIP)], deck, top, SOLID)
            m.quad((inner, NORTH-.25, top), (x, NORTH-.25, top), (x, NORTH, top),
                   (inner, NORTH, top), SOLID)

    terraces(m, n, strip)
    crown(m, n)
    pavilion(m)

    if m.detail:
        # Faint panel joints on the windowless party wall.
        for f in range(17, 37):
            z = BASE+f*FLOOR
            m.wire((WEST, NORTH+.05, z), (BAYS[tier(z-.2)][0], NORTH+.05, z), .04, 'b9bfbe')
        # Narrow steel mullions run unbroken from pavement to parapet.
        steel = metal('78858d')
        for k in range(5):
            path = front(k, 1)
            low = BASE-HEAD if k == 4 else BAYS[k+1][2]
            for a, b in zip(path, path[1:]):
                length = hypot(b[0]-a[0], b[1]-a[1])
                u, v = (b[0]-a[0])/length, (b[1]-a[1])/length
                if abs(abs(u)-abs(v)) < .01:
                    continue                # Curved glass has no centre mullion
                count = max(1, round(length/1.52))
                for i in range(count+1):
                    s = length*i/count
                    p = (a[0]+u*s+v*.06, a[1]+v*s-u*.06)
                    m.wire((*p, low), (*p, BAYS[k][2]), .045, steel)


def terraces(m, n, strip):
    rail = metal('c5d0d3')
    for k in range(1, 5):
        x, y, z = BAYS[k]
        inner = BAYS[k-1][0]
        rim = [(inner, y)] + corner(k, n) + [(x, STRIP)]
        m.cap(rim + [(x, NORTH), (inner, NORTH)], z, DECK)
        strip(rim, z, z+.45, WHITE)
        strip(rim, z+.45, z+SCREEN, clear_glass('b9dce4'))
        if m.detail:
            for a, b in zip(rim, rim[1:]):
                m.beam((*a, z+SCREEN), (*b, z+SCREEN), .11, rail, 4)
        else:
            strip(rim, z+SCREEN, z+SCREEN+.2, rail)
        # Long raised bed, set outside a clear walk along the windows.
        mid, start, end = x-2.35, y+3.2, 21.6
        m.box(mid, (start+end)/2, z, 2.9, end-start, .75, 'c9c6bc', bottom=False)
        green = leaf(('6f9958', '7ea562', '658f55', '789f5c')[k-1])
        if m.detail:
            count = round((end-start)/2.2)
            for i in range(count):
                s = sin(i*5.7+k*2.1)
                m.ellipsoid(mid+.35*s, start+(end-start)*(i+.5)/count, z+.55,
                            1.35+.15*s, 1.6, 2.5+.7*s, green, n=7, rows=4, angle=s)
        else:
            m.prism(rectangle(mid, (start+end)/2, 2.5, end-start-.6), z+.75, z+2.7, green,
                    roof=rectangle(mid, (start+end)/2, 1.5, end-start-1.8))


def crown(m, n):
    x, y, z = BAYS[0]
    outer = front(0, n)[1:-1] + [(x, NORTH), (WEST, NORTH)]
    t = .45
    inner = ([(WEST+t, -9.55), (-.67, -25.5+t)] + [(a-t*sin(pi/2*i/n), b+t*cos(pi/2*i/n))
             for i, (a, b) in enumerate(corner(0, n))] +
             [(x-t, NORTH-t), (WEST+t, NORTH-t)])
    m.cap(outer, CROWN, WHITE, [inner])
    for a, b in edges(inner):
        m.quad((*b, z), (*a, z), (*a, CROWN), (*b, CROWN), SOLID)
    # Two plant wells and the taller overrun, as in the survey.
    wells = [(-8, 9.5, 6, 7, 162.6), (-7.5, -7.5, 5, 7, 160.7)]
    m.cap(inner, z, DECK, [rectangle(a, b, w, d)[::-1] for a, b, w, d, _ in wells])
    for a, b, w, d, low in wells:
        for p, q in edges(rectangle(a, b, w, d)):
            m.quad((*q, low), (*p, low), (*p, z), (*q, z), SOLID)
        m.cap(rectangle(a, b, w, d), low, '8f9694')
    m.box(-2.4, 18, z, 4.8, 6, 2.3, 'c8c5bb', bottom=False)
    steel, dark = metal('a9aca5'), '4b5960'
    m.box(-8, 9.5, 162.6, 4.4, 5.8, 1.7, steel, bottom=False)
    m.box(-7.5, -7.5, 160.7, 3.8, 5.6, 2.7, steel, bottom=False)
    if m.detail:
        for s in (-1.4, 1.4):
            m.column(-8, 9.5+s, 164.3, 1.2, .45, metal('c0bdb1'), 12, cap=dark)
            m.box(-7.5, -7.5+s, 163.4, 3, 2.1, .12, dark, bottom=False)
        m.box(1.6, 8, z, 2.2, 3.4, 1.0, 'cfccc2', bottom=False)
        m.box(1.4, -12, z, 2.6, 2.0, .9, 'cfccc2', bottom=False)


def pavilion(m):
    """Low glazed wing on the plaza and the half-round entrance canopy."""
    wing = [(-29.6, -27.6), (-26.04, -24.5), (-25.92, -18.02), (WEST, -9.0), (WEST, 0), (-29.4, 0)]
    m.sides(wing, -3, wing, 9.4, glass('55707d'))
    m.prism(wing, 9.4, 10.1, WHITE, cap='c3cbcb')
    rear = [(-29.5, -11.6), (-18, -3.5), (WEST, -3.5), (WEST, 0), (-29.4, 0)]
    m.prism(rear, 10.1, 13.6, glass('6a838e'), cap='c3cbcb')
    # The canopy grows from the middle of the chamfered face.
    a = atan2(-11.85, -15.8)
    c = (-7.65, -16.5)
    half = [(c[0]+5.4*cos(a-pi/2+pi*i/12), c[1]+5.4*sin(a-pi/2+pi*i/12)) for i in range(13)]
    m.prism(half, 6.1, 6.6, 'ded8c9', bottom=True)
    if m.detail:
        for s in (-.55, .55):
            m.column(c[0]+4.5*cos(a+s), c[1]+4.5*sin(a+s), 0, .2, 6.1, metal('b9bfbf'), 8, cap=False)
        for p, q in list(edges(wing))[:3]:
            count = round(hypot(q[0]-p[0], q[1]-p[1])/2.4)
            for i in range(count+1):
                v = [s+(e-s)*i/count for s, e in zip(p, q)]
                m.wire((*v, 0), (*v, 9.4), .07, metal('d4d9d8'))
    m.light(c[0]+2.6*cos(a), c[1]+2.6*sin(a), 5.9, 7, 'ffcf94')
