"""Hotel Per La, the 1923 Bank of Italy at West 7th and South Olive, Los Angeles.

The front on 7th Street looks along -Y. Olive Street is on +X, the alley on -X
and the neighbor's party wall on +Y.
"""
from art import ashlar, brass, brick, glass, leaf, metal, pavers, rectangle, warm, water

X0, X1, Y0, Y1 = -17.1, 17.2, -17.55, 17.6

PLACE = dict(name="Hotel Per La", at=[-118.255577059, 34.046983249], angle=-37.7,
             group="attraction", view=[0, 0, 23, 18.85, 58, -8], detail=60,
             replace=[[X0, Y0, X1, Y1]],
             lot=dict(ground=[X0-.1, Y0-2.0, X1+1.6, Y1+.1], surface="plaza"))

TERRA = ashlar("dccbae")
TRIM = "eadcc2"
SHADE = "bca98a"
BRICK = brick("a58c6b")
PLASTER = "c9bda9"
SASH = "34363a"
GLASS = glass("4c5a63")
DARK = glass("2f383e")
LIT = warm("8d8069")
BRONZE = brass("6d5638")
MARBLE = "c78f7c"
DECK = pavers("b98670")
HEDGE = leaf("66804f")
WHITE = "d9d6cd"

BASE, BAND, LOGGIA, ENTAB, TOP, ROOF = 12.6, 35.35, 38.65, 44.8, 47.6, 47.3
FLOOR = 3.25
WIDE = 1.18
# The light well opens to the alley above the banking hall.
WELL = (3.7, -2.9, 4.8)
RETURN = 3.4


def occupied(face, floor, bay):
    k = (face*7919+floor*3571+bay*1291+17)*2654435761 % 4294967296
    return (k ^ k >> 15)*2246822519 % 4294967296 < 760000000


def bays(length, n):
    """Pairs at both ends, set apart from an even middle run."""
    s = length/(n+2.3)
    at = [1.2*s, 2.2*s]
    at += [at[-1]+1.45*s+i*s for i in range(n-4)]
    return at+[at[-1]+1.45*s, at[-1]+2.45*s]


def ledge(m, z, h, out, tint, deep=.6):
    """One course along both streets, returning a short way up the alley."""
    m.prism([(X0-out, Y0-out), (X1+out, Y0-out), (X1+out, Y1), (X1-deep, Y1),
             (X1-deep, Y0+deep), (X0+deep, Y0+deep), (X0+deep, Y0+RETURN),
             (X0-out, Y0+RETURN)], z, z+h, tint, bottom=True)


def pane(m, face, side, floor, bay, s, z, w, h, out=.05, rail=True):
    face.panel(s, z, w, h, LIT if occupied(side, floor, bay) else GLASS, out)
    if m.detail and rail:
        face.panel(s, z+h*.5-.05, w, .1, SASH, out+.04)


def teeth(face, z, h, out, step, a=0, b=None):
    b = face.length if b is None else b
    n = round((b-a)/step)
    for i in range(n):
        face.panel(a+(i+.5)*(b-a)/n, z, step*.52, h, SHADE, out)


def capital(m, x, y, z, r, h, n):
    """Plain bell and slab, without copied leafwork."""
    m.column(x, y, z, r, h*.72, TRIM, n, r*1.36, cap=False)
    m.box(x, y, z+h*.72, r*2.9, r*2.9, h*.28, TRIM, bottom=False)


def shaft(m, face, side, n):
    """Seven brick floors, a paneled tenth floor and a two-story loggia."""
    at = bays(face.length, n)
    L = face.length
    face.panel(L/2, BASE, L, BAND-BASE, BRICK, 0)
    face.panel(L/2, BAND, L, LOGGIA-BAND, TERRA, 0)
    face.panel(L/2, LOGGIA, L, ENTAB-LOGGIA, TERRA, -.5)
    for f in range(7):
        z = BASE+.82+f*FLOOR
        for i, s in enumerate(at):
            if m.detail:
                face.panel(s, z-.05, WIDE+.1, 2.08, SASH, .02)
                face.box(s, z-.19, WIDE+.16, .16, .1, TRIM, .06)
            pane(m, face, side, f, i, s, z, WIDE, 1.98)
    for i, s in enumerate(at):
        if m.detail:
            face.panel(s, BAND+.75, WIDE+.1, 1.95, SASH, .02)
        pane(m, face, side, 7, i, s, BAND+.8, WIDE, 1.85)
    if m.detail:
        cuts = [0]+at+[L]
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            a, b = a+(WIDE/2+.22 if i else .3), b-(WIDE/2+.22 if i < n else .3)
            c, w = (a+b)/2, b-a
            face.panel(c, BAND+.8, w, 1.85, SHADE, .03)
            face.panel(c, BAND+.92, w-.2, 1.61, TRIM, .06)
            face.panel(c, BAND+1.2, (w-.2)*.5, 1.05, SHADE, .09)
    # Broad masonry piers close each pair of bays at the ends of the loggia.
    h = ENTAB-LOGGIA
    half = WIDE/2+.08
    start = .02 if side else 0
    piers = [(start, at[0]-half), (at[1]+half, at[2]-half),
             (at[-3]+half, at[-2]-half), (at[-1]+half, L if side else L-.02)]
    for a, b in piers:
        face.box((a+b)/2, LOGGIA, b-a, .6, h, TERRA, -.3, top=False)
    for a, b in ((0, 1), (-2, -1)):
        c = (at[a]+at[b])/2
        face.box(c, LOGGIA, .72, .5, h, TRIM, -.27, top=False)
        if m.detail:
            face.box(c, ENTAB-.72, .95, .62, .72, TRIM, -.24, top=False)
    for a, b in zip(at[2:-3], at[3:-2]):
        x, y = face.xy((a+b)/2, -.24)
        if m.detail:
            m.column(x, y, LOGGIA, .4, .3, TRIM, 10)
            m.column(x, y, LOGGIA+.3, .34, h-1.02, TRIM, 10, .3, cap=False)
            m.box(x, y, ENTAB-.78, .62, .62, .5, TRIM, face.angle, bottom=False)
            m.box(x, y, ENTAB-.28, .86, .7, .28, TRIM, face.angle, top=False)
        else:
            m.column(x, y, LOGGIA, .36, h, TRIM, 5, cap=False)
    for i, s in enumerate(at):
        for f, z in ((8, LOGGIA+.35), (9, LOGGIA+3.55)):
            pane(m, face, side, f, i, s, z, WIDE, 2.3, -.44)
        face.panel(s, LOGGIA+2.65, WIDE, .9, SASH, -.43)
    if m.detail:
        teeth(face, LOGGIA-.42, .2, .2, .42)
        teeth(face, TOP-1.3, .3, .32, .5)
        for i in range(n):
            s = (i+.5)*L/n
            face.panel(s, ENTAB+.35, .5, .5, SHADE, .16)
            face.panel(s, ENTAB+.45, .3, .3, TRIM, .19)


def corner_bay(m, face, s, side, i, w=1.5):
    """Tall grille window, a plain block, then a small upper window."""
    if m.detail:
        face.panel(s, .75, w+.35, 5.55, SHADE, .03)
        face.box(s, 6.75, .62, .5, .85, TRIM, .2)
        face.box(s, 7.75, w+.4, .3, .2, TRIM, .12)
        for z in (2.1, 3.4, 4.7):
            face.panel(s, z, w, .08, SASH, .1)
        for t in (-.25, .25):
            face.panel(s+t*w, .9, .07, 5.2, SASH, .11)
    face.panel(s, .9, w, 5.2, LIT if i == 0 else DARK, .07)
    face.panel(s, 8, w, 1.9, LIT if occupied(side, 11, i) else GLASS, .07)
    if m.detail:
        face.panel(s, 8, .08, 1.9, SASH, .1)


def tall_bay(m, face, s, w, out, lit, door=False):
    """Banking hall glazing under a bronze screen, with second-floor sash."""
    face.panel(s, .5, w, 5.8, LIT if lit else DARK, out)
    face.panel(s, 6.3, w, .95, BRONZE, out+.04)
    face.panel(s, 7.35, w, 2.75, GLASS, out)
    if not m.detail:
        return
    for t in (-.25, .25):
        face.panel(s+t*w, 7.35, .1, 2.75, SASH, out+.04)
        face.panel(s+t*w, .5, .09, 5.8, SASH, out+.04)
    for z in (1.8, 3.1, 4.4):
        face.panel(s, z, w, .08, SASH, out+.05)
    face.panel(s, 6.62, w-.3, .3, SHADE, out+.07)
    if door:
        face.box(s, 0, w+.1, .34, 4.1, TRIM, out+.17)
        face.panel(s, .05, w-.55, 3.4, BRONZE, out+.37)
        for z in (.35, 1.5, 2.6):
            for t in (-.4, .4):
                face.panel(s+t, z, .56, .8, DARK, out+.4)
        a, b, c = [face.pt(s+u, z, out+.36) for u, z in ((-w/2, 4.1), (w/2, 4.1), (0, 4.85))]
        m.tri(a, b, c, SHADE)


def base(m, front, olive):
    L, porch, mid = front.length, 21.6, front.length/2+.15
    a, b = mid-porch/2, mid+porch/2
    # Street walls stand forward at the corners. The middle bays are recessed.
    front.panel(L/2, 0, L, BASE, TERRA, -1)
    front.box(a/2, 0, a, 1, BASE, TERRA, -.5, top=False)
    front.box((b+L-.02)/2, 0, L-.02-b, 1, BASE, TERRA, -.5, top=False)
    corner_bay(m, front, a/2, 0, 1)
    corner_bay(m, front, (b+L)/2, 0, 0)
    step = (porch-1.5)/7
    for i in range(7):
        tall_bay(m, front, a+.75+(i+.5)*step, step-1, -.94, i in (1, 3, 4), 2 <= i <= 4)
    for i in range(8):
        x, y = front.xy(a+.75+i*step, .5)
        if m.detail:
            m.box(x, y, 0, 1.5, 1.5, .4, TRIM, bottom=False)
            m.column(x, y, .4, .7, .3, TRIM, 14)
            m.column(x, y, .7, .6, 8.7, TERRA, 14, .52, cap=False)
            capital(m, x, y, 9.4, .52, 1.2, 12)
            front.box(a+.75+i*step, 0, .95, .3, 10.6, TRIM, -.84, top=False)
        else:
            m.column(x, y, 0, .6, 10.6, TERRA, 7, cap=False)
    front.box(mid, 10.6, porch+.1, 2.15, 1.45, TERRA, .1)
    front.box(mid, 12.05, porch+.9, 2.75, .55, TRIM, .38)
    # The frieze tablet stays blank.
    front.panel(mid, 10.88, porch*.6, .9, MARBLE, 1.21)
    if m.detail:
        for i in range(4):
            for side in (-1, 1):
                s = mid+side*(porch*.32+i*1.05)
                front.panel(s, 10.95, .75, .75, SHADE, 1.2)
                front.panel(s, 11.13, .39, .39, TRIM, 1.23)
        teeth(front, 11.83, .2, 1.24, .42, a, b)
        for i in range(-1, 2):
            s = mid+i*step
            m.wire(front.pt(s, 5.2, -.5), front.pt(s, 7.7, 2.1), .05, BRONZE)

    L, c = olive.length, 5.0
    olive.panel(L/2, 0, L, BASE, TERRA, -.4)
    olive.box((c+.02)/2, 0, c-.02, .4, BASE, TERRA, -.2, top=False)
    olive.box(L-c/2, 0, c, .4, BASE, TERRA, -.2, top=False)
    corner_bay(m, olive, c/2, 1, 0)
    # The secondary entrance is at the north end.
    olive.panel(L-c/2, .1, 2.3, 4.6, LIT, .07)
    olive.panel(L-c/2, 8, 1.7, 1.9, GLASS, .07)
    if m.detail:
        olive.panel(L-c/2, .1, 2.8, 5, BRONZE, .03)
        olive.panel(L-c/2, .1, .1, 3.4, SASH, .1)
        olive.panel(L-c/2, 3.5, 2.3, .12, SASH, .1)
        olive.box(L-c/2, 6.2, .62, .5, .85, TRIM, .2)
    step = (L-2*c)/6
    for i in range(6):
        tall_bay(m, olive, c+(i+.5)*step, step-1.25, -.34, i in (0, 2, 5))
    for i in range(1, 6):
        olive.box(c+i*step, 0, 1, .42, 10.6, TRIM, -.19, top=False)
        if m.detail:
            olive.box(c+i*step, 9.5, 1.25, .56, 1.1, TRIM, -.14, top=False)
            olive.box(c+i*step, 0, 1.2, .56, .5, TRIM, -.14)
    ledge(m, 10.6, 1.45, .12, TERRA, 1.05)
    ledge(m, 12.05, .55, .6, TRIM, 1.05)
    if m.detail:
        teeth(olive, 11.83, .2, .15, .42)
        for i in range(32):
            olive.panel((i+.5)*L/32, 11, .62, .62, SHADE, .15)


def plain(m, face, side, z, rows, n, margin=1.6):
    """Painted plaster and small sash on the alley and light well."""
    for f in range(rows):
        for i in range(n):
            s = margin+(face.length-2*margin)*(i+.5)/n
            lit = occupied(side, f, i)
            if m.detail or lit:
                face.panel(s, z+.85+f*FLOOR, 1.15, 1.8, LIT if lit else GLASS, .05)
            if m.detail:
                face.panel(s, z+1.71+f*FLOOR, 1.15, .09, SASH, .08)


def rear(m):
    east, south, north = WELL
    ring = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1), (X0, north), (east, north),
            (east, south), (X0, south)]
    m.cap(ring, ROOF, DECK)
    walls = m.walls(ring)
    for i in range(2, 8):
        z = 0 if i in (2, 3, 7) else 12.3
        walls[i].panel(walls[i].length/2, z, walls[i].length, ROOF-z, PLASTER, 0)
    plain(m, walls[3], 2, 12.3, 10, 4)
    plain(m, walls[4], 3, 12.3, 10, 7)
    plain(m, walls[5], 4, 12.3, 10, 2)
    plain(m, walls[6], 5, 12.3, 10, 7)
    # The street stone turns the corner into the alley, then stops.
    alley = walls[7]
    for z, h, paint in ((0, 10.6, TERRA), (BASE, BAND-BASE, BRICK), (BAND, ENTAB-BAND, TERRA)):
        alley.panel(alley.length-RETURN/2, z, RETURN, h, paint, .04)
    for f in range(10):
        for i, s in enumerate((2, 5.2, 8.4, alley.length-1.7)):
            lit = occupied(6, f, i)
            if m.detail or lit:
                alley.panel(s, 13.3+f*FLOOR, 1.15, 1.85, LIT if lit else GLASS, .08)
    if m.detail:
        for f in range(11):
            alley.box(6.8, 9.6+f*FLOOR, 4.6, .8, .1, SASH, .42)
            alley.panel(6.8, 10.5+f*FLOOR, 4.6, .07, SASH, .82)
            if f < 10:
                s = 1 if f % 2 else -1
                m.wire(alley.pt(6.8-1.8*s, 9.7+f*FLOOR, .5), alley.pt(6.8+1.8*s, 9.6+(f+1)*FLOOR, .5), .07, SASH)
    # Closed banking-hall wall below the well, its roof and the sunken court.
    m.wall((X0, north), (X0, south)).panel((north-south)/2, 0, north-south, 12.3, PLASTER, 0)
    court = [(-8, -1.6), (east-.02, -1.6), (east-.02, 2.7), (-8, 2.7)]
    m.cap([(X0, south), (east, south), (east, north), (X0, north)], 12.3, SHADE, [court])
    for wall in m.walls(court[::-1]):
        wall.panel(wall.length/2, 7.9, wall.length, 4.4, PLASTER, 0)
    m.cap(court, 7.9, DECK)
    m.box(-15.4, .9, 12.3, 3, 5.6, 4.4, WHITE, bottom=False)
    m.box(-12.4, .9, 12.3, 2.4, 3.4, 2.7, metal("a7a9a5"), bottom=False)


def rooftop(m):
    def block(x0, y0, x1, y1, top, tint, cap=None, z=ROOF):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)

    # Kitchen beside the pool, event room east of the well and north penthouses.
    block(-16.9, -13.6, -8.6, -7.8, 50.5, WHITE)
    block(4, -3.2, 12.4, 7.4, 50.7, WHITE, "c9c5ba")
    block(-16.6, 5.1, 2.8, 10.9, 50, PLASTER, "aaa79e")
    block(-13.6, 10.9, 12.2, 17.4, 53, PLASTER, "8f908c")
    block(-9.2, 14.2, -7, 16.2, 56.1, WHITE, z=53)
    for y, h in ((12.2, 54.6), (15.6, 54.7)):
        block(-5, y-.9, 11.6, y+.9, h, metal("8b949a"), z=53)
    if m.detail:
        for i in range(12):
            m.box(-4.2+i*1.37, 12.2, 54.6, .5, 1.5, .12, SASH, bottom=False)
            m.box(-4.2+i*1.37, 15.6, 54.7, .5, 1.5, .12, SASH, bottom=False)
        for x in (-12, -10.4):
            m.box(x, 12.6, 53, 1.1, 1.7, 1.6, metal("b9bcb8"), bottom=False)
        for i in range(6):
            m.box(-14.6+i*3, 8, 50, 1.4, 1.8, .9, metal("b3b6b2"), bottom=False)
        south = m.wall((4, -3.2), (12.4, -3.2))
        east = m.wall((12.4, -3.2), (12.4, 7.4))
        for w, n in ((south, 4), (east, 5)):
            w.row(n, ROOF+.2, 2.5, 1.7, DARK, .3, .05)
    # Pool and its pale coping.
    block(-4.1, -11.5, 7.9, -7.9, ROOF+.1, TRIM)
    m.quad(*[(x, y, ROOF+.16) for x, y in rectangle(1.9, -9.7, 11.2, 2.9)], water("55b9b4"))
    # Planting along the two street parapets and around the northeast terrace.
    for x0, y0, x1, y1, h in ((-9, -16.7, -.5, -14.6, 2.2), (.9, -16.7, 14.8, -15.9, 1.1),
                              (15.3, -16.7, 16.4, 9.6, 1.6), (12.8, 15.6, 16.4, 17.2, 2.1),
                              (12.8, 9.9, 14, 13, 1.9), (-8, -6.4, -2.4, -4.2, 2.2),
                              (-16.6, -6.6, -12.8, -3.4, 2.3)):
        block(x0, y0, x1, y1, ROOF+.55, WHITE)
        block(x0+.12, y0+.12, x1-.12, y1-.12, ROOF+h, HEDGE, z=ROOF+.55)
    if m.detail:
        for x in (-3, -1.2, .6, 2.4, 4.2, 6):
            m.box(x, -13.4, ROOF, .7, 1.8, .35, "eeeadf", bottom=False)
        for x, y in ((9.6, -13.6), (12.6, -12.2), (10.2, -10.4), (13, -8.2), (11.6, -5.7)):
            m.column(x, y, ROOF, .05, 2.2, SASH, 4, cap=False)
            m.column(x, y, ROOF+2.1, 1.15, .5, "a9c0c8", 8, .05, cap=False)
    m.column(.3, -16.8, ROOF, .13, 13, metal("9da09d"), 6, .06)
    m.dome(.3, -16.8, 60.28, .17, .22, BRONZE, 6, 3)


def build(m):
    front, olive = m.wall((X0, Y0), (X1, Y0)), m.wall((X1, Y0), (X1, Y1))
    base(m, front, olive)
    shaft(m, front, 0, 14)
    shaft(m, olive, 1, 16)
    rear(m)
    ledge(m, BAND-.18, .28, .16, TRIM)
    ledge(m, LOGGIA-.22, .3, .38, TRIM)
    ledge(m, ENTAB, 1.5, .12, TERRA)
    ledge(m, TOP-1.0, .45, .55, TRIM)
    ledge(m, TOP-.55, .55, .95, TRIM)
    if m.detail:
        for w, out in ((front, .97), (olive, .97)):
            teeth(w, TOP-.4, .26, out, .8)
    rooftop(m)
    for w, n in ((front, 3), (olive, 3)):
        for i in range(n):
            m.light(*w.xy((i+.5)*w.length/n, 2.2), 4, 6, "ffd09a")
            m.light(*w.xy((i+.5)*w.length/n, 1.2), LOGGIA+1, 6, "ffd8ac")
    m.light(2, -9.7, ROOF+1.4, 6, "a8e4dc")
