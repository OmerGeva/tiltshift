"""Mason Place, the former Boston Herald building on Mason and Avery streets.

The C-shaped outline, roof levels, penthouse and pier spacing follow the city's
3D survey. Storey heights, openings and ornament are original estimates drawn
after looking at the owner's photographs.
"""
from math import cos, sin, pi, hypot
from art import ashlar, brick, glass, pavers, warm
from details import planter

# Survey corners in metres around the anchor, counterclockwise from the
# north end of Mason Street. The first four edges face the streets.
RING = [(-7.19, 25.31), (-19.19, -5.5), (-21.25, -18.62), (-17.25, -22.75),
        (20.25, -24.56), (19.88, -7.56), (10.44, -7.25), (11.06, 12.06),
        (20.56, 11.75), (20.75, 18.06), (17.94, 18.19), (18.1, 24.45)]
STREET = 4
PLACE = dict(name="Mason Place", at=[-71.0634431, 42.3535415], angle=0,
             group="building", view=[-7, -5, 17, 18.85, 50, 66], detail=52,
             replace=[RING])

BASE, STOREY, TOP = 9.2, 4.25, 34.7       # estimated
ROOF, PARAPET, PIER = 36.4, 37.25, 37.7   # roof and pier tops from the survey
FLOORS = 6
DEPTH = .42

BUFF = brick("cbbb9f")
PALE = brick("d6c8ae")
REAR = brick("bfae94")
CARVED = ashlar("d9cfbd")
FLUTE = "b5a992"
PANEL = ashlar("dad5cb")
JOINT = "aca79f"
TRIM = "e6e1d6"
PLINTH = "8f8c87"
WHITE = "c9cac8"
COPING = "cfc7b8"
SHADE = "918d7c"
DARK = glass("47525c")
SHOP = glass("38424b")
LIT = warm("6b6350")
FRAME = "5b5b56"
STEEL = "8f9696"
AWNING = "6079ad"


def offset(ring, depths):
    """Move each edge inward by its own distance and rejoin the corners."""
    lines = []
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        x, y = b[0]-a[0], b[1]-a[1]
        s = hypot(x, y)
        x, y = x/s, y/s
        lines.append((a[0]-y*depths[i], a[1]+x*depths[i], x, y))
    out = []
    for i, (x, y, u, v) in enumerate(lines):
        p, q, r, s = lines[i-1]
        t = ((x-p)*v-(y-q)*u)/(r*v-s*u)
        out.append((p+r*t, q+s*t))
    return out


def lived_in(edge, floor, bay):
    return (edge*37+floor*23+bay*41+floor*bay*7) % 13 in (2, 7, 11)


def window(w, s, z, width, h, on, shade=True):
    """Aluminum sliders below a tan infill panel, as fitted for the flats."""
    m = w.model
    glazing = h*.58 if shade else h
    w.panel(s, z, width, glazing, LIT if on else DARK, .03)
    if shade:
        w.panel(s, z+glazing, width, h-glazing, SHADE, .03)
    if m.detail:
        w.panel(s, z, .07, glazing, FRAME, .06)
        if shade:
            w.panel(s, z+glazing-.04, width, .09, FRAME, .06)
        w.box(s, z-.13, width+.12, .2, .13, COPING, .05)


def shaft(w, s, width=1.05):
    """One continuous pier, fluted over the two lower apartment floors."""
    m = w.model
    mid = BASE+2*STOREY
    c = DEPTH/2
    w.box(s, BASE, width, DEPTH, mid-BASE, CARVED, c, top=False)
    w.box(s, mid, width, DEPTH, PIER-mid, PALE, c, top=TRIM)
    if m.detail:
        for d in (-.27, 0, .27):
            w.panel(s+d, BASE+.35, .1, mid-BASE-1.35, FLUTE, DEPTH+.03)
        w.panel(s, mid-.78, .72, .56, FLUTE, DEPTH+.03)
        w.box(s, PIER-1.35, width+.08, .1, 1.1, CARVED, DEPTH+.04)


def apartments(w, edge, start, end, bays):
    m = w.model
    step = (end-start)/bays
    for j in range(bays+1):
        # Folded corners get one shared pier, drawn by the following wall.
        if j < bays or edge == 3:
            shaft(w, start+j*step+(.5 if j == 0 else 0))
    for j in range(bays):
        s = start+(j+.5)*step+(.22 if j == 0 else 0)
        width = step-1.12-(.3 if j == 0 else 0)
        for k in range(FLOORS):
            z = BASE+k*STOREY+.32
            window(w, s, z, width, 2.95, lived_in(edge, k, j))
            if m.detail and k < 2:
                w.panel(s, z+3.16, width, .56, CARVED, .04)
                w.panel(s, z+3.28, width*.72, .32, FLUTE, .065)
        # Abstract relief, only a zigzag, stands for the carved parapet.
        w.panel(s, TOP+.1, step-1.05, PARAPET-TOP-.14, CARVED, .05)
        if m.detail:
            for d in (-.3, .3):
                x = s+d*width
                m.tri(w.pt(x-.32, TOP+.75, .08), w.pt(x+.32, TOP+.75, .08),
                      w.pt(x, TOP+2.05, .08), FLUTE)


def pavilion(w, s, width):
    """The flat bay that closes the Avery Street front at the alley."""
    m = w.model
    w.box(s, BASE, width, DEPTH, PIER-BASE, PALE, DEPTH/2, top=TRIM)
    for k in range(FLOORS):
        for i, d in enumerate((-1.3, 1.3)):
            z = BASE+k*STOREY+.32
            on = lived_in(9, k, i)
            w.panel(s+d, z, 1.35, 1.7, LIT if on else DARK, DEPTH+.03)
            w.panel(s+d, z+1.7, 1.35, 1.25, SHADE, DEPTH+.03)
            if m.detail:
                w.panel(s+d, z, .07, 1.7, FRAME, DEPTH+.06)
                w.box(s+d, z-.13, 1.5, .2, .13, COPING, DEPTH+.05)
    if m.detail:
        w.box(s, PIER-1.35, width+.06, .1, 1.1, CARVED, DEPTH+.04)


def opening(w, s, width, on):
    """Two broad glazed rows in the smooth stone base."""
    for i, (z, h) in enumerate(((1.15, 2.75), (4.75, 2.45))):
        w.panel(s, z, width, h, SHOP, .035)
        n = 3
        for j in range(n):
            if (j+i) % n == on:
                w.panel(s+((j+.5)/n-.5)*width, z+.25, width/n-.2, h-.6, LIT, .055)
        if w.model.detail:
            for j in range(1, n):
                w.panel(s+(j/n-.5)*width, z, .1, h, FRAME, .07)
            w.box(s, z-.12, width+.1, .16, .12, TRIM, .06)


def entrance(w, s):
    m = w.model
    w.panel(s, .05, 2.5, 3.1, SHOP, .035)
    w.panel(s+.45, .1, .95, 2.45, LIT, .055)
    for d in (-.62, .62):
        w.panel(s+d, 4.75, .85, 2.2, DARK, .035)
    # A plain fabric barrel canopy, without its lettering.
    n = 6 if m.detail else 3
    arc = [(.1+1.35*sin(pi*i/(2*n)), 2.85+1.15*cos(pi*i/(2*n))) for i in range(n+1)]
    for (a, z), (b, y) in zip(arc, arc[1:]):
        m.quad(w.pt(s-1.6, y, b), w.pt(s+1.6, y, b), w.pt(s+1.6, z, a), w.pt(s-1.6, z, a), AWNING)
        m.tri(w.pt(s+1.6, 2.85, .1), w.pt(s+1.6, y, b), w.pt(s+1.6, z, a), AWNING)
        m.tri(w.pt(s-1.6, 2.85, .1), w.pt(s-1.6, z, a), w.pt(s-1.6, y, b), AWNING)
    w.panel(s, 2.5, 3.2, .36, AWNING, 1.45)
    m.light(*w.xy(s, 1.0), 2.7, 4.5, "ffc98a")


def ground(m, front):
    """Smooth panels, horizontal joints, granite foot and molded cornice."""
    for i, w in enumerate(m.walls(front)[:STREET-1]+[m.wall(front[3], front[4])]):
        n = w.length
        w.box(n/2, -1.4, n+.12, .16, 2.25, PLINTH, .08)
        w.box(n/2, BASE-.55, n+.2, .3, .55, TRIM, .15)
        w.box(n/2, BASE-1.05, n+.1, .14, .2, TRIM, .07)
        if m.detail:
            for z in (2.0, 3.15, 4.3, 5.45, 6.6, 7.75):
                w.panel(n/2, z, n, .055, JOINT, .02)
        if i == 0:
            entrance(w, n-4.1)
            for j in range(5):
                s = 3.0+j*4.95
                for d in (-.85, .85):
                    w.panel(s+d, 4.75, 1.2, 2.2, LIT if (j*2+(d > 0)) % 7 == 3 else DARK, .035)
                    w.panel(s+d, 1.25, 1.2, 2.2, SHOP, .035)
                if m.detail:
                    for z in (4.63, 1.13):
                        w.box(s, z, 3.1, .16, .12, TRIM, .06)
        elif i == 1:
            for j, s in enumerate((3.5, 9.5)):
                opening(w, s, 4.8, 2-j)
        elif i == 2:
            opening(w, n/2, 3.6, 5)
        else:
            for j in range(7):
                opening(w, 3.05+j*5.24, 4.1, (j*2) % 5)


def rear(m, wall):
    """Plain brick, with punched windows to the alley and the open court."""
    bays = {4: 3, 5: 3, 6: 6, 7: 3, 8: 1, 11: 6}
    for i, n in bays.items():
        w = m.wall(wall[i], wall[(i+1) % len(wall)])
        for j in range(n):
            s = w.length*(j+.5)/n
            for k in range(-2, FLOORS):
                z = BASE+k*STOREY+.45 if k >= 0 else (1.2 if k == -2 else 5.2)
                on = lived_in(i, k+2, j)
                w.panel(s, z, 1.45, 2.1, LIT if on else DARK, .035)
                if m.detail:
                    w.panel(s, z, .07, 2.1, FRAME, .06)
                    w.box(s, z-.13, 1.65, .18, .13, COPING, .05)


def roof(m, wall):
    # One mitred coping loop keeps the parapet free of doubled faces.
    inner = offset(wall, [.62]*STREET+[.34]*(len(wall)-STREET))
    street, back = list(range(STREET+1)), list(range(STREET, len(wall)))+[0]
    for ids, top, paint in ((street, PARAPET, CARVED), (back, ROOF+.38, REAR)):
        for a, b in zip(ids, ids[1:]):
            m.quad((*wall[a], ROOF), (*wall[b], ROOF), (*wall[b], top), (*wall[a], top), paint)
            m.quad((*inner[b], ROOF), (*inner[a], ROOF), (*inner[a], top), (*inner[b], top), WHITE)
            m.quad((*wall[a], top), (*wall[b], top), (*inner[b], top), (*inner[a], top), COPING)
    for i in (0, STREET):  # returns where the high street parapet stops
        a, b = wall[i], inner[i]
        for p, q in ((a, b), (b, a)):
            m.quad((*p, ROOF+.38), (*q, ROOF+.38), (*q, PARAPET), (*p, PARAPET), CARVED)

    # Elevator penthouse with the notch that holds a cooling unit.
    house = [(-4.81, 4.19), (-5, -.75), (-13.44, -.5), (-13.62, -6), (5.25, -6.56), (5.56, 3.88)]
    m.prism(house, ROOF, 42.5, REAR, cap=WHITE)
    if m.detail:
        rim = offset(house, [-.09]*len(house))
        m.sides(rim, 42.2, rim, 42.56, COPING)
        lip = offset(house, [.24]*len(house))
        for a, b in zip(range(6), [1, 2, 3, 4, 5, 0]):
            m.quad((*rim[a], 42.56), (*rim[b], 42.56), (*lip[b], 42.56), (*lip[a], 42.56), COPING)
        w = m.wall(house[3], house[4])
        w.panel(5, ROOF+.1, 1, 2.1, "777a78")
        w.panel(12, ROOF+2.6, 2.6, 1.3, STEEL)
    m.box(-7.8, 2.35, ROOF, 3.5, 3.5, 2.2, STEEL, top="9da3a3")
    m.column(-7.8, 2.35, ROOF+2.2, 1.35, .4, STEEL, 12 if m.detail else 8, cap="586063")

    # Square shaft at the court corner with a small pyramid in its open top.
    x, y = 12.44, -10.28
    m.box(x, y, ROOF, 5.75, 5.95, 5, REAR, -.03, top=WHITE, bottom=False)
    m.box(x, y, 41.4, 3.3, 3.1, .16, COPING, -.03, bottom=False)
    v = [(x+a*1.4, y+b*1.28, 41.58) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for a, b in zip(v, v[1:]+v[:1]):
        m.tri(a, b, (x, y, 42.2), glass("75868c"))

    # Low masonry blocks at the ends of both wings, and a roof scuttle.
    m.box(18.45, -13, ROOF, 2.45, 10.2, 3.1, REAR, -.036, top=WHITE, bottom=False)
    m.box(19.05, 14.9, ROOF, 2.35, 5.6, 1.6, REAR, .03, top=WHITE, bottom=False)
    m.box(7.3, 13.4, ROOF, 3.8, 1, 1.3, STEEL, bottom=False)
    m.box(5.65, -9.75, ROOF, 2.3, 1, 1.5, STEEL, bottom=False)
    if m.detail:
        for x, y in ((-4, 18), (1, 20), (6, 20), (12, 17), (-5, 11), (2, 13),
                     (-14, -11), (-9, -15), (-8, -12), (-1, -14), (1, -14), (9, -17),
                     (-13, -17), (-2, -19)):
            m.column(x, y, ROOF, .42, .16, "c9c7c0", 8)
            m.column(x, y, ROOF+.16, .15, .75, STEEL, 6)


def court(m):
    """The open garden facing the alley. Its paving and planting are estimates."""
    ring = [(10.6, -7.1), (19.7, -7.4), (20.2, 11.6), (11.2, 11.9)]
    m.prism(ring, -1.2, .14, "8f8c87", cap=pavers("aaa196"))
    m.box(19.95, 2.1, .14, .3, 18.4, .85, PLINTH, .026, bottom=False)
    for y in (-2.2, 5.6):
        m.column(15.4, y, .14, 2.5, .05, pavers("c2a18c"), 24 if m.detail else 10)
        if m.detail:
            planter(m, 15.4, y, .19, .9, "7c7a76", "5e9150")
    for y in (-5.2, 1.7, 9):
        m.box(12.1, y, .14, .9, 2.8, .5, PLINTH, .03, top="5e9150", bottom=False)


def build(m):
    front = offset(RING, [DEPTH-.14]*STREET+[0]*(len(RING)-STREET))
    wall = offset(RING, [DEPTH]*STREET+[0]*(len(RING)-STREET))
    n = len(RING)
    for i in range(n):
        a, b = wall[i], wall[(i+1) % n]
        if i < STREET:
            p, q = front[i], front[(i+1) % n]
            m.quad((*p, -1.4), (*q, -1.4), (*q, BASE), (*p, BASE), PANEL)
            m.quad((*p, BASE), (*q, BASE), (*b, BASE), (*a, BASE), TRIM)
            m.quad((*a, BASE), (*b, BASE), (*b, ROOF), (*a, ROOF), BUFF)
        else:
            m.quad((*a, -1.4), (*b, -1.4), (*b, ROOF), (*a, ROOF), REAR)
    m.cap(wall, ROOF, WHITE)

    walls = m.walls(wall)
    apartments(walls[0], 0, 0, walls[0].length, 13)
    apartments(walls[1], 1, 0, walls[1].length, 5)
    apartments(walls[2], 2, 0, walls[2].length, 2)
    apartments(walls[3], 3, 0, 30.9, 12)
    pavilion(walls[3], walls[3].length-3.02, 6.04)
    ground(m, front)
    rear(m, wall)
    roof(m, wall)
    court(m)
