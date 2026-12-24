"""A granite octagon with glass corners and a pleated glass crown on Madison."""
from art import along, ashlar, curtain, edges, glass, metal, rectangle, warm, washed
from architecture import outline

PLACE = dict(name="383 Madison Avenue", at=[-73.97672773, 40.75547974], angle=-28.964,
             group="tower", order=102, detail=84, view=[0, -1, 123.8, 16.98, 51.0, 80],
             anchor=[0, -1, 229.3], replace=[[-0.1, -0.1, 9, 9]])

# Madison Avenue is on -x and 46th Street on -y. The northeast corner is cut.
SITE = [(31.9, -30.1), (31.9, 24.9), (27.0, 30.1), (-31.9, 30.1), (-31.9, -30.1)]
SHOP, BASE, PAVILION, STEP, SHAFT, WING, TOP = 10.7, 46.8, 62.1, 79.1, 87.6, 208.8, 220.2
CROWN = 229.3
CARDINAL = 1  # odd edges of outline() keep the original directions

STONE = ashlar("c6beb4")
PALE = ashlar("d0c9be")
PANES = curtain("66777e")
CORNER = curtain("6d8587")
LOUVRE = "62686a"
SILVER = metal("aebbb7")
DECK = "cdc3b2"
JADE = washed("c6dbc8")


def granite(w, z, top, floors, *, corner=2.6, bay=5.5, dark=0):
    """Paired windows between broad piers, with a glazed bay at either end.

    The wall behind supplies the glass. 'dark' counts louvred plant floors
    below the top. The overview folds each narrow pier into its neighbours.
    """
    m, h = w.model, (top-z)/floors
    span = w.length-2*corner
    mid = w.length/2
    if dark:
        w.panel(mid, top-dark*h, span, dark*h, LOUVRE, .05)
    count = max(1, round(span/bay))
    step = span/count
    broad, slim = step*.32, step*.12
    for j in range(count+1):
        size = broad if m.detail else broad+slim
        s = corner+step*j
        if j in (0, count):
            size *= .72
            s += size/2*(1 if j == 0 else -1)
        w.panel(s, z, size, top-z, PALE, .26)
        if m.detail and j < count:
            w.panel(corner+step*(j+.5), z, slim, top-z, PALE, .22)
    for j in range(floors):
        # Granite sill panels stop at the glazed corners.
        w.panel(mid, z+j*h, span, h*.36, STONE, .13)
        if m.detail and corner:
            for s in (corner/2, w.length-corner/2):
                w.panel(s, z+j*h, corner, h*.17, SILVER, .10)
    w.panel(mid, top-.85, w.length, .85, PALE, .29)


def pavilion(w, a, b, z, top):
    """A run of the two glass storeys which fill the corners above the podium."""
    size, mid = b-a, (a+b)/2
    n = max(1, round(size/3.1))
    for j in range(n+1):
        if w.model.detail or not j % 3:
            w.panel(a+size*j/n, z, .22, top-z, SILVER, .12)
    for j in range(1, 5):
        if w.model.detail or not j % 2:
            w.panel(mid, z+(top-z)*j/5, size, .3, SILVER, .10)
    w.panel(mid, top-.4, size, .4, SILVER, .16)


def wing(m, a, b, c, d, z, top, floors):
    """Raise one broad face. The open back meets the glass or shaft behind."""
    for u, v in ((a, b), (b, c), (d, a)):
        m.quad((*u, z), (*v, z), (*v, top), (*u, top), STONE)
    m.cap([a, b, c, d], top, DECK)
    granite(m.wall(a, b), z, top, floors, corner=.05, dark=floors)


def street(m):
    """Dark shopfronts under a transom and a blank granite band."""
    pier, void = "555350", glass("3d4b50")
    m.prism(SITE, -3.4, SHOP, STONE, cap=False)
    for i, w in enumerate(m.walls(SITE)):
        n = max(1, round(w.length/6.1))
        step = w.length/n
        w.panel(w.length/2, .1, w.length, 7.3, void, .06)
        for j in range(n):
            s = step*(j+.5)
            # A few occupied shops, repeated in both versions.
            if (3*j+2*i) % 5 < 2:
                w.panel(s, .55, step*.66, 4.3, warm("77746a"), .10)
            if m.detail:
                w.panel(s, .1, .14, 5.4, SILVER, .15)
        for j in range(n+1):
            w.panel(min(max(step*j, .55), w.length-.55), -.3, 1.1, 5.9, pier, .22)
        w.panel(w.length/2, 5.6, w.length, .34, SILVER, .26)
        if m.detail:
            for z in (6.3, 6.9):
                w.panel(w.length/2, z, w.length, .15, SILVER, .20)
        w.panel(w.length/2, 7.4, w.length, .4, PALE, .26)


def pleats(m, ring):
    """Folded glass sheets, with a silver pin at every outward crease."""
    path = []
    for w in m.walls(ring):
        n = round(w.length/(1.75 if m.detail else 5.4))
        for j in range(n):
            path.append(w.xy(w.length*j/n, 0))
            path.append(w.xy(w.length*(j+.5)/n, .55))
    m.sides(path, WING, path, CROWN-.5, JADE)
    step = (CROWN-.5-WING)/6
    for i, w in enumerate(m.walls(path)):
        if m.detail:
            for j in range(1, 7):
                w.panel(w.length/2, WING+step*j-.09, w.length, .14, SILVER, .05)
        if i % 2:
            x, y = path[i]
            m.box(x, y, WING, .2, .2, CROWN-WING, SILVER, w.angle, bottom=False)
    m.edge(ring, CROWN-.42, .2, SILVER, 4)


def roof(m, ring):
    """Two banks of three cooling fans beneath an open white space frame."""
    white = metal("e4e4dc")
    m.cap(ring, WING+.06, "a9a79f")
    m.box(-10.6, -.7, WING, 10.5, 21, 9.5, "98a09f", top="b4b6b0", bottom=False)
    m.box(10.8, -.7, WING, 10.5, 21, 9.5, "98a09f", top="b4b6b0", bottom=False)
    m.box(0, 1.5, WING, 8.5, 13, 6.4, "a7a79f", top="bdbbb2", bottom=False)
    for x in (-10.6, 10.8):
        for y in (-7.2, -.7, 5.8):
            m.column(x, y, WING+9.5, 2.65, .8, "7f898a", 14 if m.detail else 6, cap="3f4a4f")
            if m.detail:
                m.column(x, y, WING+10.3, .7, .16, "a3aaa9", 8)
    z = CROWN-3.2
    rim = [(.2+(x-.2)*.88, -.7+(y+.7)*.88) for x, y in ring]
    r = .27 if m.detail else .36
    m.edge(rim, z, r, white, 4)
    # Main chords join facing corners. Finer lattice only appears up close.
    for a, b in ((0, 5), (1, 4), (2, 7), (3, 6)):
        m.beam((*rim[a], z), (*rim[b], z), r, white, 4)
    if m.detail:
        for a, b in ((0, 3), (1, 6), (2, 5), (4, 7)):
            m.beam((*rim[a], z-.1), (*rim[b], z-.1), .2, white, 4)
        chords = [(rim[0], rim[5]), (rim[1], rim[4])]
        nodes = [[along(a, b, t/8) for t in range(9)] for a, b in chords]
        for j in range(8):
            u, v = nodes[j % 2][j], nodes[1-j % 2][j+1]
            m.beam((*u, z), (*v, z), .14, white, 4)
        for p in rim:
            m.beam((*p, WING), (*p, z), .2, white, 4)


def build(m):
    street(m)
    m.prism(SITE, SHOP, BASE, PANES, DECK)
    for w in m.walls(SITE):
        if w.length > 10:
            granite(w, SHOP, BASE, 7)
        else:
            w.panel(w.length/2, SHOP, w.length*.2, BASE-SHOP, PALE, .2)
            w.panel(w.length/2, BASE-.85, w.length, .85, PALE, .29)

    corner = outline(rectangle(.2, -.7, 57.4, 53.3), 3.6)
    m.prism(corner, BASE, PAVILION, CORNER, DECK)
    lower = outline(rectangle(.2, -.7, 57.4, 53.3), 13)
    for i, w in enumerate(m.walls(corner)):
        if i % 2 != CARDINAL:
            pavilion(w, 0, w.length, BASE, PAVILION)
            continue
        # Granite continues from the podium between the glass corners.
        side = 13-3.6
        pavilion(w, 0, side, BASE, PAVILION)
        pavilion(w, w.length-side, w.length, BASE, PAVILION)
        granite(m.wall(lower[i], lower[(i+1) % 8]), BASE, PAVILION, 3, corner=.05)

    # The four broad faces climb higher than the diagonals at each setback.
    shaft = outline(rectangle(.2, -.7, 50.2, 46.8), 15.1)
    lamp = outline(rectangle(.2, -.7, 42.7, 39.4), 12.3)
    for plan, inner, z, mid, top, floors, rise, dark in (
            (lower, shaft, PAVILION, STEP, SHAFT, 4, 2, 2),
            (shaft, lamp, SHAFT, WING, TOP, 30, 3, 0)):
        m.prism(plan, z, mid, CORNER, DECK)
        for i, w in enumerate(m.walls(plan)):
            granite(w, z, mid, floors, dark=dark)
            if i % 2 == CARDINAL:
                j = (i+1) % 8
                wing(m, plan[i], plan[j], inner[j], inner[i], mid, top, rise)
    pleats(m, lamp)
    roof(m, lamp)
