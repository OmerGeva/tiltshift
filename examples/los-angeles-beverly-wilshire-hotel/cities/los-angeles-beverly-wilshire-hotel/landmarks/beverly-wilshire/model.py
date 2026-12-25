"""Beverly Wilshire, Beverly Hills. The 1928 Wilshire Wing, the 1971 Beverly Wing,
the covered drive between them and the pool terrace behind.

Survey offsets are metres east and north of the reduction point used for the 2023
federal lidar. `at` turns them into the model frame, with Wilshire Boulevard on
the negative Y side. Heights are above the drive.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, leaf, metal, pavers, shingle,
                 standing_seam, warm, washed, water)


def at(e, n):
    return (25.5-e, -20-n)


def outline(e0, n0, e1, n1):
    return [at(e0, n0), at(e1, n0), at(e1, n1), at(e0, n1)]


PLACE = dict(
    name="Beverly Wilshire", at=[-118.40072377, 34.0665197], angle=180, group="attraction",
    view=[0, 0, 17, 18.5, 57, 148], detail=70,
    replace=[outline(-12.8, -29, 63.6, 24.6), outline(3.5, -42.3, 30.3, -29),
             outline(-12.6, -64.6, 63.3, -42.3), outline(27, -90.4, 63.5, -66.9)],
    lot=dict(ground=[at(*p) for p in ((-13.8, 25.6), (-13.8, -65.6), (26, -65.6), (26, -91.4),
                                      (64.6, -91.4), (64.6, 25.6))], surface="plaza"),
)

BRICK = brick("e8dfcf")
REAR = brick("c9ab8d")
TERRA = ashlar("bfa28c")
PALE = ashlar("d2baa4")
SHADE = ashlar("a18470")
CORNICE = ashlar("806a5b")
BRACKET = ashlar("a88d79")
ROOF = "d9d4c9"
DECK = "b9b4a9"
PANE = glass("3f4b52")
SHOP = glass("36383a")
SASH = metal("d8d2c6")
IRON = metal("2f3133")
CONCRETE = "d6cab6"
SLAB = "e3d8c5"
CROWN = "b8aa97"
TOWER_GLASS = glass("4a565d")
GREEN = leaf("5d7a4a")
TILE = shingle("c07c50")
STUCCO = "d8cfc0"
COPPER = standing_seam("8fae9f")
PAVING = pavers("a99c8b")
BLACK, WHITE, BLUE = "272a30", "f1eee6", "34407e"
FLOORS = (8.4, 11.9, 15.4, 19, 22.4, 25.9)
SLABS = (8.3, 11, 14.2, 17.4, 20.2, 23.5, 27, 30.3, 33.8, 37.4, 40.9, 44.45)


def lit(*key):
    """The same rooms are occupied at every scale."""
    a, b, c = key
    return (a*37+b*17+c*29+a*b*7+b*c*5) % 23 < 3


def lamp(*key):
    return warm(("7d7a72", "75767a", "857e70")[sum(key) % 3])


def block(m, e0, n0, e1, n1, z0, z1, wall, roof=None):
    m.prism(outline(e0, n0, e1, n1), z0, z1, wall, cap=roof if roof else (False if roof is False else wall))


def side(m, a, b):
    return m.wall(at(*a), at(*b))


def pane(m, w, s, z, width, h, key, frame=True):
    w.panel(s, z, width, h, lamp(*key) if lit(*key) else PANE, .06)
    if m.detail and frame:
        w.panel(s, z+h*.36, width, .09, SASH if lit(*key) else IRON, .1)


def row(m, w, places, z, h, face, f):
    """Close neighbours share one dark pane in the overview. Lit rooms stay."""
    if m.detail:
        for i, (s, width) in enumerate(places):
            pane(m, w, s, z, width, h, (face, i, f))
        return
    dark = [(s-width/2, s+width/2) for i, (s, width) in enumerate(places) if not lit(face, i, f)]
    while dark:
        a, b = dark.pop(0)
        if dark and dark[0][0]-b < 2:
            b = dark.pop(0)[1]
        w.panel((a+b)/2, z, b-a, h, PANE, .06)
    for i, (s, width) in enumerate(places):
        if lit(face, i, f):
            pane(m, w, s, z, width, h, (face, i, f))


def arched(m, w, s, z, width, h, key, out=.08):
    if not m.detail:
        w.panel(s, z, width, h-.2, lamp(*key) if lit(*key) else PANE, out)
    else:
        w.arch(s, z, width, h, lamp(*key) if lit(*key) else PANE, out, 6)
        w.panel(s, z, .1, h, WHITE, out+.03)
        w.panel(s, z+h-width/2, width, .1, WHITE, out+.03)


def quoins(m, w, z0, z1):
    for s, sign in ((0, 1), (w.length, -1)):
        if m.detail:
            n = int((z1-z0)/1.16)
            for i in range(n):
                wide = .95 if i % 2 else .6
                w.panel(s+sign*wide/2, z0+i*1.16, wide, 1.1, TERRA, .045)
        else:
            w.panel(s+sign*.4, z0, .8, z1-z0, TERRA, .05)


def facade(m, w, places, face, corners=True, top=True):
    """Six storeys of brick, then the terra cotta arcade."""
    if corners:
        quoins(m, w, 8.2, 28.1)
    for f, z in enumerate(FLOORS):
        row(m, w, places, z+.95, 1.95, face, f)
    if not top:
        return
    w.panel(w.length/2, 28.1, w.length, 6, TERRA, .06)
    for i, (s, width) in enumerate(places):
        arched(m, w, s, 29.75, min(1.45, width), 2.5, (face, i, 6), .11)
        if m.detail:
            w.panel(s, 28.55, min(1.45, width)+.5, .95, PALE, .16)
            for k in (-.5, 0, .5):
                w.panel(s+k, 28.65, .13, .72, SHADE, .19)
    w.panel(w.length/2, 28.12, w.length, .3, PALE, .2)
    if m.detail:
        w.panel(w.length/2, 32.5, w.length, .22, PALE, .16)


def ledge(m, ring, z, out, h=.55, run=1.18, skip=(), rim=.35, drop=1.05):
    """An overhanging bracketed cornice, open to the roof inside."""
    count = len(ring)
    faces = m.walls(ring)
    outer = []
    for i in range(count):
        a, b = faces[i-1], faces[i]
        x, y = ring[i]
        oa = 0 if (i-1) % count in skip else out
        ob = 0 if i in skip else out
        outer.append((x+a.sn*oa+b.sn*ob, y-a.cs*oa-b.cs*ob))
    m.sides(outer, z, outer, z+h, CORNICE)
    inner = [(x-a.sn*(0 if (i-1) % count in skip else rim)-b.sn*(0 if i in skip else rim),
              y+a.cs*(0 if (i-1) % count in skip else rim)+b.cs*(0 if i in skip else rim))
             for i, ((x, y), a, b) in enumerate(zip(ring, [faces[-1]]+faces[:-1], faces))]
    m.cap(outer, z+h, ROOF, [inner[::-1]])
    # Soffits, one quad per edge so that nothing crosses the recessed roof.
    for i in range(count):
        if i not in skip:
            j = (i+1) % count
            m.quad((*outer[i], z), (*ring[i], z), (*ring[j], z), (*outer[j], z), CORNICE)
    m.sides(inner[::-1], z+h-drop, inner[::-1], z+h, SHADE)
    m.cap(inner, z+h-drop, ROOF)
    if m.detail:
        for i, w in enumerate(faces):
            if i in skip:
                continue
            n = max(1, round(w.length/run))
            for j in range(n):
                s = w.length*(j+.5)/n
                x, y = w.xy(s, out*.42)
                m.box(x, y, z-.42, .32, out*.84, .42, BRACKET, w.angle, top=False)


def pairs(length, n, width=1.35, pad=1.7):
    return [(pad+(length-2*pad)*i/(n-1), width) for i in range(n)]


def grouped(length):
    """One near each end, with pairs between them."""
    out = [(1.75, 1.55)]
    span = length-5.8
    for i in range(3):
        c = 2.9+span*(i+.5)/3
        out += [(c-.98, 1.4), (c+.98, 1.4)]
    return out+[(length-1.75, 1.55)]


FRONT = [(1.9, 1.75), (4.95, 1.2), (7.55, 1.1), (10.15, 1.2), (13.2, 1.75)]


def escape(m, w, s):
    """Fire stairs climb from the garden parapet to the top balcony."""
    levels = (11.9, 15.4, 19, 22.4, 25.9, 28.7)
    for i, z in enumerate(levels[:-1]):
        if not m.detail:
            w.panel(s, z-.1, 3, .22, IRON, .5)
            continue
        w.box(s, z-.1, 3, 1.05, .12, IRON, .55)
        if m.detail:
            for h in (.5, .98):
                m.wire(w.pt(s-1.5, z+h, 1.08), w.pt(s+1.5, z+h, 1.08), .035, IRON)
            d = 1 if i % 2 else -1
            for q in (.45, .95):
                m.wire(w.pt(s-d*1.1, z, q), w.pt(s+d*1, levels[i+1], q), .05, IRON)


def balcony(m, w, s, length, z=28.7, deep=1.15):
    w.box(s, z-.25, length, deep, .3, PALE, deep/2)
    if m.detail:
        w.box(s, z+.85, length, .2, .14, PALE, deep-.1)
        n = int(length/.42)
        for i in range(n):
            w.panel(s-length/2+length*(i+.5)/n, z+.05, .17, .8, PALE, deep-.06)
        w.panel(s, z+.05, length, .8, SHADE, deep-.16)
    else:
        w.box(s, z+.05, length, .16, .94, TERRA, deep-.1)


def pediment(m, w, s, width, arch=False):
    z = 11.45
    if not m.detail:
        w.panel(s, z, width+.7, .3, PALE, .2)
        return
    w.box(s, z, width+.9, .3, .16, PALE, .15)
    if arch:
        for i in range(4):
            p, q = (pi*(i/4), pi*((i+1)/4))
            m.tri(w.pt(s, z+.16, .2), w.pt(s-cos(p)*(width/2+.35), z+.16+.62*sin(p), .2),
                  w.pt(s-cos(q)*(width/2+.35), z+.16+.62*sin(q), .2), TERRA)
            m.tri(w.pt(s, z+.16, .2), w.pt(s+cos(p)*(width/2+.35), z+.16+.62*sin(p), .2),
                  w.pt(s+cos(q)*(width/2+.35), z+.16+.62*sin(q), .2), TERRA)
    else:
        m.tri(w.pt(s-width/2-.45, z+.16, .24), w.pt(s+width/2+.45, z+.16, .24), w.pt(s, z+.86, .24), TERRA)
    for t in (-1, 1):
        w.panel(s+t*(width/2+.2), 9.15, .24, 2.3, TERRA, .1)


def wilshire(m):
    """The E of 1928. Cornice lines, wings and roof houses follow the survey."""
    # One continuous roof outline. Edges run counterclockwise from the southwest.
    e = [(-12.6, -15.1), (63.5, -15.1), (63.5, .6), (61.9, .6), (61.9, 23.95), (46.8, 23.95), (46.8, .4),
         (30.8, .4), (30.8, 4.8), (20.2, 4.8), (20.2, .4), (4.1, .4), (4.1, 23.95), (-11, 23.95),
         (-11, .6), (-12.6, .6)]
    ring = [at(*p) for p in e]
    m.sides(ring, 7.6, ring, 34, BRICK)
    body = [e[i] for i in (0, 1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15)]
    ledge(m, [at(*p) for p in body], 33.92, 1.55, .58, skip=(0,))
    faces = m.walls(ring)
    for i, kind in ((4, 0), (12, 1)):
        w = faces[i]
        facade(m, w, FRONT, 20+kind)
        balcony(m, w, 7.55, 7.7)
        escape(m, w, 7.55)
        for j, (s, width) in enumerate(FRONT):
            if j in (0, 2, 4):
                pediment(m, w, s, width, j == 2)
    for i in (3, 5, 11, 13):
        facade(m, faces[i], grouped(faces[i].length), 30+i)
    for i in (6, 10):
        facade(m, faces[i], pairs(faces[i].length, 6), 50+i, corners=False)
    for i in (1, 15):
        w = faces[i]
        places = [(1.7, 1.4), (4.8, 1.3), (w.length/2, 1.1), (w.length-4.8, 1.3), (w.length-1.7, 1.4)]
        facade(m, w, places, 70+i)
        escape(m, w, w.length/2)
        balcony(m, w, w.length/2, 7.4)
    # The service side keeps its unpainted brick.
    south = side(m, (-12.6, -15.1), (63.5, -15.1))
    south.panel(south.length/2, 8, south.length, 20.1, REAR, .03)
    south.panel(south.length/2, 28.1, south.length, .5, TERRA, .08)
    for f, z in enumerate(FLOORS+(29.3,)):
        for i, (s, width) in enumerate(pairs(south.length, 22, 1.4, 2.1)):
            if m.detail or lit(90, i, f) or i % 2 == 0:
                pane(m, south, s, z+.95, width if m.detail or lit(90, i, f) else 1.9, 1.9, (90, i, f), False)

    # Central pavilion, one storey above the wings.
    c = [(20.2, -4), (30.8, -4), (30.8, 4.8), (20.2, 4.8)]
    centre = [at(*p) for p in c]
    m.sides(centre, 28.1, centre, 39.3, TERRA)
    ledge(m, centre, 39.18, 1.5, .55, 1.1, skip=(0,), drop=.7)
    front, left, right = m.walls(centre)[2], m.walls(centre)[1], m.walls(centre)[3]
    bays = [(2.35, 1.3), (5.3, 1.3), (8.25, 1.3)]
    facade(m, front, bays, 80, top=False)
    for w, k in ((faces[7], 81), (faces[9], 82)):
        facade(m, w, [(w.length/2, 1.2)], k, top=False)
    balcony(m, front, 5.3, 9.4, 28.9)
    for i, (s, width) in enumerate(bays):
        pane(m, front, s, 30, width, 1.75, (83, i, 7))
        arched(m, front, s, 33.75, 1.6, 3.75, (84, i, 8), .1)
    for w, k in ((left, 85), (right, 86)):
        arched(m, w, w.length-2.2 if w is left else 2.2, 33.75, 1.6, 3.75, (k, 1, 8), .1)
    for w in (front, left, right):
        w.panel(w.length/2, 32.35, w.length, .35, PALE, .13)
        if m.detail:
            w.panel(w.length/2, 38.1, w.length, .22, PALE, .12)
            for s in ([.45, 3.82, 6.78, w.length-.45] if w is front else [.45, w.length-.45]):
                w.panel(s, 32.7, .55, 5.4, PALE, .1)

    # Roof apartments and equipment houses on the service side.
    for box, z, wall, roof in (((-3, -15.1, 6.7, -.5), 36.95, STUCCO, ROOF), ((6.7, -15.1, 16.6, -7.6), 36.8, STUCCO, ROOF),
                               ((16.6, -15.1, 31.2, -4), 40.2, STUCCO, ROOF), ((31.2, -15.1, 53.7, -7.6), 36.6, STUCCO, DECK),
                               ((46.4, -7.6, 53.7, -.6), 37.25, STUCCO, ROOF), ((26.8, -6.9, 31.7, -.4), 42.7, CROWN, DECK)):
        block(m, *box, 33.4, z, wall, roof)
    m.box(*at(30.6, -4.6), 42.7, 2.4, 3.6, 1.15, metal("aeb2ae"), bottom=False)
    x, y = at(2, -10.4)
    m.box(x, y, 36.95, 7.2, 7, .12, GREEN, bottom=False)
    m.column(x, y, 37.07, 2.35, .16 if not m.detail else .5, PALE, 14 if m.detail else 8)
    for e0, n0 in ((-6.6, 15.4), (57.4, 15.4)):
        m.box(*at(e0, n0), 33.4, 3, 2.2, 2.9, SHADE, top=ROOF, bottom=False)
        m.box(*at(.8 if e0 < 0 else 50.1, 19.2), 33.4, 1.3, 1.3, 3, PALE, bottom=False)
    for i, wall in enumerate((side(m, (-3, -.5), (-3, -15.1)), side(m, (53.7, -15.1), (53.7, -.6)))):
        for j in range(3):
            pane(m, wall, 2.6+4.4*j, 34.7, 1.6, 1.5, (95, i, j), False)
    flag(m, *at(25.5, 2), 39, 46.6, 3.2)


def flag(m, x, y, z, top, w, colors=("b84a45", "f2efe8", "3b4a70")):
    m.beam((x, y, z), (x, y, top), .075, metal("d9d8d2"), 5 if m.detail else 3)
    cloth(m, (x, y, top-.15), (x+w, y+.5, top-.35), w*.58, colors)


def cloth(m, a, b, drop, colors):
    """A small two-sided flag in broad bands, without emblems."""
    red, white, blue = colors
    n = 5 if m.detail else 1
    def pt(u, v):
        return tuple(p+(q-p)*u for p, q in zip(a, b))[:2]+(a[2]+(b[2]-a[2])*u-v*drop,)
    for i in range(n):
        tint = white if i % 2 else red
        q = [pt(0, (i+1)/n), pt(1, (i+1)/n), pt(1, i/n), pt(0, i/n)]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)
    if blue:
        q = [pt(0, .5), pt(.4, .5), pt(.4, 0), pt(0, 0)]
        for sign, order in ((.03, 1), (-.03, -1)):
            p = [(x, y-sign, z) for x, y, z in q]
            m.quad(*p[::order], blue)


def awning(m, w, s, z, width, rise, deep, dark, base=0):
    """A striped dome on a shopfront arch."""
    n = 9 if m.detail else 3
    rows = (0, .5, 1) if m.detail else (0, 1)
    def p(i, t):
        a, v = pi*i/n, t*pi/2
        return w.pt(s-width/2*cos(a)*cos(v), z+rise*sin(v), base+.1+deep*sin(a)*cos(v))
    for i in range(n):
        tint = (dark if i % 2 else WHITE) if m.detail else (WHITE if i % 2 else dark)
        for t, u in zip(rows, rows[1:]):
            if u == 1:
                m.tri(p(i, t), p(i+1, t), p(i, 1), tint)
            else:
                m.quad(p(i, t), p(i+1, t), p(i+1, u), p(i, u), tint)


def arcade(m, w, n, entry=None, key=0):
    """Round shopfront arches with a small blind arch at every pier."""
    pitch = w.length/n
    w.panel(w.length/2, -.8, w.length, 1.25, SHADE, .1)
    w.panel(w.length/2, 6.65, w.length, .32, PALE, .16)
    if m.detail:
        w.panel(w.length/2, 8.78, w.length, .22, PALE, .16)
        w.panel(w.length/2, 7.35, w.length, .16, SHADE, .12)
    for i in range(n):
        s = pitch*(i+.5)
        if i == entry:
            continue
        if m.detail:
            w.arch(s, .1, 3.75, 5.85, PALE, .09, 8)
        w.arch(s, .1, 3.3, 5.55, SHOP, .14, 8 if m.detail else 3)
        if (i*3+key) % 5 != 2:
            w.panel(s, .75, 2.55, 2.5, warm("9c8259"), .18)
            if m.detail:
                for t in (-.65, .65):
                    w.panel(s+t, .75, .09, 2.5, IRON, .21)
        awning(m, w, s, 3.75, 3.6, 1.95, 1.35, BLACK)
        if m.detail:
            w.panel(s, 7.62, pitch*.56, .95, PALE, .13)
            w.panel(s, 7.75, pitch*.48, .69, TERRA, .16)
    for i in range(n+1 if m.detail else 0):
        s = min(max(pitch*i, .5), w.length-.5)
        if entry is not None and i in (entry, entry+1):
            s += -.55 if i == entry else .55
        w.arch(s, .5, .95, 3.15, SHADE, .11, 5)
        for t in (-.82, .82):
            if .2 < s+t < w.length-.2:
                w.box(s+t, .25, .36, .4, 3.9, PALE, .16)
        w.panel(s, 4.75, 1, 1.5, PALE, .12)


def podium(m):
    wall = [at(*p) for p in ((-12.8, -15.1), (63.6, -15.1), (63.6, 24.6), (-12.8, 24.6))]
    m.sides(wall, -.8, wall, 9, TERRA)
    inner = outline(-12.4, -14.9, 63.2, 24.2)
    m.cap(wall, 9, PALE, [inner[::-1]])
    m.sides(inner[::-1], 7.8, inner[::-1], 9, PALE)
    m.cap(inner, 7.8, DECK)
    _, east, north, west = m.walls(wall)
    arcade(m, north, 13, 6, 1)
    arcade(m, east, 7, None, 2)
    arcade(m, west, 7, None, 4)
    # The entrance: a tall arch, flanking columns and a broken pediment.
    s = north.length/2
    north.box(s, -.5, 6.3, .7, 9.9, TERRA, .35)
    north.arch(s, .1, 3.9, 6.5, PALE, .74, 8 if m.detail else 4)
    north.arch(s, .1, 3.4, 6.15, SHOP, .78, 8 if m.detail else 4)
    north.panel(s, .1, 2.3, 3, warm("b0905e"), .82)
    for d in (-1, 1):
        m.column(*north.xy(s+d*2.4, 1), .1, .26, 5.1, PALE, 8 if m.detail else 5)
        a, b, c = north.pt(s+d*3.4, 9.4, .85), north.pt(s+d*.55, 9.4, .85), north.pt(s+d*.75, 10.55, .85)
        back = [(*north.xy(s+d*q, .05), z) for q, z in ((3.4, 9.4), (.55, 9.4), (.75, 10.55))]
        tri = (a, b, c) if d < 0 else (b, a, c)
        m.tri(*tri, TERRA)
        top = (a, c, back[2], back[0]) if d < 0 else (c, a, back[0], back[2])
        m.quad(*top, PALE)
    if m.detail:
        north.box(s, 5.25, 4.6, 2.1, .32, IRON, 1.75)
        for d in (-1, 1):
            m.wire(north.pt(s+d*2.1, 5.55, 2.7), north.pt(s+d*2.1, 8, .8), .04, IRON)
    m.light(*north.xy(s, 2.5), 3.4, 9, "ffcf8c")
    for q in (12, 23, 53.4, 64.4):
        m.light(*north.xy(q, 2), 2.6, 8, "ffcf8c")
    # Four angled banner poles over the front door arches.
    for i, e in enumerate((13.7, 19.7, 31.7, 37.6)):
        x, y = at(e, 24.6)
        m.beam((x, y, 8.6), (x, y-2.5, 12.2), .06, metal("dad8d0"), 4 if m.detail else 3)
        colors = (("b84a45", "f2efe8", "3b4a70"), ("f2efe8", "f2efe8", None), ("b84a45", "f2efe8", None))[i % 3]
        cloth(m, (x, y-2.4, 12.05), (x+.35, y-.9, 9.9), 1.7, colors)
    # Garden terrace between the wings.
    block(m, 16.2, 12.9, 33.2, 20.4, 7.8, 10.2, glass("56645f"), COPPER)
    m.box(*at(21.4, 10.1), 7.8, 9, 5, .1, GREEN, bottom=False)
    for e0, e1, n0 in ((5.5, 19, 22.9), (31.5, 45.5, 22.9)):
        m.box(*at((e0+e1)/2, n0), 7.8, e1-e0, 1, 1.75, GREEN, bottom=False)
    if m.detail:
        for i in range(7):
            m.box(*at(33.4+i*1.75, 7.2), 10.25, .22, 6.4, .18, IRON, bottom=False)
        for e in (33.4, 43.9):
            for n in (4.4, 10):
                m.box(*at(e, n), 7.8, .2, .2, 2.45, IRON, top=False, bottom=False)
    for e, n in ((7.6, 20.4), (17.5, 5.6), (33.4, 5.4), (43.7, 20.2)):
        m.column(*at(e, n), 7.8, .55, 3.2, GREEN, 7 if m.detail else 5, .1)


def link(m):
    """Low kitchens, the porte-cochere and the vaulted bridge."""
    for box, z in (((-12.9, -28.7, 30.3, -15.1), 6.5), ((30.3, -28.6, 63.6, -15.1), 6.4)):
        block(m, *box, -1, z, CONCRETE, DECK)
    block(m, -12.9, -28.7, 8, -28.2, 6.5, 8.6, CONCRETE, PALE)
    block(m, -12.9, -28.2, -12.3, -15.1, 6.5, 8.6, CONCRETE, PALE)
    block(m, -12.3, -17.2, 63.6, -15.1, 6.4, 8.1, CONCRETE, PALE)
    m.box(*at(47, -28.3), 6.4, 33, 1.1, 1.15, GREEN, bottom=False)
    m.box(*at(-4.5, -28.9), 5.9, 16, 1, 1.7, GREEN, bottom=False)
    block(m, 8.2, -28.9, 25.6, -23.4, 6.5, 11.3, PALE, COPPER)
    for e, n, w, d, h, tint in ((-4, -22.2, 7.4, 1.8, 2.9, metal("bfc3bd")), (0, -19, 4.6, 2.4, 2.2, COPPER),
                                (14, -20, 8, 3, 2.4, COPPER), (42.4, -22.4, 2.2, 2.2, 1.3, metal("c5c6be")),
                                (45.7, -22.4, 2.2, 2.2, 1.3, metal("c5c6be"))):
        if m.detail or w > 4:
            m.box(*at(e, n), 6.5, w, d, h, tint, bottom=False)
    # Drive under the connector, open from Rodeo to El Camino.
    m.box(*at(25.5, -35.5), -.05, 77.4, 13.4, .12, PAVING, bottom=False)
    roof = outline(3.5, -42.3, 30.3, -28.7)
    well = outline(11.9, -38.2, 22, -32.8)
    m.sides(roof, 5.2, roof, 8.4, CONCRETE)
    m.cap(roof, 8.4, COPPER, [well[::-1]])
    m.cap(roof[::-1], 5.2, washed("e8d7b4"))
    ridge = [at(e, -35.5) for e in (14.5, 19.4, 19.4, 14.5)]
    m.prism(well, 8.4, 10.7, glass("6d807f"), cap=False, roof=ridge)
    if m.detail:
        for a, b in zip(well, ridge):
            m.wire((*a, 8.45), (*b, 10.75), .07, SASH)
        for e in (14.4, 16.9, 19.4):
            for n in (-38.2, -32.8):
                m.wire((*at(e, n), 8.45), (*at(e, -35.5), 10.75), .05, SASH)
    for e in (4.2, 12.7, 21.2, 29.6):
        for n in (-41.4, -29.5):
            m.box(*at(e, n), -.2, 1, 1, 5.4, PALE, top=False, bottom=False)
    for e in (8.4, 17, 25.4):
        m.light(*at(e, -35.4), 4.2, 8, "ffd296")
    # Barrel-vaulted bridge at second-floor level.
    n = 8 if m.detail else 4
    arc = [(27.5-1.5*cos(pi*i/n), 9.9+1.75*sin(pi*i/n)) for i in range(n+1)]
    arc = [(26, 8.4)]+arc+[(29, 8.4)]
    for (e0, z0), (e1, z1) in zip(arc, arc[1:]):
        m.quad((*at(e0, -43), z0), (*at(e0, -15.2), z0), (*at(e1, -15.2), z1), (*at(e1, -43), z1), washed("e9e5dc"))
    # Iron gates and lantern posts at each street.
    for e in (-12.1, 62.5):
        n0, n1 = (-41.4, -30) if e > 0 else (-41.4, -30.6)
        for n in (n0, n1):
            m.box(*at(e, n), -.7, .7, .7, 7, IRON, bottom=False)
            m.box(*at(e, n), 6.3, .55, .55, .95, warm("d7b27a"), top=IRON, bottom=False)
        m.box(*at(e, (n0+n1)/2), 5.7, .25, n1-n0, .3, IRON)
        if m.detail:
            for d in range(-3, 4):
                if d:
                    t = d*.5+(2 if d > 0 else -2)
                    m.wire((*at(e, (n0+n1)/2+t*1.35), 0), (*at(e, (n0+n1)/2+t*1.35), 4.2), .04, IRON)
        m.light(*at(e+(1.5 if e < 0 else -1.5), -35.5), 5, 7, "ffcf8c")


def bow(w, s0, s1, out, bulge, n):
    return [w.xy(s0+(s1-s0)*i/n, out+bulge*sin(pi*i/n)) for i in range(n+1)]


def strip(m, path, z0, z1, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)


def bay(m, w, s0, s1, key, first, high=11):
    """A bowed window stack. Upper storeys carry scalloped balconies.

    `first` is the lowest slab with a balcony deep enough to read as one."""
    n = 4 if m.detail else 2
    a, b = s0+.3, s1-.3
    curve = bow(w, a, b, .04, .5, n)
    strip(m, curve, SLABS[0], SLABS[min(first, high)], TOWER_GLASS)
    if first < high:
        w.panel((a+b)/2, SLABS[first], b-a, SLABS[high]-SLABS[first], TOWER_GLASS, .05)
    for f in range(1, high):
        z, deep = SLABS[f], f >= first
        path = bow(w, s0+.08, s1-.08, 1.02, .72, n) if deep else bow(w, a, b, .1, .56, n)
        if deep or m.detail:
            strip(m, path, z-.24, z+(.1 if deep else .14), SLAB)
        if deep:
            for level, turn in ((z+.1, 1), (z-.24, -1)):
                ends = [w.xy(s0+.08, 0)]+path+[w.xy(s1-.08, 0)]
                if m.detail:
                    m.cap(ends[::turn], level, SLAB)
        if m.detail:
            for h in ((.95,) if deep else ()):
                strip(m, path, z+h, z+h+.11, IRON)
    for f in range(high):
        if lit(key, 3, f):
            z = SLABS[f]+.35
            h = SLABS[f+1]-SLABS[f]-.75
            if f < first:
                if not m.detail:
                    w.panel((a+b)/2+(.8 if f % 2 else -.8), z, 1.45, h, lamp(key, 3, f), .5)
                    continue
                c = bow(w, a, b, .09, .5, 4)
                strip(m, c[1:3] if f % 2 else c[2:4], z, z+h, lamp(key, 3, f))
            else:
                w.panel((a+b)/2+(.8 if f % 2 else -.8), z, 1.45, h, lamp(key, 3, f), .1)


def beverly(m):
    """The 1971 slab. Eighteen 4.2 m bays, a blind lift shaft and a recessed crown."""
    e = [(-12.6, -64.45), (63.25, -64.45), (63.25, -44.5), (29.6, -44.5), (29.6, -42.95), (4.3, -42.95),
         (4.3, -44.5), (-12.6, -44.5)]
    core = [at(*p) for p in e]
    m.prism(core, -1.6, SLABS[-1], CONCRETE, cap=False)
    # Two-storey base. Its wall also carries the striped canopies on the drive.
    block(m, 30.3, -44.5, 63.3, -42.3, -1.6, 8.3, CONCRETE, DECK)
    block(m, -12.6, -44.5, 4.3, -42.3, -1.6, 8.3, CONCRETE, DECK)
    m.box(*at(46.8, -42.4), 8.2, 32.4, .8, 1, GREEN, bottom=False)
    base = side(m, (63.3, -42.3), (30.3, -42.3))
    for i in range(7):
        s = 5.2+i*4.2
        base.panel(s, .3, 2.7, 3.5, warm("a88f64"), .06)
        awning(m, base, s, 3.7, 3.4, 1.9, 1.7, BLUE)
        if m.detail:
            base.panel(s, .3, .1, 3.5, SASH, .1)
    # Bay edges are the low points between the surveyed balcony scallops.
    south = side(m, (-12.6, -64.45), (63.25, -64.45))
    edges = [62.95-4.2*k for k in range(19)][::-1]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        if 4 <= i <= 6:
            continue
        bay(m, south, max(a, -12.5)+12.6, b+12.6, 110+i, 5 if i < 4 else 2)
    shaft = side(m, (4.2, -64.45), (16.7, -64.45))
    if m.detail:
        for t in (4.2, 8.35):
            shaft.panel(t, 1, .12, 43, SLAB, .05)
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        centre = 5 <= i <= 9
        if i == 4:
            continue
        w = side(m, (29.6, -42.95), (4.3, -42.95)) if centre else side(m, (63.25, -44.5), (-12.6, -44.5))
        e0 = 29.6 if centre else 63.25
        bay(m, w, e0-b if not (centre and i == 9) else .25, e0-max(a, -12.5), 140+i, 7)
    # Broad piers read continuously between the bowed windows.
    for w, e0, items in ((south, -12.6, edges), ):
        for x in items:
            if not 5 < x < 16:
                s = min(max(x-e0, .3), w.length-.3)
                if m.detail:
                    w.box(s, -1, .62, .75, 45.4, CONCRETE, .3, top=False)
                else:
                    w.panel(s, 0, .62, 44.4, CONCRETE, .6)
    for x in edges:
        centre = 4.4 < x < 29.4
        n = -42.95 if centre else -44.5
        if not m.detail:
            x = max(x, -12.2)
            side(m, (x+.31, n+.6), (x-.31, n+.6)).panel(.31, 8.3, .62, 36, CONCRETE, 0)
            continue
        m.box(*at(max(x, -12.2), n+.3), 8.3, .62, .75, 36, CONCRETE, top=False, bottom=False)
    # End walls: a balcony stack between plain concrete fields.
    for w, k in ((side(m, (-12.6, -44.5), (-12.6, -64.45)), 170), (side(m, (63.25, -64.45), (63.25, -44.5)), 171)):
        s = w.length/2
        w.panel(s, 8.6, 6.1, 35.5, TOWER_GLASS, .05)
        for f in range(1, 11):
            z = SLABS[f]
            if f >= 6 and not m.detail:
                w.panel(s, z-.24, 6.5, .34, SLAB, 1.4)
            elif f >= 6:
                w.box(s, z-.24, 6.5, 1.4, .34, SLAB, .7)
                if m.detail:
                    for h in (.52, 1):
                        w.panel(s, z+h, 6.5, .11, IRON, 1.4)
            else:
                w.panel(s, z-.24, 6.1, .38, SLAB, .1)
            for t in (-8, 8):
                if m.detail or lit(k+t, 2, f):
                    w.panel(s+t, z+.8, 1.1, 1.6, lamp(k, 2, f) if lit(k+t, 2, f) else TOWER_GLASS, .06)
            if lit(k, 5, f):
                w.panel(s+1.4, z+.3, 2.2, 2.3, lamp(k, 5, f), .1)
        for t in (-1.55, 1.55):
            w.panel(s+t, 8.6, .3, 35.5, CONCRETE, .12)
    crown(m)


def crown(m):
    def around(dx, dn, mid):
        """The plan enlarged, retaining the wider centre on the drive side."""
        return [at(*p) for p in ((-12.6-dx, -64.45-dn), (63.25+dx, -64.45-dn), (63.25+dx, -44.5+dn),
                                 (29.8+mid, -44.5+dn), (29.8+mid, -42.95+dn), (4.1-mid, -42.95+dn),
                                 (4.1-mid, -44.5+dn), (-12.6-dx, -44.5+dn))]
    rim = around(1.5, 2.05, 1)
    m.prism(rim, 44.15, 44.5, SLAB, cap=SLAB, bottom=True)
    if m.detail:
        for w in m.walls(rim):
            for z in (45, 45.5):
                w.panel(w.length/2, z, w.length, .1, IRON, -.06)
    glassy = around(-.6, -.6, 0)
    m.sides(glassy, 44.5, glassy, 47.35, TOWER_GLASS)
    for j, w in enumerate(m.walls(glassy)):
        n = max(1, round(w.length/4.2))
        if w.length < 3:
            continue
        for i in range(n+1):
            s = min(max(w.length*i/n, .35), w.length-.35)
            w.panel(s, 44.5, .62, 2.85, CONCRETE, .1)
            if i < n and lit(180+j, i, 5):
                w.panel(w.length*(i+.5)/n, 44.75, 1.9, 2.1, lamp(180+j, i, 5), .06)
    eave, top = around(1.3, .65, .5), around(.85, .3, .35)
    m.prism(eave, 47.35, 47.6, SLAB, cap=False, bottom=True)
    m.sides(eave, 47.6, top, 50.5, CROWN)
    inner = around(.35, -.2, -.15)
    m.cap(top, 50.5, SLAB, [inner[::-1]])
    m.sides(inner[::-1], 49.4, inner[::-1], 50.5, CROWN)
    m.cap(inner, 49.4, "c3c5c1")
    block(m, 2.6, -60.7, 13.2, -50.6, 49.4, 53.85, SHADE, "a9aba5")
    screen = outline(13.2, -60.7, 22.8, -50.6)
    m.sides(screen, 49.4, screen, 53, CROWN)
    m.sides(screen[::-1], 49.4, screen[::-1], 53, CROWN)
    block(m, 14.2, -59.8, 20.9, -53.5, 49.4, 53.2, metal("d6d8d3"), metal("e1e2dc"))
    if m.detail:
        for e in (16, 19.2):
            m.column(*at(e, -56.6), 53.2, 1.15, .3, metal("8d9392"), 10)
    block(m, 30.4, -59, 39.9, -54.6, 49.4, 52.75, CROWN, "b2b4ae")
    block(m, 32.6, -50.2, 38.8, -47.9, 49.4, 51.5, metal("b9bcb6"))


def pool(m):
    """Raised terrace with two tiled cabana ranges and the pool between them."""
    block(m, 27, -90.4, 63.5, -66.9, -1.8, 7.5, CONCRETE, "d9cfbd")
    for e0, e1 in ((27, 35), (56, 63.5)):
        block(m, e0+.3, -90.1, e1-.3, -68.9, 7.5, 10.1, washed("e6cfab"), False)
        eave = outline(e0, -90.4, e1, -68.6)
        mid = (e0+e1)/2
        ridge = [at(*p) for p in ((mid, -87), (mid, -87), (mid, -72), (mid, -72))]
        m.prism(eave, 10.05, 11.95, TILE, cap=False, roof=ridge)
        w = side(m, (e0+.3, -68.9), (e0+.3, -90.1)) if e0 > 50 else side(m, (e1-.3, -90.1), (e1-.3, -68.9))
        for i in range(6 if m.detail else 0):
            w.panel(1.9+i*3.45, 7.6, 1.7, 2.1, lamp(i, 3, 4) if lit(i, 9, 3) else PANE, .05)
    # Free-form basin. The outline is an estimate inside the laser-return void.
    basin = [at(*p) for p in ((39.8, -84), (41.2, -85.6), (45, -85.4), (48.5, -84.9), (51.6, -84), (50.4, -82.2),
                              (47.6, -80.8), (45, -80.7), (42.8, -82))]
    cx, cy = at(45.6, -83.3)
    m.cap([(cx+(x-cx)*1.12, cy+(y-cy)*1.22) for x, y in basin], 7.56, SLAB)
    m.cap(basin, 7.62, water("39b8c8"))
    m.box(*at(45.5, -88.9), 7.5, 20.6, 1.9, 1.9, GREEN, bottom=False)
    m.box(*at(54.9, -81), 7.5, 1.1, 13, 1.7, GREEN, bottom=False)
    if m.detail:
        for i in range(5):
            for j in range(3):
                m.box(*at(38.4+i*3.2, -70.9-j*2.9), 7.5, .8, 2, .35, WHITE, bottom=False)
        for w in m.walls(outline(27, -90.4, 63.5, -66.9))[:2]:
            for i in range(round(w.length/4.5)):
                w.panel(2.4+i*4.5, 1.3, 2.4, 4.4, PANE, .05)
    m.light(*at(45.5, -83), 8.3, 7, "8fe4ee")


def build(m):
    podium(m)
    wilshire(m)
    link(m)
    beverly(m)
    pool(m)
