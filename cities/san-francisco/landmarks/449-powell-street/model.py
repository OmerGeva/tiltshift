"""449 Powell Street, the 1913 brick palazzo on the Sutter Street corner.

Local metres, turned so +X runs east along Sutter and +Y north up Powell.
Heights are USGS laser elevations minus the map ground at PLACE (31.38 m).
See source.json for what is measured and what is estimated.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(
    name="449 Powell Street", at=[-122.408861, 37.789006], angle=8.85,
    group="building", order=99, view=[1, 2, 8, 19.95, 47, 212], detail=52,
    # The city footprint. It meets the neighbors on the south and west.
    replace=[[[15.6, -11.78], [15.48, 11.66], [-15.56, 11.49], [-15.52, -11.78]]])

W, E, S, N = -15.35, 15.32, -12.85, 10.4       # wall planes from laser returns
BASE = -3.0                                    # both streets slope, so go below
HEAD, SILL, BELT, STRING = 4.55, 6.0, 9.6, 16.15
EAVE, ROOF = 19.77, 19.5
WELL = (-3.95, 5.4, -4.7, -.2)                 # x0, x1, y0, y1 of the light well
WELL_FLOOR = 15.45

BRICK = brick("9e907e")
SIDE = brick("aa9d8d")
STONE = ashlar("cdc0a8")
CREAM = metal("e0d8c4")
SHADE = metal("9c8a70")
IRON = metal("4a4842")
MARBLE = metal("36433d")
FASCIA = metal("2c2d2f")
PANEL = "dccfae"
DARK = glass("33424a")
BLIND = glass("8a938e")
SHOP = glass("465860")
ROOM = window("62605a")
SHOPLIT = warm("b69a72")
MEMBRANE = "aeaa9d"
PLANT = "b9b8b0"
VENT = "a19d94"

MODULE = (E-W)/11                              # Sutter Street bay spacing
SUTTER = [MODULE*k for k in (1, 2, 3, 4.5, 5.5, 6.5, 8, 9, 10)]
MID = (N-S)/2                                  # Powell Street arches centre here
POWELL = [3.6, MID-2.75, MID, MID+2.75, 18.1, 20.9]


def build(m):
    sutter = m.wall((E, N), (W, N))            # distance runs west from the corner
    powell = m.wall((E, S), (E, N))
    turn = powell.length                       # Powell is laid out from the corner
    shell(m)
    second(m, sutter, SUTTER, {1, 6}, lambda d: d)
    second(m, powell, POWELL, {2, 5}, lambda d: turn-d)
    for i, s in enumerate(SUTTER):
        if i not in (3, 4, 5):
            tall(m, sutter, s, i in (2, 7))
    tall(m, powell, turn-POWELL[0], False)
    for i, s in enumerate(POWELL[4:]):
        small(m, powell, turn-s, 10.75, 1.75, i == 0)
        small(m, powell, turn-s, 13.35, 1.7, False)
    loggia(m, sutter, SUTTER[3:6], (0,))
    loggia(m, powell, [turn-s for s in POWELL[1:4]], (1, 2))
    # Fourth floor. Narrow slits sit between some of the windows.
    for i, s in enumerate(SUTTER):
        if i != 4:
            small(m, sutter, s, 16.42, 1.62, i in (0, 5, 8), i % 3 == 1)
    for i, d in enumerate((POWELL[0], POWELL[1], POWELL[3], POWELL[4], POWELL[5])):
        small(m, powell, turn-d, 16.42, 1.62, i == 3, i == 1)
    slits = [(sutter, (SUTTER[2]+SUTTER[3])/2), (sutter, (SUTTER[5]+SUTTER[6])/2),
             (powell, turn-(POWELL[0]+POWELL[1])/2), (powell, turn-(POWELL[4]+POWELL[5])/2)]
    for w, s in slits:
        w.panel(s, 16.6, .42, 1.35, DARK, .05)
    medallion(m, sutter, SUTTER[4])
    medallion(m, powell, turn-MID)
    storefront(m, sutter, [.6, 5.6, 10.4, 15.1, 19.9, 25.0, 30.3], lambda d: d, (0, 2, 3), 4)
    storefront(m, powell, [.6, 5.6, 10.3, 15.0, 19.4, 23.0], lambda d: turn-d, (0, 1, 3), 4)
    cornice(m, sutter, powell)
    rooftop(m)


def band(m, z, h, out, paint, back=0, top=None):
    """A moulding that shares one mitre at the street corner."""
    front = [(W, N+out), (E+out, N+out), (E+out, S)]
    inner = [(W, N-back), (E-back, N-back), (E-back, S)]
    for i in (0, 1):
        p, q, r, t = front[i], front[i+1], inner[i+1], inner[i]
        m.quad((*q, z), (*p, z), (*p, z+h), (*q, z+h), paint)
        m.quad((*t, z+h), (*r, z+h), (*q, z+h), (*p, z+h), top or paint)
        m.quad((*p, z), (*q, z), (*r, z), (*t, z), SHADE)
    m.quad((W, N+out, z), (W, N, z), (W, N, z+h), (W, N+out, z+h), paint)
    m.quad((E, S, z), (E+out, S, z), (E+out, S, z+h), (E, S, z+h), paint)


def shell(m):
    def face(p, q, z, top, paint):
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), paint)
    ne, nw, sw, se = (E, N), (W, N), (W, S), (E, S)
    for p, q in ((se, ne), (ne, nw)):
        face(p, q, BASE, HEAD, FASCIA)
        face(p, q, HEAD, 18.3, BRICK)
        face(p, q, 18.3, EAVE, STONE)
    face(nw, sw, BASE, ROOF, SIDE)
    face(sw, se, BASE, ROOF, SIDE)
    x0, x1, y0, y1 = WELL
    well = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap([sw, se, ne, nw], ROOF, MEMBRANE, [well[::-1]])
    for p, q in zip(well, well[1:]+well[:1]):
        face(q, p, WELL_FLOOR, ROOF, "a69d8f")
    m.cap(well, WELL_FLOOR, "8f8b81")
    cx, cy = (x0+x1)/2, (y0+y1)/2
    # Raised rim of the light well and the two party wall parapets.
    for x, y, a, b in ((cx, y0-.2, x1-x0+.8, .4), (cx, y1+.2, x1-x0+.8, .4),
                       (x0-.2, cy, .4, y1-y0), (x1+.2, cy, .4, y1-y0)):
        m.box(x, y, ROOF, a, b, .5, PLANT, bottom=False)
    m.box(W+.27, (S+9.4)/2, ROOF, .5, 9.4-S, .95, SIDE, top="b79d88", bottom=False)
    m.box((W+.52+2.6)/2, S+.25, ROOF, 2.6-W-.52, .46, .55, SIDE, top=PLANT, bottom=False)
    m.box(13, S+.25, ROOF, 3.3, .46, .5, SIDE, top=PLANT, bottom=False)
    if m.detail:
        for x in (-2.2, .7, 3.6):
            for y, out in ((y0, .04), (y1, -.04)):
                a, b = ((x+.5, y+out), (x-.5, y+out)) if out > 0 else ((x-.5, y+out), (x+.5, y+out))
                face(a, b, 16.6, 18.3, DARK)


def second(m, w, bays, on, at):
    for i, d in enumerate(bays):
        s = at(d)
        pane = ROOM if i in on else DARK
        if m.detail:
            w.panel(s, SILL+.4, 1.86, 2.86, STONE, .05)
            w.box(s, SILL+3.2, 2.0, .2, .16, STONE, .1)
            w.panel(s, SILL+.46, 1.36, 2.56, CREAM, .08)
            w.panel(s, SILL+.54, 1.18, 1.14, pane, .11)
            w.panel(s, SILL+1.78, 1.18, 1.16, pane, .11)
        else:
            w.panel(s, SILL+.42, 1.8, 2.8, STONE, .05)
            w.panel(s, SILL+.54, 1.2, 2.4, pane, .1)


def tall(m, w, s, on):
    """Casements under a transom."""
    pane = ROOM if on else DARK
    if not m.detail:
        w.panel(s, 10.85, 1.42, 3.5, CREAM, .05)
        w.panel(s, 10.95, 1.14, 3.3, pane, .1)
        return
    w.panel(s, 10.8, 1.5, 3.55, CREAM, .05)
    w.panel(s, 13.5, 1.24, .74, DARK, .08)
    for k in (-1, 1):
        w.panel(s+k*.32, 10.92, .5, 2.44, pane, .08)
        for z in (11.5, 12.1, 12.72):
            w.panel(s+k*.32, z, .5, .045, CREAM, .1)
    w.box(s, 10.66, 1.75, .22, .15, STONE, .11)
    # Flat brick arch over the opening.
    w.panel(s, 14.37, 1.8, .34, SHADE, .03)


def small(m, w, s, z, h, on, blind=False):
    pane = ROOM if on else BLIND if blind else DARK
    if m.detail:
        w.panel(s, z-.06, 1.24, h+.12, CREAM, .05)
        w.panel(s, z+.02, 1.0, h/2-.05, pane, .08)
        w.panel(s, z+h/2+.03, 1.0, h/2-.05, pane, .08)
        w.box(s, z-.15, 1.4, .16, .1, STONE, .08)
    else:
        w.panel(s, z, 1.06, h, pane, .06)


def loggia(m, w, bays, on):
    """Three arched doors behind one shallow iron balcony."""
    c, deck = bays[1], 10.12
    span = 8.0
    w.box(c, deck-.3, span, .95, .3, STONE, .475)
    n = 10 if m.detail else 5
    for i, s in enumerate(bays):
        pane = ROOM if i in on else DARK
        if m.detail:
            w.arch(s, deck, 2.3, 4.95, STONE, .04, n)
            w.arch(s, deck, 1.86, 4.7, SHADE, .07, n)
            w.arch(s, deck, 1.6, 4.55, CREAM, .1, n)
            w.arch(s, 13.3, 1.24, 1.2, DARK, .13, n)
            for k in (-1, 1):
                w.panel(s+k*.33, deck+.2, .5, 2.8, pane, .13)
                for j in range(1, 5):
                    w.panel(s+k*.33, deck+.2+j*.56, .5, .045, CREAM, .15)
                w.panel(s+k*.33, deck+.2, .045, 2.8, CREAM, .15)
            w.box(s, 14.95, .5, .3, .5, STONE, .15)
        else:
            w.arch(s, deck, 2.2, 4.9, STONE, .04, n)
            w.arch(s, deck+.15, 1.35, 4.3, pane, .1, n)
    for s in ((bays[0]+c)/2, (c+bays[2])/2):
        # Plain shield shapes between the arches.
        m.quad(w.pt(s, 14.0, .16), w.pt(s+.34, 14.4, .16), w.pt(s, 15.05, .16),
               w.pt(s-.34, 14.4, .16), STONE)
    top, out = deck+1.05, .86
    if m.detail:
        w.box(c, top, span-.1, .06, .07, IRON, out)
        for k in (-1, 1):
            w.box(c+k*(span/2-.08), top, .06, out, .07, IRON, out/2)
        count = 27
        for i in range(count+1):
            s = c+(i/count-.5)*(span-.16)
            w.panel(s, deck, .045, 1.05, IRON, out)
        for k in range(6):
            w.box(c+(k/5-.5)*(span-.7), deck-.62, .26, .6, .33, STONE, .3)
    else:
        w.panel(c, top-.05, span-.1, .12, IRON, out)


def medallion(m, w, s):
    """An abstract oval and ribbon in place of the carved relief."""
    z, n = 17.1, 12 if m.detail else 6
    rim = [w.pt(s+.62*cos(2*pi*i/n), z+.8*sin(2*pi*i/n), .2) for i in range(n)]
    hub = w.pt(s, z, .3)
    for i in range(n):
        m.tri(hub, rim[i], rim[(i+1) % n], STONE)
    for k in (-1, 1):
        pts = [w.pt(s+k*.6, z+.1, .12), w.pt(s+k*1.55, z+.25, .12), w.pt(s+k*1.35, z+.72, .12),
               w.pt(s+k*.5, z+.55, .12)]
        m.quad(*(pts if k > 0 else pts[::-1]), STONE)


def storefront(m, w, marks, at, lights, blanks):
    """Marble piers, blank sign panels and display windows. No lettering."""
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        s, wide = at((a+b)/2), b-a-.8
        entry = i == len(marks)-2
        if i < blanks:
            w.panel(s, 3.05, wide, 1.4, PANEL, .06)
        if entry:
            # Upstairs entrance, dark and set beneath a plain fascia.
            w.panel(s, BASE, wide, 3.4-BASE, DARK, .05)
            w.box(s, 3.4, wide, .5, .5, FASCIA, .25)
            w.panel(s+wide*.22, .2, wide*.3, 2.6, SHOPLIT, .08)
            continue
        z = max(-.4, 0) if w.a[1] == w.b[1] else -.55
        w.panel(s, z, wide, 2.45-z, SHOP, .06)
        if i in lights:
            w.panel(s-wide*.24, z+.12, wide*.44, 2.0-z, SHOPLIT, .09)
        if m.detail:
            for k in (1, 2):
                w.panel(s-wide/2+k*wide/3, z, .08, 2.45-z, IRON, .12)
            w.panel(s, 1.95, wide, .07, IRON, .12)
    for d in marks:
        d = min(max(d, .42), w.length-.42)
        w.box(at(d), BASE, .8, .24, HEAD-BASE, MARBLE, .12)


def cornice(m, sutter, powell):
    band(m, HEAD, .3, .2, STONE)
    band(m, SILL, .42, .26, STONE)
    band(m, BELT, .22, .4, STONE)
    band(m, BELT+.22, .25, .72, STONE)
    band(m, STRING, .16, .12, STONE)
    band(m, 18.25, .2, .2, STONE)
    band(m, 19.22, .55, .82, STONE, back=.75, top="b8b2a4")
    # Inner edge of the raised gutter.
    m.quad((W, N-.75, ROOF), (E-.75, N-.75, ROOF), (E-.75, N-.75, EAVE), (W, N-.75, EAVE), PLANT)
    m.quad((E-.75, N-.75, ROOF), (E-.75, S, ROOF), (E-.75, S, EAVE), (E-.75, N-.75, EAVE), PLANT)
    # The west and south ends of the gutter stand above the party walls.
    m.quad((W, N, ROOF), (W, N-.75, ROOF), (W, N-.75, EAVE), (W, N, EAVE), STONE)
    m.quad((E-.75, S, ROOF), (E, S, ROOF), (E, S, EAVE), (E-.75, S, EAVE), STONE)
    for w in (sutter, powell):
        n = round(w.length/(.85 if m.detail else 1.7))
        for i in range(n):
            s = (i+.5)*w.length/n
            w.box(s, 18.68, .34 if m.detail else .5, .62, .54, STONE, .31)
        if m.detail:
            # Small gutter clips give the eave its fine rhythm.
            n = round(w.length/1.7)
            for i in range(n):
                w.box((i+.5)*w.length/n, EAVE-.3, .1, .1, .34, CREAM, .86)
            # Corner rope mouldings, stopping at each course.
            for z, h in ((10.4, 5.5), (16.45, 1.7)):
                for s in (.32, w.length-.32):
                    w.box(s, z, .14, .12, h, SHADE, .06)


def flag(m, x, y, foot, top, run, z, h):
    m.column(x, y, foot, .08, top-foot, CREAM, 6, .04)
    a = (x, y)
    # Plain stripes and a plain blue corner, without stars.
    def cloth(u, lo, hi, paint, off):
        c = (x+run[0]*u, y+run[1]*u)
        d = (off*run[1], -off*run[0])
        for side in (1, -1):
            q = [(p[0]+side*d[0], p[1]+side*d[1], v) for p, v in ((a, lo), (c, lo), (c, hi), (a, hi))]
            m.quad(*(q if side > 0 else q[::-1]), paint)
    n = 7 if m.detail else 3
    for i in range(n):
        cloth(1, z+h*i/n, z+h*(i+1)/n, "e6e0d4" if i % 2 else "b8464a", .004)
    cloth(.42, z+h*3/7, z+h, "3f5585", .02)


def rooftop(m):
    z = ROOF
    # Rear penthouse with two raised skylights.
    m.box(6.95, -11.4, z, 8.0, 2.85, 2.5, SIDE, top="77756f", bottom=False)
    for x, w in ((5.5, 2.3), (8.75, 1.9)):
        m.box(x, -11.4, z+2.5, w, 1.5, .62, IRON, top=DARK, bottom=False)
    # Ventilation plant, ducts and the low enclosures beside them.
    m.box(-8.5, -6.9, z, 1.7, 4.9, 2.0, PLANT, top="a2a39e", bottom=False)
    m.box(-8.3, -11, z, 2.0, 3.1, 1.25, VENT, bottom=False)
    m.box(-11.5, -7.0, z, 1.8, 2.9, 1.4, PLANT, bottom=False)
    m.box(-2.1, -7.2, z, 1.6, 2.6, 1.6, PLANT, bottom=False)
    m.box(-.2, -8.7, z, 1.3, 3.3, .55, VENT, bottom=False)
    m.box(-2.1, -11.6, z, 4.5, 2.0, .6, PLANT, bottom=False)
    m.box(-12.7, 5.7, z, 3.5, 1.1, 1.0, PLANT, bottom=False)
    m.column(-11.0, 5.7, z+1, .65, .95, PLANT, 12 if m.detail else 6)
    m.box(12.42, 9.05, z, .9, .7, 2.05, PLANT, bottom=False)
    flag(m, 14.1, 9.25, z, 26.45, (-1.5, -1.3), 24.7, 1.5)
    flag(m, 14.55, -3.9, z, 24.2, (1.45, -1.1), 22.35, 1.6)
    if not m.detail:
        return
    for x, w in ((-13.4, 1.0), (-12.1, 1.0), (-10.6, .9)):
        m.box(x, -9.7, z, w, 1.1, .7, VENT, top=PLANT, bottom=False)
    m.box(-8.5, -7.0, z+2, 1.3, 1.8, .35, IRON, bottom=False)
    m.box(-12.5, 8.0, z, .7, .6, 1.85, PLANT, bottom=False)
    # Seams and conduits that divide the rear half of the roof.
    m.box(-9.6, -3.2, z, 10.3, .16, .4, PLANT, bottom=False)
    m.box(3.2, -5.5, z, 13.4, .16, .4, PLANT, bottom=False)
    m.box(10.4, -7.6, z, .16, 4.0, .8, PLANT, bottom=False)
    m.beam((6.9, -8.7, z+.5), (9.3, -5.8, z+.5), .26, VENT, 6)
    for y in (-6.1, -5.0):
        m.beam((10.4, y, z), (10.4, y, 22.3), .07, IRON, 4)
    m.beam((10.4, -6.1, 22.2), (10.4, -5.0, 22.2), .07, IRON, 4)
    for x, y in ((1, 5.8), (4.5, 5.6), (-7.2, -.7), (-9.9, -.8), (10.9, -3.8), (3.9, -6.1)):
        m.column(x, y, z, .2, .55, VENT, 8)
