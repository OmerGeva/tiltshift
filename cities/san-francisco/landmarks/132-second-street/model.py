"""132-140 Second Street, San Francisco. John Cotter Pelton, 1907. See source.json.

Local +X faces Second Street and local +Y faces Minna Street. The two brick
fronts share one bay design. The party and court walls are left plain.
"""
from math import cos, pi, sin

from art import brick, glass, lit, metal, warm, window

XE, XW, YN, YS = 15.85, -14.35, 7.8, -8.35    # Street, rear, Minna and party walls
WX, WY = -3.9, -14.45                          # Rear wing, to the city footprint

PLACE = dict(name='132 Second Street', at=[-122.39938634, 37.78732525], angle=44.35,
             group='building', view=[5, 1, 13, 19.8, 50, 200], detail=52,
             replace=[[(XW+.1, WY), (WX+.3, WY), (WX, -6.2), (17.05, -6.1),
                       (16.9, 9.2), (XW+.1, 9.0)]],
             # The survey draws the next building 2.2 m over the party wall.
             buildingCut=[[(WX+.05, YS), (17.3, YS), (17.3, -5.9), (WX+.05, -5.9)]])

RED = brick('a9553f')
YELLOW = brick('d0a765')
PALE = brick('dcb978')
JAMB = '8f5c42'
SHADE = '9c7440'
PARTY = brick('b9b1ac')
REAR = brick('a07566')
IRON = metal('3d443f')
IRON2 = metal('59625b')
FRAME = metal('2f3835')
DARK = glass('3c4a52')
SHOP = glass('2b363c')
ROOF = 'd6d8d5'
UNIT = metal('aab0b0')

BASE = -.8
SILLS = (6.2, 9.9, 13.6, 17.35)
WIN_H, WIN_W = 2.1, 1.12
ARCH_SILL, SPRING, RADIUS = 20.9, 21.75, 1.6
SHOP_TOP = 4.35
WALL_TOP = 24.6
TOP = 26.5
RECESS = .2

# Occupied rooms: (floor, window). Floor 4 is the arched top floor.
FRONT_LIT = {(0, 3), (1, 0), (1, 1), (2, 4), (3, 2), (4, 1)}
MINNA_LIT = {(0, 2), (0, 9), (1, 5), (1, 12), (2, 0), (2, 1), (2, 8), (3, 6), (3, 11),
             (4, 2), (4, 5)}


def pane(floor, i, occupied):
    if (floor, i) in occupied:
        return warm('d3b184') if (floor+i) % 2 else window('cdb891')
    return DARK


def band(m, out, z0, z1, tint, inner=.1, south=0., west=0., cap=None):
    """An L-shaped course along both fronts, mitered at the street corner."""
    ring = [(XE-inner, YS-south), (XE+out, YS-south), (XE+out, YN+out),
            (XW-west, YN+out), (XW-west, YN-inner), (XE-inner, YN-inner)]
    m.prism(ring, z0, z1, tint, cap=cap, bottom=True)


def strip(m, w, a, b, lo, hi, tint, out=0.):
    if b-a > .001 and hi-lo > .001:
        w.panel((a+b)/2, lo, b-a, hi-lo, tint, out)


def row(m, w, holes, lo, hi, tint, depth):
    """One storey-high strip of wall around rectangular openings with reveals."""
    s = 0
    for a, b in holes:
        strip(m, w, s, a, lo, hi, tint)
        i = -depth
        m.quad(w.pt(a, lo), w.pt(b, lo), w.pt(b, lo, i), w.pt(a, lo, i), SHADE)
        m.quad(w.pt(a, hi, i), w.pt(b, hi, i), w.pt(b, hi), w.pt(a, hi), JAMB)
        m.quad(w.pt(a, lo), w.pt(a, lo, i), w.pt(a, hi, i), w.pt(a, hi), JAMB)
        m.quad(w.pt(b, lo, i), w.pt(b, lo), w.pt(b, hi), w.pt(b, hi, i), JAMB)
        s = b
    strip(m, w, s, w.length, lo, hi, tint)


def curve(s, r, n):
    return [(s-r*cos(pi*i/n), SPRING+r*sin(pi*i/n)) for i in range(n+1)]


def sash(m, w, s, lo, tint, shade):
    """Double-hung window in a toothed surround of yellow brick."""
    hi, half = lo+WIN_H, WIN_W/2
    if not m.detail:
        strip(m, w, s-.86, s+.86, lo-.16, hi+.42, YELLOW, .05)
        strip(m, w, s-half, s+half, lo, hi, tint, .1)
        return
    out = .04
    for side in (-1, 1):
        a, b = sorted((s+side*half, s+side*.8))
        strip(m, w, a, b, lo, hi, YELLOW, out)
        for k in range(3):
            a, b = sorted((s+side*.8, s+side*.98))
            z = lo+.12+k*.74
            strip(m, w, a, b, z, z+.37, YELLOW, out)
    # Splayed flat arch and the sill.
    m.quad(w.pt(s-.8, hi, out), w.pt(s+.8, hi, out), w.pt(s+.95, hi+.45, out),
           w.pt(s-.95, hi+.45, out), PALE)
    w.box(s, lo-.16, 1.7, .14, .16, PALE, .05)
    strip(m, w, s-half, s+half, lo, hi, tint, -RECESS)
    if shade and tint is DARK:
        strip(m, w, s-half+.08, s+half-.08, hi-.95, hi-.08, 'a7aba6', -RECESS+.03)
    for a, b, c, d in ((-half, -half+.09, 0, WIN_H), (half-.09, half, 0, WIN_H),
                       (-half, half, 0, .09), (-half, half, WIN_H-.1, WIN_H),
                       (-half, half, 1.0, 1.1)):
        strip(m, w, s+a, s+b, lo+c, lo+d, FRAME, -RECESS+.07)


def arches(m, w, bays, occupied):
    n = 14 if m.detail else 8
    deep = -RECESS-.08 if m.detail else .1
    s0 = 0
    for k, s in enumerate(bays):
        tint = pane(4, k, occupied)
        pts = curve(s, RADIUS, n)
        if m.detail:
            strip(m, w, s0, s-RADIUS, ARCH_SILL, WALL_TOP, RED)
            for p, q in zip(pts, pts[1:]):
                m.quad(w.pt(*p), w.pt(*q), w.pt(q[0], WALL_TOP), w.pt(p[0], WALL_TOP), RED)
                m.quad(w.pt(*p, deep), w.pt(*q, deep), w.pt(*q), w.pt(*p), JAMB)
            for x, flip in ((s-RADIUS, 1), (s+RADIUS, -1)):
                face = [w.pt(x, ARCH_SILL), w.pt(x, ARCH_SILL, deep), w.pt(x, SPRING, deep), w.pt(x, SPRING)]
                m.quad(*face[::flip], JAMB)
            m.quad(w.pt(s-RADIUS, ARCH_SILL), w.pt(s+RADIUS, ARCH_SILL),
                   w.pt(s+RADIUS, ARCH_SILL, deep), w.pt(s-RADIUS, ARCH_SILL, deep), IRON2)
            s0 = s+RADIUS
        # Glass, then the yellow archivolt.
        strip(m, w, s-RADIUS, s+RADIUS, ARCH_SILL, SPRING, DARK, deep)
        for p, q in zip(pts, pts[1:]):
            m.tri(w.pt(s, SPRING, deep), w.pt(*q, deep), w.pt(*p, deep), DARK)
        if tint is not DARK:    # One lit light, the same at both scales
            strip(m, w, s-.54, s+.54, ARCH_SILL+.1, SPRING+.05, tint, deep+.03)
        big = curve(s, RADIUS+.55, n)
        for p, q, r, t in zip(pts, pts[1:], big[1:], big):
            m.quad(w.pt(*q, .05), w.pt(*p, .05), w.pt(*t, .05), w.pt(*r, .05), YELLOW)
        if m.detail:
            f = deep+.07
            inner = curve(s, RADIUS-.12, n)
            for p, q, r, t in zip(inner, inner[1:], pts[1:], pts):
                m.quad(w.pt(*q, f), w.pt(*p, f), w.pt(*t, f), w.pt(*r, f), FRAME)
            for x in (-RADIUS+.06, RADIUS-.06):
                strip(m, w, s+x-.06, s+x+.06, ARCH_SILL, SPRING, FRAME, f)
            for x in (-.62, .62):
                strip(m, w, s+x-.08, s+x+.08, ARCH_SILL, SPRING+1.44, FRAME, f)
            strip(m, w, s-1.5, s+1.5, SPRING+.05, SPRING+.14, FRAME, f+.01)
            strip(m, w, s-1.5, s+1.5, ARCH_SILL, ARCH_SILL+.1, FRAME, f+.01)
    if m.detail:
        strip(m, w, s0, w.length, ARCH_SILL, WALL_TOP, RED)


def shops(m, w, holes, entries, glowing):
    """Dark metal storefronts between yellow brick piers."""
    depth = .38
    if m.detail:
        row(m, w, holes, BASE, SHOP_TOP, YELLOW, depth)
    back = -depth if m.detail else .05
    for k, (a, b) in enumerate(holes):
        strip(m, w, a, b, 0 if not m.detail else BASE, SHOP_TOP, SHOP, back)
        if k in glowing:        # A single occupied pane beside the door
            c = a+(b-a)*(.62 if k % 2 else .3)
            strip(m, w, c-.55, c+.55, .75, 2.7, warm('c79c68'), back+.04)
        strip(m, w, a, b, 2.92, 3.12, IRON, back+.09)
        if not m.detail:
            continue
        strip(m, w, a, b, BASE, .45, IRON, back+.06)
        strip(m, w, a, b, SHOP_TOP-.14, SHOP_TOP, FRAME, back+.08)
        for i in range(4):
            s = a+.05+(b-a-.1)*i/3
            strip(m, w, s-.05, s+.05, .45, SHOP_TOP, FRAME, back+.1)
        if k in entries:
            s = a+(b-a)*(.83 if k % 2 == 0 else .17)
            strip(m, w, s-.62, s+.62, BASE, 2.9, FRAME, back+.12)
            strip(m, w, s-.44, s+.44, .3, 2.6, glass('50616a'), back+.15)
    # Pier caps and footings give the ground floor its rhythm.
    s = 0
    for a, b in [*holes, (w.length, w.length)]:
        if m.detail and a-s > .3:
            w.box((s+a)/2, SHOP_TOP-.42, a-s+.1, .16, .3, PALE, .06)
            w.box((s+a)/2, BASE, a-s+.08, .14, 1.15, SHADE, .05)
        s = b


def front(m, w, centers, spread, piers, occupied, entries, glowing):
    windows = [s+d for s in centers for d in (-spread, spread)]
    holes = [(a+.43, b-.43) for a, b in zip(piers, piers[1:])]
    L = w.length
    if m.detail:
        z = SHOP_TOP
        for lo in SILLS:
            strip(m, w, 0, L, z, lo, YELLOW if z == SHOP_TOP else RED)
            row(m, w, [(s-WIN_W/2, s+WIN_W/2) for s in windows], lo, lo+WIN_H, RED, RECESS)
            z = lo+WIN_H
        strip(m, w, 0, L, z, ARCH_SILL, RED)
    else:
        strip(m, w, 0, L, BASE, 5.7, YELLOW)
        strip(m, w, 0, L, 5.7, WALL_TOP, RED)
    shops(m, w, holes, entries, glowing)
    for f, lo in enumerate(SILLS):
        for i, s in enumerate(windows):
            sash(m, w, s, lo, pane(f, i, occupied), (f*5+i*3) % 7 in (1, 4))
    arches(m, w, centers, occupied)
    # Yellow corner quoins from the first belt up to the intermediate cornice.
    for s, side in ((0, 1), (L, -1)):
        a, b = sorted((s, s+side*.3))
        strip(m, w, a, b, 6.2, 20, YELLOW, .04)
        if m.detail:
            a, b = sorted((s+side*.3, s+side*.52))
            for k in range(18):
                strip(m, w, a, b, 6.3+k*.76, 6.3+k*.76+.38, YELLOW, .04)
    # Pier consoles under the intermediate cornice.
    for i, s in enumerate(piers):
        s = min(max(s, .42), L-.42)
        w.box(s, 19.15, .72, .36, 1.0, IRON, .18)
        if m.detail:
            w.box(s, 19.9, .84, .5, .3, IRON2, .25)
            w.box(s, 19.35, .34, .12, .34, IRON2, .4)
    if m.detail:
        # Corbel teeth below the two yellow belts, dentils, then cornice brackets.
        for z, a, b in ((5.62, .1, L-.1), (16.8, 1.1, L-1.1)):
            n = round((b-a)/.42)
            for i in range(n):
                strip(m, w, a+(b-a)*(i+.25)/n, a+(b-a)*(i+.75)/n, z-.14, z, PALE, .05)
        n = round(L/.32)
        for i in range(n):
            w.panel(L*(i+.5)/n, 20.2, .16, .18, IRON2, .25)
        n = round(L/.33)
        for i in range(n):
            w.box(L*(i+.5)/n, 24.98, .17, .2, .22, IRON2, .42, False)
        n = round(L/.68)
        for i in range(n):
            w.box(L*(i+.5)/n, 25.3, .26, .78, .5, IRON2, .75, False)


def cornices(m):
    band(m, .13, 5.62, 6.12, PALE)
    band(m, .10, 16.8, 17.17, PALE)
    # Intermediate cornice. The laser survey puts its lip 0.45 m out at 20.9 m.
    band(m, .2, 20.12, 20.45, IRON)
    band(m, .32, 20.45, 20.65, IRON)
    band(m, .48, 20.65, 20.9, IRON2)
    # Main cornice, projecting about 1.3 m with a full return on the south.
    band(m, .14, 24.4, 24.9, IRON, 1.3, .1)
    band(m, .32, 24.9, 25.25, IRON, 1.3, .25)
    band(m, .36, 25.25, 25.8, IRON, 1.3, .3)
    band(m, 1.2, 25.8, 26.15, IRON, 1.3, 1.05)
    band(m, 1.32, 26.15, TOP, IRON2, 1.3, 1.2, cap='c4c8c4')    # Pale roofing runs to the lip


def party(m):
    """Plain walls above the neighbors and around the rear light court."""
    for a, b, top, tint in (((XW, YN), (XW, WY), 25.45, REAR), ((XW, WY), (WX, WY), 25.75, REAR),
                            ((WX, WY), (WX, YS), 25.75, REAR), ((WX, YS), (XE, YS), 25.85, PARTY)):
        w = m.wall(a, b)
        end = w.length-(1.3 if b[0] == XE else 0)
        strip(m, w, 0, w.length, BASE, 24.5, tint)
        strip(m, w, 0, end, 24.5, top, tint)
        t = -.45
        m.quad(w.pt(0, top), w.pt(end, top), w.pt(end, top, t), w.pt(0, top, t), 'b98d7c' if tint is REAR else 'c9c7c2')
        m.quad(w.pt(end, 24.4, t), w.pt(0, 24.4, t), w.pt(0, top, t), w.pt(end, top, t), 'c2c2be')

    # The survey sets the neighbor's front 1.2 m ahead. Close its trimmed end.
    w = m.wall((17.08, YS), (XE, YS))
    strip(m, w, 0, w.length, BASE, 20.35, 'b8b4b6')


def roof(m):
    x1, y1 = XE-1.3, YN-1.3
    slope = lambda x: 24.55+.75*(x-XW)/(x1-XW)
    # Edges stop inside the walls so the deck never shows through them.
    w, e, y, f = XW+.1, WX-.1, YS+.1, WY+.1
    m.quad((w, y, slope(w)), (x1, y, slope(x1)), (x1, y1, slope(x1)), (w, y1, slope(w)), ROOF)
    m.quad((w, f, 25.05), (e, f, 25.05), (e, y, slope(e)), (w, y, slope(w)), ROOF)

    def block(x0, x1, y0, y1, top, tint=UNIT, cap=None, z=24.5):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)
    # Stair and lift housings, chimney and the larger units, placed from laser returns.
    block(5.3, 9.2, YS+.02, -4.6, 28.25, 'c4c2bc', 'd0d1cd')
    block(6.0, 8.0, -7.3, -5.4, 28.88, UNIT)
    block(-12.9, -9.2, 2.6, 6.45, 26.4, 'c4c2bc', 'd0d1cd')
    block(-11.9, -10.3, 3.6, 5.6, 27.0, UNIT)
    block(XW+.02, XW+.85, -.3, 1.5, 27.8, REAR, 'b98d7c')
    block(-1.2, .5, .8, 3.3, 26.55)
    block(-4.9, -2.1, -6.9, -4.7, 26.2)
    block(-.1, 2.7, -7.2, -4.7, 26.0)
    block(-9.1, -6.6, -10.4, -8.7, 26.75)
    block(-12.1, -10.1, -13.3, -12.2, 26.4)
    block(-10.9, -10.1, -7.2, -.8, 25.8, metal('b9bfbe'))
    if m.detail:
        block(.5, 2.6, .8, 1.5, 26.2, metal('b9bfbe'))
        for x, y, z, r in ((-.35, 2.05, 26.55, .6), (-4.2, -5.8, 26.2, .5), (-2.8, -5.8, 26.2, .5),
                           (.6, -5.9, 26.0, .5), (2.0, -5.9, 26.0, .5), (-7.8, -9.5, 26.75, .6),
                           (7, -6.35, 28.88, .62)):
            m.column(x, y, z, r, .07, metal('697275'), 12)
        w = m.wall((-9.2, 2.6), (-9.2, 6.45))
        strip(m, w, 1.2, 2.1, 24.75, 26.2, '7c8583', .04)
        w = m.wall((9.2, YS), (9.2, -4.6))
        strip(m, w, 1.7, 2.6, 25.25, 27.2, '7c8583', .04)
        w = m.wall((9.2, -4.6), (5.3, -4.6))
        for i in range(6):
            strip(m, w, .7, 3.2, 26.1+i*.28, 26.24+i*.28, '858d8c', .04)
        for x, y, z in ((13.8, -1, 27.2), (10.5, 3.5, 26), (4.5, 4.6, 25.8), (-6.5, 4.2, 25.6), (-7.1, -3, 25.5)):
            m.column(x, y, 24.7, .12, z-24.7, UNIT, 7)


def escape(m, w, s):
    """Iron fire escape on the middle Minna Street bay."""
    levels = (5.75, 9.4, 13.1, 16.85, 20.95)
    a, b, far = s-2, s+2, 1.05
    r = .045
    for k, z in enumerate(levels):
        w.box(s, z-.08, b-a, far, .08, IRON, far/2+.02)
        rails = (.5, .95) if m.detail else (.95,)
        for h in rails:
            m.beam(w.pt(a, z+h, far), w.pt(b, z+h, far), r, IRON, 4)
            for e in (a, b):
                m.beam(w.pt(e, z+h, .05), w.pt(e, z+h, far), r, IRON, 4)
        if m.detail:
            for i in range(9):
                p = a+(b-a)*i/8
                m.beam(w.pt(p, z, far), w.pt(p, z+.95, far), .022, IRON, 3)
            for e in (a+.2, b-.2):
                m.beam(w.pt(e, z-.75, .03), w.pt(e, z-.05, far-.1), .035, IRON, 4)
        if k+1 < len(levels):
            up = levels[k+1]
            for o in ((.35, .8) if m.detail else (.6,)):
                m.beam(w.pt(a+.7, z, o), w.pt(b-.7, up, o), .055, IRON, 4)
            if m.detail:
                for i in range(1, 11):
                    t = i/11
                    p = a+.7+(b-a-1.4)*t
                    m.beam(w.pt(p, z+(up-z)*t, .35), w.pt(p, z+(up-z)*t, .8), .03, IRON, 3)
    # Ladder over the main cornice.
    for o in ((-.2, .2) if m.detail else (0,)):
        m.beam(w.pt(s+1.5+o, levels[-1], 1.4), w.pt(s+1.5+o, 27.2, 1.4), .04, IRON, 4)


def lamps(m, w, piers):
    for s in piers:
        s = min(max(s, .42), w.length-.42)
        w.box(s, 3.25, .2, .2, .36, lit('ffd9a0'), .13)
        if m.detail:
            m.light(*w.pt(s, 3.1, .5), 2.2, 'ffc27c')


def build(m):
    second = m.wall((XE, YS), (XE, YN))
    minna = m.wall((XE, YN), (XW, YN))
    piers = [.42, 5.55, 10.55, second.length-.42]
    front(m, second, [3.2, 8.05, 12.95], 1.06, piers, FRONT_LIT, {0, 2}, {1})
    n, L = 7, minna.length
    pitch = (L-1.0)/n
    sides = [.5+pitch*i for i in range(n+1)]
    middles = [.5+pitch*(i+.5) for i in range(n)]
    front(m, minna, middles, 1.0, sides, MINNA_LIT, {5}, {1, 4})
    cornices(m)
    party(m)
    roof(m)
    escape(m, minna, middles[3])
    lamps(m, second, piers)
