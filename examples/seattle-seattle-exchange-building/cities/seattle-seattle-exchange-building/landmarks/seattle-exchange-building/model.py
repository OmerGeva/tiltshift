"""Exchange Building, 821 Second Avenue, Seattle.

Local +X runs uphill toward Second Avenue and +Y toward Marion Street.
Height zero is the Second Avenue sidewalk. First Avenue lies 12.6 m lower,
so the walls carry on below zero and their foot follows Marion Street downhill.
"""
from math import cos, sin
from zlib import crc32
from art import ashlar, brass, glass, lit, metal, warm

L, S, W, N = -71.2, -9.3, -53.3, 9.0       # west front, main bar south, wing east, Marion front
WING, COURT = -27.3, -33.0                 # wing south end, court's east side
MID = -35.4                                # centre of the Marion front

PLACE = dict(name="Exchange Building", at=[-122.334504, 47.604237], angle=32.7,
             group="attraction", view=[-38, -6, 29, 18.05, 58, 98], detail=95,
             replace=[[(L, WING), (COURT, WING), (COURT, S), (0, S), (0, N), (L, N)]],
             lot=dict(ground=[(L-.4, WING-.4), (COURT+.4, WING-.4), (COURT+.4, S-.4),
                              (.4, S-.4), (.4, N+.4), (L-.4, N+.4)], surface="plaza"))

WALL = ashlar("cdb793")
PIER = ashlar("e2cfac")
CAP = ashlar("ecdcbc")
CARVED = "bda27a"
PLAIN = ashlar("cfc3ae")
FRAME = "4a4540"
SPANDREL = "6b5f51"
GRANITE = "453f3d"
PANES = [glass(c) for c in ("40525f", "4a5f6d", "364651", "5b6f7a")]
LAMPS = [warm("8d8069"), warm("94866d"), warm("857b69")]
GOLD = brass("c09a4c")
TAN, GRAVEL, DECK = "a08a6d", "aaa79f", "6a6157"
PLANT, STEEL = "d3d1c5", metal("c6c8c5")

FLOOR = 3.22
ROWS = [44.0-FLOOR*k for k in range(12)]   # window centres below the paired top floors
BASE = 6.9                                 # belt course over the tall lower windows
MARION = [MID+e*d for e in (-1, 1) for d in (1.65, 4.25, 7.55, 10.15, 13.45, 16.05)]
MARION_WINGS = [MID+e*d for e in (-1, 1) for d in (19.1, 21.7, 24.95, 27.55, 30.85, 33.45)]


def room(a, b):
    """A fixed pattern of occupied and dark rooms for each floor and bay."""
    n = crc32(f"{a}/{b}".encode()) % 997
    return LAMPS[n % 3] if n < 135 else PANES[n % 4]


def foot(x):
    """Bottom of the wall, under the sloping sidewalk with some to spare."""
    return .22*x-.6


def pane(m, face, s, z, w, h, key, out=.06):
    """The same rooms are lit in both detail levels."""
    tint = room(*key)
    if m.detail:
        face.panel(s, z-h/2-.09, w+.2, h+.18, FRAME, out-.03)
    face.panel(s, z-h/2, w, h, tint, out)


def ribs(m, face, s, z, w, h, out=.05):
    """Carved panel reduced to a plain field with two flutes."""
    face.panel(s, z, w, h, CARVED, out)
    if m.detail:
        for d in (-.27, .27):
            face.panel(s+d*w, z+.12, .14, h-.24, PIER, out+.04)


def slab(m, face, s, z, w, h, out, tint, cap):
    """A pier against a wall. Its hidden back and foot are left out."""
    a, b, top, p = s-w/2, s+w/2, z+h, face.pt
    face.panel(s, z, w, h, tint, out)
    m.quad(p(b, z, out), p(b, z), p(b, top), p(b, top, out), tint)
    m.quad(p(a, z), p(a, z, out), p(a, top, out), p(a, top), tint)
    m.quad(p(a, top, out), p(b, top, out), p(b, top), p(a, top), cap)


def piers(m, face, cols, z, top, out, tint=PIER, ends=True, wide=1.42):
    """Unbroken stone between the window columns."""
    stops = [0]+sorted(cols)+[face.length]
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        lo = a+(wide/2+.07 if i else 0)
        hi = b-(wide/2+.07 if i < len(stops)-2 else 0)
        if not ends and i in (0, len(stops)-2):
            continue
        slab(m, face, (lo+hi)/2, z, hi-lo, top-z, out, tint, CAP)


def grid(m, face, cols, rows, seed, w=1.4, h=1.92, bands=True):
    for i, s in enumerate(cols):
        for j, z in enumerate(rows):
            pane(m, face, s, z, w, h, (i+seed, j+seed % 5))
            if bands and m.detail and j:
                ribs(m, face, s, z+h/2+.16, w, FLOOR-h-.32, .045)


def crown(m, face, cols, seed):
    """Two top floors joined by dark spandrels, over a carved band."""
    for i, s in enumerate(cols):
        face.panel(s, 47.25, 1.42, 5.3, SPANDREL, .035)
        for j, z in enumerate((48.25, 51.5)):
            pane(m, face, s, z, 1.3, 1.95, (i+seed, 20+j), .075)
        ribs(m, face, s, 45.15, 1.42, 1.85)
        if m.detail:
            face.panel(s, 52.85, 1.3, .8, CARVED, .06)


def front(m, a, b, cols, seed):
    """A street front of a 54 m wing."""
    face = m.wall(a, b)
    grid(m, face, cols, ROWS, seed)
    crown(m, face, cols, seed)
    piers(m, face, cols, BASE, 46.9, .3)
    piers(m, face, cols, 46.9, 54.3, .16)
    if m.detail:
        stops = sorted(cols)
        for u, v in zip(stops, stops[1:]):
            face.box((u+v)/2, 46.35, max(.55, v-u-1.75), .5, 1.05, CAP, .12)
            face.box((u+v)/2, 53.35, max(.55, v-u-1.75), .3, .95, CARVED, .1, CAP)
    return face


def parapet(m, runs, z, h, tint=PIER, t=.4):
    for x0, y0, x1, y1 in runs:
        m.box((x0+x1)/2, (y0+y1)/2, z, abs(x1-x0) or t, abs(y1-y0) or t, h, tint, top=CAP, bottom=False)


def masses(m):
    i = .3
    n1, n2 = MID-17.8, MID+17.8
    y2 = 7.6
    # Main bar and wing, notched where the centre of the Marion front steps back.
    ring = [(L+i, WING), (W, WING), (W, S), (-i, S), (-i, N-i), (n2, N-i), (n2, y2),
            (n1, y2), (n1, N-i), (L+i, N-i)]
    m.prism(ring, 0, 53.3, WALL, TAN)
    m.box(MID, (y2+N-i)/2, 0, 35.6, N-i-y2, 45.4, WALL, top=CAP, bottom=False)
    outer = [(L+i, WING), (COURT, WING), (COURT, S), (-i, S), (-i, N-i), (L+i, N-i)]
    for (a, b), (c, d) in zip(outer, outer[1:]+outer[:1]):
        tint = PLAIN if b == d == WING else WALL
        m.quad((a, b, foot(a)), (c, d, foot(c)), (c, d, 0), (a, b, 0), tint)
    # East terrace carries a darker deck.
    m.box(-7.2, -.1, 53.3, 13.2, 17, .06, DECK, bottom=False)
    x0, x1 = -56.6, -14.2
    m.box((x0+x1)/2, (S+y2)/2, 53.3, x1-x0, y2-S, 11.35, WALL, top=GRAVEL, bottom=False)
    t0, t1, ty = -53.9, -16.6, 5.3
    m.box((t0+t1)/2, (S+ty)/2, 64.65, t1-t0, ty-S, 6.55, WALL, top=GRAVEL, bottom=False)
    # Parapets.
    c = .2
    parapet(m, [(L+i+c, WING, L+i+c, N-i), (-i-c, S, -i-c, N-i), (L+i+.4, WING+c, W, WING+c),
                (W-c, WING+.4, W-c, S), (x1, S+c, -i-.4, S+c), (L+i+.4, N-i-c, n1, N-i-c),
                (n2, N-i-c, -i-.4, N-i-c)], 53.3, 1.0)
    parapet(m, [(x0+c, S, x0+c, y2), (x1-c, S, x1-c, y2), (x0+.4, y2-c, x1-.4, y2-c)], 64.65, 1.0)
    parapet(m, [(t0+c, S, t0+c, ty), (t1-c, S, t1-c, ty), (t0+.4, ty-c, t1-.4, ty-c),
                (t0+.4, S+c, t1-.4, S+c)], 71.2, 1.3)
    # Low lobby roof inside the L.
    m.box((W+COURT)/2, (WING+S)/2, 0, COURT-W, S-WING, 6.8, PLAIN, top=DECK, bottom=False)
    for x in (-50.1, -45.0):
        for y in (-12.7, -18.7, -24.7):
            m.box(x, y, 6.8, 2.9, 2.5, 1.0, "8f8270", top=glass("7b8d92"), bottom=False)
    return (x0, x1, y2), (t0, t1, ty)


def centre(m, tier, top):
    """The Marion front rises through four floors of arched strips."""
    x0, x1, y2 = tier
    low = m.wall((MID+17.8, N-.3), (MID-17.8, N-.3))
    at = [MID+17.8-x for x in sorted(MARION, reverse=True)]
    grid(m, low, at, ROWS, 3)
    piers(m, low, at, BASE, 45.4, .3)
    face = m.wall((x1, y2), (x0, y2))
    cols = [x1-x for x in sorted(MARION, reverse=True)]
    for i, s in enumerate(cols):
        face.panel(s, 45.45, 1.42, 10.9, SPANDREL, .035)
        for j, z in enumerate((47.3, 50.5, 53.7)):
            pane(m, face, s, z, 1.3, 1.95, (i+3, 20+j), .075)
        face.arch(s, 55.9, 1.3, 2.05, room(i+3, 23), .075, 8 if m.detail else 3)
        pane(m, face, s, 61.55, 1.15, 3.1, (i+3, 24))
    for i, s in enumerate((x1-(MID+19.4), x1-(MID-19.4))):
        pane(m, face, s, 57.0, 1.3, 1.9, (i+31, 23))
        pane(m, face, s, 61.55, 1.05, 3.1, (i+31, 24))
    # Alternate broad and slim piers start from carved heads above the shaft.
    for k, (a, b) in enumerate(zip([cols[0]-3.2]+cols, cols+[cols[-1]+3.2])):
        broad = k % 2 == 0
        w = b-a-1.56
        mid = (a+b)/2
        slab(m, face, mid, 45.4, w, 20.25 if broad else 17.6, .4, PIER, CAP)
        if m.detail:
            face.box(mid, 45.4, w+.05, .75, 1.5, CAP, .35)
            face.box(mid, 58.35, w+.02, .3, 1.15, CARVED, .3, CAP)
            face.box(mid, 64.3, w*.72, .3, 1.2, CARVED, .3, CAP)
    # Penthouse, one tall floor of slits.
    t0, t1, ty = top
    face = m.wall((t1, ty), (t0, ty))
    for i, x in enumerate(sorted(MARION, reverse=True)):
        pane(m, face, t1-x, 68.35, 1.05, 3.6, (i+7, 26))
    if m.detail:
        for x in [MID+5.9*k for k in range(-2, 3)]:
            face.box(t1-x, 65.7, 1.5, .2, 6.6, PIER, .05, CAP)


def ends(m, tier, top):
    x0, x1, y2 = tier
    t0, t1, ty = top
    for side, (a, b) in enumerate((((x1, S), (x1, y2)), ((x0, y2), (x0, S)))):
        face = m.wall(a, b)
        h = face.length/2
        for i, d in enumerate((-6.6, -4.4, -1.25, 1.25, 4.4, 6.6)):
            pane(m, face, h+d, 61.45, 1.0, 3.1, (i+11+side*6, 24))
            if abs(d) < 2:
                face.arch(h+d, 55.8, 1.3, 2.2, room(i+11+side*6, 23), .06, 8 if m.detail else 3)
            else:
                pane(m, face, h+d, 56.8, 1.3, 1.9, (i+11+side*6, 23))
        for d in (-2.9, 0, 2.9):
            slab(m, face, h+d, 54.4, 1.1, 11.25, .25, PIER, CAP)
        if m.detail:
            face.box(h, 58.7, .8, .3, 1.6, CARVED, .22, CAP)
    for side, (a, b) in enumerate((((t1, S), (t1, ty)), ((t0, ty), (t0, S)))):
        face = m.wall(a, b)
        h = face.length/2
        for i, d in enumerate((-5.1, -2.55, 0, 2.55, 5.1)):
            pane(m, face, h+d, 68.35, 1.0, 3.6, (i+17+side*5, 26))
        if m.detail:
            for d in (-1.27, 1.27):
                face.box(h+d, 65.7, .7, .2, 6.6, PIER, .05, CAP)


def rear(m, tier, top):
    """Quieter light court walls, mostly plain stone and small windows."""
    main = m.wall((W, S), (0, S))
    upper = [z for z in ROWS if z > 17]
    east = [W*-1+x for x in (-12.2, -9.8, -7.1, -4.7, -2.3)]
    for i, s in enumerate(east):
        for j, z in enumerate(upper):
            pane(m, main, s, z, 1.15, 1.8, (i+41, j))
        main.panel(s, 47.25, 1.2, 5.3, SPANDREL, .035)
        for j, z in enumerate((48.25, 51.5)):
            pane(m, main, s, z, 1.1, 1.95, (i+41, 20+j), .075)
    piers(m, main, [s for s in east], 17, 54.3, .12, WALL, False, 1.2)
    for i, x in enumerate((-17.4, -46.4, -49.6)):
        for j, z in enumerate([57.0, 53.7, 50.5, 47.3]+upper+([13.9-.06, 10.5] if i else [])):
            pane(m, main, x-W, z, 1.1, 1.8, (i+53, j))
    # Three service strips run almost the full height, framed by plain piers.
    for i, x in enumerate((-26.6, -31.2, -35.8)):
        main.panel(x-W, 17.2, 1.15, 42.2, SPANDREL, .035)
        for j in range(13):
            pane(m, main, x-W, 18.7+j*FLOOR, 1.05, 2.1, (i+61, j), .075)
    for x in (-23, -28.9, -33.5, -39.4):
        slab(m, main, x-W, 17, 2.2, 47.4, .34, PIER, CAP)
    for i, x in enumerate(MARION):
        pane(m, main, x-W, 68.1, 1.0, 3.4, (i+67, 26))
        if i % 2:
            pane(m, main, x-W, 61.9, .95, 2.2, (i+67, 25))
    # Wing: the court side and the plain party wall.
    court = m.wall((W, WING), (W, S))
    cols = [2.4, 4.9, 7.9, 10.4, 13.4, 15.9]
    for i, s in enumerate(cols):
        for j, z in enumerate(ROWS[:-1]):
            pane(m, court, s, z, 1.3, 1.8, (i+79, j))
        court.panel(s, 47.25, 1.35, 5.3, SPANDREL, .035)
        for j, z in enumerate((48.25, 51.5)):
            pane(m, court, s, z, 1.2, 1.95, (i+79, 20+j), .075)
    piers(m, court, cols, 6.9, 54.3, .16, PIER, False, 1.34)
    south = m.wall((L+.3, WING), (W, WING))
    south.panel(south.length/2, 0, south.length-.3, 54.1, PLAIN, .03)
    for i, s in enumerate((10.4, 14.2)):
        for j, z in enumerate(ROWS[:-2]+[48.2, 51.4]):
            pane(m, south, s, z, 1.0, 1.6, (i+89, j), .09)


def base(m):
    """Tall lower windows, shop bays and the Second Avenue portal."""
    marion, first, second = (m.wall((-.3, N-.3), (L+.3, N-.3)), m.wall((L+.3, N-.3), (L+.3, WING)),
                             m.wall((-.3, S), (-.3, N-.3)))
    for face in (marion, first, second):
        face.box(face.length/2, 6.45, face.length+.5, .5, .5, CAP, .1)
        slab(m, face, face.length/2, 0, face.length+.3, .6, .3, GRANITE if face is second else PIER, CAP)
    cols = sorted(MARION+MARION_WINGS, reverse=True)
    for i, x in enumerate(cols):
        s = -.3-x
        if i > 5:
            pane(m, marion, s, 3.6, 1.35, 4.9, (i+5, 31), .1)
        if x < -47:                       # visible where Marion Street falls away
            pane(m, marion, s, -4.1, 1.35, 5.6, (i+5, 32), .06)
    piers(m, marion, [-.3-x for x in cols[6:]], .6, 6.45, .3)
    for k, s in enumerate((3.2, 9.0, 14.8)):
        marion.panel(s, .75, 3.9, 3.5, FRAME, .33)
        marion.panel(s, .95, 3.6, 2.7, warm("9a8462") if k == 0 else PANES[2], .37)
        marion.box(s, 4.25, 4.2, .4, .55, GOLD, .4)
    fc = [first.length/2+c+e for c in (-14.2, -8.8, -2.95, 2.95, 8.8, 14.2) for e in (-1.3, 1.3)]
    for i, s in enumerate(fc):
        pane(m, first, s, 3.6, 1.35, 4.9, (i+2, 31), .1)
        pane(m, first, s, -4.1, 1.35, 5.6, (i+2, 32), .06)
    piers(m, first, fc, .6, 6.45, .3)
    for k in range(6):
        s = first.length/2+(k-2.5)*5.6
        first.panel(s, -12.4, 4.9, 3.8, FRAME, .1)
        first.panel(s, -12.1, 4.5, 3.0, warm("80705a") if k in (1, 4) else PANES[2], .16)
    first.box(first.length/2, -8.5, 32, 1.8, .3, FRAME, 1.1)
    # Second Avenue: arch in the middle, a glazed bay on either side.
    h = second.length/2
    piers(m, second, [], .6, 6.45, .3)
    for d in (-5.6, 5.6):
        second.panel(h+d, .35, 4.0, 3.75, FRAME, .34)
        second.panel(h+d, .55, 3.7, 2.9, warm("a08a66"), .38)
        second.box(h+d, 4.1, 4.4, .5, .6, GOLD, .45)
        if m.detail:
            for e in (-.62, .62):
                second.panel(h+d+e, .55, .12, 2.9, FRAME, .42)
    second.arch(h, .05, 4.7, 6.2, CAP, .33, 10 if m.detail else 4)
    second.arch(h, .05, 4.0, 5.75, CARVED, .37, 10 if m.detail else 4)
    for d in (-.95, .95):
        second.arch(h+d, .05, 1.65, 3.35, FRAME, .41, 6 if m.detail else 3)
        second.panel(h+d, .1, 1.35, 2.25, warm("b38a55"), .45)
        if m.detail:
            second.panel(h+d, .1, .09, 2.25, GOLD, .49)
            second.panel(h+d, 2.42, 1.4, .14, GOLD, .49)
    for d in (-5.6, 0, 5.6):
        m.light(*second.xy(h+d, 1.4), 2.6, 6.5, "ffc98a")
    for d in (-2.75, 2.75):
        m.light(*second.xy(h+d, .8), 3.1, 2.6, "ffc27c", True)
    m.light(*marion.xy(3.2, 1.4), 2.4, 5, "ffc98a")


def rooftop(m):
    # Raised parapet at the south end of the wing.
    m.box(-67.6, WING+.85, 54.3, 6.4, 1.7, 1.5, PIER, top=CAP, bottom=False)
    # Cooling plant on the east terrace.
    m.box(-8.4, -1.0, 53.4, 6.8, 9.6, .75, "a49c89", bottom=False)
    m.box(-7.05, -1.1, 54.15, 3.7, 7.4, 5.3, PLANT, bottom=False)
    m.box(-10.0, -1.1, 54.15, 1.5, 6.0, 3.3, "bcb9ac", bottom=False)
    for y in (-3.5, -1.1, 1.3):
        m.column(-7.05, y, 59.45, .95, .1, "77796f", 14 if m.detail else 5)
    if m.detail:
        for z in (55.5, 56.8, 58.1):
            m.box(-7.05, -1.1, z, 3.78, 7.48, .1, "b2afa3", bottom=False)
        for y in (-5.7, 3.7):
            m.beam((-11.5, y, 55.1), (-5.1, y, 55.1), .06, STEEL, 4)
    # Small surveyed fittings on the penthouse and the wing.
    m.column(-48.1, -6.1, 71.2, .85, 2.35, PLANT, 12 if m.detail else 6)
    m.box(-51.4, -2.8, 71.2, 1.3, 1.2, 2.2, STEEL, bottom=False)
    m.box(-37.6, -7.8, 71.2, 1.9, 1.7, 3.2, PLANT, bottom=False)
    m.box(-19.7, 1.4, 71.2, .7, .9, 2.5, STEEL, bottom=False)
    # Davits lean over the Marion parapet.
    for i in range(10):
        x = -51.3+i*3.55
        m.wire((x, 3.6, 71.3), (x, 5.75, 73.0), .06, STEEL)
    # Flagpole with its flag flying uphill, as in the survey.
    px, py, a = -38.4, -.6, .47
    m.column(px, py, 71.2, .13, 15.7, "e6e4dc", 6 if m.detail else 4, .06)

    def cloth(u0, u1, z0, z1, tint):
        p, q = [(px+cos(a)*u, py+sin(a)*u) for u in (u0, u1)]
        m.quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), tint)
        m.quad((*q, z0), (*p, z0), (*p, z1), (*q, z1), tint)
    cloth(.1, 1.35, 85.5, 86.6, "34456f")
    cloth(1.35, 3.3, 85.5, 86.6, "b4474a")
    cloth(.1, 3.3, 84.9, 85.5, "ece7dd")
    cloth(.1, 3.3, 84.4, 84.9, "b4474a")


def build(m):
    tier, top = masses(m)
    e = -.3
    wing_e = sorted(-.3-x for x in MARION_WINGS if x > MID)
    front(m, (e, N-.3), (MID+17.8, N-.3), wing_e, 5)
    x = MID-17.8
    front(m, (x, N-.3), (L+.3, N-.3), sorted(x-v for v in MARION_WINGS if v < MID), 23)
    first = N-.3-WING
    front(m, (L+.3, N-.3), (L+.3, WING),
          [first/2+c+d for c in (-14.2, -8.8, -2.95, 2.95, 8.8, 14.2) for d in (-1.3, 1.3)], 29)
    second = N-.3-S
    front(m, (e, S), (e, N-.3), [second/2+d for d in (-6.9, -4.25, -1.25, 1.25, 4.25, 6.9)], 47)
    centre(m, tier, top)
    ends(m, tier, top)
    rear(m, tier, top)
    base(m)
    rooftop(m)
