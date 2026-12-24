"""Brookings Hall: twin-fronted gate tower, slate wings, gabled ends, east terrace.

u runs east, v north, in the building's own axes. Heights are written as surveyed
elevations and shifted by DATUM, the map's ground level under the tower.
"""
from math import cos, sin, pi
from art import (ashlar, brick, clay, glass, lit_stone, metal, pavers, setts,
                 shingle, warm, window)

PLACE = dict(name="Brookings Hall", at=[-90.30505806, 38.64800901], angle=-7,
             group="attraction", view=[4, 0, 9, 18.5, 61, -62], detail=60, replace=[])

DATUM = 162.45
QUAD, TERRACE = 165.55, 164.2          # surveyed grade west and east of the hall
EAVE, DECK = 175.15, 178.5             # wing gutter and flat roof
ROOF, PARAPET = 183.35, 184.4          # tower roof and battlement
CROWN = 190.5                          # turret tops
W, E = -7.95, 7.6                      # wing walls
TW, TE = -8.55, 8.5                    # tower walls between the turrets
C = .87                                # tower centreline
TURRETS = [(7.55, C+6.42), (7.55, C-6.42), (-7.55, C+6.42), (-7.55, C-6.42)]
ENDS = [(40.2, 50.6), (-49.3, -39.0)]  # cross-gabled end blocks
XW, XE = -21.8, 15.4
APOTHEM = 2.35

RED = ashlar("a98876")
RED2 = ashlar("a08070")
LIME = ashlar("dccfb4")
TRIM = "e2d6bd"
TRIM2 = "cdbfa3"
SLATE = shingle("8f9a98")
FLAT = "6a6664"
STACK = brick("8f6355")
DARK = glass("48565c")
LIT = [window("ffd08a"), window("f6c179"), window("ffdca6")]
STEP = "c99a8b"


def z(e):
    return e-DATUM


def face(m, pts, n, tint):
    """A flat polygon fan turned to look along n."""
    a, b, c = pts[:3]
    p = [b[i]-a[i] for i in range(3)]
    q = [c[i]-a[i] for i in range(3)]
    k = ((p[1]*q[2]-p[2]*q[1])*n[0]+(p[2]*q[0]-p[0]*q[2])*n[1] +
         (p[0]*q[1]-p[1]*q[0])*n[2])
    if k < 0:
        pts = pts[::-1]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def octagon(u, v, apothem):
    r = apothem/cos(pi/8)
    return [(u+r*cos(pi/8+i*pi/4), v+r*sin(pi/8+i*pi/4)) for i in range(8)]


def pane(key, share=5):
    """Same occupied rooms at both detail levels."""
    k = (key*7919+key*key*31) % 101
    return LIT[k % 3] if k % share == 0 else DARK


def bay(m, w, s, e, width, height, lights, key, rows=1):
    """Limestone-framed mullioned window."""
    q = .24
    w.panel(s, z(e)-q, width+2*q, height+2*q, TRIM, .05)
    w.panel(s, z(e), width, height, pane(key), .10)
    if m.detail:
        for i in range(1, lights):
            w.panel(s-width/2+width*i/lights, z(e), .15, height, TRIM, .15)
        for j in range(1, rows+1):
            w.panel(s, z(e)+height*(j/(rows+1) if rows > 1 else .62), width, .12, TRIM, .15)
        w.box(s, z(e)-q-.12, width+.7, .3, .16, TRIM, .1)


def merlons(m, w, e, top, n, depth=.42, tint=LIME, inset=0):
    pitch = (w.length-2*inset)/n
    for i in range(n):
        m.box(*w.xy(inset+pitch*(i+.5), -depth/2), z(e), pitch*.58, depth, top-e, tint, w.angle, bottom=False)


# ------------------------------------------------------------------ gate tower
def arch_profile(width=5.3, spring=168.0, apex=170.35, n=5):
    """Four-centred Tudor head, south springing to north springing."""
    half = []
    for i in range(n+1):
        t = i/n
        x = width/2*(1-t)
        half.append((x, spring+(apex-spring)*(.7*(1-(1-t)**4)**.5+.3*t)))
    return [(-x, e) for x, e in half]+[(x, e) for x, e in half[-2::-1]]


def portal(m, u, side, floor):
    """Front with a real opening, stone surround and jambs."""
    v0, v1 = C-6.3, C+6.3
    pts = arch_profile()
    n = (side, 0, 0)
    top = 171.6
    for a, b in ((v0, C+pts[0][0]), (C+pts[-1][0], v1)):
        face(m, [(u, a, z(floor)-3), (u, b, z(floor)-3), (u, b, z(top)), (u, a, z(top))], n, RED)
    for (a, ea), (b, eb) in zip(pts, pts[1:]):
        face(m, [(u, C+a, z(ea)), (u, C+b, z(eb)), (u, C+b, z(top)), (u, C+a, z(top))], n, RED)
    face(m, [(u, v0, z(top)), (u, v1, z(top)), (u, v1, z(PARAPET-.75)), (u, v0, z(PARAPET-.75))], n, RED)
    # moulded limestone surround, bevelled into the opening
    path = [(pts[0][0], floor)]+pts+[(pts[-1][0], floor)]
    outer = [(a*1.27, 168+(e-168)*1.27 if e > 168 else e) for a, e in path]
    o, i = u+side*.2, u-side*.45
    for (a, ea), (b, eb), (c, ec), (d, ed) in zip(path, path[1:], outer, outer[1:]):
        k1, k2 = (a+c)/2, (b+d)/2
        h1, h2 = (ea+ec)/2, (eb+ed)/2
        face(m, [(o, C+c, z(ec)), (o, C+d, z(ed)), (o, C+k2, z(h2)), (o, C+k1, z(h1))], n, TRIM)
        face(m, [(o, C+k1, z(h1)), (o, C+k2, z(h2)), (i, C+b, z(eb)), (i, C+a, z(ea))], n, TRIM2)


def passage(m):
    pts = arch_profile()
    path = [(pts[0][0], TERRACE-1)]+pts+[(pts[-1][0], TERRACE-1)]
    vault = ashlar("a58f7a")
    for (a, ea), (b, eb) in zip(path, path[1:]):
        mid = ((a+b)/2, (ea+eb)/2)
        face(m, [(TW, C+a, z(ea)), (TW, C+b, z(eb)), (TE, C+b, z(eb)), (TE, C+a, z(ea))],
             (0, -mid[0], 167-mid[1]), vault)
    x0, x1 = C-2.7, C+2.7
    # quad-level floor, then steps down to the terrace just inside the east arch
    m.quad((TW, x0, z(QUAD)), (4.6, x0, z(QUAD)), (4.6, x1, z(QUAD)), (TW, x1, z(QUAD)), pavers("b98a78"))
    drop = (QUAD-TERRACE)/8
    for i in range(8):
        a, b, h = 4.6+i*.42, 4.6+(i+1)*.42, QUAD-(i+1)*drop
        face(m, [(a, x0, z(h)), (a, x1, z(h)), (a, x1, z(h+drop)), (a, x0, z(h+drop))], (1, 0, 0), STEP)
        face(m, [(a, x0, z(h)), (b, x0, z(h)), (b, x1, z(h)), (a, x1, z(h))], (0, 0, 1), STEP)
    m.box(0, C, z(169.0), .45, .45, .7, warm("ffc06e"))
    m.light(0, C, z(168.6), 7, "ffb768")
    if m.detail:
        m.beam((0, C, z(169.7)), (0, C, z(170.3)), .05, "4c4640", 4)


def turret(m, u, v, east, north):
    ring = octagon(u, v, APOTHEM)
    m.prism(ring, z(161.5), z(187.6), RED2, cap=False)
    wide = octagon(u, v, APOTHEM+.09)
    base = TERRACE if east else QUAD
    m.prism(wide, z(161.5), z(base+1.2), LIME, cap=TRIM)
    for e in (173.3, 179.6):
        m.prism(octagon(u, v, APOTHEM+.16), z(e), z(e+.32), LIME, cap=TRIM, bottom=m.detail)
    # crown: cornice, limestone drum, corner merlons and a sunken roof
    m.prism(octagon(u, v, APOTHEM), z(187.6), z(187.75), LIME, roof=octagon(u, v, 2.62), cap=False)
    m.prism(octagon(u, v, 2.62), z(187.75), z(188.0), LIME, cap=TRIM)
    out, inn = octagon(u, v, 2.48), octagon(u, v, 2.08)
    m.prism(out, z(188.0), z(189.55), LIME, cap=False)
    m.cap(out, z(189.55), TRIM, holes=[inn])
    for i in range(8):
        a, b = inn[i], inn[(i+1) % 8]
        face(m, [(*a, z(188.12)), (*b, z(188.12)), (*b, z(189.55)), (*a, z(189.55))],
             (u-(a[0]+b[0])/2, v-(a[1]+b[1])/2, 0), LIME)
    m.cap(inn, z(188.12), "8d8c86")
    for i in range(8):
        mix = lambda r, j, t: tuple(p+(q-p)*t for p, q in zip(r[i], r[(i+j) % 8]))
        t = .3
        if not m.detail:
            a, b = mix(out, -1, t), mix(out, 1, t)
            for p, q in ((a, out[i]), (out[i], b), (b, a)):
                m.quad((*p, z(189.55)), (*q, z(189.55)), (*q, z(CROWN)), (*p, z(CROWN)), LIME)
            m.cap([a, out[i], b], z(CROWN), TRIM)
            continue
        m.prism([mix(out, -1, t), out[i], mix(out, 1, t), mix(inn, 1, t), inn[i], mix(inn, -1, t)],
                z(189.55), z(CROWN), LIME, cap=TRIM)
    # quoins: long and short limestone blocks on every angle
    walls = m.walls(ring)
    for k, w in enumerate(walls):
        L = w.length
        if m.detail:
            for j in range(23):
                e = 165.9+j*.95
                if any(e < c+.35 and e+.5 > c for c in (173.3, 179.6)) or e+.55 > 187.6 or e < base+1.2:
                    continue
                long = .5 if j % 2 else .28
                w.panel(long/2, z(e), long, .95 if j % 2 == 0 else .55, TRIM, .045)
                long = .5 if j % 2 else .28
                w.panel(L-long/2, z(e), long, .95 if j % 2 == 0 else .55, TRIM, .045)
        else:
            w.panel(.17, z(base+1.2), .34, 187.6-base-1.2, TRIM, .045)
            w.panel(L-.17, z(base+1.2), .34, 187.6-base-1.2, TRIM, .045)
    # small stair lights on the outer front and the two diagonals beside it
    front = 7 if east else 3
    for n, (d, e) in enumerate(((0, 175.0), (0, 184.6), (1, 167.6), (-1, 167.6), (1, 177.0), (-1, 177.0))):
        w = walls[(front+d) % 8]
        key = n+TURRETS.index((u, v))*7+3
        w.panel(w.length/2, z(e)-.2, 1.0, 2.0, TRIM, .07)
        w.panel(w.length/2, z(e), .58, 1.55, pane(key, 6), .11)


def gate(m):
    v0, v1 = C-6.3, C+6.3
    for u, side, floor in ((TE, 1, TERRACE), (TW, -1, QUAD)):
        portal(m, u, side, floor)
    passage(m)
    # flanks above the wing roofs, tower roof
    s0, s1 = C-7.55, C+7.55
    for v, n in ((s0, -1), (s1, 1)):
        face(m, [(TW+1, v, z(QUAD)), (TE-1, v, z(QUAD)), (TE-1, v, z(PARAPET-.75)), (TW+1, v, z(PARAPET-.75))],
             (0, n, 0), RED)
    m.quad((TW, s0, z(ROOF)), (TE, s0, z(ROOF)), (TE, s1, z(ROOF)), (TW, s1, z(ROOF)), "cfccc2")
    m.box(-.2, C, z(ROOF), 1.1, 1.1, .8, "a9aaa4", bottom=False)
    east = m.wall((TE, v0), (TE, v1))
    west = m.wall((TW, v1), (TW, v0))
    south = m.wall((TW, s0), (TE, s0))
    north = m.wall((TE, s1), (TW, s1))
    for w, inset in ((east, 1.9), (west, 1.9), (south, 3.3), (north, 3.3)):
        w.box(w.length/2, z(PARAPET-.75), w.length-2*inset+.6, .42, .2, LIME, -.21)
        # back of the parapet
        w.box(w.length/2, z(ROOF), w.length-2*inset+.6, .3, PARAPET-.75-ROOF, LIME, -.36)
        merlons(m, w, PARAPET-.55, PARAPET+.1, 7 if w in (east, west) else 9, inset=inset)
        w.box(w.length/2, z(180.0), w.length-2*inset+.6, .5, .3, LIME, .05)
    mid = east.length/2
    # east front: limestone frieze, great windows, niche, crest and inscription band
    east.panel(mid, z(180.3), 8.3, PARAPET-.75-180.3, LIME, .06)
    for w in (east, west):
        w.box(mid, z(172.35), 8.4, .4, .3, LIME, .1)
        w.box(mid, z(173.1), 8.4, .4, .25, LIME, .1)
        w.panel(mid, z(172.6), 8.3, .55, TRIM2, .06)
        for i, s in enumerate((mid-2.05, mid+2.05)):
            w.panel(s, z(173.55), 3.35, 5.5, TRIM, .06)
            for col in range(3):
                for row in range(3):
                    on = i == 1 and row < 3 if w is east else i == 0
                    w.panel(s+(col-1)*.98, z(173.85)+row*1.66, .78, 1.45,
                            LIT[(col+row) % 3] if on else DARK, .11)
        w.box(mid, z(174.6), .55, .4, .35, LIME, .1)
        w.box(mid, z(177.3), .6, .45, 1.5, LIME, .1)
        # blank shield over the arch and blank roundels
        if w is east:
            w.panel(mid, z(171.25), 1.0, 1.2, TRIM, .26)
            for s in (mid-3.25, mid+3.25):
                p = [w.pt(s+.52*cos(pi*k/5), z(171.3)+.52*sin(pi*k/5), .08) for k in range(10)]
                face(m, p, (1, 0, 0), TRIM)
    if m.detail:
        for i in range(9):
            east.box(mid-3.6+i*.9, z(180.3), .14, .2, 2.9, TRIM, .1)
            east.box(mid-3.6+i*.9, z(179.75), .3, .5, .25, TRIM, .1)
    east.box(mid, z(181.0), 1.9, .5, 3.9, LIME, .05)
    east.box(mid, z(184.9), 1.3, .45, .6, LIME, .05)
    for s in (mid-.95, mid+.95):
        east.box(s, z(184.9), .22, .3, 1.0, LIME, .05)
    # quad front carries the clock
    west.box(mid, z(180.5), 2.5, .4, 3.4, LIME, .05)
    if m.detail:
        west.clock(mid, z(182.1), .92, .3)
    else:
        west.panel(mid, z(181.3), 1.6, 1.6, lit_stone("fff0cc"), .3)
    for u, v in TURRETS:
        turret(m, u, v, u > 0, v > C)
    # flagpoles on the two eastern turrets, height estimated from photographs
    for u, v in TURRETS[:2]:
        m.beam((u, v, z(188.1)), (u, v, z(198.5)), .09, metal("d9dcdc"), 5, .05)
        m.box(u, v, z(198.5), .22, .22, .22, metal("d8bd72"))


# ------------------------------------------------------------------- the wings
def storeys(m, w, n, e0, seed, margin=1.6, oriel=(), skip=()):
    """Two rows of mullioned bays, bands and downpipes."""
    pitch = (w.length-2*margin)/n
    for i in range(n):
        s = margin+pitch*(i+.5)
        if i in skip:
            continue
        for row, e in enumerate(e0):
            lights = 3 if (i*2+seed) % 5 else 2
            key = seed*13+i*5+row*23
            if i in oriel:
                w.box(s, z(e-.75), 3.1, 1.5, 3.2, LIME, 0, top=TRIM)
                for c in (-.95, 0, .95):
                    w.panel(s+c, z(e), .72, 1.9, pane(key), .82)
                continue
            bay(m, w, s, e, .82*lights, 1.9, lights, key)
    mid = w.length/2
    for e in (e0[0]+2.65, e0[1]+2.55):
        if m.detail:
            w.box(mid, z(e), w.length, .22, .2, TRIM, .06)
        else:
            w.panel(mid, z(e), w.length, .2, TRIM, .06)
    if m.detail:
        for i in range(1, n, 2):
            w.box(margin+pitch*i, z(e0[0]-1.2), .14, .16, EAVE-e0[0]+1.0, "4c4a48", .1)


def wing(m, sign):
    a, b = (C+7.4, 41.5) if sign > 0 else (-40.3, C-7.4)
    ring = [(W, a), (E, a), (E, b), (W, b)]
    m.prism(ring, z(161.5), z(EAVE), RED, cap="77736e")
    # slate slopes rise from the gutter to a flat deck; hipped into the end block
    end = 45.3 if sign > 0 else -44.2
    far = 48.6 if sign > 0 else -47.6
    near = a if sign > 0 else b
    for u0, u1, n in ((-6.2, -3.1, -1), (6.1, 2.7, 1)):
        face(m, [(u0, near, z(EAVE)), (u0, far, z(EAVE)), (u1, end, z(DECK)), (u1, near, z(DECK))],
             (n, 0, 1), SLATE)
    face(m, [(-3.1, near, z(DECK)), (2.7, near, z(DECK)), (2.7, end, z(DECK)), (-3.1, end, z(DECK))],
         (0, 0, 1), FLAT)
    face(m, [(-3.1, end, z(DECK)), (2.7, end, z(DECK)), (6.1, far, z(EAVE)), (-6.2, far, z(EAVE))],
         (0, sign, 1), SLATE)
    east = m.wall((E, a), (E, b))
    west = m.wall((W, b), (W, a))
    for w in (east, west):
        w.box(w.length/2, z(EAVE-.05), w.length, .5, .3, TRIM, -.1)
    # leave the length behind the turret and the end block clear
    trim = 2.6
    if sign > 0:
        e, q = m.wall((E, a+trim), (E, 40.2)), m.wall((W, 40.2), (W, a+trim))
    else:
        e, q = m.wall((E, -39.0), (E, b-trim)), m.wall((W, b-trim), (W, -39.0))
    storeys(m, e, 8, (165.7, 169.95), 2 if sign > 0 else 5, .3)
    storeys(m, q, 8, (166.75, 170.35), 3 if sign > 0 else 7, .3,
            oriel=(2, 5) if sign < 0 else ())
    # chimneys and the roof hatch, all placed from lidar returns
    mv, ev = (27.4, 45.6) if sign > 0 else (-25.6, -43.9)
    stacks = [(-.1, mv, 4.7, 1.05), (-3.3, ev, 1.2, 4.5), (3.3, ev, 1.2, 4.0)]
    for u, v, du, dv in stacks:
        m.box(u, v, z(175.4), du, dv, 6.2, STACK, bottom=False)
        m.box(u, v, z(181.6), du+.25, dv+.25, .25, brick("7d5548"))
        if m.detail:
            n = 5
            for i in range(n):
                t = (i+.5)/n-.5
                m.box(u+(t*du*.9 if du > dv else 0), v+(t*dv*.9 if dv > du else 0),
                      z(181.85), .45, .45, .22, clay("a5604b"), bottom=False)
    m.box(-.2, 41.4 if sign > 0 else -39.4, z(DECK), 2.2, 1.9, .7, "a9a79f", bottom=False)


def end_block(m, v0, v1, sign):
    ring = [(XW, v0), (XE, v0), (XE, v1), (XW, v1)]
    m.prism(ring, z(158.9), z(EAVE), RED, cap="77736e")
    c, h = (v0+v1)/2, 178.2
    a, b = v0+1.75, v1-1.75
    for v, n in ((a, -1), (b, 1)):
        face(m, [(XW+.2, v, z(EAVE)), (XE-.2, v, z(EAVE)), (XE-.2, c, z(h)), (XW+.2, c, z(h))],
             (0, n, 1), SLATE)
    # coped gables
    for u, n in ((XW, -1), (XE, 1)):
        prof = [(v0, EAVE), (v1, EAVE), (v1, 175.7), (v1-1.1, 175.9), (c+.3, 179.1), (c-.3, 179.1),
                (v0+1.1, 175.9), (v0, 175.7)]
        t = u-n*.45
        face(m, [(u, v, z(e)) for v, e in prof], (n, 0, 0), RED)
        face(m, [(t, v, z(e)) for v, e in prof], (-n, 0, 0), RED)
        top = prof[2:]
        for (p, e1), (q, e2) in zip(top, top[1:]+[(v0, EAVE)]):
            if (p, q) == (v0, v0):
                continue
            face(m, [(u+n*.12, p, z(e1)+.12), (u+n*.12, q, z(e2)+.12), (t, q, z(e2)+.12), (t, p, z(e1)+.12)],
                 (0, 0, 1), TRIM)
            face(m, [(u+n*.12, p, z(e1)-.18), (u+n*.12, q, z(e2)-.18), (u+n*.12, q, z(e2)+.12),
                     (u+n*.12, p, z(e1)+.12)], (n, 0, 0), TRIM)
        m.box(u-n*.2, c, z(179.1), .45, .5, .6, LIME)
        for v in (v0+.3, v1-.3):
            m.box(u-n*.25, v, z(175.7), .6, .6, .5, LIME)
    ew, ww = m.wall((XE, v0), (XE, v1)), m.wall((XW, v1), (XW, v0))
    seed = 11 if sign > 0 else 4
    for w, levels in ((ew, (166.0, 170.3)), (ww, (166.75, 170.45))):
        for k, e in enumerate(levels):
            for j, s in enumerate((w.length*.29, w.length*.71)):
                bay(m, w, s, e, 2.5, 2.2, 3, seed+k*3+j*5+(9 if w is ww else 0))
        bay(m, w, w.length/2, 174.6, 1.5, 1.5, 2, seed+1)
        for e in (169.3, 173.4):
            if m.detail:
                w.box(w.length/2, z(e), w.length, .22, .2, TRIM, .06)
            else:
                w.panel(w.length/2, z(e), w.length, .2, TRIM, .06)
    # long outer side and the short returns beside the wing
    outer = m.wall((XE, v1), (XW, v1)) if sign > 0 else m.wall((XW, v0), (XE, v0))
    inner = v0 if sign > 0 else v1
    e_ret = m.wall((E, inner), (XE, inner)) if sign > 0 else m.wall((XE, inner), (E, inner))
    w_ret = m.wall((XW, inner), (W, inner)) if sign > 0 else m.wall((W, inner), (XW, inner))
    storeys(m, outer, 9, (166.0, 170.3), seed+3, 1.2)
    storeys(m, e_ret, 2, (166.0, 170.3), seed+6, .6)
    storeys(m, w_ret, 3, (166.75, 170.45), seed+8, .8)
    for w in (outer, e_ret, w_ret):
        w.box(w.length/2, z(EAVE-.05), w.length, .5, .3, TRIM, -.1)


# -------------------------------------------------------------- east approach
S0, S1 = -5.5, 6.3       # stair cheek walls, both visible in the survey
EDGE = 23.3


def balustrade(m, a, b, ea, eb):
    """Stone rail between two plan points, following the slope."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    length = (dx*dx+dy*dy)**.5
    nx, ny = -dy/length*.17, dx/length*.17
    for lo, hi, t in ((0, .16, TRIM2), (.78, .98, TRIM)):
        p = [(a[0]+nx, a[1]+ny), (a[0]-nx, a[1]-ny), (b[0]-nx, b[1]-ny), (b[0]+nx, b[1]+ny)]
        es = [ea, ea, eb, eb]
        top = [(*q, z(e+hi)) for q, e in zip(p, es)]
        low = [(*q, z(e+lo)) for q, e in zip(p, es)]
        face(m, top, (0, 0, 1), t)
        face(m, [low[1], low[2], top[2], top[1]], (-nx, -ny, 0), t)
        face(m, [low[3], low[0], top[0], top[3]], (nx, ny, 0), t)
    if m.detail:
        n = max(1, int(length/.75))
        for i in range(n):
            t = (i+.5)/n
            m.box(a[0]+dx*t, a[1]+dy*t, z(ea+(eb-ea)*t)+.1, .2, .2, .72, TRIM, top=False, bottom=False)


def flight(m, u0, u1, e0, e1, n):
    n = n if m.detail else 4
    v0, v1 = S0+.3, S1-.3
    for i in range(n):
        a, b = u0+(u1-u0)*i/n, u0+(u1-u0)*(i+1)/n
        h, g = e0+(e1-e0)*i/n, e0+(e1-e0)*(i+1)/n
        face(m, [(a, v0, z(g)), (a, v1, z(g)), (a, v1, z(h)), (a, v0, z(h))], (1, 0, 0), "b78678")
        face(m, [(a, v0, z(g)), (b, v0, z(g)), (b, v1, z(g)), (a, v1, z(g))], (0, 0, 1), STEP)


def approach(m):
    grass, walk, path = "9ccb7c", pavers("d9d0c0"), setts("b98574")
    def flat(u0, v0, u1, v1, e, t):
        m.quad((u0, v0, z(e)), (u1, v0, z(e)), (u1, v1, z(e)), (u0, v1, z(e)), t)
    # paved axis, brick garden walks and lawns on the surveyed terrace
    flat(TE-1, S0, 21, S1, TERRACE, walk)
    for sign, a, b in ((-1, -39.0, S0), (1, S1, 40.2)):
        flat(E, a, EDGE, b, TERRACE, grass)
        near = b if sign < 0 else a
        lo, hi = sorted((near, near+sign*20))
        flat(9.4, lo, 12.4, hi, TERRACE+.05, path)
        flat(17.4, lo, 20.4, hi, TERRACE+.05, path)
        lo, hi = sorted((near+sign*15.5, near+sign*20))
        flat(12.4, lo, 17.4, hi, TERRACE+.05, path)
        # retaining wall and balustrade
        wall = m.wall((EDGE, a), (EDGE, b))
        wall.panel(wall.length/2, z(159.5), wall.length, TERRACE-159.5, RED2, 0)
        balustrade(m, (EDGE-.2, a), (EDGE-.2, b), TERRACE, TERRACE)
        outer = a if sign < 0 else b
        face(m, [(XE, outer, z(159.5)), (EDGE, outer, z(159.5)), (EDGE, outer, z(TERRACE)), (XE, outer, z(TERRACE))],
             (0, sign, 0), RED2)
        balustrade(m, (XE, outer-sign*.2), (EDGE, outer-sign*.2), TERRACE, TERRACE)
        for v in (outer-sign*.25, (a+b)/2):
            m.box(EDGE-.2, v, z(TERRACE), .6, .6, 1.15, LIME, bottom=False)
    # two flights and a landing between balustraded cheek walls
    flight(m, 21, 26, TERRACE, 162.15, 14)
    flat(26, S0, 29, S1, 162.15, walk)
    flight(m, 29, 33.7, 162.15, 160.25, 13)
    line = [(20.6, TERRACE), (26, 162.15), (29, 162.15), (33.7, 160.25)]
    for v in (S0, S1):
        for (a, ea), (b, eb) in zip(line, line[1:]):
            for d in (-1, 1):
                face(m, [(a, v+d*.3, z(158.8)), (b, v+d*.3, z(158.8)), (b, v+d*.3, z(eb)), (a, v+d*.3, z(ea))],
                     (0, d, 0), LIME)
            face(m, [(a, v-.3, z(ea)), (b, v-.3, z(eb)), (b, v+.3, z(eb)), (a, v+.3, z(ea))], (0, 0, 1), TRIM)
            balustrade(m, (a, v), (b, v), ea, eb)
        for u, e in line:
            m.box(u, v, z(e)-.4, .8, .8, 1.65, LIME)
        # lantern on the upper pedestal
        m.beam((20.6, v, z(TERRACE+1.25)), (20.6, v, z(TERRACE+2.9)), .07, "35383a", 5)
        m.box(20.6, v, z(TERRACE+2.9), .42, .42, .65, warm("ffc87e"))
        m.box(20.6, v, z(TERRACE+3.55), .56, .56, .12, "35383a")
        m.light(20.6, v, z(TERRACE+3.1), 6, "ffbf84")
    # quad-side ground meets the walls at its surveyed level
    # and its outer edge tucks under the map's own terrain
    rim = [(-39.0, 163.6), (C, 163.7), (40.2, 163.0)]
    for (a, ea), (b, eb) in zip(rim, rim[1:]):
        face(m, [(-14.5, a, z(ea)), (W, a, z(165.5)), (W, b, z(165.5)), (-14.5, b, z(eb))], (0, 0, 1), grass)
    face(m, [(-14.5, C-2.4, z(163.8)), (TW-.1, C-2.4, z(165.57)), (TW-.1, C+2.4, z(165.57)), (-14.5, C+2.4, z(163.8))],
         (0, 0, 1), path)


def build(m):
    for v0, v1 in ENDS:
        end_block(m, v0, v1, 1 if v0 > 0 else -1)
    wing(m, 1)
    wing(m, -1)
    gate(m)
    approach(m)
