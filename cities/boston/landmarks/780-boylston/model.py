"""780 Boylston, the middle apartment slab at Prudential Center.

The city survey fixes the outline, main roof and penthouse. Red piers, dark
ribbed panels and windows follow the rhythm of the matching sibling towers.
"""
from art import glass, window, warm, metal, rectangle, edges

PLACE = dict(name="780 Boylston", at=[-71.08081986, 42.34813541], angle=19.82,
             group="tower", order=16, view=[0, 0, 40, 17.75, 62, 148], detail=52,
             replace=[[0, 0, 57, 22.4]])

W, D = 56.4, 21.1            # surveyed outline
ROOF, PENT, VENT = 78.5, 86.9, 89.6  # surveyed heights
DECK = 7.7                   # surrounding plaza deck, read from the map
BAND = DECK+5.7              # top of the deep concrete belt over the lobby
FLOORS = 22
CROWN = 74.3                 # floor of the glazed top storey
STOREY = (CROWN-BAND)/FLOORS

HALF = "DDDWWWDWDWDWWDWWD"
LONG = HALF+HALF[::-1]
SHORT = "DDWWDWWDWWDD"

PANEL = "51474a"
RIB = "685c5c"
PIER = "96594d"
STONE = "b9b0a5"
JOINT = "968d84"
WHITE = "ece9e2"
FRAME = metal("cfd2ce")
RAIL = metal("a9b1b3")
PANE = (glass("6f8c98"), glass("5d7985"), glass("839ea6"))
ROOMS = (window("7f8684"), window("748088"), window("8a8a80"))


def lived_in(side, floor, bay):
    """The same scattered rooms are lit at both levels of detail."""
    n = (side+1)*73856093 ^ (floor+3)*19349663 ^ (bay+7)*83492791
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffff) % 100 < 17


def frontage(m, w, side, plan):
    step = w.length/len(plan)
    for i in range(len(plan)+1):
        end = i in (0, len(plan))
        s = min(max(i*step, .42), w.length-.42)
        width = .84 if end else .4
        if m.detail:
            w.box(s, BAND, width, .2, CROWN-BAND, PIER, .08, False)
        else:
            w.panel(s, BAND, width, CROWN-BAND, PIER, .12)
    if m.detail:
        for i, kind in enumerate(plan):
            if kind == "D":
                for k in (-.27, 0, .27):
                    w.panel((i+.5)*step+k, BAND, .055, CROWN-BAND, RIB, .03)
    for f in range(FLOORS):
        z = BAND+f*STOREY
        run = None
        for i, kind in enumerate(plan+"D"):
            lit = kind == "W" and lived_in(side, f, i)
            if kind == "W" and m.detail:
                s = (i+.5)*step
                w.panel(s, z+.78, 1.14, 1.72, FRAME, .06)
                paint = (ROOMS if lit else PANE)[(f*5+i*3+side) % 3]
                w.panel(s, z+.88, .98, 1.52, paint, .12)
            elif not m.detail:
                if lit:
                    w.panel((i+.5)*step, z+.85, 1.06, 1.58, ROOMS[(f*5+i*3+side) % 3], .05)
                if kind == "W" and not lit:
                    run = i if run is None else run
                elif run is not None:
                    w.panel((run+i)*step/2, z+.85, (i-run)*step-.5, 1.58, PANE[f % 3], .05)
                    run = None
        if f:
            if m.detail:
                w.box(w.length/2, z-.16, w.length+.44, .3, .36, STONE, .07)
                # Haunches under each belt give the windows their arched heads.
                for i in range(1, len(plan)):
                    s = i*step
                    m.quad(w.pt(s-.2, z-.3, .2), w.pt(s+.2, z-.3, .2),
                           w.pt(s+.62, z-.16, .2), w.pt(s-.62, z-.16, .2), STONE)
            else:
                w.panel(w.length/2, z-.2, w.length+.3, .42, STONE, .15)


def lobby(m):
    inner = rectangle(0, 0, W-3.6, D-3.6)
    m.prism(inner, DECK-2.2, BAND-1.7, "9d958c", cap=False)
    for side, w in enumerate(m.walls(inner)):
        n = 12 if side % 2 == 0 else 4
        step = w.length/n
        for i in range(n):
            solid = i in (0, n-1)
            if solid:
                continue
            open_ = i in (n//2-1, n//2) or (side+i) % 5 == 0
            w.panel((i+.5)*step, DECK+.25, step*.9, BAND-DECK-2.3,
                    warm("6b7373") if open_ else glass("50616a"), .05)
            if m.detail:
                w.panel((i+.5)*step, DECK+.25, .09, BAND-DECK-2.3, FRAME, .09)
    outer = rectangle(0, 0, W-.7, D-.7)
    for side, w in enumerate(m.walls(outer)):
        n = 11 if side % 2 == 0 else 4
        for i in range(n):
            w.box(w.length*i/n+.4, DECK-2.2, .72, .72, BAND-DECK+.6, STONE, -.36, False)
    m.box(0, 0, BAND-1.75, W, D, 1.75, STONE)
    if m.detail:
        for w, plan in zip(m.walls(rectangle(0, 0, W, D)), (LONG, SHORT, LONG, SHORT)):
            for i in range(1, len(plan)//2):
                w.panel(i*2*w.length/len(plan), BAND-1.7, .07, 1.6, JOINT, .03)


def top_storey(m):
    m.box(0, 0, CROWN, W+.25, D+.25, .34, STONE, bottom=False)
    glazed = rectangle(0, 0, W-.9, D-.9)
    m.prism(glazed, CROWN+.3, ROOF-1.15, glass("86a4ad"), cap=False)
    for side, w in enumerate(m.walls(glazed)):
        n = 18 if side % 2 == 0 else 7
        for i in range(n):
            s = (i+.5)*w.length/n
            if (i*7+side*5) % 9 == 0:
                w.panel(s, CROWN+.5, w.length/n-.3, 2.35, warm("7f8a89"), .03)
            if m.detail:
                w.box(i*w.length/n, CROWN+.3, .13, .16, ROOF-1.45-CROWN, FRAME, .05, False)
    m.box(0, 0, ROOF-1.15, W, D, 1.15, STONE, top=WHITE)
    if m.detail:
        for side, w in enumerate(m.walls(rectangle(0, 0, W, D))):
            n = 17 if side % 2 == 0 else 6
            for i in range(1, n):
                w.panel(i*w.length/n, ROOF-1.1, .06, 1.05, JOINT, .03)
        fence = rectangle(0, 0, W-.8, D-.8)
        for a, b in edges(fence):
            for h in (.55, 1.05):
                m.wire((*a, ROOF+h), (*b, ROOF+h), .028, RAIL)
        for w in m.walls(fence):
            n = round(w.length/3.5)
            for i in range(n):
                w.box(i*w.length/n, ROOF, .06, .06, 1.08, RAIL)


def penthouse(m):
    x0, x1, y = -18.6, 18.55, 7.6
    body = [(x0, -y), (x1, -y), (x1, y), (x0, y)]
    pit = [(9.42, -6.65), (16.1, -6.65), (17.03, -5.7), (17.03, 5.7), (16.1, 6.65), (9.42, 6.65)]
    shaft = [(-5.7, 0), (-3.62, 0), (-3.62, 2.15), (-5.7, 2.15)]
    m.sides(body, ROOF, body, PENT, "96594d")
    m.cap(body, PENT, WHITE, holes=[pit, shaft])
    for hole, floor in ((pit, 82.6), (shaft, 84.6)):
        back = hole[::-1]
        m.sides(back, floor, back, PENT, "7b7774")
        m.cap(hole, floor, "565a5d")
    for w in m.walls(body):
        w.box(w.length/2, PENT-.42, w.length+.2, .16, .46, STONE, .03)
        if m.detail:
            w.panel(w.length/2, ROOF+4.05, w.length, .3, STONE, .03)
    # Paired cooling fans and lower plant stand inside the open well.
    m.box(11.9, 2.6, 82.6, 3.3, 5.6, 3.2, "aab2b1")
    m.box(13.4, -3.6, 82.6, 4.4, 3.3, 1.9, "8d9698")
    if m.detail:
        for v in (1.25, 3.95):
            m.column(11.9, v, 85.8, 1.12, .32, "c3c9c7", 16, cap="3d4448")
            for a in range(3):
                m.box(11.9, v, 86.13, 2.0, .2, .05, "d8dcda", a*1.0472)
        m.box(10.6, -4.2, 82.6, 1.2, 2.4, 2.7, "94655a")
        m.beam((13.4, .1, 83.4), (13.4, -2.2, 83.4), .28, RAIL, 6)
        m.box(-14.2, .6, PENT, 1.9, 1.1, .32, "d5d3cd")
    # The surveyed high fitting beside the well.
    m.box(6.3, 2.47, PENT, 1.12, 1.08, VENT-PENT, "a7aaa8")
    if m.detail:
        m.column(6.3, 2.47, VENT-.5, .78, .3, "8f9696", 10)
    # Low link and gridded access frames on the two end terraces.
    m.box(20.05, 1.2, ROOF, 2.95, 1.24, 1.1, "cbc8c1")
    for x in (-26.1, 26.1):
        m.box(x, 0, ROOF, 3.1, 3.7, .22, "6c7375")
        if m.detail:
            for k in range(5):
                m.box(x, -1.8+k*.9, ROOF+.22, 3.1, .09, .1, WHITE, bottom=False)
            for k in range(4):
                m.box(x-1.5+k, 0, ROOF+.22, .09, 3.7, .1, WHITE, bottom=False)


def build(m):
    shell = rectangle(0, 0, W-.3, D-.3)
    m.prism(shell, BAND, CROWN, PANEL, cap=False)
    for side, (w, plan) in enumerate(zip(m.walls(shell), (LONG, SHORT, LONG, SHORT))):
        frontage(m, w, side, plan)
    lobby(m)
    top_storey(m)
    penthouse(m)
