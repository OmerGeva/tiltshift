"""Inigo Jones's Banqueting House, Whitehall. X runs south, -Y faces Whitehall."""
from math import cos, pi, sin
from art import ashlar, glass, metal, rectangle, standing_seam, warm

HX, HY = 18.45, 9.7                    # main block half length and half depth
AX, AW, AE = -23.95, -6.5, 8.9         # stair annexe: north, west and east faces
OUTLINE = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY),
           (-HX, AE), (AX, AE), (AX, AW), (-HX, AW)]

PLACE = dict(name="Banqueting House", at=[-0.1259258, 51.5045576], angle=-79.45,
             group="attraction", view=[-2, 0, 13, 18.7, 60, 122], detail=54,
             replace=[[list(p) for p in OUTLINE]],
             lot=dict(ground=[-25, -10.9, 18.8, 10.9], surface="plaza"))

STONE = ashlar("ddd5c3")
TRIM = "ebe4d4"
SHADE = "b9b09d"
RUSTIC = ashlar("cbc2af")
STUCCO = "b5a077"
STUCCO_LOW = "a59068"
PANE = glass("39434b")
SASH = "e9e5da"
SLATE = "4a4d53"
LEAD = standing_seam("a9adb0")
FLASH = metal("c9cccd")
IRON = metal("2b2d2f")
GILT = metal("c9a24b")
POLE = metal("e2ddd0")

BAY = 4.85
BAYS = [i*BAY for i in range(-3, 4)]
COLUMNS = [-1.5*BAY, -.5*BAY, .5*BAY, 1.5*BAY]
PILASTERS = [-17.8, -16.6, -2.5*BAY, 2.5*BAY, 16.6, 17.8]
BASE, MID, TOP = 3.65, 12.35, 20.5     # podium, lower cornice, main cornice
RAIL, CREST = 21.35, 22.7              # parapet plinth and balustrade top


def sash(m, w, s, z, width, h, lit, out):
    w.panel(s, z, width, h, warm("c9a873") if lit else PANE, out)
    if m.detail:
        for i in (-1, 0, 1):
            w.panel(s+i*width/4, z, .05, h, SASH, out+.025)
        for i in range(1, 6):
            w.panel(s, z+h*i/6-.025, width, .09 if i == 3 else .05, SASH, out+.03)


def surround(m, w, s, z, width, h, out, tint=TRIM):
    """Four raised strips leave the sash visibly recessed."""
    if not m.detail:
        w.panel(s, z-.24, width+.6, h+.5, tint, out+.015)
        return
    for side in (-1, 1):
        w.box(s+side*(width/2+.15), z, .3, .22, h, tint, out+.09)
    w.box(s, z-.24, width+.75, .36, .24, tint, out+.13)
    w.box(s, z+h, width+.6, .24, .27, tint, out+.1)


def pediment(m, w, s, z, width, out, curved):
    w.box(s, z, width, .55, .2, TRIM, out+.25)
    n = 8 if m.detail else 3
    if curved:
        arc = [(-width/2*cos(pi*i/n), .72*sin(pi*i/n)) for i in range(n+1)]
    else:
        arc = [(-width/2, 0), (0, .82), (width/2, 0)]
    for (a, b), (c, d) in zip(arc, arc[1:]):
        front = [w.pt(s+a, z+.2, out+.5), w.pt(s+c, z+.2, out+.5),
                 w.pt(s+c, z+.2+d, out+.5), w.pt(s+a, z+.2+b, out+.5)]
        m.quad(*front, SHADE)
        m.quad(front[3], front[2], w.pt(s+c, z+.2+d, out), w.pt(s+a, z+.2+b, out), TRIM)
    if m.detail:
        for (a, b), (c, d) in zip(arc, arc[1:]):
            m.beam(w.pt(s+a, z+.2+b, out+.5), w.pt(s+c, z+.2+d, out+.5), .085, TRIM, 4)


def order(m, w, s, z, top, out, round_, capital):
    """One pilaster or three-quarter column with its base and capital."""
    if round_:
        x, y = w.xy(s, out+.17)
        m.column(x, y, z+.38, .47, top-z-.38-capital, TRIM, 12 if m.detail else 5, .41, cap=False)
        depth, at = 1.24, out+.13
    else:
        w.box(s, z+.38, .84, .3, top-z-.38-capital, TRIM, out+.1, top=False)
        depth, at = .42, out+.12
    if m.detail:
        w.box(s, z, 1.12, depth, .38, TRIM, at)
    w.box(s, top-capital, 1.08, depth-.04, capital, SHADE if capital > .6 else TRIM, at)
    if m.detail:
        w.box(s, top-.14, 1.2, depth+.1, .14, TRIM, at+.01)
        if capital > .6:
            for u in (-.36, 0, .36):
                w.box(s+u, top-capital+.1, .2, .16, .55, TRIM, at+depth/2)
        else:
            for u in (-.5, .5):
                a = w.pt(s+u, top-.32, at-.1)
                m.beam(a, w.pt(s+u, top-.32, at+depth/2+.1), .2, TRIM, 8)


def cornice(m, w, c, z, h, out):
    """Entablature breaking forward over the four central columns."""
    w.box(c, z, 2*HX+.3, .5, h-.55, STONE, .1)
    w.box(c, z+h-.55, 2*HX+.64, 1.12, .55, TRIM, .3)
    w.box(c, z, 16.4, .4, h-.55, STONE, out+.14)
    w.box(c, z+h-.55, 16.8, .9, .55, TRIM, out+.52)
    for s in COLUMNS:
        w.box(c+s, z, 1.2, .5, h-.55, TRIM, out+.55)
        w.box(c+s, z+h-.55, 1.6, .5, .55, TRIM, out+1.19)
    if m.detail:
        n = 62
        for i in range(n):
            s = -HX+.3+(2*HX-.6)*i/(n-1)
            if min(abs(s-q) for q in COLUMNS) < .9:
                continue
            edge = .97 if abs(s) < 8.4 else .86
            w.box(c+s, z+h-.74, .22, .3 if edge > .9 else .42, .19, SHADE, edge-.21)


def swags(m, w, c, out):
    """Generic festoons between the upper capitals."""
    z = 18.42
    for i, b in enumerate(BAYS):
        o = out if 2 <= i <= 4 else 0
        if not m.detail:
            w.panel(c+b, z-.18, 3.1, .5, SHADE, o+.05)
            continue
        for side in (-1, 1):
            pts = [w.pt(c+b+side*(.22+1.35*t), z+.3-.95*t*(1-t)*2, o+.1) for t in (0, .25, .5, .75, 1)]
            for p, q in zip(pts, pts[1:]):
                m.beam(p, q, .13, SHADE, 4)
        w.box(c+b, z-.12, .36, .24, .52, TRIM, o+.1)


def front(m, w, facing):
    c, fwd = HX, .35
    w.box(c, 0, 16.4, fwd, TOP-.02, STONE, fwd/2, top=False)
    w.box(c, 0, 2*HX+.2, .3, BASE-.35, RUSTIC, .15)
    w.box(c, 0, 16.8, .3, BASE-.35, RUSTIC, fwd+.15)
    w.box(c, BASE-.35, 2*HX+.36, .5, .35, TRIM, .22)
    w.box(c, BASE-.35, 17.1, .5, .35, TRIM, fwd+.4)
    if m.detail:
        for z in (.82, 1.64, 2.46):
            for a, b, o in ((-HX, -8.45, .31), (-8.4, 8.4, fwd+.31), (8.45, HX, .31)):
                w.panel(c+(a+b)/2, z, b-a, .07, SHADE, o)
    for i, b in enumerate(BAYS):
        mid = 2 <= i <= 4
        o = fwd if mid else 0
        s = c+b
        # Few rooms glow at once. The hall usually stays dark after hours.
        low = (i*5+facing*3) % 7 == 1
        high = (i*3+facing*2) % 7 == 4
        sash(m, w, s, 1.35, 1.15, 1.05, (i+facing) % 5 == 3, o+.34)
        sash(m, w, s, 5.25, 1.6, 3.35, low, o+.04)
        surround(m, w, s, 5.25, 1.6, 3.35, o)
        pediment(m, w, s, 9.0, 2.75, o, i % 2 == 0)
        sash(m, w, s, 13.75, 1.6, 3.2, high, o+.04)
        surround(m, w, s, 13.75, 1.6, 3.2, o)
        w.box(s, 17.28, 2.55, .56, .24, TRIM, o+.24)
        if m.detail:
            for side in (-1, 1):
                w.box(s+side*1.08, 8.4, .2, .34, .6, TRIM, o+.16)
                w.box(s+side*1.08, 16.7, .2, .34, .58, TRIM, o+.16)
            if mid:
                for k in range(7):
                    w.box(s-.75+k*.25, BASE+.1, .12, .14, 1.0, TRIM, o+.38, top=False)
                w.box(s, BASE+1.1, 1.95, .28, .16, TRIM, o+.38)
    for s in PILASTERS:
        order(m, w, c+s, BASE, 10.95, 0, False, .5)
        order(m, w, c+s, MID, 19.05, 0, False, .85)
    for s in COLUMNS:
        order(m, w, c+s, BASE, 10.95, fwd, True, .5)
        order(m, w, c+s, MID, 19.05, fwd, True, .85)
    cornice(m, w, c, 10.95, MID-10.95, fwd)
    cornice(m, w, c, 19.05, TOP-19.05, fwd)
    swags(m, w, c, fwd)


def balustrade(m, a, b, z, crest, piers):
    """Open parapet on the inner side of a wall line. Piers are distances."""
    w = m.wall(a, b)
    rail = z+.85
    w.box(w.length/2, z, w.length, .55, .85, STONE, -.3)
    w.box(w.length/2, crest-.2, w.length, .46, .2, TRIM, -.3)
    for s in piers:
        w.box(s, rail, .82, .6, crest-rail+.06, TRIM, -.29)
    for p, q in zip(piers, piers[1:]):
        p, q = p+.41, q-.41
        if m.detail:
            n = max(1, round((q-p)/.4))
            for i in range(n):
                x, y = w.xy(p+(q-p)*(i+.5)/n, -.3)
                m.column(x, y, rail, .09, .4, TRIM, 4, .13, cap=False, phase=pi/4)
                m.column(x, y, rail+.4, .13, crest-.6-rail, TRIM, 4, .08, cap=False, phase=pi/4)
        else:
            # Alternating solids keep the parapet's open look at a distance.
            n = max(1, round((q-p)/2.2))
            for i in range(n):
                w.box(p+(q-p)*(i+.5)/n, rail, (q-p)/n*.55, .16, crest-.2-rail, TRIM, -.3, top=False)


def main_roof(m):
    z, top = TOP+.1, 23.05
    m.cap([(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)], z, LEAD)
    eaves = rectangle(0, 0, 34.4, 16.9)
    flat = rectangle(0, 0, 22.6, 7.2)
    m.prism(eaves, z+.05, top, SLATE, cap=LEAD, roof=flat)
    for e, f in zip(eaves, flat):
        m.beam((*e, z+.12), (*f, top+.04), .13, FLASH, 4)
    for x, y, w, d in ((-9.6, -2.3, 1.2, .9), (-9.3, 2.2, 1.1, .8), (9.7, -2.2, 1.2, .9),
                       (9.5, 2.3, 1.0, .8), (.9, 1.7, 1.4, 1.1), (-.8, -2.6, 1.1, .8)):
        m.box(x, y, top, w, d, .42, "c4c6c5", top=LEAD, bottom=False)
    m.box(1.4, 6.1, 21.55, 1.0, .8, .95, "c4c6c5", bottom=False)
    # The central staff, and the gilded vane by the north end.
    m.beam((0, 0, top), (0, 0, 31.1), .085, POLE, 5, .05)
    m.quad((.06, 0, 29.4), (2.3, .25, 29.25), (2.3, .25, 30.6), (.06, 0, 30.85), "2f4668")
    m.quad((.06, 0, 30.85), (2.3, .25, 30.6), (2.3, .25, 29.25), (.06, 0, 29.4), "2f4668")
    m.beam((-16.9, 0, z), (-16.9, 0, 25.6), .07, IRON, 5, .04)
    m.beam((-17.6, 0, 25.0), (-16.2, 0, 25.0), .06, GILT, 4)
    if m.detail:
        m.beam((-16.9, -.5, 24.5), (-16.9, .5, 24.5), .04, IRON, 4)
        m.beam((-17.4, 0, 24.5), (-16.4, 0, 24.5), .04, IRON, 4)
        m.quad((-17.6, 0, 24.8), (-17.1, 0, 24.95), (-17.1, 0, 25.3), (-17.6, 0, 25.45), GILT)
        m.quad((-17.6, 0, 25.45), (-17.1, 0, 25.3), (-17.1, 0, 24.95), (-17.6, 0, 24.8), GILT)
        m.dome(0, 0, 31.08, .13, .16, GILT, 6, 2)
    for s in COLUMNS:
        m.beam((s, -9.35, 22.5), (s, -14.0, 24.3), .075, POLE, 5, .05)


def annexe(m):
    ring = [(-HX, AE), (AX, AE), (AX, AW), (-HX, AW)]
    for a, b in zip(ring, ring[1:]):
        w = m.wall(a, b)
        c, n = w.length/2, w.length
        north = a[0] == b[0]
        w.box(c, 0, n+.16, .3, 3.3, STUCCO_LOW, .0)
        w.panel(c, 3.3, n, 7.85, STUCCO, 0)
        w.panel(c, 11.6, n, 7.4, STUCCO, 0)
        for z, h, o in ((3.3, .3, .16), (11.15, .45, .14), (19.0, .95, .08), (19.95, .3, .3)):
            w.box(c, z, n+o, .3, h, TRIM, o-.05)
        if m.detail:
            w.box(c, 5.0, n+.06, .2, .16, TRIM, .0)
        if north:
            for i, u in enumerate((-4.6, 0, 4.6)):
                for f, (z, h) in enumerate(((5.35, 3.25), (13.6, 3.25))):
                    sash(m, w, c+u, z, 1.5, h, (i, f) == (1, 0) or (i, f) == (2, 1), .05)
                    surround(m, w, c+u, z, 1.5, h, 0, SHADE)
                    if m.detail:
                        w.box(c+u, z+h+.27, 2.3, .5, .22, SHADE, .2)
                if i:
                    sash(m, w, c+u, 1.25, 1.1, 1.05, False, .18)
            w.panel(c-5.4, .05, 1.25, 2.35, "8d8c86", .18)
        elif a[1] == AW:
            # Visitors enter through the recess beside the Whitehall front.
            w.box(c, .02, 2.3, .4, 2.95, TRIM, .12)
            w.panel(c, .05, 1.5, 2.45, warm("d9b67d"), .34)
            if m.detail:
                w.panel(c, .05, .08, 2.45, IRON, .37)
                w.panel(c, 2.0, 1.5, .08, IRON, .37)
                for u in (-1.7, 1.7):
                    w.box(c+u, 2.35, .24, .24, .42, warm("ffd79a"), .4)
    m.cap([(AX, AW), (-HX, AW), (-HX, AE), (AX, AE)], 20.0, "85868a")
    # Sunken plant deck with the round fan housing seen from above.
    m.box(-21.1, 4.4, 20.0, 3.3, 5.0, 1.35, "6d7074", top="7d8083", bottom=False)
    m.column(-21.1, 4.9, 21.35, 1.15, .4, "cfd1cf", 14 if m.detail else 8, cap="4a4d50")
    m.box(-21.0, -1.6, 20.0, 3.0, 3.2, .9, "8e9194", bottom=False)
    z, crest = 20.25, 22.3
    balustrade(m, (-HX, AE), (AX, AE), z, crest, [.4, 5.09])
    balustrade(m, (AX, AE), (AX, AW), z, crest, [.41, 5.13, 10.27, 14.99])
    balustrade(m, (AX, AW), (-HX, AW), z, crest, [.41, 5.1])


def build(m):
    body = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]
    west, south, east, north = m.walls(body)
    for w in (west, east):
        w.panel(HX, 0, 2*HX, TOP, STONE, 0)
    south.panel(HY, 0, 2*HY, TOP, STUCCO, 0)
    north.panel(HY, 0, 2*HY, TOP, STUCCO, 0)
    for w in (north, south):
        for z, h in ((11.15, .45), (19.0, 1.5)):
            w.box(HY, z, 2*HY-.6, .2, h, TRIM, .02)
    front(m, west, 0)
    front(m, east, 1)
    annexe(m)
    main_roof(m)
    long = [.42]+[HX+s for s in (-2.5*BAY, *COLUMNS, 2.5*BAY)]+[2*HX-.42]
    for a, b in ((body[0], body[1]), (body[2], body[3])):
        balustrade(m, a, b, TOP, CREST, long)
    for a, b in ((body[1], body[2]), (body[3], body[0])):
        balustrade(m, a, b, TOP, CREST, [.42, 5.0, HY, 2*HY-5.0, 2*HY-.42])
    for s in (-14.5, -4.85, 4.85, 14.5):
        m.light(s, -10.6, 4.4, 7.5, "ffd7a0")
        m.light(s, 10.6, 4.4, 6.5, "ffd7a0")
    m.light(-21.2, -7.4, 2.6, 5, "ffcf90")
