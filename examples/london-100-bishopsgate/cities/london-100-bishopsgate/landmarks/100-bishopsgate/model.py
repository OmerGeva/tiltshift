"""100 Bishopsgate. A parallelogram at the street folds into a rectangular crown.

Local -Y faces Bishopsgate, -X faces Camomile Street. The north-west and
south-east edges stay upright while the other two rake back to the hinge.
"""
from zlib import crc32
from art import glass, metal, window, warm, pavers, turf

XN, XS, Y = -20.2, 20.3, 30.2           # rectangular upper plan
FOLD = 12.75                            # extra width at the two raking corners
SOFFIT, HINGE, OFFICE, TOP = 8.6, 97.0, 156.7, 167.1
WING = (-32.5, -1.9, 30.2, 91.5)
DECK = 31.1
LEVELS = [SOFFIT, 13.8, 19.0]+[19.0+4.05*i for i in range(1, 35)]

PLACE = dict(name="100 Bishopsgate", at=[-0.081417, 51.515678], angle=-127.8,
             group="tower", view=[0, 10, 80, 16.95, 60, 146], detail=70,
             replace=[[(-20.2, -30.2), (33.05, -30.2), (20.3, 30.2), (-1.9, 30.2),
                       (-1.9, 91.5), (-32.5, 91.5), (-32.95, 30.2)]],
             lot=dict(ground=[(-21.2, -31.4), (34.6, -31.4), (21.4, 31.4), (-.7, 31.4),
                              (-.7, 92.7), (-33.7, 92.7), (-34.2, 29.8)], surface="plaza"))

GLASS = glass("7393a1")
SIDE = glass("5b7885")
PLANT = glass("2b3a43")
SCREEN = glass("7f9f9f")
WHITE = metal("dce1e2")
FIN = metal("d3d9da")
LINE = metal("93a3ab")
STEEL = metal("a5abad")
ROOF = "a9adab"
ROOMS = [window("8f9c9c"), window("849698"), window("98a19c")]


def rake(z):
    """1 at the soffit, 0 from the hinge upwards."""
    return min(1, max(0, 1-(z-SOFFIT)/(HINGE-SOFFIT)))


# Each face maps a run along the wall, a height and an offset to a point.
# The long glass faces fold along a diagonal, so floor lines have one bend.
def west(s, z, out=0): return (s, -Y-out, z)
def east(s, z, out=0): return (-s, Y+out, z)
def north(s, z, out=0): return (XN-FOLD*min(rake(z), (Y-s)/(2*Y))-out, -s, z)
def south(s, z, out=0): return (XS+FOLD*min(rake(z), (Y-s)/(2*Y))+out, s, z)


def span(face, z):
    if face is west: return XN, XS+FOLD*rake(z)
    if face is east: return -XS, -XN+FOLD*rake(z)
    return -Y, Y


def panel(m, face, a, b, z, top, paint, out):
    m.quad(face(a, z, out), face(b, z, out), face(b, top, out), face(a, top, out), paint)


def band(m, face, z, h, out, paint):
    a, b = span(face, z)
    stops = [a, b]
    if face in (north, south) and 0 < rake(z) < 1:
        stops.insert(1, Y-2*Y*rake(z))
    for p, q in zip(stops, stops[1:]):
        if q-p < .02: continue
        panel(m, face, p, q, z, z+h, paint, out)
        if m.detail:
            for e, up in ((z+h, True), (z, False)):
                ring = [face(p, e, out), face(q, e, out), face(q, e), face(p, e)]
                m.quad(*(ring if up else ring[::-1]), paint)


def hidden(face, s, z):
    """Bays of the east wall behind the podium."""
    return face is east and z < DECK+1 and s > 1


def tower(m):
    d0, a0 = (XN, -Y), (XS+FOLD, -Y)
    b0, c0 = (XS, Y), (XN-FOLD, Y)
    a1, c1 = (XS, -Y), (XN, Y)
    lo = lambda p: (*p, SOFFIT)
    hi = lambda p: (*p, HINGE)
    m.quad(lo(d0), lo(a0), hi(a1), hi(d0), SIDE)
    m.quad(lo(b0), lo(c0), hi(c1), hi(b0), SIDE)
    m.tri(lo(c0), lo(d0), hi(d0), GLASS)
    m.tri(lo(c0), hi(d0), hi(c1), GLASS)
    m.tri(lo(a0), lo(b0), hi(b0), GLASS)
    m.tri(lo(a0), hi(b0), hi(a1), GLASS)
    m.cap([c0, b0, a0, d0], SOFFIT, "d5d8d6")
    top = [d0, a1, b0, c1]
    for (p, q), paint in zip(zip(top, top[1:]+top[:1]), (SIDE, GLASS, SIDE, GLASS)):
        m.quad((*p, HINGE), (*q, HINGE), (*q, OFFICE), (*p, OFFICE), paint)
        m.quad((*p, OFFICE), (*q, OFFICE), (*q, TOP), (*p, TOP), SCREEN)

    # Projecting spandrel at every floor. One tall dark plant storey.
    for face in (west, south, east, north):
        for i, z in enumerate(LEVELS):
            band(m, face, z, .72 if face in (west, east) else .5, .3, WHITE)
        if m.detail: band(m, face, 162, .3, .2, LINE)
        band(m, face, TOP-.55, .55, .36, WHITE)
        # The floor above the podium is a dark, unlit plant storey.
        z, up = LEVELS[5]+.7, LEVELS[5]+4.05
        low, high = span(face, z), span(face, up)
        if face in (north, south):
            low = (low[0], Y-2*Y*rake(z), low[1])
            high = (high[0], Y-2*Y*rake(up), high[1])
        for (p, r), (q, t) in zip(zip(low, high), zip(low[1:], high[1:])):
            m.quad(face(p, z, .1), face(q, z, .1), face(t, up, .1), face(r, up, .1), PLANT)

    # Occupied rooms, the same bays at both detail levels.
    for f, (face, bay) in enumerate(((west, 1.5), (south, 3.02), (east, 1.5), (north, 3.02))):
        for i, (z, up) in enumerate(zip(LEVELS, LEVELS[1:])):
            if i == 5: continue
            a, b = span(face, up)
            n = int((b-a-.4)/bay)
            bend = Y-2*Y*rake(z)
            for j in range(n):
                s = a+.2+j*bay
                pick = crc32(f"{f}/{i}/{j//(3 if bay < 2 else 2)}".encode()) % 100
                one = crc32(f"{i}-{f}-{j}".encode()) % 100
                if pick > 24 or one > 35 or hidden(face, s, z): continue
                if bay > 2 and bend-bay*1.6 < s < bend+bay*2: continue
                panel(m, face, s+.16, s+bay-.16, z+.95, up-.25, ROOMS[one % 3], .13)

    # Deep vertical fins on the street and east walls, cut by the raking edge.
    step = 1.5 if m.detail else 4.5
    for face in (west, east):
        a = span(face, HINGE)[0]
        s = a+.2+step
        while s < a+XS-XN+FOLD-.5:
            over = (s-a-(XS-XN))/FOLD
            top = TOP-.5 if over <= 0 else SOFFIT+(1-over)*(HINGE-SOFFIT)
            base = DECK+.8 if hidden(face, s, 0) else SOFFIT
            if top-base > 1:
                e = .1 if m.detail else .16
                panel(m, face, s-e, s+e, base, top, FIN, .52)
                if m.detail:
                    for x, flip in ((s-e, False), (s+e, True)):
                        q = [face(x, base), face(x, base, .52), face(x, top, .52), face(x, top)]
                        m.quad(*(q[::-1] if flip else q), FIN)
            s += step
    # Thin joints between the large panes, bending with the glass.
    if m.detail:
        for face in (north, south):
            for j in range(1, 20):
                s = -Y+.2+j*3.02
                mid = SOFFIT+(1-(Y-s)/(2*Y))*(HINGE-SOFFIT)
                for z, up in ((SOFFIT, mid), (mid, HINGE), (HINGE, TOP-.5)):
                    m.quad(face(s-.05, z, .1), face(s+.05, z, .1),
                           face(s+.05, up, .1), face(s-.05, up, .1), LINE)

    # Pale corner posts carry the folded outline above the roof screen.
    for p, q in ((d0, d0), (a0, a1), (b0, b0), (c0, c1)):
        m.beam(lo(p), hi(q), .62, WHITE, 4)
        m.beam(hi(q), (*q, TOP), .62, WHITE, 4)


def crown(m):
    ring = [(XN, -Y), (XS, -Y), (XS, Y), (XN, Y)]
    inner = [(XN+.7, -Y+.7), (XS-.7, -Y+.7), (XS-.7, Y-.7), (XN+.7, Y-.7)]
    m.cap(ring, TOP, WHITE, holes=[inner[::-1]])
    m.sides(inner[::-1], 162.6, inner[::-1], TOP, LINE)
    m.cap(inner, 162.6, "7e8787")
    # Raised solar deck with a pale frame, open around its edge.
    m.box(0, 0, 162.6, 31.5, 50, 3.3, "8d9696", top="e2e6e4", bottom=False)
    for i in range(3):
        for j in range(4):
            x, y = -10.2+10.2*i, -18.3+12.2*j
            m.quad((x-4.7, y-5.6, 166.02), (x+4.7, y-5.6, 166.02),
                   (x+4.7, y+5.6, 166.02), (x-4.7, y+5.6, 166.02), glass("4a6c8c"))
            if m.detail:
                for k in (-1.57, 1.57):
                    m.box(x+k, y, 166.03, .1, 11.2, .05, "b8c6cf", bottom=False)
    if m.detail:
        for j in range(17):
            y = -28+3.5*j
            for s in (-1, 1):
                m.box(s*17.6, y, 165.6, 3.7, .22, .25, WHITE)
        for i in range(9):
            for s in (-1, 1):
                m.box(-14+3.5*i, s*27.2, 165.6, .22, 4.4, .25, WHITE)
    # Compact window-cleaning cradle parked on the deck.
    m.box(0, 0, 166.0, 3.4, 2.6, 1.6, STEEL, bottom=False)
    m.beam((0, 0, 167.5), (7.5, 3, 168.1), .26, STEEL, 4)


def street(m):
    m.prism(PLACE["lot"]["ground"], 0, .06, pavers("b9b6ae"))
    # Set-back glazed lobby around the pale stone lift core.
    lobby = [(-20.5, -26.2), (26, -26.2), (27.4, -24.6), (17.6, 25), (16, 26.4),
             (-26, 26.4), (-27.6, 24.8), (-22, -24.6)]
    m.prism(lobby, .06, SOFFIT, glass("58737c"), cap=False)
    walls = m.walls(lobby)
    for k, w in enumerate(walls):
        if w.length < 5: continue
        n = round(w.length/4.4)
        for j in range(n):
            s = (j+.5)*w.length/n
            if crc32(f"lobby{k}/{j}".encode()) % 5 < 2:
                w.panel(s, .7, w.length/n-.9, 6.6, warm("b5ab98"), .06)
            if m.detail:
                w.box(s+w.length/n/2-.1, .06, .16, .2, SOFFIT-.06, STEEL, .06, top=False)
    # Steel columns at about nine metres, leaning with the raking corners.
    n = 8 if m.detail else 3
    for i in range(6):
        t = i/5
        x = -18.6+49.2*t
        m.beam((x, -28.6, 0), (x, -28.6, SOFFIT), .62, STEEL, n)
        m.beam((-31.2+49.2*t, 28.6, 0), (-31.2+49.2*t, 28.6, SOFFIT), .62, STEEL, n)
    for i in range(1, 6):
        t = i/6
        y = -28.6+57.2*t
        m.beam((-18.6-12.6*t, y, 0), (-18.6-12.6*t, y, SOFFIT), .62, STEEL, n)
        m.beam((30.6-12.6*t, y, 0), (30.6-12.6*t, y, SOFFIT), .62, STEEL, n)


def podium(m):
    x0, x1, y0, y1 = WING
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, SOFFIT, ring, DECK+1, GLASS)

    m.quad(*[(*p, SOFFIT) for p in ring[::-1]], "d5d8d6")
    inner = [(x0+.5, y0+.1), (x1-.5, y0+.1), (x1-.5, y1-.5), (x0+.5, y1-.5)]
    m.cap(ring, DECK+1, WHITE, holes=[inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], DECK+1, "b4bab9")
    m.cap(inner, DECK, ROOF)
    # The ground floor stops short of the tower, leaving the covered passage.
    m.box((x0+x1)/2, (41+y1-1.4)/2, .06, x1-x0-3, y1-1.4-41, SOFFIT-.06, glass("4b626c"), top=False, bottom=False)
    walls = [m.wall((x1, y0), (x1, y1)), m.wall((x1, y1), (x0, y1)), m.wall((x0, y1), (x0, y0))]
    for k, w in enumerate(walls):
        for i, z in enumerate(LEVELS[:6]):
            if m.detail:
                w.box(w.length/2, z, w.length, .3, .6, WHITE, .15)
            else:
                w.panel(w.length/2, z, w.length, .6, WHITE, .3)
        n = round(w.length/3)
        for i, (z, up) in enumerate(zip(LEVELS[:5], LEVELS[1:6])):
            for j in range(n):
                if crc32(f"wing{k}/{i}/{j}".encode()) % 100 < 15:
                    w.panel((j+.5)*w.length/n, z+.85, w.length/n-.35, up-z-1.1, ROOMS[j % 3], .08)
        for j in range(1, n):
            if m.detail:
                w.box(j*w.length/n, SOFFIT, .13, .4, DECK+1-SOFFIT, FIN, .2, top=False)
        for j in range(round(w.length/8.7) if m.detail else 0):
            s = (j+.5)*w.length/round(w.length/8.7)
            m.beam(w.pt(s, 0, -1), w.pt(s, SOFFIT, -1), .45, STEEL, 6 if m.detail else 4)
    # Terrace beside the tower, glazed roof panels and screened plant beyond.
    m.box(-17.2, 38.5, DECK, 22, 11, .16, pavers("c7c2b6"), bottom=False)
    for x, y, w, d in ((-27.3, 38.5, 2.6, 12), (-17, 45.6, 20, 2.2), (-6.6, 38, 2.2, 10)):
        m.box(x, y, DECK, w, d, .75, "8c908c", top=turf("748a55"), bottom=False)
    for x, y in ((-24, 45.6), (-19, 45.6), (-14, 45.6), (-27.3, 41), (-27.3, 35.5), (-6.6, 38)):
        m.tree(x, y, DECK+.7, 3.7)
    m.box(-17.2, 59, DECK, 25, 19, .5, "cfd4d2", top="d9dddb", bottom=False)
    if m.detail:
        for i in range(9):
            m.box(-27+i*2.45, 59, DECK+.5, .14, 18.4, .1, "a7b0b0", bottom=False)
    m.box(-17.2, 79.5, DECK, 21, 15, 3, "7d8789", top="9aa1a1", bottom=False)
    for i in range(4):
        m.box(-24.6+4.9*i, 79.5, DECK+3, 3.2, 9, .7, "68757a", top="8f999b", bottom=False)


def build(m):
    street(m)
    tower(m)
    crown(m)
    podium(m)
