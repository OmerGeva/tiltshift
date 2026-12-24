"""1701 K Street, a 1954 limestone office block on the corner of 17th Street.

Ribbon windows run between black steel piers, with one tall strip of blue
curtain wall on 17th Street and a top floor set back behind a terrace.
"""
from art import ashlar, clear_glass, glass, metal, warm

PLACE = dict(
    name="1701 K Street",
    at=[-77.0387799, 38.9029033],
    angle=0,
    group="tower",
    detail=56,
    replace=[[0, 0, 4, 4]],
    view=[0, 0, 17, 18.75, 60, -42],
)

# Survey outline. West is a party wall, open only at a small light well.
W, E, S, N = -6.73, 6.69, -18.36, 18.26
BASE, STOREY, FLOORS = 4.3, 3.0, 10
TERRACE, LEDGE, ROOF, PARAPET = 34.4, 35.2, 37.69, 38.5
SILL, HEAD = .95, 2.7
REVEAL = .3

STONE = ashlar("eaddc4")
TRIM = "eee4cf"
SIDE = "d9ccb3"
GRAVEL = "b8a686"
BLACK = metal("2a2d31")
FRAME = metal("b9c2c0")
STEEL = metal("9aa4a6")
PANE = glass("4d717d")
ROOM = warm("5c777c")
BLUE = glass("2c6d8e")
BLUE_ROOM = warm("3a7390")
SHOP = glass("46575a")
SHOP_LIT = warm("80745f")


def occupied(face, floor, unit):
    """A fixed scatter of rooms in use, the same at both detail levels."""
    return (face*37 + floor*53 + unit*29 + floor*unit*17 + (floor*floor % 7)*11) % 100 < 21


def ribbon(m, w, a, b, z, height, units, face, floor, first):
    """Dark panes merge into runs. Each room in use keeps its own panel."""
    step, out = (b-a)/units, -REVEAL+.04
    start = 0
    for i in range(units+1):
        on = i < units and occupied(face, floor, first+i)
        if on or i == units:
            if i > start:
                w.panel(a+(start+i)*step/2, z, (i-start)*step, height, PANE, out)
            start = i+1
        if on:
            w.panel(a+(i+.5)*step, z, step, height, ROOM, out)
    if m.detail:
        for i in range(1, units):
            w.panel(a+i*step, z, .1, height, FRAME, out+.05)
        w.panel((a+b)/2, z+height*.62, b-a, .07, FRAME, out+.04)


def front(m, w, face, left, right, bays, piers):
    """One street face. Bays are (start, end, window units) from the left."""
    a, b = left, w.length-right
    mid, span = (a+b)/2, b-a
    # Stone bands stand forward of the glass, so every ribbon has a reveal.
    low = BASE-.75
    for k in range(FLOORS+1):
        high = BASE+k*STOREY+SILL if k < FLOORS else LEDGE
        w.box(mid, low, span, REVEAL, high-low, STONE, -REVEAL/2)
        low = BASE+k*STOREY+HEAD
    for k in range(FLOORS):
        first = 0
        for u, v, units in bays:
            ribbon(m, w, u, v, BASE+k*STOREY+SILL, HEAD-SILL, units, face, k, first)
            first += units
    # The second floor is a continuous ribbon. Piers begin above it.
    foot = BASE+HEAD+.12
    for s in piers:
        w.box(s, foot, .4, REVEAL+.2, 34.72-foot, BLACK, -.05)


def blue_strip(m, w, a, b):
    foot, top = BASE+HEAD+.12, 34.5
    mid, width = (a+b)/2, b-a
    w.box(mid, foot, width, REVEAL+.12, top-foot, BLUE, -.09)
    for k in range(1, FLOORS):
        for i in (0, 1):
            if occupied(3, k, i+1):
                w.panel(a+width*(.25+.5*i), BASE+k*STOREY+.5, width*.46, 2.1, BLUE_ROOM, .16)
    w.box(mid, foot, .2, .14, top-foot, BLACK, .19)
    if m.detail:
        for t in (.25, .75):
            w.panel(a+width*t, foot, .07, top-foot, BLACK, .2)
        for j in range(1, 19):
            w.panel(mid, foot+(top-foot)*j/19, width, .075, BLACK, .185)


def shops(m, w, posts, lit, door=None):
    """Glazed ground floor between stone posts. Signs are left out."""
    for i, (u, v) in enumerate(zip(posts, posts[1:])):
        w.panel((u+v)/2, .45, v-u, BASE-1.2, SHOP_LIT if i in lit else SHOP, -REVEAL+.04)
        if m.detail:
            w.panel((u+v)/2, 2.65, v-u, .09, BLACK, -REVEAL+.08)
            n = max(2, round((v-u)/1.5))
            for j in range(1, n):
                w.panel(u+(v-u)*j/n, .45, .08, BASE-1.2, BLACK, -REVEAL+.09)
    for s in posts[1:-1]:
        w.box(s, -1.5, .55, REVEAL, BASE+.75, STONE, -REVEAL/2)
    if door is not None:
        w.box(door, .02, 2.5, .12, 2.6, BLACK, -REVEAL+.1)
        w.panel(door, .1, 2.2, 2.4, SHOP_LIT, -REVEAL+.19)


def canopy(m, w, a, b, reach, z=3.42):
    """Thin sloping glass awning on steel brackets."""
    lip = z-.32
    m.quad(w.pt(a, lip, reach), w.pt(b, lip, reach), w.pt(b, z, .02), w.pt(a, z, .02),
           clear_glass("9fc0c0"))
    w.box((a+b)/2, lip-.09, b-a, .09, .13, STEEL, reach)
    if m.detail:
        n = max(2, round((b-a)/1.6))
        for i in range(n+1):
            s = a+.04+(b-a-.08)*i/n
            m.beam(w.pt(s, z+.03, .02), w.pt(s, lip+.03, reach), .035, STEEL, 4)


def rim(m, ring, inner, roof, top, tint, cap):
    """Parapet with an inner face, sitting on the outer wall below."""
    m.cap(ring, top, cap, holes=[inner])
    back = inner[::-1]
    m.sides(back, roof, back, top, tint)


def setback(m):
    a, b, c, d = W, E-1.5, S+1.5, N-1.6
    ring = [(a, c), (b, c), (b, d), (a, d)]
    t = .32
    inner = [(a+t, c+t), (b-t, c+t), (b-t, d-t), (a+t, d-t)]
    m.prism(ring, TERRACE, PARAPET, STONE, cap=False)
    m.cap(inner, ROOF, GRAVEL)
    rim(m, ring, inner, ROOF, PARAPET, SIDE, TRIM)
    for face, w in enumerate(m.walls(ring)[:2]):
        n = 5 if face == 0 else 14
        z, h = 35.02, 1.35
        u, v = .7, w.length-.7
        step = (v-u)/n
        w.panel(w.length/2, z, v-u, h, PANE, .04)
        for i in range(n):
            if occupied(face+5, 3, i):
                w.panel(u+(i+.5)*step, z, step*.94, h, ROOM, .07)
        if m.detail:
            for i in range(n+1):
                w.panel(u+i*step, z, .13, h, BLACK, .1)


def fan(m, x, y):
    m.box(x, y, ROOF, .85, .85, .35, STEEL, bottom=False)
    m.column(x, y, ROOF+.35, .34, .4, metal("dadfdd"), 10)


def roof(m):
    # Lift head in the northwest corner.
    m.box(-4.35, 10.9, ROOF, 4.3, 8.2, 3.5, SIDE, top="a8946f", bottom=False)
    # Sunken-looking plant yard beside it, with one large cooling unit.
    m.box(1.7, 12.6, ROOF, 5.2, 5.0, .1, "4a4b49", bottom=False)
    for x, y, w, d in ((1.7, 10.0, 5.5, .22), (1.7, 15.2, 5.5, .22),
                       (-1.0, 12.6, .22, 5.0), (4.4, 12.6, .22, 5.0)):
        m.box(x, y, ROOF, w, d, .75, SIDE, bottom=False)
    m.box(.5, 12.6, ROOF+.1, 2.4, 3.9, 1.7, metal("cfd5d5"), bottom=False)
    # Window-washing rig, an angled frame on a green cabinet.
    m.box(-3.5, -8.2, ROOF, .95, 3.0, 1.9, "6f8f78", bottom=False)
    m.box(-4.9, 2.2, ROOF, 2.6, 2.3, .55, "6e706d", bottom=False)
    if not m.detail:
        return
    for j in range(5):
        m.box(.5, 11.1+j*.75, ROOF+1.8, 2.2, .3, .08, "7d8786", bottom=False)
    for y in (11.3, 12.6, 13.9):
        m.beam((2.0, y, ROOF+.6), (4.0, y, ROOF+.6), .13, STEEL, 6)
    m.beam((3.4, 10.6, ROOF+.75), (3.4, 14.6, ROOF+.75), .16, STEEL, 6)
    top = ROOF+2.1
    a, b, c = (-3.4, -6.9, top), (1.9, -6.9, top), (-3.4, -11.6, top)
    for p, q in ((a, b), (b, c), (c, a)):
        m.beam(p, q, .12, "53655a", 5)
    for p in (b, c):
        m.beam((p[0], p[1], ROOF), p, .1, "53655a", 5)
    m.box(-1.5, -6.9, top+.05, 2.3, .4, .28, metal("dfe3e0"))
    for j in range(6):
        m.box(-4.9, 1.25+j*.38, ROOF+.55, 2.4, .12, .07, "b0b5b2", bottom=False)
    for x, y in ((-2.7, 5.4), (-2.6, 2.0), (-5.2, -1.2)):
        fan(m, x, y)
    m.box(-4.8, -3.6, ROOF, 1.9, .75, .8, STEEL, bottom=False)
    m.box(-.2, -13.0, ROOF, 2.7, 1.3, .22, "3b3d3d", bottom=False)
    # Pale walkway pavers and the thin safety rail along the street side.
    m.box(-.6, .6, ROOF, .5, 16.4, .05, "cfc2a4", bottom=False)
    m.box(2.6, -2.8, ROOF, .1, 23.5, .12, "5f5a50", bottom=False)


def build(m):
    core = [(W, S+REVEAL), (E-REVEAL, S+REVEAL), (E-REVEAL, N), (W, N)]
    m.prism(core, -1.5, TERRACE, STONE, GRAVEL)
    south, east = m.wall((W, S), (E, S)), m.wall((E, S), (E, N))

    # Solid ends and the corner post carry the full height.
    c = 1.25
    m.box(E-c/2, S+c/2, -1.5, c, c, LEDGE+1.5, STONE, bottom=False)
    south.box(.4, -1.5, .8, REVEAL, LEDGE+1.5, STONE, -REVEAL/2)
    east.box(east.length-.55, -1.5, 1.1, REVEAL, LEDGE+1.5, STONE, -REVEAL/2)

    # K Street: one narrow, one wide and one middle bay.
    front(m, south, 0, .8, c, [(.8, 2.65, 1), (3.05, 8.75, 4), (9.15, 12.17, 2)],
          [2.85, 8.95])
    # 17th Street: four even bays, the blue strip and a last short bay.
    strip = (26.55, 31.35)
    pitch = (strip[0]-c)/4
    bays, piers = [], []
    for i in range(4):
        u = c+i*pitch
        bays.append((u+(.2 if i else 0), u+pitch-.2, 4))
        piers.append(u+pitch)
    bays.append((strip[1]+.2, east.length-1.1, 3))
    # The second-floor windows show below the strip.
    front(m, east, 1, c, 1.1, bays, piers[:3])
    ribbon(m, east, strip[0]-.2, strip[1]+.2, BASE+SILL, HEAD-SILL, 3, 1, 0, 19)
    blue_strip(m, east, *strip)
    for s in (strip[0]-.2, strip[1]+.1):
        east.box(s, BASE+HEAD+.12, .3, REVEAL+.24, 34.72-BASE-HEAD-.12, BLACK, -.03)

    shops(m, south, [.8, 4.9, 8.9, south.length-c], {0, 2})
    shops(m, east, [c, 7.55, 13.9, 20.2, 26.4, 31.5, east.length-1.1], {0, 1, 3}, door=28.95)
    canopy(m, south, 4.7, south.length-.3, .95)
    canopy(m, east, .3, 26.0, .95)
    canopy(m, east, 27.0, 30.9, 1.9, 3.6)
    canopy(m, south, .5, 3.8, 1.1, 3.6)

    # Slim cornice over the last full floor.
    for w in (south, east):
        w.box(w.length/2+(.06 if w is south else -.06), LEDGE, w.length+.12, REVEAL+.24,
              .16, TRIM, -.03)

    # Light well at the northwest.
    well = m.wall((W, N), (W, 14.94))
    for k in range(FLOORS):
        well.panel(well.length/2, BASE+k*STOREY+SILL, 1.5, HEAD-SILL, PANE, .04)

    setback(m)
    roof(m)
