"""TD North Tower, 77 King Street West. A black steel slab on open columns.

+X runs along the broad faces. King Street is on +Y, the court on -Y.
"""
from math import cos, pi, sin
from zlib import crc32
from art import clear_glass, glass, metal, pavers, rectangle, warm, washed

# Outer faces of the surveyed ring. Its corners step in twice by STEP.
HX, HY, STEP, TOP = 32.665, 18.945, .26, 182.9
OUTLINE = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]

PLACE = dict(name="TD North Tower", at=[-79.3819876, 43.64789005], angle=16.70,
             group="tower", detail=70, view=[0, 0, 88, 16.95, 57, 12],
             anchor=[0, 0, TOP], replace=[OUTLINE],
             lot=dict(ground=[-HX-1, -HY-1, HX+1, HY+1], surface="plaza"))

MODULE, BAY = 1.524, 6          # facade grid, modules in a broad-face column bay
SOFFIT, FLOOR, WINDOW = 9.2, 3.66, 2.7
LOW, HIGH = 14, 29              # glazed floors under and over the plant band
BAND = SOFFIT + .5 + LOW*FLOOR  # lower plant band
BAND_TOP = BAND + 6.9
CROWN = BAND_TOP + HIGH*FLOOR   # louvres under the roof edge
DECK = 181.2

BLACK = metal("25282b")
STEEL = metal("363a3d")
LOUVRE = metal("15181a")
PANE = glass("5f6265")
BLIND = glass("77786f")
ROOM = warm("81796a")
TRAVERTINE = washed("e2b984")
ROOF = "e9e9e4"
GEAR = metal("5c6163")


def walls(m):
    """The four skin planes, one step behind the mullion faces."""
    return m.walls(rectangle(0, 0, 2*(HX-STEP), 2*(HY-STEP)))


def body(m):
    x, y = HX-STEP, HY-STEP
    ring = [(-x+STEP, -y), (x-STEP, -y), (x-STEP, -y+STEP), (x, -y+STEP),
            (x, y-STEP), (x-STEP, y-STEP), (x-STEP, y), (-x+STEP, y),
            (-x+STEP, y-STEP), (-x, y-STEP), (-x, -y+STEP), (-x+STEP, -y+STEP)]
    m.prism(ring, SOFFIT, TOP, BLACK, cap=False)
    m.cap(ring[::-1], SOFFIT, metal("4c4a45"))
    inner = rectangle(0, 0, 2*x-1.1, 2*y-1.1)
    m.cap(ring, TOP, STEEL, holes=[inner])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, STEEL)
    m.cap(inner, DECK, ROOF)


def scatter(*key):
    """A repeatable number from 0 to 99 without diagonal patterns."""
    return crc32(bytes(key)) % 100


def occupied(face, floor):
    """Short, repeatable runs of lit rooms. Most of each storey stays dark."""
    count, i = (42, 24)[face % 2], scatter(face, floor) % 6
    busy = scatter(floor, face, 7) < 28
    while i < count:
        seed = scatter(face, floor, i, 3)
        width = 1 + scatter(i, floor, face) % 3
        if seed < (36 if busy else 19) and i+width <= count:
            yield i, width
        i += width + 2 + seed % 4


def skin(m):
    for j, w in enumerate(walls(m)):
        bays = (42, 24)[j % 2]
        mid, span = w.length/2, bays*MODULE
        start = mid - span/2
        levels = [SOFFIT+.5+i*FLOOR for i in range(LOW)]
        levels += [BAND_TOP+i*FLOOR for i in range(HIGH)]
        for f, z in enumerate(levels):
            w.panel(mid, z+.74, span, WINDOW, PANE, .06)
            for i, n in occupied(j, f):
                w.panel(start+(i+n/2)*MODULE, z+.86, n*MODULE-.2, WINDOW-.24, ROOM, .12)
            if m.detail:
                for i in range(bays):
                    if scatter(j, f, i, 11) < 5:
                        drop = 1.1+scatter(i, j, f, 5) % 3*.6
                        w.panel(start+(i+.5)*MODULE, z+3.38-drop, 1.3, drop, BLIND, .09)
        for z, h in ((BAND+.35, BAND_TOP-BAND-.5), (CROWN+.6, TOP-CROWN-1.3)):
            w.panel(mid, z, span, h, LOUVRE, .06)
            if m.detail:
                for i in range(1, 8):
                    w.panel(mid, z+h*i/8, span, .1, STEEL, .09)
        # Welded I-sections: a face and two returns each, running past every floor.
        for i in range(bays+1):
            s, r = start+i*MODULE, .085
            a, b, c, d = w.xy(s-r), w.xy(s-r, STEP), w.xy(s+r, STEP), w.xy(s+r)
            for p, q in ((a, b), (b, c), (c, d)):
                m.quad((*p, SOFFIT), (*q, SOFFIT), (*q, TOP-.35), (*p, TOP-.35), STEEL)


def lobby(m):
    m.box(0, 0, 0, 65, 37.5, .08, pavers("aaa7a0"), bottom=False)
    # Columns stay in the plane of the tower. Glass stands well behind them.
    for i in range(8):
        for y in (-18.17, 18.17):
            m.box(-31.89+i*9.111, y, 0, 1.02, 1.02, SOFFIT, BLACK, top=False, bottom=False)
    for x in (-31.89, 31.89):
        for y in (-6.1, 6.1):
            m.box(x, y, 0, 1.02, 1.02, SOFFIT, BLACK, top=False, bottom=False)
    # Two travertine lift cores on a softly lit floor, a walkway's width behind the glass.
    m.cap(rectangle(0, 0, 58.4, 30.3), .14, washed("bb9c70"))
    for x in (-13.6, 13.6):
        m.box(x, 0, .14, 22, 18.4, SOFFIT-.14, TRAVERTINE, top=False, bottom=False)
    for j, w in enumerate(m.walls(rectangle(0, 0, 58.6, 30.5))):
        mid = w.length/2
        w.panel(mid, .1, w.length, SOFFIT-.1, clear_glass("8f8878"), 0)
        n = (20, 10)[j % 2]
        for i in range(n+1):
            if m.detail or i % 2 == 0:
                w.panel(w.length*i/n, .08, .16, SOFFIT-.08, BLACK, .05)
        if m.detail:
            w.panel(mid, 2.75, w.length, .13, BLACK, .07)
            if j % 2 == 0:      # revolving doors toward King Street and the court
                for t in (-4.4, 4.4):
                    x, y = w.xy(mid+t, .1)
                    m.column(x, y, .16, 1.05, 2.5, glass("8a8576"), 12, cap=BLACK)
        for i in range((4, 2)[j % 2]):
            t = w.length*(i+.5)/(4, 2)[j % 2]
            m.light(*w.xy(t, 1.2), 5, 10, "ffd09a")


def track(m, inset, radius, width):
    """One rail of the window-washing track, turning at each corner."""
    def path(r_in, r):
        x, y = HX-r_in-r, HY-r_in-r
        pts = []
        for k, (u, v) in enumerate(((x, y), (-x, y), (-x, -y), (x, -y))):
            pts += [(u+r*cos(pi/2*(k+t/4)), v+r*sin(pi/2*(k+t/4))) for t in range(5)]
        return pts
    m.cap(path(inset, radius), DECK+.22, GEAR, holes=[path(inset+width, radius-width)])


def roof(m):
    track(m, 1.55, 3.3, .2)
    track(m, 2.95, 1.9, .2)
    z = DECK+.16
    # Six cooling fans on the King Street side, beside a long open plant slot.
    for x in (-23, -19, -13.6, -8.3, -4.3, 1.2):
        m.column(x, 11.2, DECK, 1.5, .7, GEAR, 20 if m.detail else 10, cap=metal("2a2e30"))
        if m.detail:
            for k in range(3):
                m.box(x, 11.2, DECK+.74, 2.7, .16, .06, metal("8b9091"), k*pi/3, bottom=False)
            m.column(x, 11.2, DECK+.74, .33, .14, metal("a5a9a8"), 8)
    m.box(-12.7, 6.5, DECK, 35.6, 2.4, .16, metal("303538"), bottom=False)
    if m.detail:
        for i in range(6):
            m.box(-28+i*6.4, 6.5, z, .3, 2.4, .2, GEAR, bottom=False)
        for i in range(9):
            m.box(-26.4+i*3.3, 6.4+(i % 2)*.4, z, 1.9, .9, .3, metal("939894"), bottom=False)
    # Low plant enclosure, the parked washing rig and its branch of track.
    m.box(-2.2, -.9, DECK, 7.6, 4.2, .9, ROOF, bottom=False)
    m.box(-2.5, 1.95, DECK, 7.4, 1.2, 1.5, GEAR, bottom=False)
    m.box(-6.3, -.2, DECK, 1.2, 3.2, 1.2, GEAR, bottom=False)
    for x in (3.9, 5.3):
        m.box(x, -7.2, DECK+.12, .2, 17.2, .1, GEAR, bottom=False)
    for y in (-.2, 1.2):
        m.box(3.2, y, DECK+.12, 4, .2, .1, GEAR, bottom=False)
    if m.detail:
        for i in range(12):
            m.box(4.6, -15+i*1.42, DECK+.06, 1.4, .1, .08, GEAR, bottom=False)
        for x in range(-27, 28, 2):
            for y in (-16.6, 16.6):
                m.box(x, y, DECK+.06, .1, 1.4, .08, GEAR, bottom=False)
        for y in range(-13, 14, 2):
            for x in (-30.3, 30.3):
                m.box(x, y, DECK+.06, 1.4, .1, .08, GEAR, bottom=False)
        m.wire((-6, 2.6, DECK+1.45), (1, 2.6, DECK+1.45), .06, metal("b5b8b6"))
        for x, y, s in ((-13, -3.2, 1.8), (-18.7, -13.3, 1.5), (-1, -13, 1.6), (18.6, -4.3, 1.1),
                        (22.6, 10.3, .8), (24.2, 15, .8), (12, 4, .8), (18, 9.2, .6), (-18, -.4, .8)):
            m.box(x, y, DECK, s, s, .24, metal("4c5254"), bottom=False)


def build(m):
    lobby(m)
    body(m)
    skin(m)
    roof(m)
