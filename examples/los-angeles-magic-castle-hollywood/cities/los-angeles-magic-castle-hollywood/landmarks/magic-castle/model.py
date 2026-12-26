"""The Magic Castle, Hollywood. +Y is north and Franklin Avenue lies to the south.

Zero is the pavement at the east entrance. The real drive climbs about four
metres around the west side. The model keeps its base flat.
"""
from math import cos, sin, tau
from art import circle, glass, lit, metal, shingle, warm, washed

OUTLINE = [(-17.2, 9), (-17.2, 1.8), (-8.8, -7.1), (-7.7, -9.5), (8.7, -9.5),
           (11.3, -8.9), (14.8, -6.1), (15.95, -1), (15.7, .6), (13.8, .6), (13.8, 5.8), (12.6, 8.7),
           (10.2, 11.5), (3.6, 13.3), (-12, 13.3), (-12, 9)]
PLACE = dict(
    name="Magic Castle", at=[-118.34179409, 34.10456394], angle=0,
    group="attraction", view=[1.5, -1, 7.2, 20.15, 63, -38], detail=60,
    replace=[OUTLINE],
    lot=dict(
        ground=[(-18.2, 14.3), (-18.2, 1.3), (-9.6, -8), (-8.4, -10.9), (9, -10.9),
                (11.8, -10.1), (15.5, -7), (16.4, -1.5), (16.2, 1), (14.4, 1.1), (14.4, 6),
                (12.2, 14.3)],
        surface="plaza",
    ),
)

STUCCO = "77787b"
SHADE = "616266"
SLATE = "434448"
CREAM = "e3d6b4"
STONE = "c9bb98"
OXBLOOD = "85413f"
ROOF = shingle("3d4048")
DECK = "a9a69f"
IRON = metal("d9d9d4")
DARK = metal("2c2f33")
PANE = glass("34424f")
GLOW = warm("ffcf8c")
GLOBE = lit("ffe2ae")


def spire(m, x, y, z, h, r=.13):
    """Finial. The overview keeps the same tip."""
    m.column(x, y, z, r, h, IRON, 6 if m.detail else 3, .03, cap=False)
    if m.detail:
        m.ellipsoid(x, y, z+h*.36, r*1.8, r*1.8, r*1.5, IRON, 6, 4)
        m.box(x, y, z+h*.7, .5, .07, .08, IRON)
        m.box(x, y, z+h*.7, .07, .5, .08, IRON)


def globe(m, x, y, z, r=.2):
    m.ellipsoid(x, y, z, r, r, r, GLOBE, 6 if m.detail else 4, 4 if m.detail else 2)


def facets(m, x, y, r, n, start=0, end=tau):
    p = [(x+r*cos(start+(end-start)*i/n), y+r*sin(start+(end-start)*i/n)) for i in range(n+1)]
    return [m.wall(a, b) for a, b in zip(p, p[1:])]


def lattice(m, w, z, h, out=.05, step=.62):
    """Pierced balustrade, dark red openings between pale bars."""
    w.panel(w.length/2, z, w.length, h, OXBLOOD, out)
    if not m.detail:
        w.panel(w.length/2, z+h-.18, w.length, .18, CREAM, out+.05)
        return
    n = max(1, round(w.length/step))
    for i in range(n):
        s = (i+.5)*w.length/n
        w.panel(s, z, .13, h, CREAM, out+.05)
    for t in (0, h-.16):
        w.panel(w.length/2, z+t, w.length, .16, CREAM, out+.07)


def sash(m, w, s, z, width, h, light=False, lights=2, out=.06):
    """Flat window with a pale surround."""
    if m.detail:
        w.panel(s, z-.14, width+.34, h+.3, CREAM, out)
        w.box(s, z-.24, width+.5, .3, .13, CREAM, out+.05)
    if m.detail or not light:
        w.panel(s, z, width, h, PANE, out+.05)
    if light:
        # One occupied room fills one sash, never the full bay.
        w.panel(s-width/2+width/lights/2, z, width/lights-.05, h, GLOW, out+.1)
    if m.detail:
        for i in range(1, lights):
            w.panel(s-width/2+width*i/lights, z, .1, h, CREAM, out+.14)
        w.panel(s, z+h*.68, width, .08, CREAM, out+.13)


def arched(m, w, s, z, width, h, tint, out=.06, frame=CREAM):
    n = 8 if m.detail else 4
    if m.detail and frame:
        w.arch(s, z-.12, width+.36, h+.3, frame, out, n)
    w.arch(s, z, width, h, tint, out+.05, n)


def house(m):
    """Three storeys below a cut mansard, measured crest 12.5 m."""
    m.box(3.35, 2.1, 0, 18.1, 13.4, 6.7, STUCCO, top=False, bottom=False)
    foot = [(-5.7, -4.6), (12.4, -4.6), (12.4, 8.8), (-5.7, 8.8)]
    top = [(-3.1, -2.5), (9.5, -2.5), (9.5, 6.8), (-3.1, 6.8)]
    for w in m.walls(foot):
        w.box(w.length/2, 6.45, w.length+.3, .55, .36, CREAM)
    m.prism(foot, 6.8, 12, ROOF, cap=False, roof=top)
    m.cap(top, 11.85, DECK)
    for w in m.walls(top):
        w.box(w.length/2, 11.85, w.length+.2, .3, .55, STONE, -.1)
        n = round(w.length/.8) if m.detail else 0
        for i in range(n):
            a, b = w.pt((i+.25)*w.length/n, 12.4, -.1), w.pt((i+.75)*w.length/n, 12.4, -.1)
            m.tri(a, b, w.pt((i+.5)*w.length/n, 12.88, -.1), IRON)
            m.tri(b, a, w.pt((i+.5)*w.length/n, 12.88, -.1), IRON)

    # West wing. Its ridge rises towards the crest, then ends in a spire.
    m.box(-6.9, 6.1, 6.5, 3, 6.6, .5, CREAM, bottom=False)
    a, b = (-8.4, 6.1, 11), (-5.4, 6.1, 12.7)
    c = (-3, 6.1, 12.7)
    s1, s2, n1, n2 = (-8.4, 2.8, 7), (-3, 2.8, 7), (-8.4, 9.4, 7), (-3, 9.4, 7)
    m.tri(n1, s1, a, ROOF)
    m.quad(s1, s2, c, b, ROOF)
    m.tri(s1, b, a, ROOF)
    m.quad(n2, n1, b, c, ROOF)
    m.tri(n1, a, b, ROOF)
    m.column(-5.4, 6.1, 12.5, .34, .5, IRON, 6, .1)
    spire(m, -5.4, 6.1, 12.95, .6)

    # Low north rooms, three and four metres below the eave.
    m.box(3.35, 10, 0, 13.3, 2.8, 6.1, SHADE, top=DECK, bottom=False)
    m.box(-4.3, 12.2, 0, 15.6, 1.8, 4, SHADE, top=DECK, bottom=False)
    w = m.wall((10, 11.4), (-3.3, 11.4))
    w.box(w.length/2, 5.9, w.length+.1, .25, .25, CREAM)
    v = m.wall((3.5, 13.1), (-12.1, 13.1))
    v.box(v.length/2, 3.8, v.length+.1, .25, .25, CREAM)
    for i in range(4):
        if m.detail:
            sash(m, w, 1.9+i*3.1, 4.35, .95, 1.1, light=i == 1)


def dormer(m, a, b, z, eave, peak, back, tip, light=False):
    """Tall gabled window. A to B runs with its face on the right."""
    w = m.wall(a, b)
    L = w.length
    p, r = (lambda s, h, out=0: w.pt(s, h, out)), -back
    m.quad(p(0, z), p(L, z), p(L, eave), p(0, eave), STUCCO)
    m.tri(p(0, eave), p(L, eave), p(L/2, peak-.25), OXBLOOD)
    m.quad(p(L, z), p(L, z, r), p(L, eave, r), p(L, eave), SHADE)
    m.quad(p(0, z, r), p(0, z), p(0, eave), p(0, eave, r), SHADE)
    m.quad(p(L+.12, eave-.1, .12), p(L+.12, eave-.1, r), p(L/2, peak-.12, r), p(L/2, peak-.12, .12), ROOF)
    m.quad(p(-.12, eave-.1, r), p(-.12, eave-.1, .12), p(L/2, peak-.12, .12), p(L/2, peak-.12, r), ROOF)
    # Raking coping carries the outline at both scales.
    for s in (0, L):
        m.beam(p(s, eave-.05, .1), p(L/2, peak, .1), .12, CREAM, 4 if m.detail else 3)
        w.box(s, z, .22, .26, eave-z+.45, CREAM, .06)
        if m.detail:
            m.column(*w.xy(s, .06), eave+.45, .13, .42, CREAM, 4, 0, cap=False)
    sash(m, w, L/2, z+.55, L-.75, eave-z-.95, light, 2, .04)
    w.box(L/2, eave-.18, L+.3, .3, .2, CREAM, .06)
    if m.detail:
        for u in (.3, .5, .7):
            m.beam(p(L*u, eave+.1, .06), p(L/2, peak-.55, .06), .045, CREAM, 3)
    spire(m, *w.xy(L/2, .06), peak-.05, tip-peak+.05, .09)


def dormers(m):
    dormer(m, (-3.55, -4.75), (-1.35, -4.75), 7, 9.8, 11.5, 2.6, 11.95)
    dormer(m, (2.2, -4.75), (4.5, -4.75), 7, 9.85, 12, 2.5, 12.6, True)
    dormer(m, (12.55, 1.75), (12.55, 4.05), 6.9, 9.9, 12, 2.8, 12.6, True)
    dormer(m, (-5.85, 1.1), (-5.85, -.9), 6.9, 9.75, 11.45, 2.6, 11.95)
    for x, on in ((-4.55, False), (-1.6, True), (1.6, False)):
        dormer(m, (x+.9, 9), (x-.9, 9), 7, 9.7, 11.2, 2, 11.75, on)


def turret(m, x, y, r, eave, peak, tip, base=0):
    n = 14 if m.detail else 8
    m.column(x, y, base, r, eave-base, STUCCO, n, cap=False)
    m.column(x, y, eave-.35, r+.02, .35, CREAM, n, r+.25)
    m.column(x, y, eave, r+.25, peak-eave, ROOF, n, .1, cap=False)
    m.column(x, y, peak-.45, .22, .5, IRON, 6, .08)
    spire(m, x, y, peak, tip-peak, .11)
    if m.detail:
        m.column(x, y, eave-1.75, r+.09, .16, CREAM, n)
        for w in facets(m, x, y, r, 8)[::2]:
            w.panel(w.length/2, eave-1.4, .42, .8, PANE, .12)


def tower(m):
    """Corner tower with a gallery, narrow drum and lamp-studded cone."""
    x, y = 9.6, -2.8
    n = 32 if m.detail else 14
    m.column(x, y, 0, 2.95, 6.35, STUCCO, n, cap=False)
    m.column(x, y, 6.05, 2.98, .75, CREAM, n, 3.4, cap=False)
    m.column(x, y, 6.8, 3.52, .33, CREAM, n, cap=DECK)
    for w in facets(m, x, y, 3.38, n):
        lattice(m, w, 7.13, .85, step=.7)
        if m.detail:
            w.panel(w.length/2, 7.13, w.length, .85, CREAM, -.12)
            # Corbels below the gallery.
            w.box(w.length/2, 6.3, .23, .42, .5, STONE, -.14)
    if m.detail:
        # Coping and the inside of the parapet.
        ring = circle(x, y, 3.5, n)
        inner = circle(x, y, 3.22, n)
        for i in range(n):
            j = (i+1) % n
            m.quad((*ring[i], 8), (*ring[j], 8), (*inner[j], 8), (*inner[i], 8), CREAM)
            m.quad((*inner[j], 7.13), (*inner[i], 7.13), (*inner[i], 8), (*inner[j], 8), STONE)
    m.column(x, y, 7.1, 2.35, 2.45, STUCCO, n, cap=False)
    m.column(x, y, 9.45, 2.42, .28, CREAM, n, 2.68, cap=False)
    m.column(x, y, 9.73, 2.68, .27, CREAM, n, cap=CREAM)
    m.column(x, y, 10, 2.5, 5, ROOF, n, .16, cap=False)
    m.column(x, y, 14.75, .3, .55, IRON, 8, .1, cap=False)
    spire(m, x, y, 15.2, 2, .14)
    # Tall pairs look to the south and east. Smaller openings light the drum.
    for i, a in enumerate((-2.05, -1.22, -.35, .42)):
        u = 1.45/2.95/2
        w = m.wall((x+2.95*cos(a-u), y+2.95*sin(a-u)), (x+2.95*cos(a+u), y+2.95*sin(a+u)))
        if i:
            sash(m, w, w.length/2, 3.85, 1.35, 1.95, light=i == 2, out=.13)
        q = m.wall((x+2.35*cos(a-.22), y+2.35*sin(a-.22)), (x+2.35*cos(a+.22), y+2.35*sin(a+.22)))
        sash(m, q, q.length/2, 8.2, .78, .98, light=i == 1, lights=1, out=.09)
    # Bulbs run down the cone.
    ribs, rows = (16, 9) if m.detail else (8, 4)
    for i in range(ribs):
        a = tau*i/ribs
        for j in range(rows):
            t = (j+.4)/rows
            r, z = 2.5+(.16-2.5)*t+.05, 10+5*t
            s = .05 if m.detail else .07
            c = (x+r*cos(a), y+r*sin(a))
            dx, dy = -sin(a)*s, cos(a)*s
            m.quad((c[0]-dx, c[1]-dy, z-s), (c[0]+dx, c[1]+dy, z-s),
                   (c[0]+dx, c[1]+dy, z+s), (c[0]-dx, c[1]-dy, z+s), GLOBE)
    m.light(x+2.2, y-2.6, 8.2, 3.6, "ffd9a0")


def frontage(m):
    """The later south range with five bays and a central gable."""
    front = [(-8.7, -7), (-7.6, -9.3), (8.6, -9.3), (8.6, -4.8), (-8.7, -4.8)]
    m.prism(front, 0, 6.6, STUCCO, cap=DECK)
    a, b, c = front[0], front[1], front[2]
    chamfer, main, end = m.wall(a, b), m.wall(b, c), m.wall(c, front[3])
    for w in (chamfer, main, end):
        L = w.length
        w.box(L/2, 6.45, L+.1, .42, .5, CREAM, .1)
        w.box(L/2, 7.95, L+.1, .36, .15, CREAM, -.04)
        w.box(L/2, 6.95, L, .16, 1, STONE, -.1)
        lattice(m, w, 7, .95, .06)
        w.box(L/2, 3.2, L+.1, .5, .3, CREAM, .1)
        if m.detail:
            for i in range(round(L/.5)):
                w.box((i+.5)*L/round(L/.5), 6.22, .17, .26, .23, STONE, .13)
    posts = (0, 3.35, 6.5, 9.85, 12.95, 16.2)
    for i, s in enumerate(posts):
        main.box(s, 3.2, .42, .5, 5, CREAM, .12)
        if i not in (2, 3):
            main.box(s, 8.2, .3, .3, .3, CREAM, .1)
            globe(m, *main.xy(s, .1), 8.75, .21)
        if m.detail:
            main.box(s, 2.75, .62, .75, .5, CREAM, .1)
    for i, s in enumerate((1.68, 4.93, 11.4, 14.6)):
        if i in (0, 3):
            arched(m, main, s, 3.85, 2.15, 2.25, PANE)
            if i == 3:
                main.panel(s-.55, 3.9, .92, 1.15, GLOW, .17)
            if m.detail:
                for u in (-.36, .36):
                    main.panel(s+u, 3.85, .09, 2.05, CREAM, .2)
                main.panel(s, 5.12, 2.15, .09, CREAM, .2)
        else:
            sash(m, main, s, 3.85, 2.3, 2.2, i == 1, 3)
        # Shallow balconies at the sills.
        main.box(s, 3.3, 2.7, .7, .2, CREAM, .3)
        for u, v in ((s-1.3, s+1.3),):
            w = m.wall(main.xy(u, .62), main.xy(v, .62))
            lattice(m, w, 3.45, .5, 0, .5)
    # Blank arched sign bay and its steep gable.
    s = 8.17
    main.box(s, 3.1, 3.1, .85, .45, CREAM, .3)
    main.box(s, 3.55, 2.95, .4, 3.4, STUCCO, .12)
    arched(m, main, s, 3.95, 1.45, 2.5, "273346", .34)
    main.box(s, 6.95, 3.4, .55, 1.05, CREAM, .1)
    left, right, tip = main.pt(s-1.35, 8, .3), main.pt(s+1.35, 8, .3), main.pt(s, 10.3, .3)
    back = [main.pt(s-1.35, 8, -.12), main.pt(s+1.35, 8, -.12), main.pt(s, 10.3, -.12)]
    m.tri(left, right, tip, OXBLOOD)
    m.tri(back[1], back[0], back[2], STONE)
    for q, r in ((left, back[0]), (right, back[1])):
        mid = tuple((i+j)/2 for i, j in zip(q, r))
        end_ = tuple((i+j)/2 for i, j in zip(tip, back[2]))
        m.beam(mid, (*end_[:2], 10.4), .2, CREAM, 4)
    if m.detail:
        for u in (-.65, 0, .65):
            m.beam(main.pt(s+u, 8.05, .35), main.pt(s, 9.65, .35), .06, CREAM, 3)
    for t in (-1.6, 1.6):
        main.box(s+t, 8, .36, .5, .6, CREAM, .1)
        globe(m, *main.xy(s+t, .1), 8.85, .21)
    # Arches at the drive.
    n = 6
    for i in range(n):
        arched(m, main, 1.4+i*2.7, .35, 1.65, 2.35, DARK if i % 3 else "3a3f47", .04, STONE)
    arched(m, chamfer, chamfer.length/2, 3.85, 1.35, 2.2, PANE)
    for q in (3.2, 13):
        m.light(*main.xy(q, .9), 4.1, 3.4, "ffc98a")


def west_wing(m):
    """Low roof beside the parking deck. Most of its wall meets a bank."""
    ring = [(-17, 1.9), (-8.7, -7), (-5.6, -7), (-5.6, 9), (-17, 9)]
    m.prism(ring, 0, 6.5, SHADE, cap=DECK)
    walls = m.walls(ring)
    for w in (walls[0], walls[4]):
        w.box(w.length/2, 6.4, w.length, .35, .3, CREAM)
        n = 5 if w is walls[0] else 3
        for i in range(n+1):
            if m.detail:
                w.box(i*w.length/n, 0, .4, .4, 6.4, CREAM)
        for i in range(n):
            s = (i+.5)*w.length/n
            if m.detail or i % 2:
                sash(m, w, s, 3.95, 1.25, 1.55, light=w is walls[0] and i == 3)
    # Curved inner rail, simplified to the surveyed line.
    w = walls[3]
    for s in (3.5, 6.1):
        sash(m, w, s, 4.45, 1, 1.3, light=s > 5)
    path = [(-12.6, 0), (-8.2, -4.4), (-4.4, -7.8), (3.8, -7.9)]
    for p, q in zip(path, path[1:]):
        w = m.wall(p, q)
        w.box(w.length/2, 6.5, w.length, .2, .75, STONE)
    m.box(-13.2, 8.35, 6.5, 7.6, .9, 1.5, STONE, bottom=False)
    m.box(-10.7, 4.5, 6.5, .5, 1.8, 1.45, STONE, bottom=False)


def pavilion(m):
    """Single-storey curved front with alternating dark boards and red strips."""
    arc = [(8.6, -9.1), (10.2, -8.95), (11.8, -8.4), (13.2, -7.5), (14.4, -6.2),
           (15.2, -4.7), (15.65, -3), (15.8, -1.2), (15.6, .5)]
    ring = arc + [(8.6, .5)]
    m.prism(ring, 0, 3.3, SLATE, cap=DECK)
    for i, w in enumerate([m.wall(a, b) for a, b in zip(arc, arc[1:])]):
        L = w.length
        w.box(L/2, 3.22, L+.06, .34, .2, CREAM)
        if m.detail:
            n = round(L/.42)
            for j in range(n):
                s = (j+.5)*L/n
                m.tri(w.pt(s-.13, 3.42, .1), w.pt(s+.13, 3.42, .1), w.pt(s, 3.76, .1), IRON)
                m.tri(w.pt(s+.13, 3.42, .1), w.pt(s-.13, 3.42, .1), w.pt(s, 3.76, .1), IRON)
        else:
            w.panel(L/2, 3.42, L, .2, IRON, .1)
        if i % 2:
            w.panel(L/2, 2.15, .92, .98, OXBLOOD, .05)
            arched(m, w, L/2, .5, .85, 1.7, "20242a", .06, CREAM)
            globe(m, *w.xy(L/2, .26), 1.55, .22)
            if m.detail:
                m.column(*w.xy(L/2, .26), .55, .11, .78, CREAM, 6, .07)
        elif i == 2:
            w.panel(L/2, .55, 1.15, 2.35, PANE, .06)
        if m.detail:
            for t in (.1, .27, .73, .9):
                w.panel(L*t, .15, .075, 3, OXBLOOD, .05)
        # Kerbed planting, clear of the entrance.
        if i < 6:
            w.box(L/2, 0, L+.2, .5, .42, "aeb0b0", .55)
            w.box(L/2, .42, L+.15, .38, .6, "52683c", .55)
    for p in ((12.6, -9.2), (16.3, -4.1)):
        m.light(*p, 1.6, 3.2, "ffc27c")


def entrance(m):
    """Slate-clad vestibule under the east dormer, with a low awning."""
    base = [(12.35, .5), (13.7, .5), (13.7, 5.7), (12.35, 5.7)]
    m.prism(base, 0, 3.2, SLATE, cap=False)
    m.prism(base, 3.2, 6.4, ROOF, cap=DECK, roof=[(12.35, .9), (13.1, .9), (13.1, 5.3), (12.35, 5.3)])
    w = m.wall((13.62, 1), (13.62, 5.2))
    # One coloured-glass bay, plain panes only.
    m.quad(w.pt(1.35, 3.5, .06), w.pt(2.85, 3.5, .06), w.pt(2.85, 6, -.4), w.pt(1.35, 6, -.4), warm("e2b65c"))
    if m.detail:
        for s in (1.35, 1.85, 2.35, 2.85):
            m.beam(w.pt(s, 3.45, .11), w.pt(s, 6.05, -.36), .05, DARK, 3)
        for z in (4.1, 4.75, 5.4):
            o = .11-.47*(z-3.45)/2.6
            m.beam(w.pt(1.35, z, o), w.pt(2.85, z, o), .04, DARK, 3)
    m.box(14.75, 3.5, 2.35, 2.5, 6, .16, "2f4a42")
    w = m.wall((16, .5), (16, 6.5))
    w.panel(3, 1.95, 6, .42, "2f4a42", .01)
    for y in (.8, 3.5, 6.2):
        m.column(15.8, y, 0, .06, 2.4, DARK, 5)
    m.box(13.74, 3.2, .05, .06, 1.7, 2.15, "5b3a2a")
    m.light(14.9, 3.5, 2.2, 3.6, "ffc27c", True)


def roof_gear(m):
    m.box(-1.7, 6.55, 11, .95, 1.05, 2.95, STONE)
    for x, y, w, d, z in ((.5, 4, 1.6, 3, 12.85), (2.8, 3.5, 1.7, 2.4, 12.85),
                          (6, 2.8, 1.6, 1.5, 13.25), (7.8, 3, 1.1, 1.2, 13),
                          (-.5, 1.2, 1, .7, 13.35), (6.3, .5, 1, 1, 13.55)):
        m.box(x, y, 11.85, w, d, z-11.85, "b9bcbb", bottom=False)
        if m.detail and w > 1.5:
            m.column(x, y, z, .5, .12, DARK, 10)
    # Two plain cloths. No seal or emblem.
    x, y = 3.65, 0
    m.column(x, y, 11.85, .09, 7.85, IRON, 6 if m.detail else 3, .05)
    m.ellipsoid(x, y, 19.7, .1, .1, .1, IRON, 5, 4)
    for z, h, tint, cloth in ((18.2, 1.25, "a9383d", "eee9df"), (16.8, 1.15, "eee9df", "eee9df")):
        n = 5 if tint != cloth else 1
        for i in range(n):
            q = [(x+.08, y, z+h*i/n), (x+1.95, y+.35, z-.2+h*i/n),
                 (x+1.95, y+.35, z-.2+h*(i+1)/n), (x+.08, y, z+h*(i+1)/n)]
            c = cloth if i % 2 else tint
            m.quad(*q, c)
            m.quad(*q[::-1], c)


def lamp(m, x, y):
    m.column(x, y, 0, .13, 2.6, DARK, 6, .07)
    for i in range(3):
        a = tau*i/3
        globe(m, x+.34*cos(a), y+.34*sin(a), 2.65, .2)
    globe(m, x, y, 3.1, .22)
    m.light(x, y, 2.8, 4.2, "ffc27c")


def grounds(m):
    """Clipped planting and lamps. The live map draws the private loop drive."""
    w = m.wall((-7.2, -10.35), (8.3, -10.35))
    w.box(w.length/2, 0, w.length, .55, .22, "aeb0b0")
    w.box(w.length/2, .22, w.length-.15, .42, .5, "52683c")
    lamp(m, 9.5, -10.45)
    lamp(m, 13.2, 9.4)
    m.tree(14.3, 12.4, 0, 15, "palm")


def build(m):
    house(m)
    dormers(m)
    turret(m, 11.4, 7.1, 1.1, 7.3, 11.1, 12.3)
    turret(m, -4.45, -4.1, .92, 8.1, 11.2, 12, 6.6)
    tower(m)
    frontage(m)
    west_wing(m)
    pavilion(m)
    entrance(m)
    roof_gear(m)
    grounds(m)
