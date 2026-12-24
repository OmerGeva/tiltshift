"""35-37 North Moore Street, the former refrigerating warehouse in Tribeca."""
from math import cos, sin, pi
from art import ashlar, brick, glass, leaf, metal, warm, window

W, S = 8.28, 26.8            # half width and half depth of the surveyed lot
CX, CY0, CY1 = -1.18, -6.23, 2.77   # open court on the east side
ROOF, PARAPET, DECK = 25.9, 27.1, 32.6

PLACE = dict(name="35 North Moore Street", at=[-74.007796, 40.7202164], angle=-7.46,
             group="building", view=[0, -10, 14, 18.95, 52, -24],
             anchor=[0, 0, 40], detail=58,
             replace=[[0, 0, 15.6, 52]])

TAN = dict(wall=brick("cdbb9b"), pier=brick("d6c5a6"), stone=ashlar("d9d1bf"),
           trim="ab8d6c", cap="b98f63", corbel=brick("a99a80"))
RED = dict(wall=brick("a2523e"), pier=brick("ad5a44"), stone=ashlar("cdc6b8"),
           trim="8c4434", cap="a5583d", corbel=brick("86402f"))
SIDE = brick("9b6a55")
CREAM = "d8cfbc"
COPING = "c9c3b5"
SASH = metal("6b3a33")
IRON = metal("2d3336")
BALLAST = "b9a98a"
PAVER = "a39d90"
UNIT = "9aa09e"
DUCT = metal("555a5c")
PANES = ("41545f", "4b606a", "384b57")

# Sill and head of each upper storey; the last one is the arcade.
FLOORS = ((6.35, 9.15), (10.1, 12.75), (14.45, 17.05), (18.1, 20.6))
SIGN = (13.2, 14.15)
PITCH, OPEN = 5.2, 4.3
SPRING, RADIUS = 22.75, 2.15


def pane(side, floor, i):
    n = (side*37 + floor*23 + i*41 + floor*i*7) % 17
    return warm("8a8b80") if n in (2, 9) else window("7c8c92") if n == 6 else glass(PANES[n % 3])


def facade(m, w, side, p):
    """Three arcaded bays with paired sash. Wall depth 0 is the recessed plane."""
    mid = w.length/2
    # Cast-iron base: a shaded opening in each bay behind the loading dock.
    w.panel(mid, 0, w.length, 5.45, IRON, .02)
    for b in range(3):
        s = mid + (b-1)*PITCH
        garage = side == 1 and b == 0
        if garage:
            w.panel(s, .1, 3.7, 3.7, metal("5b6164"), .06)
            if m.detail:
                for k in range(1, 6):
                    w.panel(s, .1+k*.62, 3.7, .07, IRON, .09)
        else:
            for k in range(3):
                paint = warm("b59a70") if (b+k+side) % 4 == 1 else glass("3a474c")
                w.panel(s+(k-1)*1.32, 1.35, 1.16, 2.55, paint, .06)
        w.panel(s, 4.1, 3.9, .75, glass("333f45"), .06)
    for b in range(4):
        w.box(mid+(b-1.5)*PITCH, 0, .62, .5, 5.0, IRON, .1)
    w.box(mid, 5.0, w.length, .5, .55, IRON, .1)

    # Projecting piers, one at each end and two between the bays.
    half = (w.length-3*PITCH)/2 + (PITCH-OPEN)/2
    for s, width in ((half/2, half), (mid-PITCH/2, PITCH-OPEN),
                     (mid+PITCH/2, PITCH-OPEN), (w.length-half/2, half)):
        w.box(s, 5.55, width, .3, SPRING-5.55, p["pier"], .15)
        lip = .16 if width < .92 else 0     # end capitals stop at the lot line
        w.box(s, 21.75, width+lip, .5, 1.0, p["cap"], .25)
        if m.detail:
            w.box(s, 22.62, width+lip*2, .66, .2, p["cap"], .33)

    n = 12 if m.detail else 7
    for b in range(3):
        s = mid + (b-1)*PITCH
        for f, (z0, z1) in enumerate(FLOORS):
            w.panel(s, z1, OPEN, .5, p["stone"], .07)
            w.box(s, z0-.24, OPEN, .22, .24, p["stone"], .11)
            for j in (0, 1):
                x = s + (j-.5)*2.12
                w.panel(x, z0, 1.52, z1-z0, SASH, .04)
                w.panel(x, z0+.1, 1.3, z1-z0-.2, pane(side, f+1, b*2+j), .07)
                if m.detail:
                    w.panel(x, (z0+z1)/2-.05, 1.3, .1, SASH, .1)
                    w.panel(x, z0+.1, .06, z1-z0-.2, SASH, .09)
                    if f == 2:
                        for k in range(3):
                            w.panel(x, z0+.2+k*.22, 1.4, .05, IRON, .14)
        # Arched pairs below one broad relieving arch.
        w.box(s, 21.4, OPEN, .22, .24, p["stone"], .11)
        for j in (0, 1):
            x = s + (j-.5)*2.1
            k = 8 if m.detail else 4
            w.arch(x, 21.64, 1.5, 2.6, SASH, .04, k)
            w.arch(x, 21.74, 1.28, 2.38, pane(side, 5, b*2+j), .07, k)
            if m.detail:
                w.panel(x, 22.85, 1.28, .1, SASH, .1)
                w.panel(x, 21.74, .06, 2.3, SASH, .09)
        arc = [(s-RADIUS*cos(pi*i/n), SPRING+RADIUS*sin(pi*i/n)) for i in range(n+1)]
        rim = [(s-(RADIUS+.3)*cos(pi*i/n), SPRING+(RADIUS+.3)*sin(pi*i/n)) for i in range(n+1)]
        for i in range(n):
            (a, za), (c, zc) = arc[i], arc[i+1]
            m.quad(w.pt(a, za, .3), w.pt(c, zc, .3), w.pt(c, 25.35, .3), w.pt(a, 25.35, .3), p["pier"])
            m.quad(w.pt(a, za, 0), w.pt(c, zc, 0), w.pt(c, zc, .3), w.pt(a, za, .3), p["trim"])
            (d, zd), (e, ze) = rim[i], rim[i+1]
            m.quad(w.pt(a, za, .35), w.pt(c, zc, .35), w.pt(e, ze, .35), w.pt(d, zd, .35), p["trim"])
        for x in (s-(PITCH+OPEN)/4, s+(PITCH+OPEN)/4):
            w.panel(x, SPRING, (PITCH-OPEN)/2, 25.35-SPRING, p["pier"], .3)
    edge = mid-1.5*PITCH
    for s in (edge/2, w.length-edge/2):
        w.panel(s, SPRING, edge, 25.35-SPRING, p["pier"], .3)

    # Blank stone band where the building carries its carved name.
    w.box(mid, SIGN[0], w.length, .44, SIGN[1]-SIGN[0], p["stone"], .22)
    # Corbel table, parapet and coping form the street roofline.
    w.box(mid, 25.35, w.length, .5, 1.35, p["pier"], .11)
    w.box(mid, 25.2, w.length, .46, .15, p["trim"], .23)
    for i in range(24):
        w.panel((i+.5)*w.length/24, 25.6, .34, .85, p["corbel"], .39)
    w.box(mid, 26.7, w.length, .85, .4, COPING, .22)

    # Suspended sheet-metal canopy and raised dock.
    reach = 3.1 if side == 0 else 2.4
    w.box(mid, 4.72, w.length-.3, reach, .22, IRON, .3+reach/2, top=metal("50575a"))
    dock = w.length if side == 0 else w.length-5.6
    w.box(w.length-dock/2, 0, dock-.3, 1.5, .95, "77736b", 1.05, top=metal("5d6263"))
    for k in range(3 if m.detail else 0):
        w.box(w.length-.95, 0, 1.4, .3, .72-k*.24, "817c73", 1.95+k*.3)
    for b in range(4):
        s = mid + (b-1.5)*PITCH*.98
        m.beam(w.pt(s, 4.94, reach+.1), w.pt(s, 8.8, .32), .045, IRON, 3)
    if m.detail:
        w.box(mid, 1.9, dock-3.6 if side == 0 else 6, .05, .05, IRON, 1.75)
        for i in range(7):
            s = mid + (i-3)*((dock-3.6)/6 if side == 0 else 1)
            w.box(s, .95, .05, .05, .95, IRON, 1.75)
        for b in (-1, 1):
            m.light(*w.pt(mid+b*PITCH/2, 2.7, .5), 1.9, "ffc386", True)


def court(m, walls):
    """Loft windows around the light court; a few rooms are occupied."""
    for side, w in enumerate(walls):
        n = 3
        for f in range(7):
            z = 2.1 + f*3.95 if f < 6 else 28
            for i in range(n):
                s = w.length*(i+.5)/n
                w.panel(s, z, 1.7, 2.35, SASH, .03)
                w.panel(s, z+.1, 1.48, 2.15, pane(side+3, f, i), .06)


def unit(m, x, y, z, w, d, h):
    m.box(x, y, z, w, d, h, UNIT, bottom=False)
    if m.detail:
        m.column(x, y, z+h, min(w, d)*.36, .12, DUCT, 10)


def hedge(m, x, y, z, w, d, h):
    m.box(x, y, z, w+.15, d+.15, .6, "8b8174", bottom=False)
    n = max(1, round(max(w, d)/1.5))
    for i in range(n):
        t = (i+.5)/n-.5
        px, py = (x+t*w, y) if w > d else (x, y+t*d)
        rx, ry = (w/n*.58, d*.55) if w > d else (w*.55, d/n*.58)
        tall = h*(.8+.2*((i*7+round(abs(x+y))) % 3)/2)
        m.ellipsoid(px, py, z+.45+tall/2, rx, ry, tall/2,
                    leaf(("61784a", "718351", "566f47")[i % 3]), 7 if m.detail else 5, 4)


def build(m):
    F = S-.3
    # Six original storeys wrap the court.
    body = [(-W, -F), (W, -F), (W, CY0), (CX, CY0), (CX, CY1), (W, CY1), (W, F), (-W, F)]
    m.prism(body, 0, ROOF, SIDE, cap=PAVER)
    south, _, c0, c1, c2, _, north, _ = m.walls(body)
    for w, p in ((south, TAN), (north, RED)):
        w.panel(w.length/2, 5.4, w.length, 20, p["wall"], .015)
    # Return the pier depth to the party walls.
    for sign, p in ((-1, TAN), (1, RED)):
        for x in (-W, W):
            m.quad(*((x, y, z) for y, z in ((sign*F, 5.55), (sign*S, 5.55),
                     (sign*S, 25.35), (sign*F, 25.35))[::1 if x*sign < 0 else -1]), p["pier"])
    facade(m, south, 0, TAN)
    facade(m, north, 1, RED)

    # Low party parapets around the two roof terraces.
    for x in (-W+.15, W-.15):
        m.box(x, -21.6, ROOF, .3, 9.6, 1.1, SIDE, top=COPING, bottom=False)
        m.box(x, 21.65, ROOF, .3, 9.5, 1.1, SIDE, top=COPING, bottom=False)

    # Set-back penthouse storeys. The north room ends in a sloping skylight.
    P0, P1, P2 = -16.9, 13.8, 16.9
    upper = [(-W, P0), (W, P0), (W, CY0), (CX, CY0), (CX, CY1), (W, CY1), (W, P1), (-W, P1)]
    m.prism(upper, ROOF, DECK, CREAM, cap=BALLAST)
    pw, _, u0, u1, u2, _, _, _ = m.walls(upper)
    m.box(0, (P1+P2)/2, ROOF, 2*W, P2-P1, 3.75, CREAM, bottom=False)
    lo, hi = 29.65, 33.0
    sky = glass("4d6169")
    m.quad((W, P2-.1, lo), (-W, P2-.1, lo), (-W, P1, hi), (W, P1, hi), sky)
    m.quad((-W, P1, DECK), (W, P1, DECK), (W, P1, hi), (-W, P1, hi), CREAM)
    for x in (-W, W):
        t = [(x, P1, lo), (x, P1, hi), (x, P2-.1, lo)]
        m.tri(*(t if x > 0 else t[::-1]), CREAM)
    for i in range(15 if m.detail else 8):
        x = -W+.06 + i*(2*W-.12)/(14 if m.detail else 7)
        m.beam((x, P2-.1, lo+.04), (x, P1, hi+.04), .06, metal("aab0ae"), 3)
    nw = m.wall((W, P2), (-W, P2))
    for w, seed in ((pw, 8), (nw, 9)):
        for i in range(6):
            s = w.length*(i+.5)/6
            w.panel(s, ROOF+.15, 2.45, 2.6, metal("c3c2b9"), .03)
            w.panel(s, ROOF+.25, 2.25, 2.4, pane(seed, 6, i), .06)
            if seed == 8 and i % 5:
                w.panel(s, ROOF+3.75, 2.25, 1.9, pane(seed, 7, i), .06)
    pw.box(pw.length/2, DECK-.1, pw.length, .4, .35, COPING, .05)

    # Court floor, its low western bay and its pale walls with paired sash.
    m.box((CX+W)/2, (CY0+CY1)/2, .02, W-CX-.02, CY1-CY0-.02, 1.0, "8f897c", bottom=False)
    m.box(CX+1.0, (CY0+CY1)/2, 1.02, 1.98, CY1-CY0-.04, 4.1, CREAM, top=PAVER, bottom=False)
    for w in (c0, c1, c2):
        w.panel(w.length/2, 1.02, w.length, ROOF-1.02, brick("c9b99c"), .015)
    court(m, (c0, c1, c2))

    # Stair and elevator bulkhead west of the court, with its flues and plant.
    bx, by = (-W+CX)/2, 0
    m.box(bx, by, DECK, W+CX, 12.46, 3.7, CREAM, top=BALLAST, bottom=False)
    m.box(-3.5, 2.6, 36.3, 3.0, 2.0, 1.6, brick("a7826b"), top=COPING, bottom=False)
    m.box(-1.95, 1.0, 36.3, .8, .8, 2.7, UNIT, bottom=False)
    unit(m, -3.0, -5.1, 36.3, 2.2, 1.6, 1.2)
    m.box(-6.0, -1.1, 36.3, 1.3, 1.5, .45, "e0ddd2", bottom=False)

    # Rooftop condensers and bent ducts on the south and north decks.
    for x, y, w, d, h in ((-6.6, -12.4, 1.9, 2.1, 1.45), (5.6, -12.4, 1.7, 1.6, 1.35),
                          (.8, -11.6, 1.1, 1.3, .8), (-4.8, 8.6, 1.9, 2.3, 1.6),
                          (6.9, 9.0, 1.3, 2.5, 1.35), (5.2, 11.0, 1.5, 1.2, .9),
                          (2.2, 11.6, 1.2, 1.0, .7)):
        unit(m, x, y, DECK, w, d, h)
    for x in (-W+.75, W-.75):
        m.box(x, -14.6, DECK, 1.1, 3.6, 1.25, "a7afae", bottom=False)
    for path in ([(-5.5, -11.4), (-3.4, -11.7), (-2.9, -13), (-2.9, -15.6)],
                 [(4.8, -12.2), (2.9, -12.4), (2.3, -13.4), (2.3, -15.6)],
                 [(-6.8, 11.6), (-3.2, 11.6), (-2.2, 10.2), (-2.2, 8.9)]):
        m.rail([(*q, DECK+.65) for q in path], .42, DUCT, 6 if m.detail else 4)
    if m.detail:
        steel = metal("6d7170")
        for z in (.55, 1.05):
            for a, b in (((CX, CY0-.15), (W, CY0-.15)), ((CX, CY1+.15), (W, CY1+.15))):
                m.beam((*a, DECK+z), (*b, DECK+z), .03, steel, 3)
            for y in (-6.1, 6.1):
                m.beam((-W+.1, y, 36.3+z), (CX-.1, y, 36.3+z), .03, steel, 3)
        for i in range(7):
            x = CX + i*(W-CX)/6
            for y in (CY0-.15, CY1+.15):
                m.box(x, y, DECK, .05, .05, 1.05, steel, bottom=False)
        for x, y in ((-2.5, 21.5), (3, 21), (.8, -21.5), (4.3, -22.6)):
            m.box(x, y, ROOF+.35, 1.7, .9, .12, "7b6650")
            for d in (-1.2, 1.2):
                m.box(x+d, y, ROOF, .55, .6, .42, "6a5a4a", bottom=False)

    # Planted terrace edges.
    hedge(m, 0, -25.4, ROOF, 14.4, .9, 1.35)
    hedge(m, -7.3, -20.8, ROOF, 1.1, 6.6, 2.3)
    hedge(m, 7.3, -20.9, ROOF, 1.1, 7.2, 2.5)
    hedge(m, -7.3, 20.8, ROOF, 1.1, 5.6, 2.2)
    m.box(-2.7, -21.9, ROOF, 1.6, 2.4, .55, "c5bda9", bottom=False)
