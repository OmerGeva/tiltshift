"""Benedict Hall · the south wing of the connected South Mall halls in Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, clay, glass, metal, rectangle, warm
from details import shrub

PLACE = {'name': 'Benedict Hall',
 'at': [-97.73899058, 30.28398354],
 'angle': -4.72,
 'group': 'building',
 'order': 92,
 'view': [-3, -.5, 7.2, 19.05, 55, 47],
 'detail': 67,
 # One wing of a connected survey footprint. Mezes, Batts and the link stay.
 'buildingCut': [[(-24.8, -9.9), (24.8, -9.9), (24.8, 9.5), (-24.8, 9.5)]],
 'anchor': [-6, 0, 18.7]}

# Local metres. The wall sits about a metre inside the surveyed eaves.
WALL = 45, 17
EAVES = 47, 18.9
EAVE, RIDGE = 14.24, 18.45
BELT = 11.32
BAY = 3.75
BAYS = [-18.2+BAY*i for i in range(11)]

STONE = ashlar("f4ead3")
PLAIN = "f3e8d1"
TRIM = "f8efdd"
JOINT = "c9b996"
FRAME = "e9e3d3"
BRONZE = metal("4a403a")
TILE = clay("a8624a")
TILE_EDGE = "bd7a5f"
DARK = glass("4b5d66")
ROOM = warm("56626a")


def pane(key):
    """The same few rooms stay occupied at both levels of detail."""
    return ROOM if key % 7 == 3 or key % 11 == 5 else DARK


def opening(w, s, z, wide, high, key, *, surround=0, rows=4):
    """Steel casement with pale glazing bars, optionally in a raised surround."""
    if surround:
        w.panel(s, z-surround, wide+2*surround, high+2*surround, PLAIN, .06)
    w.panel(s, z, wide, high, pane(key), .11)
    if not w.model.detail:
        return
    if surround:
        w.box(s, z-surround-.1, wide+2*surround+.18, .3, .15, TRIM, .1)
    else:
        w.panel(s, z+high, wide+.22, .1, JOINT, .07)
        w.box(s, z-.13, wide+.24, .24, .13, TRIM, .09)
    for k in (-1, 0, 1):
        w.panel(s+k*wide/4, z, .055, high, FRAME, .145)
    for k in range(rows+1):
        w.panel(s, z+(high-.06)*k/rows, wide, .06, FRAME, .15)


def quoin(m, x, y):
    """A rusticated corner pier, from the ground to the upper belt."""
    m.box(x, y, -3, 1.75, 1.75, BELT+3, PLAIN, bottom=False)
    if m.detail:
        for j in range(13):
            m.box(x, y, -.58+j*.93, 1.79, 1.79, .075, JOINT, top=False, bottom=False)


def dormer(m, x, y, axis, key, *, wide=2.75, reach=5.5):
    """Hipped roof dormer. Axis points out from the ridge."""
    c, s = axis
    def p(u, v, z):
        return x+u*-s+v*c, y+u*c+v*s, z
    h, low, high, top = wide/2, 14.7, 16.83, 17.57
    ring = [p(-h, 0, 0)[:2], p(-h, -reach, 0)[:2], p(h, -reach, 0)[:2], p(h, 0, 0)[:2]]
    m.sides(ring, low, ring, high, BRONZE)
    e = h+.35
    a, b, q, r = p(-e, .4, high), p(e, .4, high), p(e, -reach, high), p(-e, -reach, high)
    tip, back = p(0, .4-e*.92, top), p(0, -reach, top)
    m.tri(a, b, tip, TILE)
    m.quad(b, q, back, tip, TILE)
    m.quad(r, a, tip, back, TILE)
    if m.detail:
        m.quad(a, r, q, b, BRONZE)
        m.rail([r, a, b, q], .07, BRONZE, 4)
        m.wire(tip, back, .09, TILE_EDGE)
    f = m.wall(p(-h, 0, 0)[:2], p(h, 0, 0)[:2])
    for k in (-1, 1):
        t = h+k*wide*.23
        f.panel(t, 15.43, wide*.4, 1.17, pane(key+k), .06)
        if m.detail:
            f.panel(t, 15.43, .06, 1.17, FRAME, .1)
            f.panel(t, 15.98, wide*.4, .06, FRAME, .105)


def railing(m, path, z, height, tint, spacing):
    """Slender posts and two rails."""
    m.rail([(x, y, z+height) for x, y in path], .045, tint, 4)
    if not m.detail:
        return
    m.rail([(x, y, z+.12) for x, y in path], .03, tint, 4)
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        n = max(1, round(((bx-ax)**2+(by-ay)**2)**.5/spacing))
        for j in range(n+1):
            x, y = ax+(bx-ax)*j/n, ay+(by-ay)*j/n
            m.wire((x, y, z), (x, y, z+height), .022, tint)


def roof(m):
    a, b = EAVES[0]/2, EAVES[1]/2
    m.box(0, 0, 13.92, EAVES[0]-.16, EAVES[1]-.16, .2, TRIM, top=False)
    m.box(0, 0, 14.06, *EAVES, .18, BRONZE, top=False, bottom=False)
    # The end slopes are measured: the west hip is a little longer.
    p, q = (-14.05, 0, RIDGE), (15.35, 0, RIDGE)
    c = [(*xy, EAVE) for xy in rectangle(0, 0, 2*a, 2*b)]
    m.quad(c[0], c[1], q, p, TILE)
    m.tri(c[1], c[2], q, TILE)
    m.quad(c[2], c[3], p, q, TILE)
    m.tri(c[3], c[0], p, TILE)
    if m.detail:
        for s, t in [(p, q), (c[0], p), (c[3], p), (c[1], q), (c[2], q)]:
            m.beam(s, t, .13, TILE_EDGE, 5)
    for i, x in enumerate((-10.7, .55, 12.05)):
        dormer(m, x, -7.5, (0, -1), 3*i+1)
    for i, x in enumerate((-10.7, -3.2, 4.3)):
        dormer(m, x, 7.5, (0, 1), 3*i+3)
    dormer(m, -21.35, 0, (-1, 0), 9, wide=3.05)
    dormer(m, 21.8, 0, (1, 0), 13)
    # Low hatch beside the ridge.
    m.box(8.55, 1.15, 16.6, 3, 2, 1.95, BRONZE, bottom=False)


def west_front(m, w):
    """Entrance, balcony and broken segmental pediment facing the mall."""
    s = w.length/2
    for k in (-1, 1):
        t = s+k*3.95
        opening(w, t, 2.82, 1.62, 2.32, 5+k, rows=5)
        opening(w, t, 6.55, 1.55, 3.05, 11+2*k, surround=.3, rows=6)
        opening(w, t, 11.88, 1.55, 1.68, 18+k, rows=3)
        # Rusticated entrance piers.
        w.box(s+k*1.92, .5, 1.12, .42, 5.18, PLAIN, .16)
        # Tall flat piers that carry the curved pediment.
        w.box(s+k*1.52, 6.1, .56, .3, 5.2, PLAIN, .12)
        if m.detail:
            for j in range(5):
                w.panel(s+k*1.92, 1.95+j*.76, 1.12, .07, JOINT, .4)
    w.panel(s, 1.5, 2.8, 4.18, PLAIN, .09)
    w.box(s, 4.28, 2.1, .16, .98, TRIM, .17)          # blank name panel
    w.panel(s, 1.5, 1.98, 2.42, "6a3425", .16)
    if m.detail:
        for k in (-1, 1):
            for z in (1.82, 2.86):
                w.panel(s+k*.49, z, .62, .78, DARK, .2)
        w.panel(s, 1.5, .05, 2.42, "3e241d", .21)
    opening(w, s, 6.3, 1.95, 4, 3, surround=.24, rows=8)
    w.box(s, 10.92, 3.9, .5, .3, TRIM, .2)
    w.box(s, 11.5, 1.15, .22, 1.15, TRIM, .14)        # blank tablet
    n = 6 if m.detail else 2
    for k in (-1, 1):
        def at(j):
            t = .12+j/n*1.1
            return w.pt(s+k*(.42+2*cos(t)), 11.5+1.34*sin(t), .22)
        for j in range(n):
            m.beam(at(j), at(j+1), .17, TRIM, 5)
    # Balcony slab with its dark edge and pale iron rail.
    w.box(s, 5.72, 10.7, 1.25, .28, TRIM, .62)
    w.box(s, 6, 10.86, 1.35, .1, BRONZE, .67, top="c9bfa9")
    railing(m, [w.xy(s-5.3, .1), w.xy(s-5.3, 1.24), w.xy(s+5.3, 1.24), w.xy(s+5.3, .1)],
            6.1, 1.02, "f4efe2", .42)
    for k in (-1, 1):
        w.box(s+k*6.72, 1.1, .13, .13, 12.8, BRONZE, .12)
        m.light(*w.pt(s+k*1.9, 4.1, .8), 4.6, "ffd197")
    # Raised entrance terrace, three steps and low flanking walls.
    w.box(s, -1, 12.6, 2.3, 2.45, "d8cdb8", 1.15)
    for j in range(3):
        w.box(s, -1, 3.4, .38, 2.45-.14*(j+1), "e2d8c4", 2.48+.36*j)
    for k in (-1, 1):
        w.box(s+k*2.05, -1, .5, 1.5, 3.02, PLAIN, 2.75, top=TRIM)
        if m.detail:
            railing(m, [w.xy(s+k*2.4, 2.2), w.xy(s+k*6.2, 2.2), w.xy(s+k*6.2, .2)],
                    1.45, .95, "3b3b3a", .6)


def build(m):
    a, b = WALL[0]/2, WALL[1]/2
    plan = rectangle(0, 0, *WALL)
    m.prism(plan, -3, BELT, STONE, cap=False)
    m.prism(plan, BELT, 14, PLAIN, cap=False)
    for x in (-1, 1):
        for y in (-1, 1):
            quoin(m, x*(a-.72), y*(b-.72))
    south, east, north, west = m.walls(plan)
    for k, w in enumerate((south, east, north, west)):
        w.box(w.length/2, BELT, w.length+.3, .32, .26, TRIM, .02)
        if m.detail:
            w.box(w.length/2, 13.5, w.length+.16, .24, .3, TRIM, .02)
            n = round(w.length/1.29)
            for j in range(n):
                w.box((j+.5)*w.length/n, 13.67, .25, .82, .25, "d9b987", .46)
    for w, xs, seed in ((south, [a+x for x in BAYS], 0), (north, [a-x for x in BAYS[:6]], 40)):
        for i, s in enumerate(xs):
            opening(w, s, 2.82, 1.62, 2.32, seed+i, rows=5)
            opening(w, s, 6.82, 1.5, 2.72, seed+3*i+14, surround=.3, rows=6)
            opening(w, s, 11.88, 1.5, 1.62, seed+5*i+2, rows=3)
            if w is south:
                opening(w, s, -.02, 1.5, 1.05, seed+2*i+31, rows=2)
        w.box(xs[0]+(BAY/2 if w is south else -BAY/2), -1, .13, .13, 14.9, BRONZE, .1)
    # Plinth and simple secondary east elevation, both estimated.
    for w in (south, east):
        w.box(w.length/2, 1.72, w.length-3.4, .22, .24, TRIM, .02)
    for i in range(3):
        s = b+(i-1)*4.3
        for z, h, edge, rows, key in ((2.82, 2.32, 0, 5, 60), (6.82, 2.72, .3, 6, 67), (11.88, 1.62, 0, 3, 75)):
            opening(east, s, z, 1.55, h, key+2*i, surround=edge, rows=rows)
    west_front(m, west)
    roof(m)
    # Close the open end of the retained survey block above this roof.
    m.box(11.75, 9.56, -3, 22.5, .2, HEAD+3, "d6d0c8", bottom=False)
    if m.detail:
        with m.drape():
            for i in range(10):
                x = BAYS[i]+BAY/2
                if i not in (3, 7):
                    shrub(m, x, -10.3, .02, .85, ("5f8248", "6d8e4d")[i % 2], 7)


# Top of the neighbouring survey block above this object's local grade.
HEAD = 28.08
