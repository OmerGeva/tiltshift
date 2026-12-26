"""Bankers Investment Building, 722-742 Market Street, through to 49 Geary Street.

East and north metres from a point inside the L-shaped plan. Heights are above
14.55 m, the map's ground level there. Market Street lies about 0.7 m below it
and Geary Street 0.5 m above. See source.json for measurements and estimates.
"""
from math import cos, sin, pi, radians
from art import glass, metal, warm, window

# Surveyed outline. The mask follows it, the walls add small lidar corrections.
SITE = [(-13.4, -43.8), (27.2, -3.5), (16.7, 9.0), (12.1, 37.8), (-17.5, 33.2),
        (-13.8, 9.2), (8.2, 12.9), (-23.9, -19.1)]
PLACE = dict(name="Bankers Investment Building", at=[-122.4043583, 37.7874434], angle=0,
             group="building", view=[2, -10, 12, 18.75, 55, -28], detail=58, replace=[SITE])

A, B, C, D = (-13.2, -44.0), (27.2, -3.5), (12.06, 37.4), (-17.44, 32.8)
E1, F, G, H = (16.7, 9.0), (-13.8, 9.2), (8.2, 12.9), (-23.9, -19.1)
RING = [A, B, E1, C, D, F, G, H]

STONE, PALE, SHADE = "cfc09f", "ddd0b2", "a99b7e"
PARTY, ROOF, COPING = "c4bcab", "d3d4cf", "bdb8aa"
SASH, IRON, AWNING = "2c4442", "33393c", "a4463e"
PANE = glass("4c5f68")
TEAL = glass("4a8f88")
SHOP = warm("65736f")
ROOM = window("66767c")
DECK, TOP = 27.15, 27.85
MARKET, GEARY = radians(44.9), radians(8.9)


def occupied(face, bay, row, k):
    """The same scattered rooms at both levels of detail."""
    return (bay*29+row*47+k*23+face*61+bay*row*11+k*k*5) % 19 < 4


def band(w, z, h, project, tint, top=None):
    """A straight moulding, set 0.2 m into the wall."""
    w.box(w.length/2, z, w.length, project+.2, h, tint, (project-.2)/2, top)


def group(m, w, face, bay, row, mid, z, h, width):
    """Four sashes between piers, lit one room at a time."""
    pitch = width/4
    w.panel(mid, z, width, h, SASH if m.detail else PANE, .05)
    for k in range(4):
        s = mid+(k-1.5)*pitch
        on = occupied(face, bay, row, k)
        if m.detail or on:
            w.panel(s, z+.1, pitch-.32, h-.2, ROOM if on else PANE, .1)
        if m.detail and k:
            w.panel(s-pitch/2, z, .16, h, STONE, .15)
    if m.detail:
        w.panel(mid, z+h*.62, width, .08, SASH, .13)


def second(m, w, face, bay, mid, width):
    """Second floor: one wide pane between two narrow ones."""
    z, h = 8.4, 2.55
    w.panel(mid, z, width, h, SASH if m.detail else PANE, .05)
    for k, (s, v) in enumerate(((-.385, .2), (0, .5), (.385, .2))):
        on = occupied(face, bay, 0, k)
        if m.detail or on:
            w.panel(mid+s*width, z+.1, v*width-.05, h-.2, ROOM if on else PANE, .1)
    if m.detail:
        for k in (-1, 1):
            w.panel(mid+k*width*.268, z, .17, h, STONE, .15)
            w.box(mid+k*width*.268, z+h-.6, .22, .3, .6, PALE, .2, top=False)


def upper(m, w, face, bays):
    """The shared order on Market and Geary, second floor to parapet."""
    step = w.length/bays
    width = step-1.45
    for j in range(bays):
        mid = (j+.5)*step
        second(m, w, face, j, mid, width)
        group(m, w, face, j, 1, mid, 12.25, 2.8, width)
        group(m, w, face, j, 2, mid, 16.1, 2.65, width)
        group(m, w, face, j, 3, mid, 22.65, 2.95, width)
        if m.detail:
            w.panel(mid, 15.3, width-.3, .5, PALE, .06)
            for s in (-.25, .25):                          # rose marble lozenges
                a, r = mid+s*step, .15
                m.quad(w.pt(a-r, 11.45, .09), w.pt(a, 11.45-r, .09),
                       w.pt(a+r, 11.45, .09), w.pt(a, 11.45+r, .09), "a8665a")
    for j in range(bays+1):
        s = min(max(j*step, .5), w.length-.5)
        w.box(s, 8.35, 1.05, .4, 2.6, PALE, .02, top=False)
        w.box(s, 12.05, 1.05, .5, 7.0, STONE, .07, top=False)
        w.box(s, 22.5, .95, .4, 3.3, STONE, .04, top=False)
        if m.detail:
            w.box(s, 12.05, 1.25, .62, .4, PALE, .08)       # base
            w.box(s, 18.0, 1.12, .6, .3, PALE, .09)         # capital, two steps
            w.box(s, 18.3, 1.3, .76, .75, PALE, .1)
            w.panel(s, 12.8, .5, 2.15, PALE, .35)
            w.panel(s, 15.65, .5, 2.1, PALE, .35)
            w.panel(s, 15.1, .36, .36, SHADE, .36)
            w.panel(s, 22.95, .46, 2.4, PALE, .27)
            r = .2
            m.quad(w.pt(s-r, 19.65, .1), w.pt(s, 19.65-r, .1),
                   w.pt(s+r, 19.65, .1), w.pt(s, 19.65+r, .1), "a8665a")
    band(w, 8.0, .25, .35, PALE)
    band(w, 11.75, .3, .42, PALE)
    band(w, 20.55, .5, 1.05, PALE)
    band(w, 22.2, .3, .28, PALE)
    band(w, 26.2, .55, .6, PALE)
    if m.detail:
        band(w, 11.0, .16, .2, SHADE)
        band(w, 19.1, .22, .28, PALE)
        band(w, 20.0, .16, .3, SHADE)
        band(w, 25.85, .16, .24, SHADE)
        n = bays*8
        for i in range(n):
            w.box((i+.5)*w.length/n, 20.2, .3, .75, .35, SHADE, .4, top=False)


def arcade(m, w):
    """Nine wide arches over glass shops on Market Street."""
    step = w.length/9
    r = step/2-.52
    z = 3.3
    n = 12 if m.detail else 8
    for j in range(9):
        mid = (j+.5)*step
        w.panel(mid, -.75, step-1.0, 3.75, SHOP if j in (1, 3, 4, 7) else PANE, .06)
        for i in range(n):                                  # glazed lunette
            a, b = pi*i/n, pi*(i+1)/n
            m.tri(w.pt(mid, z, .06), w.pt(mid+r*cos(a), z+r*sin(a), .06),
                  w.pt(mid+r*cos(b), z+r*sin(b), .06), TEAL)
            if m.detail:
                q = r+.3
                m.quad(w.pt(mid+r*cos(a), z+r*sin(a), .16), w.pt(mid+q*cos(a), z+q*sin(a), .16),
                       w.pt(mid+q*cos(b), z+q*sin(b), .16), w.pt(mid+r*cos(b), z+r*sin(b), .16), PALE)
        # A plain sloping awning, no lettering.
        s, t = mid-step/2+.45, mid+step/2-.45
        m.quad(w.pt(s, 2.68, 1.05), w.pt(t, 2.68, 1.05), w.pt(t, 3.2, .08), w.pt(s, 3.2, .08), AWNING)
        m.quad(w.pt(s, 2.42, 1.05), w.pt(t, 2.42, 1.05), w.pt(t, 2.68, 1.05), w.pt(s, 2.68, 1.05), "8d3a34")
        if m.detail:
            m.quad(w.pt(s, 3.18, .08), w.pt(t, 3.18, .08), w.pt(t, 2.66, 1.05), w.pt(s, 2.66, 1.05), "7a332e")
            for k in (-1, 0, 1):
                w.panel(mid+k*step*.21, -.75, .09, 3.75, SASH, .11)
            for k in (-1, 1):
                w.panel(mid+k*r*.36, z, .09, r*.92, SASH, .11)
            w.panel(mid, z+.95, r*1.86, .09, SASH, .12)
            if j > 6:                                       # blank sign boards
                w.box(mid, 3.45, 3.9, .12, .6, "455150", .2)
    for j in range(10):
        s = min(max(j*step, .4), w.length-.4)
        w.box(s, -.95, .72, .5, 4.1, SHADE, .1, top=False)
        if m.detail:
            w.box(s, 3.1, .95, .6, .3, PALE, .1)
            if 0 < j < 9:                                   # simplified spandrel relief
                m.tri(w.pt(s, 4.0, .1), w.pt(s+1.25, 6.05, .1), w.pt(s-1.25, 6.05, .1), PALE)
                m.tri(w.pt(s, 4.6, .14), w.pt(s+.62, 5.85, .14), w.pt(s-.62, 5.85, .14), SHADE)
    if m.detail:
        band(w, 6.4, .2, .22, PALE)


def geary_shops(m, w):
    step = w.length/5
    for j in range(5):
        mid = (j+.5)*step
        # The first bay is the taller entrance to 49 Geary.
        w.panel(mid, .45, step-1.2, 5.1 if j == 0 else 4.3, SHOP if j in (0, 2) else PANE, .06)
        if m.detail:
            w.panel(mid, 3.45, step-1.2, .14, SASH, .11)
            for k in (-1, 1):
                w.panel(mid+k*step*.14, .45, .1, 4.3, SASH, .11)
            if j:
                w.box(mid, 5.2, step-1.2, .14, .85, "8f8570", .1)   # blank sign panel
    for j in range(6):
        s = min(max(j*step, .55), w.length-.55)
        w.box(s, -.3, 1.0, .4, 7.0, PALE, .06, top=False)
        if m.detail and 1 < j < 5:                          # blank blade panels
            w.box(s, 12.8, .1, .8, 2.6, "7b4a44", .82)
    band(w, 6.75, .25, .25, PALE)
    # Iron fire escape on the eastern bay.
    levels = [7.85, 11.85, 15.65, 22.25]
    for i, z in enumerate(levels):
        w.box(3.7, z, 4.7, .95, .1, IRON, .85)
        if m.detail:
            for h in (.5, .98):
                w.model.rail([w.pt(1.35, z+h, .35), w.pt(1.35, z+h, 1.32), w.pt(6.05, z+h, 1.32),
                              w.pt(6.05, z+h, .35)], .035, IRON, 3)
            for k in range(7):
                p = 1.35+k*4.7/6
                m.beam(w.pt(p, z, 1.32), w.pt(p, z+.98, 1.32), .03, IRON, 3)
            if i < 3:
                for d in (.75, 1.15):
                    m.beam(w.pt(3.1, z+.1, d), w.pt(4.5, levels[i+1], d), .05, IRON, 3)


def skylight(m, x, y, size, rise, angle):
    c, s = cos(angle), sin(angle)
    h = size/2
    ring = [(x+u*c-v*s, y+u*s+v*c) for u, v in ((-h, -h), (h, -h), (h, h), (-h, h))]
    m.sides(ring, DECK, ring, DECK+.35, COPING)
    peak = (x, y, DECK+rise)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, DECK+.35), (*b, DECK+.35), peak, glass("8199a0"))
        if m.detail:
            m.beam((*a, DECK+.35), peak, .06, PALE, 3)


def roof(m):
    for x, y in [(-10.8, -24.0), (-6.3, -19.5), (-1.85, -15.0), (2.9, -10.5), (7.4, -6.0), (12.3, -1.5)]:
        skylight(m, x, y, 3.5, 1.45, MARKET)
    for x, y in [(-13.25, 25.3), (-6.8, 22.1), (-1.2, 23.2)]:
        skylight(m, x, y, 3.9, 1.6, GEARY)
    skylight(m, 15.4, 5.5, 2.5, 1.0, radians(-50))
    skylight(m, -18.5, -27.4, 1.7, .9, MARKET)
    # Penthouses, stair head and stack at their surveyed heights.
    m.box(6.25, 4.5, DECK, 7.4, 5.1, 3.85, "bfb8a8", MARKET, "d0cec5", False)
    m.box(-12.5, -37.1, DECK, 4.5, 5.1, 3.2, "bfb8a8", MARKET, "c9c7be", False)
    m.prism([(9.0, 12.6), (15.2, 13.6), (13.4, 26.6), (7.1, 25.6)], DECK, 30.85, PARTY, cap="d0cec5")
    for x, y, w, d in [(12.5, 24.4, 2.4, 2.4), (13.0, 19.5, 2.2, 3.6), (13.6, 14.8, 2.2, 2.0)]:
        m.box(x, y, 30.85, w, d, .33, COPING, GEARY, bottom=False)
    m.box(5.1, 22.7, DECK, 2.6, 3.1, 5.15, "b9b1a0", GEARY, "cbc9c0", False)
    m.box(4.9, 19.8, DECK, 2.8, 2.6, 2.0, COPING, GEARY, bottom=False)
    m.column(14.55, 13.6, 30.85, .4, 1.8, metal("8f9492"), 8)
    # Steel struts holding the two wings apart above the light court.
    for a, b in [((-.6, 11.3), (-.3, 4.6)), ((-.5, 11.3), (3.5, 8.4)), ((3.4, 11.9), (-.3, 4.8))]:
        m.beam((*a, 26.85), (*b, 26.85), .2, "a9aeac", 4)
    if not m.detail:
        return
    c, s = cos(MARKET), sin(MARKET)
    def strip(u, v, w, d):
        """A dark roof seam in the Market wing's own axes."""
        m.box(-1.5+u*c-v*s, -17+u*s+v*c, DECK+.01, w, d, .07, "83898a", MARKET, bottom=False)
    strip(4, 4.2, 38, .28)
    strip(4, -6.2, 38, .28)
    for u in (-15, -8.7, -2.4, 3.9, 10.2, 16.5, 23):
        strip(u, -1, .24, 10.1)
    for x, y, w, d, h in [(5.9, -3.8, 2.6, 1.4, 1.2), (4.0, -1.0, 1.6, 1.4, 1.0), (8.4, .7, 1.8, 1.4, 1.1),
                          (-4.2, 28.6, 2.6, .9, .8), (-3.6, 26.9, .9, 2.0, .9), (-12.1, 17.7, 2.0, 1.0, .7),
                          (-1.0, 12.4, 1.4, 1.0, 1.0), (14.4, 9.3, 1.1, 1.6, 1.0), (4.0, 28.9, .9, .9, .6)]:
        m.box(x, y, DECK, w, d, h, metal("a4aaa8"), MARKET if y < 10 else GEARY, bottom=False)
    for x, y in [(-13.4, -30.9), (10.8, -9.5), (18.3, -7.9), (-5.2, -11.4)]:
        m.column(x, y, DECK, .3, .8, metal("8f9492"), 6)


def build(m):
    # One shell: terra cotta street fronts, painted party and court walls.
    for i, (a, b) in enumerate(zip(RING, RING[1:]+RING[:1])):
        m.quad((*a, -3), (*b, -3), (*b, TOP), (*a, TOP), STONE if i in (0, 3) else PARTY)
    m.cap(RING, DECK, ROOF)
    # Parapet inner faces and coping, drawn as a closed curb.
    for i, (a, b) in enumerate(zip(RING, RING[1:]+RING[:1])):
        w = m.wall(a, b)
        front = i in (0, 3)
        t = .4 if front else .3
        m.quad(w.pt(0, TOP), w.pt(w.length, TOP), w.pt(w.length, TOP, -t), w.pt(0, TOP, -t),
               PALE if front else COPING)
        m.quad(w.pt(w.length, DECK, -t), w.pt(0, DECK, -t), w.pt(0, TOP, -t), w.pt(w.length, TOP, -t), PARTY)
    # The low roof in the light court shared with the lot to the west.
    m.prism([(-17.0, -8.2), (-12.95, -8.15), G, F, (-15.2, 7.6), (-18.6, 3.6)], -1, 7.95, PARTY, cap="aeb0ab")
    market, geary = m.wall(A, B), m.wall(C, D)
    arcade(m, market)
    upper(m, market, 0, 9)
    geary_shops(m, geary)
    upper(m, geary, 1, 5)
    roof(m)
    # Plain workroom windows around the court.
    for face, (a, b, n) in enumerate([(G, H, 11), (F, G, 6), (D, F, 0)]):
        w = m.wall(a, b)
        for row, z in enumerate((8.9, 12.7, 16.5, 22.8)):
            for j in range(n):
                on = occupied(face+4, j, row, 1)
                if m.detail or on:
                    w.panel((j+.5)*w.length/n, z, 2.1, 2.1, ROOM if on else PANE, .06)
