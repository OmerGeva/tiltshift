"""Georgetown's Lauinger Library: concrete pods, sawtooth walls and an open-topped tower.

Local axes follow the building. Z = 0 is the ground at the middle of the plan.
The north entrance is a floor and a half above that, the south lot 3 m below.
"""
from art import glass, metal, warm

PLACE = dict(
    name="Georgetown University · Lauinger Library",
    at=[-77.07218516, 38.90647549],
    angle=2.12,
    group="landmark",
    order=54,
    detail=62,
    replace=[[-1, -3, 6, 6]],
    view=[-1, -3, 10, 18.25, 57, -27],
)

STONE = "9d9385"    # poured concrete with dark granite aggregate
PANEL = "aea392"    # recessed wall panels
DARK = "857c71"     # tower and shaft fronts
EDGE = "bdb2a0"     # copings, frames and spandrels
SOFFIT = "d9c7a8"
GRAVEL = "c2b094"
JOINT = "7d7468"
MULLION = metal("4a4740")

FLOOR = 4.18
LEVEL = [-2.9 + FLOOR*i for i in range(7)]   # six storeys and the roof deck
DECK = LEVEL[6]
RIM = 23.0
FIN = 24.7
BASE = -6

# Counterclockwise envelope behind the projecting bays.
CORE = [(-32.9, -19.2), (-10.1, -19.2), (-10.1, -24.4), (-5.6, -24.4), (-5.6, -28.8),
        (30.8, -28.8), (30.8, 10.1), (11.9, 10.1), (11.9, 13.8), (8.9, 13.8),
        (8.9, 20.1), (-32.9, 20.1)]


def pane(i, j=0):
    """A few occupied rooms. The same ones in both levels of detail."""
    return warm("544c3f") if (i*97 + j*57)*(i + 2*j + 3) % 11 < 2 else glass("35424a")


def inset(ring, d):
    """Offset a rectilinear counterclockwise ring inwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        for u, v in ((x-a, y-b), (c-x, e-y)):
            if abs(u) > abs(v):
                y += d if u > 0 else -d
            else:
                x += -d if v > 0 else d
        out.append((x, y))
    return out


def tray(m, ring, z, deck, top, wall, rim, width=.45):
    """A flat roof below a parapet with a pale coping."""
    inner = inset(ring, width)
    m.sides(ring, z, ring, top, wall)
    m.cap(ring, top, rim, [inner])
    m.sides(inner[::-1], deck, inner[::-1], top, wall)
    m.cap(inner, deck, GRAVEL)


def rect(a, b, c, d):
    return [(a, b), (c, b), (c, d), (a, d)]


def teeth(m, w, a, b, z, top, flip, seed):
    """Four angled panels. The short return of each is a full-height slit window."""
    n, near, far = 4, 2.35, 3.15
    step = (b-a)/n
    path = []
    for i in range(n):
        s = a + i*step
        path += [(s, near), (s+.42, far)] if not flip else [(s, near), (s+step-.42, far)]
    path.append((b, near))
    front = [w.xy(s, o) for s, o in path]
    ring = [w.xy(a, 0)] + front + [w.xy(b, 0)]
    m.cap(ring, top, GRAVEL)
    m.quad(*[w.pt(s, z, o) for s, o in ((b, 0), (b, near), (a, near), (a, 0))], SOFFIT)
    m.quad(w.pt(a, z), w.pt(a, z, near), w.pt(a, top, near), w.pt(a, top), STONE)
    m.quad(w.pt(b, z, near), w.pt(b, z), w.pt(b, top), w.pt(b, top, near), STONE)
    for i, (p, q) in enumerate(zip(front, front[1:])):
        slit = i % 2 == (1 if flip else 0)
        m.quad((*p, z), (*q, z), (*q, top), (*p, top),
               glass("35424a") if slit else (STONE if i//2 % 2 else "a59b8c"))
        for k in range(round((top-z-1)/FLOOR) if slit else 0):
            # One storey of a slit at a time can be occupied.
            if (3*seed+5*(i//2)+7*k) % 10 == 0:
                g = m.wall(p, q)
                g.panel(g.length/2, z+.9+k*FLOOR, g.length*.7, 2.7, warm("544c3f"), .04)
    # The underside of each tooth.
    for i in range(n):
        p, q, r = front[2*i], front[2*i+1], front[2*i+2]
        m.tri((*r, z), (*q, z), (*p, z), JOINT)
    if m.detail:
        # A narrow light coping makes the serrated line read from above.
        for p, q in zip(front, front[1:]):
            m.wall(p, q).panel(m.wall(p, q).length/2, top-.16, m.wall(p, q).length, .16, EDGE, .03)
        for s, o in path[2:-1:2]:
            for k in range(1, round((top-z)/FLOOR)):
                m.box(*w.xy(s+(-.2 if flip else .2), o+.35), z+k*FLOOR, .5, .5, .12, JOINT, w.angle)


def windows(m, w, a, b, z, top, floors, out, seed):
    """A projecting tray with one or two rows of five deep windows."""
    c, width = (a+b)/2, b-a
    ring = [w.xy(a, 0), w.xy(a, out), w.xy(b, out), w.xy(b, 0)]
    m.sides(ring, z, ring, top, STONE)
    m.cap(ring, top, GRAVEL)
    m.quad(*[(*p, z) for p in ring[::-1]], SOFFIT)
    face = m.wall(w.xy(a, out), w.xy(b, out))
    n, margin = 5, .45
    step = (width-2*margin)/n
    for j, f in enumerate(floors):
        low, h = f+1.05, 2.05
        if m.detail:
            face.box(width/2, low-.55, width-.3, .3, .55, EDGE, .15)
            face.box(width/2, low+h, width-.3, .3, .32, EDGE, .15)
            for i in range(n+1):
                face.box(margin+i*step, low, .36, .3, h, EDGE, .15)
        else:
            face.panel(width/2, low-.45, width-.3, h+.8, EDGE, .05)
        for i in range(n):
            face.panel(margin+(i+.5)*step, low, step-.36, h, pane(i+seed, j+seed), .09)
    if m.detail:
        face.panel(width/2, top-1.0, width, .1, JOINT, .03)


def ribbon(m, w, a, b, low, h, n, seed, out=0.):
    """Broad glazing between concrete spandrels."""
    step = (b-a)/n
    for i in range(n):
        w.panel(a+(i+.5)*step, low, step-(.1 if m.detail else 0), h, pane(i+seed, seed), out+.09)
    if m.detail:
        w.panel((a+b)/2, low, b-a, h, MULLION, out+.05)
        w.box((a+b)/2, low-.3, b-a, .3, .3, EDGE, out+.12)


def fin(m, w, s, out=1.0, top=FIN):
    w.box(s, BASE, .5, out, top-BASE, STONE, out/2, EDGE)


def gap(m, w, a, b, floors, seed, out=1.0, top=FIN):
    """Paired piers with a column of slit windows between them."""
    fin(m, w, a+.25, out, top)
    fin(m, w, b-.25, out, top)
    for j in floors:
        if b-a > 1.15:
            w.panel((a+b)/2, LEVEL[j]+.95, b-a-1, 2.5, pane(seed, j), .08)


def slabs(m, x0, x1, back, profile, z, tint):
    """Extrude a side view along X. The profile lists (front y, height) going up."""
    order = -1 if profile[0][0] > back else 1

    def face(paint, *points):
        m.quad(*points[::order], paint)

    levels = [(profile[0][0], z)] + profile
    for (y, a), (v, b) in zip(levels, levels[1:]):
        face(tint, (x0, back, a), (x0, y, a), (x0, v, b), (x0, back, b))
        face(tint, (x1, y, a), (x1, back, a), (x1, back, b), (x1, v, b))
        face(tint, (x0, y, a), (x1, y, a), (x1, v, b), (x0, v, b))
    y, top = levels[-1]
    face(tint, (x1, back, z), (x0, back, z), (x0, back, top), (x1, back, top))
    face(EDGE, (x0, y, top), (x1, y, top), (x1, back, top), (x0, back, top))


def north_tower(m):
    """Two thin side walls climb past the front and frame an opening to the sky."""
    x0, x1, back = 3.5, 8.9, 20.1
    side = [(27.6, 6.9), (28.5, 7.9), (28.5, 22.4), (25.4, 27.0), (25.4, 35.7)]
    for a, b in ((x0, x0+.6), (x1-.6, x1)):
        slabs(m, a, b, back, side, BASE, STONE)
    fill = [(27.3, 6.9), (28.2, 7.9), (28.2, 22.2), (25.1, 26.8), (25.1, 27.7)]
    slabs(m, x0+.6, x1-.6, back+.3, fill, BASE, DARK)
    m.box((x0+x1)/2, (back+25.1)/2+.1, 32.4, x1-x0-1.2, 4.6, 2.6, DARK, top=GRAVEL)
    if m.detail:
        front = m.wall((x1-.6, 28.2), (x0+.6, 28.2))
        for z in (11.4, 15.1, 18.8):
            front.panel(front.length/2, z, front.length, .09, JOINT, .04)
        for x in (x0, x1):
            w = m.wall((x, back), (x, 28.5)) if x == x1 else m.wall((x, 28.5), (x, back))
            for z in (11.4, 15.1, 18.8):
                w.panel(w.length/2, z, w.length, .09, JOINT, .04)
    for x, h in ((4.9, 2.1), (7.4, 1.6)):
        m.beam((x, 22.6, 35), (x, 22.6, 35+h+.7), .05, MULLION, 4)
        m.beam((x-1, 22.6, 35+h), (x+1, 22.6, 35+h), .04, MULLION, 4)


def south_shaft(m):
    x0, x1, back = -14.1, -10.1, -17.6
    side = [(-27.0, 8.4), (-27.8, 9.3), (-27.8, 21.6), (-23.2, 25.6), (-23.2, 29.6)]
    for a, b in ((x0, x0+.45), (x1-.45, x1)):
        slabs(m, a, b, back, side, BASE, STONE)
    fill = [(-26.8, 8.4), (-27.6, 9.3), (-27.6, 21.4), (-23.0, 25.4), (-23.0, 25.9)]
    slabs(m, x0+.45, x1-.45, back-.2, fill, BASE, PANEL)
    m.box(-12.1, -19.6, 25.9, 3.1, 3.4, 3.2, DARK, top=GRAVEL)
    # The shallow relief on the south face.
    w = m.wall((x0+.45, -27.6), (x1-.45, -27.6))
    w.panel(w.length/2, 11.6, .24, 8.2, JOINT, .06)
    w.panel(w.length/2, 17.2, 1.7, .24, JOINT, .06)


def porch(m):
    """The deep entrance frame facing Healy Lawn. The lintel stays blank."""
    x0, x1, y0, y1 = -4.9, 2.9, 20.1, 30.6
    for x in (x0+.35, x1-.35):
        m.box(x, (y0+y1)/2, BASE, .7, y1-y0, 15.9-BASE, STONE, top=EDGE)
    mid, width = (x0+x1)/2, x1-x0-1.4
    m.box(mid, (y0+y1)/2-.15, 13.5, width, y1-y0-.3, 2.1, STONE, top=GRAVEL)
    m.quad((x0+.7, 30.2, 13.47), (x0+.7, 27, 13.47), (x1-.7, 27, 13.47), (x1-.7, 30.2, 13.47), SOFFIT)
    m.box(mid, 28.75, 8.35, width, 3.1, 1.5, STONE, top=EDGE)
    m.box(mid, 24, BASE, width, 6.6, 13.5-BASE, glass("28343b"), top=False, bottom=False)
    w = m.wall((x1-.7, 27.3), (x0+.7, 27.3))
    for i in range(4):
        w.panel((i+.5)*w.length/4, 9.95, w.length/4-.12, 3.4, glass("4c6877"), .07)
    d = m.wall((x1-.7, 28.6), (x0+.7, 28.6))
    d.panel(d.length/2, 3, d.length, 5.35, "4b4035", .03)
    for i in range(6):
        d.panel((i+.5)*d.length/6, 5.2, d.length/6-.2, 2.7,
                warm("a28a62") if i in (1, 2, 4) else glass("394650"), .08)
    m.light(mid, 31.2, 7.6, 7, "ffc78c")


def roof(m):
    tray(m, rect(-19, -20, 14, 9), DECK, 25.7, 26.2, PANEL, "e4ddcf", .35)
    tray(m, rect(-19, 9, 1.9, 13), DECK, 23.9, 24.4, PANEL, "e4ddcf", .35)
    tray(m, rect(-4.5, -25, 14, -20), DECK, 23.9, 24.4, PANEL, "e4ddcf", .35)
    # Lift and stair block between the tower and the penthouse.
    tray(m, rect(1.9, 9, 8.9, 20.1), DECK, 27.7, 28.2, STONE, EDGE)
    tray(m, rect(8.9, 9, 11.9, 13.8), DECK, 24.9, 25.4, STONE, EDGE)
    if m.detail:
        # The walkway pads that ring the penthouse.
        for x, y, w, d in ((-20.8, -4, .9, 37), (16, -8.5, .9, 34), (5.7, -26, 21.5, .8),
                           (-9.9, 14.4, 21.8, .8)):
            m.box(x, y, DECK, w, d, .07, "a89e90", bottom=False)
        for x, y in ((-27, -11), (-27, 8), (24, -20), (24, 0), (-10, -8), (6, -8)):
            m.column(x, y, DECK if abs(x) > 15 else 25.7, .3, .3, MULLION, 6)


def build(m):
    tray(m, CORE, BASE, DECK, RIM, PANEL, EDGE)
    west = m.wall((-32.9, 20.1), (-32.9, -19.2))
    south_west = m.wall((-32.9, -19.2), (-10.1, -19.2))
    south = m.wall((-5.6, -28.8), (30.8, -28.8))
    east = m.wall((30.8, -28.8), (30.8, 10.1))
    north_east = m.wall((30.8, 10.1), (11.9, 10.1))
    north = m.wall((8.9, 20.1), (-32.9, 20.1))

    # Window pods. Positions are distances along each wall.
    for k, (a, b) in enumerate(((9.6, 17.4), (18.8, 26.5), (27.8, 35.4))):
        windows(m, south, a, b, LEVEL[4]-.35, RIM-.05, LEVEL[4:6], 1.75, 3*k)
        windows(m, south, a, b, LEVEL[2]-.35, LEVEL[3]+.35, LEVEL[2:3], 1.75, 3*k+1)
    for k, (a, b) in enumerate(((15.0, 22.8), (24.0, 32.0), (33.3, 40.9))):
        windows(m, north, a, b, LEVEL[4]-.35, RIM-.05, LEVEL[4:6], 1.45, 2*k+4)
        for j in (2, 3):
            ribbon(m, north, a+.2, b-.2, LEVEL[j]+.5, 3.1, 5, 2*k+j)

    # Sawtooth pods. A tall pair of storeys floats above a single one.
    saw = [(east, a, b, False) for a, b in ((10.5, 18.2), (20.1, 28.0), (29.9, 37.9))]
    saw += [(west, a, b, True) for a, b in ((10.9, 18.8), (20.7, 28.6), (30.4, 38.2))]
    saw += [(south_west, .7, 8.4, False), (south_west, 9.7, 17.6, False)]
    saw += [(north_east, .7, 8.5, False), (north_east, 9.9, 17.7, False)]
    for k, (w, a, b, flip) in enumerate(saw):
        teeth(m, w, a, b, LEVEL[4]-.5, RIM+.4, flip, k)
        teeth(m, w, a, b, LEVEL[2]-.5, LEVEL[3]+.5, flip, k+5)

    # Piers and slit windows keep the vertical rhythm between the pods.
    every = range(1, 6)
    for a, b in ((8.4, 9.6), (17.4, 18.8), (26.5, 27.8)):
        gap(m, south, a, b, every, 3)
    for a, b in ((13.8, 15.0), (22.8, 24.0), (32.0, 33.3)):
        gap(m, north, a, b, range(2, 6), 5)
    for w, spans in ((east, ((8.6, 10.5), (18.2, 20.1), (28.0, 29.9))),
                     (west, ((9.0, 10.9), (18.8, 20.7), (28.6, 30.4)))):
        for a, b in spans:
            gap(m, w, a, b, every, 2)
    gap(m, south_west, 8.4, 9.7, every, 4)
    gap(m, north_east, 8.5, 9.9, every, 4)
    for w, s in ((south, 36.15), (east, .25), (north, 41.55), (west, .25)):
        fin(m, w, s)

    # Continuous reading room bays.
    fin(m, south, .25)
    for j in every:
        ribbon(m, south, .6, 8.3, LEVEL[j]+.95, 2.45, 6, j, .1)
        ribbon(m, east, 1.1, 8.4, LEVEL[j]+.95, 2.45, 5, j+3, .1)
        if j > 1:
            ribbon(m, west, 1.1, 8.8, LEVEL[j]+.95, 2.45, 5, j+6, .1)

    # The strip above the entrance canopy.
    ribbon(m, north, 7.3, 13.5, 16.3, 1.6, 5, 4, .05)

    # Lot level: loading louvres, curtained glass and the lower door.
    south.panel(13.5, -3.2, 7.6, 3.6, "68645d", .06)
    for a, b in ((19, 26.3), (28, 33)):
        for i in range(5):
            south.panel(a+(i+.5)*(b-a)/5, -2.5, (b-a)/5-.12, 3.0, glass("8b7b50"), .06)
    south.panel(34.3, -3.2, 2, 3.7, warm("5d5647"), .06)
    south.panel(4.4, -3.2, 7, 3.5, "4d4a45", .06)
    if m.detail:
        for i in range(7):
            south.panel(13.5, -2.7+.45*i, 7.4, .12, JOINT, .1)
        # Vertical joints in the recessed walls.
        for w, spans in ((south, ((9.6, 17.4), (18.8, 26.5), (27.8, 35.4))),
                         (east, ((10.5, 18.2), (20.1, 28.0), (29.9, 37.9))),
                         (west, ((10.9, 18.8), (20.7, 28.6), (30.4, 38.2)))):
            for a, b in spans:
                for i in range(1, 5):
                    s = a+(b-a)*i/5
                    w.panel(s, LEVEL[3]+.7, .09, 3, JOINT, .03)
                    w.panel(s, LEVEL[1]+.1, .09, 3.6, JOINT, .03)

    roof(m)
    north_tower(m)
    south_shaft(m)
    porch(m)
