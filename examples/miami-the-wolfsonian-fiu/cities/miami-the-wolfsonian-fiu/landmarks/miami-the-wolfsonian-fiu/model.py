"""The Wolfsonian-FIU, the former Washington Storage Company, Miami Beach.

The front on Washington Avenue faces -Y and the 10th Street side faces +X.
"""
from math import cos, pi, sin
from art import brass, glass, metal, warm

L, R, F, B = -15.13, 14.95, -14.5, 14.75      # wall planes from the survey
NOTCH = (-2.72, 2.74, 8.9)                    # open court at the rear
TOP, DECK = 20.2, 18.95
DOOR, HEAD = 2.65, 3.95

PLACE = dict(name="The Wolfsonian–FIU", at=[-80.1324651, 25.78091489], angle=-101.2,
             group="attraction", view=[0, 0, 13, 19.05, 60, 56], detail=52,
             replace=[[L, F, R, B]],
             lot=dict(ground=[-15.4, -15.9, 16, 15.9], surface="plaza"))

STUCCO = "eeeae1"
TRIM = "f6f3ec"
SHADE = "d9d4c9"
ROOF = "b9bbba"
OLD_ROOF = "8c8b86"
PLINTH = "b08a62"
TERRA = "c69c7c"
PALE = "dcb798"
DEEP = "9a7058"
DARK = glass("2b333b")
FRAME = metal("2f3233")
GILT = brass("a98646")
VERDIGRIS = "5d8a78"
SLATE = "3a4147"
LAMP = warm("6f675c")
SHADED = warm("d9d4ca")                       # an occupied room behind pale blinds
BLIND = "dfe3e2"

FRONT_BAYS = (-9.4, -3.25, 3.25, 9.4)         # upper pilasters
SIDE_BAYS = (5.85, 11.7, 17.55, 23.4)         # distance along 10th Street


def skirt(m, ring, z, top, tint, skip=()):
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        if i not in skip:
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def tier(m, x0, y0, x1, y1, z, roof, top, t=.28, paint=STUCCO, floor=ROOF, skip=()):
    """Walls, a parapet with real thickness and the roof inside it."""
    outer, inner = rect(x0, y0, x1, y1), rect(x0+t, y0+t, x1-t, y1-t)
    skirt(m, outer, z, top, paint, skip)
    skirt(m, inner[::-1], roof, top, SHADE)
    m.cap(outer, top, TRIM, [inner])
    m.cap(inner, roof, floor)


def scroll(m, w, s, z, r, out, turn=1):
    """One raised leaf curl of the cast stone friezes."""
    n, a0 = 5, pi*.1
    for i in range(n):
        a, b = a0+i*1.5*pi/n, a0+(i+1)*1.5*pi/n
        o, q = r*(1-.09*i), r*(1-.09*(i+1))
        p = [(s+turn*o*cos(a), z+o*sin(a)), (s+turn*q*cos(b), z+q*sin(b)),
             (s+turn*(q-.12)*cos(b), z+(q-.12)*sin(b)), (s+turn*(o-.12)*cos(a), z+(o-.12)*sin(a))]
        m.quad(*[w.pt(u, v, out) for u, v in (p[::-1] if turn > 0 else p)], PALE)


def shield(m, w, s, z, wide, h, out):
    p = [(-.5, 1), (-.5, .38), (0, 0), (.5, .38), (.5, 1)]
    pts = [w.pt(s+u*wide, z+v*h, out) for u, v in p]
    for i in range(1, 4):
        m.tri(pts[0], pts[i], pts[i+1], PALE)


def shell(m, w, s, z, r, out, tints=(PALE, TERRA)):
    n = 8 if m.detail else 4
    c = w.pt(s, z, out)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri(c, w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), tints[i % 2])


def small_window(m, w, s, z, lit=False, h=1.15, wide=.72):
    w.panel(s, z, wide, h, LAMP if lit else DARK, .05)
    if m.detail:
        w.panel(s-wide/2-.04, z, .08, h, SHADE, .055)
        w.box(s, z-.1, wide+.2, .16, .1, SHADE, .04)


def grille(m, w, s, z, lit=False):
    w.panel(s, z, .85, 1.0, LAMP if lit else DARK, .05)
    if m.detail:
        for i in range(6):
            w.panel(s-.75+.3*i, z-.35, .045, 1.75, FRAME, .3)
        for i in range(5):
            w.panel(s, z-.15+.32*i, 1.65, .045, FRAME, .31)


def upper_order(m, w, bays):
    """Cornice, pilasters and the broad frieze above the third floor."""
    c = w.length/2
    w.box(c, 19.74, w.length+.3, .5, .46, TRIM, .02)
    w.box(c, 12.15, w.length+.16, .36, .28, TERRA, .04)
    w.panel(c, 12.43, w.length, .8, DEEP, .05)
    w.box(c, 13.2, w.length+.24, .52, .45, PALE, .06)
    if m.detail:
        w.box(c, 13.38, w.length+.34, .62, .09, TERRA, .06)
        w.box(c, 18.86, w.length, .2, .16, TRIM, .02)
        n = round(w.length/1.0)
        for i in range(n):
            s = (i+.5)*w.length/n
            if all(abs(s-b) > .72 for b in bays):
                scroll(m, w, s-.2, 12.83, .34, .1, 1)
                scroll(m, w, s+.24, 12.8, .22, .11, -1)
    for s in bays:
        w.box(s, 14.1, 1.02, .16, 5.66, TRIM, .02)
        w.box(s, 12.2, 1.12, .5, 2.05, TERRA, .1)
        shield(m, w, s, 12.4, .8, 1.15, .37)
        if m.detail:
            w.panel(s, 14.3, .5, 4.7, SHADE, .11)
            shell(m, w, s, 19.12, .27, .12, (TRIM, SHADE))
            for u in (-.82, .82):
                scroll(m, w, s+u*.8, 12.85, .3, .12, 1 if u > 0 else -1)


def buttress(m, w, s, wide):
    """A battered pier with a wavy cast stone cap."""
    lo, hi, k = wide/2, wide/2-.06, .4
    a, b, c, d = [w.pt(s+u, z, o) for u, z, o in ((-lo, 0, k), (lo, 0, k), (hi, 5.5, .22), (-hi, 5.5, .22))]
    e, f, g, h = [w.pt(s+u, z, -.05) for u, z in ((-lo, 0), (lo, 0), (hi, 5.5), (-hi, 5.5))]
    m.quad(a, b, c, d, STUCCO)
    m.quad(e, a, d, h, STUCCO)
    m.quad(b, f, g, c, STUCCO)
    crown = [(-hi, 5.5), (-hi*.45, 5.72), (0, 6.02), (hi*.45, 5.72), (hi, 5.5)]
    for (u, p), (v, q) in zip(crown, crown[1:]):
        m.quad(w.pt(s+u, 5.42, .22), w.pt(s+v, 5.42, .22), w.pt(s+v, q, .22), w.pt(s+u, p, .22), STUCCO)
        m.quad(w.pt(s+u, p-.14, .25), w.pt(s+v, q-.14, .25), w.pt(s+v, q, .25), w.pt(s+u, p, .25), TERRA)
        m.quad(w.pt(s+u, p, .25), w.pt(s+v, q, .25), w.pt(s+v, q, -.05), w.pt(s+u, p, -.05), DEEP)
    w.panel(s, 0, wide+.03, 1, PLINTH, .425)


def lower_bay(m, w, a, b, lit=False):
    """The frieze and barred window between two piers."""
    s, n = (a+b)/2, b-a
    w.panel(s, 0, n, 1, PLINTH, .05)
    w.box(s, 4.05, n, .3, .22, TERRA, .02)
    w.panel(s, 4.27, n, .66, DEEP, .06)
    w.box(s, 4.93, n, .44, .28, TERRA, .04)
    grille(m, w, s, 2.6, lit)
    if m.detail:
        k = max(2, round(n/1.1))
        for i in range(k):
            t = a+n*(i+.5)/k
            shield(m, w, t, 4.3, .42, .6, .14)
            for u in (-1, 1):
                scroll(m, w, t+u*.33, 4.6, .24, .12, u)
        for u in (-.55, .55):
            w.box(s+u, 5.21, .42, .2, .16, TERRA, .05)


def portal(m, w, c):
    """The 1927 cast stone frontispiece over the entrance."""
    def at(x, z, wide, depth, h, tint, out=0):
        w.box(c+x, z, wide, depth, h, tint, out)
    # A plain stucco surround carries the wide upper band.
    for x in (-3.5, 3.5):
        at(x, 0, 1.6, .5, 7.7, STUCCO, .02)
        w.panel(c+x, 0, 1.64, 1, SLATE, .285)
    at(0, HEAD, 5.9, 1.2, 1.35, TERRA, .1)
    at(0, 5.3, 6.2, 1.36, .18, PALE, .1)
    at(0, 5.48, 5.4, .7, 2.3, DEEP, .05)
    at(0, 7.7, 8.7, .8, 1.35, TERRA, .06)
    at(0, 9.0, 9.0, 1.2, .24, PALE, .1)
    at(0, 9.24, 8.7, .7, .86, TERRA, .05)
    at(0, 10.1, 8.9, .84, .17, PALE, .06)
    for i in range(6):
        x = -4.2+1.68*i
        px, py = w.xy(c+x, .22)
        m.column(px, py, 10.27, .17, .32, PALE, 6, .22, cap=False)
        m.column(px, py, 10.59, .22, .42, TERRA, 6, 0)
        if m.detail:
            at(x, 7.7, .3, .2, 2.5, PALE, .5)
            at(x, 8.92, .46, .3, .38, TERRA, .62)
    for i in range(5):
        shell(m, w, c-3.36+1.68*i, 8.1, .6, .49)
        if m.detail:
            scroll(m, w, c-3.6+1.68*i, 9.66, .28, .44, 1)
            scroll(m, w, c-3.12+1.68*i, 9.66, .28, .44, -1)
    for i in range(3):
        x = -1.76+1.76*i
        w.panel(c+x, 6.5, .62, 1.0, LAMP if i == 1 else DARK, .43)
        shield(m, w, c+x, 5.55, .62, .85, .44)
        if m.detail:
            for u in (-1, 1):
                scroll(m, w, c+x+u*.52, 6.95, .22, .43, u)
                scroll(m, w, c+x+u*.5, 6.0, .27, .43, u)
                scroll(m, w, c+x+u*.42, 4.72, .3, .73, u)
    for i in range(4):
        at(-2.64+1.76*i, 5.48, .3, .2, 2.24, PALE, .47)
        if m.detail:
            at(-2.64+1.76*i, 4.25, .34, .26, 1.05, PALE, .74)
    for x in (-2.95, 2.95):
        at(x, 2.7, .42, .45, 1.5, TERRA, .35)
        if m.detail:
            scroll(m, w, c+x, 3.95, .32, .6, 1 if x > 0 else -1)
            scroll(m, w, c+x, 2.95, .24, .6, 1 if x > 0 else -1)
    # Recessed doors behind the gilded gates.
    back = m.wall((c+L-DOOR, F+1.7), (c+L+DOOR, F+1.7))
    back.panel(DOOR, 0, 2*DOOR, HEAD, DARK, 0)
    for x in (-1.05, 1.05):
        back.panel(DOOR+x, .1, .82, 2.25, LAMP, .04)
    for x in (-DOOR, 0, DOOR):
        w.box(c+x*.985, 0, .1, .1, HEAD, GILT, -.1)
    w.box(c, 2.55, 2*DOOR, .1, .12, GILT, -.1)
    if m.detail:
        for i in range(19):
            w.panel(c-2.4+4.8*i/18, .1, .05, 3.7, GILT, -.08)
        for z in (.12, .9, 1.7, 3.6):
            w.panel(c, z, 2*DOOR, .07, GILT, -.07)
        for i in range(8):
            scroll(m, w, c-2.3+4.6*i/7, 3.1, .24, -.06, 1 if i % 2 else -1)


def front(m):
    c = 15.04                                # the middle, measured along the wall
    for a, b, z in ((0, c-DOOR, 0), (c+DOOR, R-L, 0), (c-DOOR, c+DOOR, HEAD)):
        m.quad((L+a, F, z), (L+b, F, z), (L+b, F, TOP), (L+a, F, TOP), STUCCO)
    x0, x1, y1 = L+c-DOOR, L+c+DOOR, F+1.7
    m.quad((x0, F, 0), (x0, y1, 0), (x0, y1, HEAD), (x0, F, HEAD), SHADE)
    m.quad((x1, y1, 0), (x1, F, 0), (x1, F, HEAD), (x1, y1, HEAD), SHADE)
    m.quad((x0, F, .03), (x1, F, .03), (x1, y1, .03), (x0, y1, .03), "a58f82")
    m.quad((x0, y1, HEAD), (x1, y1, HEAD), (x1, F, HEAD), (x0, F, HEAD), SHADE)
    w = m.wall((L, F), (R, F))
    upper_order(m, w, [c+x for x in FRONT_BAYS])
    portal(m, w, c)
    for x, wide in ((-14.35, 1.4), (-9.4, 1.15), (9.4, 1.15), (14.35, 1.4)):
        buttress(m, w, c+x, wide)
    lower_bay(m, w, c-13.65, c-9.97)
    lower_bay(m, w, c-8.83, c-4.3, True)
    lower_bay(m, w, c+4.3, c+8.83)
    lower_bay(m, w, c+9.97, c+13.65, True)
    for x, z, on in ((-11.9, 6.5, 0), (-6.6, 6.5, 0), (6.6, 6.5, 0), (11.9, 6.5, 1), (11.9, 9.7, 0),
                     (11.9, 14.0, 0), (11.9, 17.0, 1), (-11.9, 17.0, 0)):
        small_window(m, w, c+x, z, on)
    # Four sloping poles over the pavement. The survey gives their pitch.
    for x, tint in ((-12, "8c4a44"), (-6.1, "44607d"), (6.1, "4f7560"), (12, "b08c4e")):
        a, b = w.pt(c+x, 5.95, .1), w.pt(c+x, 10.6, 4.75)
        m.beam(a, b, .09, TRIM, 6 if m.detail else 4, .055)
        m.beam(w.pt(c+x, 5.85, 0), w.pt(c+x, 6.45, .6), .2, VERDIGRIS, 6, .13)
        if m.detail:
            w.box(c+x, 5.5, .5, .12, .9, VERDIGRIS, .04)
            m.ellipsoid(*b, .11, .11, .11, GILT, 5, 4)
        p, q = w.pt(c+x, 10.35, 4.5), w.pt(c+x, 8.75, 2.9)
        hang = [w.pt(c+x+.32, 8.2, 3.95), w.pt(c+x+.18, 7.35, 2.85)]
        m.quad(p, q, hang[1], hang[0], tint)
        m.quad(q, p, hang[0], hang[1], tint)
    m.light(L+c, F-1.0, 2.6, 6, "ffc987")


def side(m):
    w = m.wall((R, F), (R, B))
    upper_order(m, w, SIDE_BAYS)
    piers = [(.5, 1.0), *[(s, .95) for s in SIDE_BAYS], (w.length-.45, .9)]
    for s, wide in piers:
        buttress(m, w, s, wide)
    for i, ((a, p), (b, q)) in enumerate(zip(piers, piers[1:])):
        lower_bay(m, w, a+p/2, b-q/2, i in (1, 4))


def corner(m):
    """Join the end piers into one solid corner at 10th Street."""
    foot, head = rect(R-.02, F-.4, R+.4, F+.02), rect(R-.02, F-.22, R+.22, F+.02)
    m.prism(foot, 0, 5.36, STUCCO, roof=head)
    m.prism(rect(R-.02, F-.25, R+.25, F+.02), 5.36, 5.5, TERRA)
    m.box(R+.2, F-.2, 0, .45, .45, 1, PLINTH, bottom=False)


def main_block(m):
    x0, x1, y = NOTCH
    ring = [(L, F), (R, F), (R, B), (x1, B), (x1, y), (x0, y), (x0, B), (L, B)]
    skirt(m, ring, 0, TOP, STUCCO, {0, 3, 4, 5})
    # The court is open from the alley to the sky.
    for a, b in ((ring[3], ring[4]), (ring[4], ring[5]), (ring[5], ring[6])):
        m.quad((*a, 0), (*b, 0), (*b, 28.8), (*a, 28.8), STUCCO)
    t = .4
    inner = [(L+t, F+t), (R-t, F+t), (R-t, B-t), (9.3, B-t), (9.3, y), (-9.3, y), (-9.3, B-t), (L+t, B-t)]
    outer = [(L, F), (R, F), (R, B), (9.3, B), (9.3, y), (-9.3, y), (-9.3, B), (L, B)]
    for i in (0, 1, 2, 6, 7):
        j = (i+1) % 8
        m.quad((*outer[i], TOP), (*outer[j], TOP), (*inner[j], TOP), (*inner[i], TOP), TRIM)
        m.quad((*inner[j], DECK), (*inner[i], DECK), (*inner[i], TOP), (*inner[j], TOP), SHADE)
    m.cap(inner, DECK, OLD_ROOF)
    # North wall is plain. A few openings at the back are estimated.
    n = m.wall((L, B), (L, F))
    n.box(n.length/2, 19.95, n.length, .3, .25, TRIM, .02)
    b = m.wall((R, B), (L, B))
    for s in (2.85, b.length-2.9):
        b.box(s, 19.95, 5.6, .3, .25, TRIM, .02)
        for f, z in enumerate((6.4, 9.9, 14.2, 17.0)):
            small_window(m, b, s, z, f == 1 and s < 5)
    for a, c in ((0, 7.5), (10.1, 12.21), (17.67, 20.85), (21.95, b.length)):
        b.panel((a+c)/2, 0, c-a, 1, PLINTH, .04)
    b.panel(8.8, 0, 2.6, 3.1, metal("8b8f8e"), .06)
    b.panel(21.4, 0, 1.1, 2.3, metal("6d7272"), .06)
    if m.detail:
        for i in range(7):
            b.panel(8.8, .35+.4*i, 2.6, .05, metal("6d7272"), .08)
    # Gridded glass roof in the court. Its level is estimated.
    m.quad((x0, y, 4.8), (x1, y, 4.8), (x1, B, 4.5), (x0, B, 4.5), DARK)
    m.quad((x1, B, 0), (x0, B, 0), (x0, B, 4.5), (x1, B, 4.5), DARK)
    if m.detail:
        for i in range(5):
            x = x0+(x1-x0)*i/4
            m.beam((x, y, 4.86), (x, B, 4.56), .05, FRAME, 4)
            m.beam((x, B+.03, 0), (x, B+.03, 4.5), .05, FRAME, 4)
        for i in range(5):
            u = i/4
            m.beam((x0, y+(B-y)*u, 4.86-.3*u), (x1, y+(B-y)*u, 4.86-.3*u), .05, FRAME, 4)
    court = m.wall((x1, y), (x0, y))
    for f in range(6):
        court.panel(court.length/2, 6.2+3.7*f, 3.0, 2.0, LAMP if f == 3 else DARK, .05)


def crown(m):
    """The sixth and seventh floors of 1992, stepped back from the old walls."""
    x0, x1, y0, y1 = -9.6, 9.6, -9.4, 8.9
    tier(m, x0, y0, x1, y1, DECK, 28.75, 29.5, .4)
    for i in range(7):
        x = x0+.33+(x1-x0-.66)*i/6
        m.box(x, y0+.24, 29.5, .66, .56, .36, TRIM, bottom=False)
    for i in range(1, 7):
        y = y0+.33+(y1-y0-.66)*i/6
        for x in (x0+.24, x1-.24):
            m.box(x, y, 29.5, .56, .66, .36, TRIM, bottom=False)
    w = m.wall((x0, y0), (x1, y0))
    c = w.length/2
    # The bay window with a deep bronze hood.
    w.box(c, 26.35, 5.75, .98, .92, FRAME, .45)
    for i in range(5):
        s, z = c-2.24+1.12*i, 23.3 if i in (0, 4) else DECK+.25
        tint = SHADED if i in (1, 4) else BLIND
        w.panel(s, z, 1.0, 26.35-z, tint, .72)
    w.box(c, 23.1, 5.6, .7, .16, FRAME, .34)
    for i in range(6):
        z = DECK+.25 if 0 < i < 5 else 23.1
        w.box(c-2.8+1.12*i, z, .12, .74, 26.4-z, FRAME, .36)
    for sign in (-1, 1):
        for y, lit in ((-9.05, sign < 0), (2.05, sign > 0)):
            a, b = sorted((sign*9.6, sign*13.55))
            tier(m, a, y, b, y+5.65, DECK, 26.8, 27.2, skip={1 if sign < 0 else 3})
            face = m.wall((13.55, y), (13.55, y+5.65)) if sign > 0 else m.wall((-13.55, y+5.65), (-13.55, y))
            small_window(m, face, 2.82, 23.6, lit, 1.5, .85)
        a, b = sorted((sign*2.73, sign*9.4))
        tier(m, a, 8.9, b, B+.05, DECK, 30.5, 31.55, .22, skip={0})
        m.box((a+b)/2+.3, 12.2, 30.5, 2.5, 2.3, .55, SHADE, top=DARK, bottom=False)
        # Low mechanical enclosures at the corners.
        a, b = sorted((sign*11.05, sign*13.3))
        tier(m, a, -13.05, b, -10.4, DECK, 20.7, 22.45, .22, floor=OLD_ROOF)
        a, b = sorted((sign*10.9, sign*14.3))
        tier(m, a, 9.3, b, 13.05, DECK, 19.6, 21.7, .22, floor=OLD_ROOF)
        x = sign*12.6
        m.box(x, 11.2, 19.6, 1.8, 1.8, 1.3, metal("a4a8a8"), bottom=False)
        m.column(x, 11.2, 20.9, .72, .22, FRAME, 10 if m.detail else 6)
        # Fins across the front terrace and the tall roof flags.
        m.box(sign*9.75, -11.8, DECK, .4, 4.75, .85, TRIM, bottom=False)
        if m.detail:
            m.box(sign*3.2, -12.75, DECK, .4, 2.6, .65, TRIM, bottom=False)
            m.box(sign*6.4, -11.8, DECK, 1.3, 1.6, .3, SHADE, bottom=False)
        x = sign*8.95
        m.column(x, -13.0, DECK, .08, 7.3, TRIM, 6 if m.detail else 4, .055)
        m.ellipsoid(x, -13.0, 26.35, .13, .13, .13, GILT, 6 if m.detail else 4, 4 if m.detail else 2)
        tint = "8c4a44" if sign > 0 else "44607d"
        p = [(x, -13, 24.5), (x+.85, -12.75, 24.15), (x+1.7, -13.1, 24.35)]
        for a, b in zip(p, p[1:]):
            q = [a, b, (*b[:2], b[2]+1.45), (*a[:2], a[2]+1.45)]
            m.quad(*q, tint)
            m.quad(*q[::-1], tint)


def build(m):
    main_block(m)
    front(m)
    side(m)
    corner(m)
    crown(m)
