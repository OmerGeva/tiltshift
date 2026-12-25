"""Orpheum Theatre and lofts, 842 South Broadway.

The street is on -Y. Metres above the Broadway sidewalk. Every sign face is
deliberately blank. source.json lists what was measured and what was judged.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, edges, glass, glow, lit, metal, warm

HALF, FRONT, BACK = 21.05, -23.0, 23.2
PLACE = dict(name="Orpheum Theatre", at=[-118.25534111, 34.04256734], group="attraction",
             angle=-128.4, view=[-1, -8, 28, 18.9, 55, 122], detail=54,
             replace=[[[-20.9, -22.9], [20.9, -22.9], [20.9, 23.0], [-20.9, 23.0]]],
             lot=dict(ground=[-21.5, -23.9, 21.5, 23.3], surface="plaza"))

TERRA = ashlar("cbc6ba")       # grey glazed terra cotta
TRIM = ashlar("dcd8cc")
SHADE = ashlar("aca698")
SASH = metal("35493f")
PANES = glass("5d6d74"), glass("6d7b80"), glass("4c5b63")
LAMP = warm("b9a27a")
RED = brick("9a5847")
OCHRE = brick("cf9f4d")
CREAM = brick("d8cfb2")
SALMON = "b98a72"              # painted roof coating
DECK = "a29a8c"
MEMBRANE = "b7b6af"
COPING = "d0cabc"
STEEL = metal("3b4048")
GOLD = "a98a4c"
BULB = lit("ffc677")
CRIMSON = "a3322c"
TEAL = "1f7a70"
BLUE = "38598f"

ROOF, LOW, CORNICE, TOP = 45.8, 46.35, 46.3, 47.65
BAYS = 7
BAY = 2*HALF/BAYS
UNIT = 1.58                    # three sashes to a bay
FLOOR = [15.3+3.23*i for i in range(7)]
OFFICE = [(-HALF, FRONT+.45), (HALF, FRONT+.45), (HALF, BACK), (10, BACK), (10, -11.3), (7.6, -11.3),
          (7.6, -14.9), (-5.15, -14.9), (-5.15, -11.3), (-HALF, -11.3)]
REAR = 21.7
# Lidar profile along the depth of the auditorium: position, height.
VAULT = [(-11.3, 20.3), (-7.6, 22.0), (-4.6, 23.7), (-1, 24.4), (3, 25.0), (8, 24.6), (11, 24.1),
         (13.6, 23.3), (17, 21.3), (19.4, 19.85), (REAR, 19.5)]


def occupied(face, floor, unit):
    return (face*31+floor*19+unit*7+floor*unit*5) % 13 in (0, 5)


def bays(w):
    return [(i, BAY*(i+.5)) for i in range(BAYS)]


def sashes(m, w, face, floor, z, h, bay, s, out=.05, width=1.34):
    """Three double-hung windows. The dark panes merge into one face far away."""
    if not m.detail:
        w.panel(s, z, 3*UNIT-.24, h, PANES[0], out)
    for j in range(3):
        c, on = s+(j-1)*UNIT, occupied(face, floor, bay*3+j)
        tint = LAMP if on else PANES[(bay+j*2+floor) % 3]
        if m.detail:
            w.panel(c, z, width, h, SASH, out)
            w.panel(c, z+.07, width-.16, h*.5-.1, tint, out+.03)
            w.panel(c, z+h*.5+.04, width-.16, h*.5-.11, tint, out+.03)
        elif on:
            w.panel(c, z, width, h, LAMP, out+.05)


def segment(m, w, s, z, half, rise, tint, out, n):
    """Flat top segment of the wide third-floor arches."""
    p = [w.pt(s+half*cos(pi*i/n), z+rise*sin(pi*i/n), out) for i in range(n+1)]
    for i in range(1, n):
        m.tri(p[0], p[i], p[i+1], tint)


def band(m, w, lo, hi, out, tint, top=None):
    """Projecting course over the core wall."""
    w.box(w.length/2, lo, w.length, out+.45, hi-lo, tint, out/2-.225, top)


def facade(m):
    w = m.wall((-HALF, FRONT+.45), (HALF, FRONT+.45))
    n = 8 if m.detail else 4
    for i, s in bays(w):
        # Second and third floors share one broad, segmental frame.
        sashes(m, w, 0, 0, 7.35, 2.05, i, s)
        sashes(m, w, 0, 1, 10.35, 2.45, i, s)
        segment(m, w, s, 12.75, 2.32, .82, PANES[0], .055, n)
        for f, z in enumerate(FLOOR):
            sashes(m, w, 0, f+2, z+.62, 2.12, i, s)
        sashes(m, w, 0, 9, 39.45, 1.95, i, s)
        for j in range(3):
            c, on = s+(j-1)*UNIT, occupied(0, 10, i*3+j)
            tint = LAMP if on else PANES[(i+j) % 3]
            w.arch(c, 42.0, 1.24, 2.35, tint, .06, 6 if m.detail else 3)
            if m.detail:
                w.panel(c, 43.05, 1.24, .08, SASH, .09)
                for k in range(6):
                    a, b = pi*k/6, pi*(k+1)/6
                    q = [w.pt(c+r*cos(t), 43.73+r*sin(t), .14)
                         for r, t in ((.62, a), (.79, a), (.79, b), (.62, b))]
                    m.quad(*q, TRIM)
        if m.detail:
            for k in range(n):
                a, b = pi*k/n, pi*(k+1)/n
                q = [w.pt(s+(2.32+d)*cos(t), 12.75+(.82+d)*sin(t), .3)
                     for d, t in ((0, a), (.26, a), (.26, b), (0, b))]
                m.quad(*q, TRIM)
            for side in (-1, 1):
                w.box(s+side*2.45, 6.9, .26, .3, 5.85, TRIM, .15, False)
            w.box(s, 9.45, 4.6, .16, .82, SHADE, .1)
            w.panel(s, 9.62, 4.2, .48, TRIM, .2)
            for z in FLOOR[1:]:
                w.box(s, z-.42, 4.95, .2, .98, TERRA, .1)
            for j in range(3):
                w.panel(s+(j-1)*UNIT, 41.52, 1.3, .36, TRIM, .12)
        for d in (-UNIT/2, UNIT/2):
            if m.detail:
                w.box(s+d, 6.9, .2, .24, 6.6, TRIM, .12, False)
                w.box(s+d, 14.9, .22, .22, 23.0, TERRA, .11, False)
                w.box(s+d, 39.3, .3, .3, 4.45, TRIM, .15)
            else:
                w.panel(s+d, 7, .24, 6, TERRA, .09)
                w.panel(s+d, 15, .24, 29, TERRA, .09)
    # Full-height piers carry the grid. End piers finish flush at the party walls.
    for i in range(BAYS+1):
        s = min(max(i*BAY, .32), w.length-.32)
        width = .64 if i in (0, BAYS) else 1.0
        w.box(s, -.2, width, .5, 45.6, TERRA, .2, False)
        if m.detail:
            w.box(s, 38.9, width*.62, .3, 5.6, TRIM, .55)      # attached upper shafts
            w.box(s, 44.0, width*.95, .42, .5, TRIM, .56)
            w.box(s, 37.6, width*.7, .4, .9, TRIM, .55)
            w.box(s, 13.0, width*.8, .4, .9, TRIM, .55)
            x, y = w.xy(s, .62)
            m.column(x, y, 15.05, .16, .4, TRIM, 6, .3)
            m.column(x, y, 15.45, .22, .62, TRIM, 6, .06)
    band(m, w, 6.25, 6.85, .62, TRIM)
    band(m, w, 13.85, 14.5, .5, SHADE)
    band(m, w, 14.5, 15.05, .72, TRIM)
    band(m, w, 38.45, 38.9, .72, TRIM)
    band(m, w, 44.65, 45.55, .48, SHADE)
    band(m, w, 45.55, CORNICE, .98, TRIM)
    w.box(w.length/2, CORNICE, w.length, .5, TOP-CORNICE, TERRA, .15, COPING)
    if m.detail:
        for i in range(BAYS*6):                                # bracket and shell rhythm
            s = BAY*(i+.5)/6
            w.box(s, 38.0, .24, .5, .45, TRIM, .3)
            w.panel(s, 44.8, .62, .56, TRIM, .5)
            w.panel(s, 13.98, .6, .38, TRIM, .52)
        for i in range(BAYS+1):
            s = min(max(i*BAY, .4), w.length-.4)
            w.box(s, 45.5, .8, .62, 2.35, TRIM, .72 if i % 7 else .5)
    return w


def shops(m, w):
    """Ground floor: three theatre portals under the marquee, then storefronts."""
    for i, s in bays(w):
        w.panel(s, -.1, 4.95, 6.2, "56595a", .04)
        if i < 3:
            w.panel(s, 0, 4.5, 3.75, "33302c", .06)
            for j in range(4):
                on = (i*4+j) % 3 != 1
                w.panel(s-1.62+1.08*j, .1, .9, 2.45, LAMP if on else PANES[2], .09)
            w.panel(s, 2.85, 4.4, .6, "d8c79c", .09)
        else:
            w.panel(s, .55, 4.6, 3.45, LAMP if i == 5 else PANES[2], .08)
            w.panel(s, 4.35, 4.75, 1.55, "d5d3cc", .1)
            if m.detail:
                for d in (-1.15, 1.15):
                    w.box(s+d, .1, .1, .14, 4.0, STEEL, .12)
                w.box(s, 3.05, 4.7, .16, .12, STEEL, .13)
                w.box(s, 4.15, 4.9, .5, .18, STEEL, .25)
                w.panel(s+.0, .1, 1.2, 2.7, STEEL, .1)
                w.panel(s+.0, .3, .98, 2.4, PANES[0], .125)


def marquee(m):
    ring = [(-20.3, -22.5), (-18.7, -26.55), (-5.8, -26.55), (-4.1, -22.5)]
    faces = m.walls(ring)[:3]
    m.cap(ring[::-1], 4.1, "d9bd86")
    m.cap(ring, 7.45, "77756f")
    for w in faces:
        c, n = w.length/2, w.length
        w.panel(c, 4.1, n, .68, CRIMSON, 0)
        w.panel(c, 4.78, n, 1.62, STEEL, 0)
        w.panel(c, 4.9, n-1.0, 1.38, glow("d9d4c2"), .05)
        w.panel(c, 6.4, n, 1.15, TEAL, 0)
        w.panel(c, 4.72, n-.7, .08, BULB, .07)
        w.panel(c, 6.42, n-.7, .08, BULB, .07)
        count = round(n/.72)
        for i in range(count):                                 # stepped, coloured crown
            s = n*(i+.5)/count
            k = i % 4
            h = (.95, .7, .82, .7)[k]
            tint = (CRIMSON, BLUE, "d2a03c", BLUE)[k]
            if m.detail:
                w.box(s, 7.5, n/count-.05, .12, h, tint, -.05)
                w.panel(s, 7.62, .06, h-.3, BULB if k == 0 else TRIM, .035)
                w.panel(s, 4.32, .42, .22, GOLD, .05)
            elif i % 3 == 0:
                w.box(s, 7.5, 2*n/count-.1, .12, h, tint, -.05, )
    for x, y in ring[1:3]:
        if not m.detail:
            m.column(x, y, 4.0, .4, 2.4, BLUE, 6)
            m.column(x, y, 6.4, .4, 2.6, CRIMSON, 6)
            continue
        n = 10
        m.column(x, y, 4.0, .44, .75, BLUE, n)
        m.column(x, y, 4.75, .36, 1.65, "7d9fc4", n)
        m.column(x, y, 6.4, .42, 1.5, CRIMSON, n)
        m.column(x, y, 7.9, .34, .75, BLUE, n)
        m.column(x, y, 8.65, .22, .35, CRIMSON, n)
    if m.detail:
        for i in range(8):
            for y in (-25.4, -24.0):
                m.box(-17.4+1.45*i, y, 4.02, .26, .26, .07, BULB)
    m.light(-12.2, -25.0, 3.6, 10, "ffbf78")
    m.light(-12.2, -27.3, 5.6, 7, "ffd9a0")


def slab(m, x, outline, half, tint, rim):
    """Extrude a Y,Z outline across X. Outline runs clockwise from the west side."""
    west = [(x-half, y, z) for y, z in outline]
    east = [(x+half, y, z) for y, z in outline]
    cy, cz = sum(y for y, _ in outline)/len(outline), sum(z for _, z in outline)/len(outline)
    for (a, b), (c, d) in zip(edges(west), edges(east)):
        m.tri((x-half, cy, cz), b, a, tint)
        m.tri((x+half, cy, cz), c, d, tint)
        m.quad(a, b, d, c, rim)


def blade(m):
    """Projecting neon sign, reduced to an empty crimson cabinet and gold edge."""
    x, y, r = -3.0, -24.55, .88
    n = 10 if m.detail else 6
    outline = [(y-.78, 18.6), (y-.78, 29.2)]
    outline += [(y-r*cos(pi*i/n), 29.6+r*sin(pi*i/n)) for i in range(n+1)]
    outline += [(y+.78, 29.2), (y+.78, 18.6), (y+.42, 18.25), (y, 17.4), (y-.42, 18.25)]
    slab(m, x, outline, .24, GOLD, GOLD)
    for side in (-1, 1):
        def plate(y0, y1, z0, z1, tint, d):
            q = [(x+side*d, a, b) for a, b in ((y0, z0), (y1, z0), (y1, z1), (y0, z1))]
            m.quad(*(q if side > 0 else q[::-1]), tint)
        plate(y-.62, y+.62, 18.8, 28.6, CRIMSON, .27)
        for o in (-.74, .66):
            plate(y+o, y+o+.08, 18.7, 29.2, BULB, .28)
        disk = [(x+side*.28, y+.55*cos(tau*i/8), 29.55+.55*sin(tau*i/8)) for i in range(8)]
        for i in range(1, 7):
            t = (disk[0], disk[i], disk[i+1])
            m.tri(*(t if side > 0 else t[::-1]), CRIMSON)
    for z in (20.0, 24.3, 28.6):
        m.box(x, -23.3, z, .12, 1.0, .12, STEEL)


def billboard(m):
    """The open rooftop frame in its two surveyed planes, without lettering."""
    left, right, low, high = -19.7, 4.1, 48.6, 60.4
    mid, span = (left+right)/2, right-left
    for y in (-21.0, -18.7):
        front = y < -20
        for x in (left+.35, right-.35):
            m.box(x, y, ROOF, .5, .5, high-ROOF, STEEL, bottom=False)
            if front:
                m.box(x, y-.3, 49, .2, .1, 11, GOLD)
        for z, h in ((low, .34), (high-.45, .45)):
            m.box(mid, y, z, span, .4, h, STEEL)
            if front:
                m.box(mid, y-.24, z+.1, span-.4, .08, .14, GOLD)
        n = 8 if m.detail else 4
        posts = [left+.35+(span-.7)*i/n for i in range(n+1)]
        for x in posts[1:-1]:
            m.box(x, y, ROOF, .16, .16, high-ROOF, STEEL, top=False, bottom=False)
        for i in range(1, 8):
            if m.detail or i == 4:
                m.box(mid, y, low+i*1.45, span, .1, .1, STEEL, bottom=False)
        # Low sunburst crest at the middle of the top rail.
        k = 8 if m.detail else 4
        rim = [(mid+2.0*cos(pi*i/k), high-.1+1.2*sin(pi*i/k)) for i in range(k+1)]
        for (a, b), (c, d) in zip(rim, rim[1:]):
            m.tri((mid, y-.12, high-.1), (c, y-.12, d), (a, y-.12, b), GOLD)
            m.tri((mid, y+.12, high-.1), (a, y+.12, b), (c, y+.12, d), STEEL)
            m.quad((a, y-.12, b), (c, y-.12, d), (c, y+.12, d), (a, y+.12, b), STEEL)
        if front:
            face = m.wall((left, y-.28), (right, y-.28))
            c = span/2
            for z in (low+.02, high-.08):
                face.panel(c, z, span-.2, .13, BULB, .06)
            for s in (.12, span-.12):
                face.panel(s, low, .13, high-low, BULB, .1)
        if m.detail:
            for i in range(0, n):
                for z in (low+.3, 54.4):
                    a, b = posts[i], posts[i+1]
                    if i % 2:
                        a, b = b, a
                    m.wire((a, y, z), (b, y, z+5.6), .045, STEEL)
    if m.detail:
        for x in posts:                                        # ties and raking struts
            for z in (low+.2, 54.4, high-.3):
                m.beam((x, -21.0, z), (x, -18.7, z), .05, STEEL, 4)
            m.wire((x, -21.0, low), (x, -18.7, 54.4), .045, STEEL)
            m.wire((x, -18.7, 54.4), (x, -21.0, high-.3), .045, STEEL)
            m.beam((x, -18.7, 53.4), (x, -15.6, ROOF), .06, STEEL, 4)


def rear_windows(m, w, face, stops, floors, width=1.5):
    for f, z in floors:
        for i, s in enumerate(stops):
            on = occupied(face, f, i)
            if m.detail:
                w.panel(s, z, width, 1.9, "d6cfbf", .04)
                w.panel(s, z+.1, width-.2, 1.7, LAMP if on else PANES[(f+i) % 3], .07)
            elif on or (i+f) % 2 == 0:
                w.panel(s, z, width, 1.9, LAMP if on else PANES[0], .06)


def massing(m):
    for i, (a, b) in enumerate(edges(OFFICE)):
        tint = TERRA if i in (0, 9) else OCHRE if i == 8 else RED
        w = m.wall(a, b)
        # Hidden party walls still get a full surface beside a changing city.
        base = 17 if i in (4, 5, 6, 7, 8) else -.2
        w.panel(w.length/2, base, w.length, LOW-base, tint, 0)
    m.cap(OFFICE, ROOF, DECK)
    # Salmon coating over the long south wing.
    m.quad((10.4, -11.3, ROOF+.04), (HALF-.4, -11.3, ROOF+.04), (HALF-.4, BACK-.4, ROOF+.04),
           (10.4, BACK-.4, ROOF+.04), SALMON)
    inner = [(-HALF+.35, FRONT+.8), (HALF-.35, FRONT+.8), (HALF-.35, BACK-.35), (10.35, BACK-.35),
             (10.35, -11.65), (7.25, -11.65), (7.25, -15.25), (-5.5, -15.25), (-5.5, -11.65),
             (-HALF+.35, -11.65)]
    for (a, b), (c, d) in zip(edges(OFFICE), edges(inner)):
        m.quad((*a, LOW), (*b, LOW), (*d, LOW), (*c, LOW), COPING)
        m.quad((*d, ROOF), (*c, ROOF), (*c, LOW), (*d, LOW), SHADE)
    m.quad((-5.15, -14.9, 20.9), (7.6, -14.9, 20.9), (7.6, -11.3, 20.9), (-5.15, -11.3, 20.9), "8d8b85")

    # Auditorium: outer walls follow the measured, transverse vault.
    lines = [(-HALF, 1.0), (-18.2, 0), (7.4, 0), (10, 1.6)]
    rows = [[(x, y, z-drop*(1 if 0 < i < len(VAULT)-1 else .25)) for x, drop in lines]
            for i, (y, z) in enumerate(VAULT)]
    for a, b in zip(rows, rows[1:]):
        for j in range(3):
            m.quad(a[j], a[j+1], b[j+1], b[j], MEMBRANE)
        m.quad((*b[0][:2], -.2), (*a[0][:2], -.2), a[0], b[0], CREAM)
    rear = m.wall((10, REAR), (-HALF, REAR))
    rear.panel(rear.length/2, -.2, rear.length, 20.1, CREAM, 0)
    m.box((10-HALF)/2, REAR-.17, 19.0, 10+HALF, .34, .9, CREAM, top=COPING, bottom=False)
    # Low ochre service volumes and stage doors on the alley.
    m.box(-18.35, 22.35, -.2, 5.4, 1.5, 16.0, OCHRE, top=COPING, bottom=False)
    m.box(-12.35, 22.35, -.2, 6.6, 1.5, 9.6, OCHRE, top=COPING, bottom=False)
    low = m.wall((-9.05, 23.1), (-HALF, 23.1))
    for s in (2.0, 5.1):
        low.panel(s, 0, 2.6, 2.7, "3b4a45", .04)
    if m.detail:
        for s, z in ((1.6, 5.5), (3.1, 5.5), (7.4, 5.2), (7.4, 9.6)):
            low.panel(s, z, 1.0, 1.7, PANES[1], .05)
        low.panel(6, -.1, 12, .5, "4d5b54", .03)
        for x in (-3.0, 5.8):
            m.box(x, REAR+.12, 6, .16, .16, 13.8, SHADE)
        m.box(-7.6, REAR+.3, 9.8, 1.3, .6, 8.7, "8aa898")

    wing = m.wall((10, 23.2), (10, -11.3))
    upper = [(f, z+.65) for f, z in enumerate(FLOOR) if z > 24]+[(7, 39.4), (8, 42.5)]
    rear_windows(m, wing, 1, [3+3.55*i for i in range(9)], upper)
    office = m.wall((-5.15, -11.3), (-HALF, -11.3))
    rear_windows(m, office, 2, [1.5+2.55*i for i in range(6)], upper)
    well = m.wall((7.6, -14.9), (-5.15, -14.9))
    rear_windows(m, well, 3, [1.8+3.05*i for i in range(4)], upper)
    alley = m.wall((HALF, 23.2), (10, 23.2))
    floors = [(f, z) for f, z in enumerate([4.2, 7.6, 11.0]+[z+.65 for z in FLOOR]+[39.4, 42.5])]
    rear_windows(m, alley, 4, [1.7, 5.5, 9.0], floors)


def stairs(m):
    """Green steel exit stair and gallery behind the stage wall."""
    green = "6c8f7d"
    m.box(-1.9, 22.95, 5.25, 7.0, 2.4, .25, green)
    for x in (-5.2, 1.4):
        m.box(x, 24.0, 0, .16, .16, 5.3, green, bottom=False)
    for i, z in enumerate((5.4, 8.1, 10.8, 13.5)):
        m.box(5.6, 22.95, z, 7.4 if i == 0 else 6.2, 2.0, .16, green)
        if m.detail and i:
            a, b = (3.0, 8.2) if i % 2 else (8.2, 3.0)
            m.beam((a, 23.4, z-2.6), (b, 23.4, z), .13, green, 4)
        if m.detail:
            m.wire((2.6, 23.95, z+1.05), (8.6, 23.95, z+1.05), .04, green)
    for x in (2.7, 8.5):
        m.box(x, 23.85, 0, .14, .14, 14.6, green, bottom=False)
    if m.detail:
        m.wire((-5.3, 24.1, 6.5), (1.6, 24.1, 6.5), .04, green)


def rooftop(m):
    def block(x0, x1, y0, y1, top, tint, cap="bdb9ae"):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, top-ROOF, tint, top=cap, bottom=False)
    block(14.5, 20.95, -20.4, -11.6, 51.4, "d3cfc4")            # stair and lift house
    block(14.5, 20.9, -11.6, -7.8, 48.8, "c5c0b3")
    block(7.8, 14.5, -16.6, -11.5, 48.7, RED, SALMON)
    block(13.0, 14.2, -15.3, -13.9, 53.4, "a7a9a5")
    block(17.4, 20.9, 18.1, 23.0, 50.6, RED, SALMON)            # alley stair head
    block(10.6, 12.8, 20.0, 22.9, 48.5, RED, SALMON)
    block(17.3, 19.7, 10.4, 14.6, 50.8, "b8b7b0")
    block(11.3, 13.4, 11.4, 14.3, 50.3, "a9aaa6")
    block(18.0, 20.4, 7.3, 9.9, 49.4, "aaaaa5")
    block(13.4, 17.3, 9.8, 14.4, 46.8, "c0bcb0")
    if not m.detail:
        return
    for x, y, w, d, h in ((-17.4, -14.0, 1.8, 1.4, 1.0), (-13.2, -13.4, 1.2, 1.2, .8), (-8.6, -14.2, 2.0, 1.2, 1.1),
                          (12.4, -4.5, 1.6, 1.6, .9), (16.2, 1.2, 2.2, 1.4, 1.1), (13.0, 5.6, 1.2, 1.2, .8),
                          (15.2, 18.8, 1.6, 1.2, .9), (18.6, -2.6, 1.3, 1.3, .7)):
        m.box(x, y, ROOF, w, d, h, "aeb0ac", top="c6c7c2", bottom=False)
    for x in (-15, -9, -3, 3):                                 # low auditorium vents
        m.column(x, 8.9, 24.3, .5, 2.0, "c2c2bb", 8)
    m.box(-17.5, 4.2, 23.9, 1.6, 2.6, 2.7, "b0b2ae", top="c6c7c2")
    west = m.wall((14.5, -11.6), (14.5, -20.4))
    west.panel(4.6, ROOF+.05, 1.0, 2.1, "6b6f6d", .04)
    west.panel(7.2, 49.2, 1.3, 1.1, PANES[0], .04)
    for a, b in (((-20.3, -15.6), (-6, -15.6)), ((-6, -15.6), (7, -15.6))):
        m.wire((*a, ROOF+1.1), (*b, ROOF+1.1), .035, STEEL)


def build(m):
    massing(m)
    shops(m, facade(m))
    marquee(m)
    blade(m)
    billboard(m)
    stairs(m)
    rooftop(m)
