"""Alfred I. DuPont Building, East Flagler Street at NE 2nd Avenue, Miami."""
from math import cos, pi, sin
from art import ashlar, brass, edges, glass, metal, rectangle, warm


PLACE = dict(name="Alfred I. DuPont Building", at=[-80.19060998, 25.77454073],
             group="attraction", angle=2.15, view=[0, 0, 37, 18.3, 57, -38],
             detail=70,
             replace=[[-29.3, -22.3, 23.85, 22.3]])

STONE = ashlar("ddd5c4")
TRIM = ashlar("ebe4d4")
SHADE = ashlar("b3a996")
GRANITE = metal("25272b")
SPANDREL = "4c5d50"
GREEN = metal("5c8a6b")
GLASS = glass("4b6272")
OCCUPIED = warm("8d8a7c")
ROOF = "e8e7e1"
GRAVEL = "a9a498"
AWNING = "1f6b50"
BRONZE = brass("96743f")

# Levels in metres above the sidewalk. Lidar gives the roofs, ledge and parapets.
GRANITE_TOP, LEDGE, COURT = 6.4, 16.6, 20.0
MAIN, MAIN_TOP = 63.0, 64.25
UPPER, UPPER_TOP = 68.1, 69.2
CROWN, CROWN_TOP = 75.5, 76.5
STOREY, STRIP_TOP, CENTRE_TOP = 3.57, 62.35, 67.2
W, E, N, IN, HALF = -20.9, 23.4, 22.2, 7.0, 8.1
CENTRE, BACK, RECESS = 23.75, 4.2, .35


def shrink(ring, d):
    """Inset a counterclockwise, right-angled outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        for a, b in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if abs(a[0]-b[0]) < 1e-6:
                u = x - d if b[1] > a[1] else x + d
            else:
                v = y + d if b[0] > a[0] else y - d
        out.append((u, v))
    return out


def occupied(face, bay, floor):
    return (face*37 + bay*bay*13 + floor*29 + bay*floor*7) % 53 < 8


def parapet(m, ring, base, roof, top, skip=()):
    """Outer band, coping, inner face and roof deck."""
    inner = shrink(ring, .45)
    for i, (a, b) in enumerate(edges(ring)):
        if i not in skip:
            m.quad((*a, base), (*b, base), (*b, top), (*a, top), STONE)
    m.cap(ring, top, TRIM, [inner])
    m.cap(inner, roof, ROOF)
    for a, b in edges(inner):
        m.quad((*b, roof), (*a, roof), (*a, top), (*b, top), SHADE)


def sash(m, face, s, z, width, h, tint, out, pair):
    if pair and m.detail:
        for t in (-1, 1):
            face.panel(s+t*(width/4+.04), z, width/2-.16, h, tint, out)
    else:
        face.panel(s, z, width-.16, h, tint, out)
    if m.detail:
        face.panel(s, z+h*.5, width-.16, .1, GREEN, out+.05)


def shaft(m, a, b, bays, seed, bottom=LEDGE, top=STRIP_TOP, first=0, extra=()):
    """Stone piers in front of continuous green window strips.

    bays: (distance along wall, width, kind), where 1 is a punched window,
    2 a single strip and 3 a paired strip.
    """
    face = m.wall(a, b)
    m.quad(face.pt(0, bottom, -RECESS), face.pt(face.length, bottom, -RECESS),
           face.pt(face.length, top, -RECESS), face.pt(0, top, -RECESS), SPANDREL)
    start = 0
    for s, width, kind in [*bays, (face.length, 0, 0)]:
        if kind == 1:
            continue
        end = s-width/2
        m.box(*face.xy((start+end)/2, -RECESS/2), bottom, end-start, RECESS, top-bottom,
              STONE, face.angle, top=False, bottom=False)
        if m.detail and kind == 3:
            face.box(s, bottom, .16, .14, top-bottom, GREEN, -RECESS+.07, top=False)
        start = s+width/2
    for i, (s, width, kind) in enumerate(bays):
        for f in range(first, 13):
            z = LEDGE+f*STOREY+.72
            tint = OCCUPIED if occupied(seed, i, f) else GLASS
            sash(m, face, s, z, width, 2.06, tint, .06 if kind == 1 else -RECESS+.08, kind == 3)
            if m.detail and kind == 1:
                face.panel(s, z-.2, width+.1, .17, SHADE, .06)
        if kind in extra:
            z = LEDGE+13*STOREY+.9
            tint = OCCUPIED if occupied(seed, i, 13) else GLASS
            sash(m, face, s, z, width, 2.06, tint, -RECESS+.08, kind == 3)
    return face


def flutes(m, face, places, z, h):
    if m.detail:
        for s in places:
            for t in (-.32, 0, .32):
                face.panel(s+t, z, .13, h, SHADE, .05)


def long_bays():
    """Twelve bays on Flagler Street, with ten pairs in five groups."""
    out = [(2.25, 1.25, 1)]
    for g in range(5):
        c = 22.15+(g-2)*7.2
        out += [(c-1.63, 2.3, 3), (c+1.63, 2.3, 3)]
    return out+[(42.05, 1.25, 1)]


def tower(m):
    for i, (a, b) in enumerate([((W, -N), (E, -N)), ((E, N), (W, N))]):
        bays = long_bays()
        face = shaft(m, a, b, bays, 1+i*3)
        flutes(m, face, [.6, *(22.15+(g-2)*7.2 for g in range(5)), 43.7], 62.6, 1.35)
        flutes(m, face, [s for s, _, k in bays if k == 3], 62.75, .75)
    # The avenue has paired outer bays and six single strips in a shallow projection.
    side = [(2.2, 1.25, 1), (5.75, 2.3, 3), (9.05, 2.3, 3), (12.35, 2.3, 3)]
    mirror = [(N-HALF-s, w, k) for s, w, k in side[::-1]]
    for i, (a, b, bays) in enumerate([((E, -N), (E, -HALF), side), ((E, HALF), (E, N), mirror)]):
        face = shaft(m, a, b, bays, 7+i*4)
        flutes(m, face, [s for s, _, k in bays], 62.75, .95)
    middle = [(HALF+t, 1.25, 2) for t in (-6.22, -4.07, -1.07, 1.07, 4.07, 6.22)]
    shaft(m, (CENTRE, -HALF), (CENTRE, HALF), middle, 9, top=CENTRE_TOP, extra=(2,))
    for y, s in ((-HALF, -1), (HALF, 1)):
        a, b = ((E-.01, y), (CENTRE, y))[::-s]
        m.quad((*a, LEDGE), (*b, LEDGE), (*b, CROWN_TOP), (*a, CROWN_TOP), STONE)
    # West ends of the two wings, then the courtyard between them.
    ends = [(1.95, 1.25, 2), (4.25, 1.25, 2), (7.6, 1.25, 2), (10.95, 1.25, 2), (13.25, 1.25, 2)]
    shaft(m, (W, N), (W, IN), ends, 14)
    shaft(m, (W, -IN), (W, -N), ends, 17)
    court = [(2.1, 1.25, 1)]+[(5.6+i*3.85, 2.2, 3) for i in range(5)]
    length = BACK-W
    shaft(m, (W, IN), (BACK, IN), court, 20, bottom=COURT, first=1)
    shaft(m, (BACK, -IN), (W, -IN), [(length-s, w, k) for s, w, k in court[::-1]], 23, bottom=COURT, first=1)
    shaft(m, (BACK, IN), (BACK, -IN), [(3.2, 1.25, 1), (7, 2.2, 3), (10.8, 1.25, 1)], 26, bottom=COURT, first=1)
    m.quad((W, -IN, COURT), (BACK, -IN, COURT), (BACK, IN, COURT), (W, IN, COURT), GRAVEL)
    m.box(W+.2, 0, LEDGE, .4, 2*IN, 21-LEDGE, STONE, bottom=False)

    u = [(W, -N), (E, -N), (E, -HALF), (E, HALF), (E, N), (W, N), (W, IN), (BACK, IN), (BACK, -IN), (W, -IN)]
    parapet(m, u, STRIP_TOP, MAIN, MAIN_TOP, skip=(2,))


def setbacks(m):
    # Sixteenth floor: long rooms over each wing, stepping toward the avenue.
    for k in (-1, 1):
        ring = [(W, -17.5), (17, -17.5), (17, -11.5), (E, -11.5), (E, -HALF), (BACK, -HALF), (BACK, -IN), (W, -IN)]
        hidden = {4, 5}
        if k == 1:
            ring = [(x, -y) for x, y in ring[::-1]]
            hidden = {1, 2}
        parapet(m, ring, MAIN_TOP, UPPER, UPPER_TOP, skip=hidden)
        for i, (a, b) in enumerate(edges(ring)):
            if i in hidden or m.wall(a, b).length < 3:
                continue
            face = m.wall(a, b)
            n = max(1, round(face.length/3.6))
            if not (a[0] == b[0] in (W, E) or abs(a[1]) == abs(b[1]) == IN):
                m.quad((*a, MAIN), (*b, MAIN), (*b, MAIN_TOP), (*a, MAIN_TOP), STONE)
            for j in range(n):
                s = face.length*(j+.5)/n
                tint = OCCUPIED if occupied(31+i+k, j, 5) else GLASS
                sash(m, face, s, 64.75, 1.3, 2.05, tint, .06, False)
                flutes(m, face, [s], 67.5, 1.1)
        m.box(E-.225, k*(11.5+HALF)/2, UPPER_TOP, .45, 11.5-HALF, .7, STONE, bottom=False)

    # Seventeenth floor and the stepped crest over the avenue.
    ring = [(BACK, -HALF), (CENTRE, -HALF), (CENTRE, HALF), (BACK, HALF)]
    parapet(m, ring, MAIN_TOP, CROWN, CROWN_TOP, skip=(1,))
    face = m.wall(ring[1], ring[2])
    m.quad((CENTRE, -HALF, CENTRE_TOP), (CENTRE, HALF, CENTRE_TOP),
           (CENTRE, HALF, CROWN_TOP), (CENTRE, -HALF, CROWN_TOP), STONE)
    m.quad((CENTRE-RECESS, HALF, CENTRE_TOP), (CENTRE, HALF, CENTRE_TOP),
           (CENTRE, -HALF, CENTRE_TOP), (CENTRE-RECESS, -HALF, CENTRE_TOP), SHADE)
    m.box(CENTRE-.225, 0, CROWN_TOP, .45, 10.6, .9, STONE, top=TRIM, bottom=False)
    for i, t in enumerate((-6.22, -4.07, -1.07, 1.07, 4.07, 6.22)):
        face.panel(HALF+t, 69.7, 1.05, 1.25, OCCUPIED if i == 2 else GLASS, .06)
        flutes(m, face, [HALF+t], 71.9, 3.9)

    # Elevator house, round vent, flagpole and the older service shaft.
    house = rectangle((BACK+13.25)/2, 0, 13.25-BACK-.02, 10.5)
    parapet(m, house, CROWN, 78.55, 79.6)
    m.column(8.9, 0, 78.55, 1.3, 2.35, metal("a4a7a5"), 16 if m.detail else 8)
    m.beam((13.05, 0, 78.55), (13.05, 0, 88.7), .11, metal("d6d8d5"), 6)
    flag = [(13.17, -.05), (14.5, -.85), (15.9, -1.85)]
    for (a, b), (z, y) in zip(zip(flag, flag[1:]), ((87.95, 87.65), (87.65, 87.2))):
        for p, q, r, s in ((a, b, z, y), (b, a, y, z)):
            m.quad((*p, r-1.55), (*q, s-1.55), (*q, s), (*p, r), "ece9e2")
    m.box((W-23.85)/2, 16.45, 5.6, 23.85+W, 5.7, 66.9-5.6, STONE, top=ROOF, bottom=False)
    m.box((W-16.3)/2, 18.4, MAIN, W*-1-16.3, 1.75, 3.9, STONE, top=ROOF, bottom=False)
    m.box(-19.45, 21.15, MAIN, 1.9, 1.5, 4.5, STONE, bottom=False)
    m.column(-19.45, 21.15, 67.5, .62, 1.3, metal("a9b0ae"), 10 if m.detail else 6, .55, cap=False)
    m.column(-19.45, 21.15, 68.8, .8, .6, metal("a9b0ae"), 10 if m.detail else 6, 0)


def tall_window(m, face, s, width, seed):
    """Multi-pane banking hall window with a blank decorative transom."""
    face.panel(s, 6.95, width+.36, 6.55, SHADE, .05)
    face.panel(s, 7.1, width, 6.2, warm("7f8279") if seed % 4 == 1 else GLASS, .1)
    if m.detail:
        n = 4 if width > 2.5 else 3
        for i in range(1, n):
            face.panel(s-width/2+width*i/n, 7.1, .09, 6.2, metal("8b9590"), .15)
        for z in (8.6, 10.15, 11.7):
            face.panel(s, z, width, .1, metal("8b9590"), .15)
        face.panel(s, 12.45, width, .85, metal("6f7d77"), .19)


def storefront(m, face, s, width, awning, shine):
    face.panel(s, .45, width, 3.05, warm("8c8676") if shine else GLASS, .08)
    if m.detail:
        for i in range(1, round(width/1.8)):
            face.panel(s-width/2+i*width/round(width/1.8), .45, .08, 3.05, BRONZE, .13)
    if awning:
        l, r = s-width/2-.15, s+width/2+.15
        a, b, c, d = face.pt(l, 2.95, 1.05), face.pt(r, 2.95, 1.05), face.pt(r, 4.45, .06), face.pt(l, 4.45, .06)
        m.quad(a, b, c, d, AWNING)
        m.quad(d, c, b, a, AWNING)
        if m.detail:
            face.panel(s, 2.65, width+.3, .3, AWNING, 1.05)


def entrance(m, face, s, width):
    face.panel(s, .02, width+.7, 4.7, BRONZE, .08)
    face.panel(s, .12, width, 4.2, warm("9a8a68"), .13)
    if m.detail:
        for i in range(5):
            face.panel(s-width/2+i*width/4, .12, .1, 4.2, BRONZE, .18)
        face.panel(s, 2.75, width, .18, BRONZE, .2)
    m.light(*face.xy(s, 1), 3, 6.5, "ffce8c")


def octagon(m, face, s, z):
    if m.detail:
        for r, tint, out in ((.62, BRONZE, .08), (.47, GLASS, .13)):
            p = [face.pt(s+r*cos(pi*(i+.5)/4), z+r*sin(pi*(i+.5)/4), out) for i in range(8)]
            for i in range(1, 7):
                m.tri(p[0], p[i], p[i+1], tint)


def base(m):
    rim = [(W, -N), (E, -N), (E, -HALF), (CENTRE, -HALF), (CENTRE, HALF), (E, HALF), (E, N), (W, N)]
    ring = shrink(rim, -.1)
    m.prism(ring, 0, GRANITE_TOP, GRANITE, cap=False)
    m.prism(ring, GRANITE_TOP, 16.05, STONE, cap=False)
    ledge = shrink(rim, -.32)
    m.prism(ledge, 16.05, LEDGE, TRIM, bottom=True)
    south, a, _, middle, _, b, north, west = m.walls(ring)
    if m.detail:
        for face in (south, a, middle, b, north):
            face.panel(face.length/2, GRANITE_TOP-.08, face.length, .16, metal("3b3d41"), .04)
            margin = 5 if face.length > 20 else .8
            face.panel(face.length/2, 14.25, face.length-2*margin, 1.0, SHADE, .05)
            n = round((face.length-2*margin)/1.15)
            for i in range(n):
                face.panel(margin+(face.length-2*margin)*(i+.5)/n, 14.42, .62, .66, TRIM, .1)
    for g in range(5):
        c = 22.25+(g-2)*7.2
        tall_window(m, south, c, 3.3, g+3)
        tall_window(m, north, c, 3.3, g)
    for i, s in enumerate((5.85, 9.15, 12.45)):
        tall_window(m, a, s, 1.8, i)
        tall_window(m, b, b.length-s, 1.8, i+2)
    for i, t in enumerate((-5.15, 0, 5.15)):
        tall_window(m, middle, middle.length/2+t, 2.3, i+1)
    for s, k in ((2.6, 1), (6.1, 1), (9.6, 0), (32.8, 0), (36.3, 1), (39.8, 1)):
        tall_window(m, west, s, 1.8, 2*k)
    for s, w, awning, shine in ((5.2, 5.2, 1, 1), (13.2, 6.2, 1, 0), (31.6, 6.2, 1, 1), (39.4, 5.6, 1, 0)):
        storefront(m, south, s, w, awning, shine)
    entrance(m, south, 22.25, 3.6)
    for s in (18.4, 26.1):
        octagon(m, south, s, 3)
    storefront(m, a, 8.7, 8, 1, 1)
    storefront(m, b, b.length-8.7, 8, 1, 0)
    octagon(m, a, 2, 3)
    octagon(m, b, b.length-2, 3)
    entrance(m, middle, middle.length/2, 3.4)
    for t in (-4.1, 4.1):
        octagon(m, middle, middle.length/2+t, 3)


def annex(m):
    """Low shop wing beside the tower, granite toward Flagler Street."""
    ring = [(-29.2, -21.9), (W-.1, -21.9), (W-.1, 22.1), (-29.2, 22.1)]
    parapet(m, ring, 5.4, 5.6, 6.25, skip=(1,))
    for i, (a, b) in enumerate(edges(ring)):
        if i != 1:
            m.quad((*a, 0), (*b, 0), (*b, 5.4), (*a, 5.4), GRANITE if i == 0 else STONE)
    face = m.wall(ring[0], ring[1])
    face.panel(face.length/2, 5.4, face.length, .85, GRANITE, .05)
    storefront(m, face, face.length/2, 6.6, 1, 0)
    m.box(-27, 16.4, 5.6, 2.2, 2.8, 2.7, metal("9fa39f"), bottom=False)


def build(m):
    base(m)
    annex(m)
    tower(m)
    setbacks(m)
