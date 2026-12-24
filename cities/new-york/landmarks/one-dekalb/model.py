"""One DeKalb Avenue, the terracotta wedge that opened City Point."""
from math import hypot, radians
from art import edges, glass, metal, pavers, warm
from details import shrub

PLACE = dict(name="One DeKalb Avenue", at=[-73.9832109, 40.6902643], angle=0,
             group="building", order=186, detail=60, view=[1, -2, 14, 18.85, 56, -64],
             anchor=[0, 0, 34], replace=[[.7, 0, 7, 7]])

# City footprint, in metres east and north. The north edge stops .25 m short of
# the retail podium next door, so the two party walls never share a plane.
SW, S, NE, NW = (-15.11, -16.24), (3.62, -17.39), (22.1, 12.3), (-12.91, 14.5)
FOLD = (11.34, -4.99)       # the high wall crosses from SW and meets DeKalb here
SITE = [SW, S, FOLD, NE, NW]
HIGH = [SW, FOLD, NE, NW]
SOFFIT, TERRACE, RAIL, ROOF, PARAPET = 6.5, 20.5, 22.1, 27.3, 28.5

CLAY = ("ece8e0", "e2ddd5", "d8d2ca")
RIB = "b5afa8"
DARK = metal("3b3f44")
ZINC = metal("777d82")
PANE = glass("4c6475")
SHOP = glass("394851")
LIT = warm("587080")
SLAT = "c3c4c3"
MEMBRANE = "e3dfd5"
STEEL = metal("a3a9ab")


def inset(ring, by):
    """Move each edge inward by its own distance and join the new lines."""
    lines = []
    for (a, b), d in zip(edges(ring), by):
        n = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/n, (b[1]-a[1])/n
        lines.append((a[0]-v*d, a[1]+u*d, u, v))
    out = []
    for (x, y, u, v), (p, q, r, s) in zip(lines[-1:]+lines[:-1], lines):
        t = ((p-x)*s-(q-y)*r)/(u*s-v*r)
        out.append((x+u*t, y+v*t))
    return out


def tray(m, ring, by, floor, top, coping, deck):
    """Parapet and sunken roof. An inset of zero leaves that edge open."""
    inner = inset(ring, by)
    m.cap(inner, floor, deck)
    for (a, b), (c, d), t in zip(edges(ring), edges(inner), by):
        if t:
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), coping)
            m.quad((*d, floor), (*c, floor), (*c, top), (*d, top), CLAY[2])
    return inner


def cladding(m, w, z, top, seed, start=0, end=None):
    """Staggered columns of terracotta, with fine shadow joints up close."""
    if not m.detail:
        return
    end = w.length if end is None else end
    n = max(1, round((end-start)/2.55))
    step = (end-start)/n
    for i in range(n):
        s = start+(i+.5)*step
        cut = z+(top-z)*(.24+.13*((i*3+seed) % 5))
        for lo, hi, k in ((z, cut, 0), (cut, top, 1)):
            w.panel(s, lo, step, hi-lo, CLAY[(i*2+seed+k) % 3], .03)
        rows = round((top-z)/.72)
        for j in range(1, rows):
            w.panel(s, z+(top-z)*(j+.22*(i % 2))/rows, step, .13, RIB, .055)
        if i:
            w.panel(start+i*step, z, .06, top-z, RIB, .06)


def frame(m, w, a, b, z, top, left=True, right=True):
    """A dark projecting reveal around an opening."""
    c, d = (a+b)/2, .34
    for y in (z-.09, top-.09):
        w.box(c, y, b-a, d, .2, DARK, .1)
    for x, on in ((a, left), (b, right)):
        if on:
            w.box(x, z, .2, d, top-z, DARK, .1)


def panes(m, w, a, b, z, top, cols, rows, occupied):
    """Dark glass at both scales, with the same few lit panels."""
    w.panel((a+b)/2, z, b-a, top-z, PANE, .09)
    dx, dz = (b-a)/cols, (top-z)/rows
    for i, j in occupied:
        w.panel(a+(i+.5)*dx, z+j*dz+.1, dx-.16, dz-.2, LIT, .115)
    if m.detail:
        for i in range(1, cols):
            w.panel(a+i*dx, z, .1, top-z, DARK, .14)
        for j in range(1, rows):
            w.panel((a+b)/2, z+j*dz-.04, b-a, .08, DARK, .135)


def louvre(m, w, a, b, z, top, pitch=.42):
    """Clay sunscreen rods across an opening."""
    w.panel((a+b)/2, z, b-a, top-z, "4b4f52" if m.detail else "85888a", .09)
    if m.detail:
        n = round((top-z)/pitch)
        for j in range(n):
            w.panel((a+b)/2, z+(j+.3)*(top-z)/n, b-a, .2, SLAT, .17)


def shopfront(m, w, seed):
    """Glazed ground floor between slim dark piers."""
    n = max(2, round(w.length/3.1))
    step = w.length/n
    w.panel(w.length/2, .3, w.length, 5.2, SHOP, .04)
    for i in range(n):
        s = (i+.5)*step
        if (i*2+seed) % 5 in (0, 3):
            w.panel(s, .5, step-.6, 3.45, LIT, .08)
        if m.detail:
            w.box(i*step+.12, 0, .34, .34, SOFFIT, DARK, .08)
            w.panel(s, .5, .08, 4.95, DARK, .11)
    if m.detail:
        w.panel(w.length/2, 4.05, w.length, .16, DARK, .12)
    w.panel(w.length/2, 5.5, w.length, 1, DARK, .13)


def wedge(m):
    south, plaza, dekalb, party, west = m.walls(SITE)
    shop = inset(SITE, [.35, .35, .35, 0, .35])
    m.prism(shop, -2, SOFFIT, "4a4e51", cap=False)
    for i, w in enumerate(m.walls(shop)):
        if i != 3:
            shopfront(m, w, i)
    for a, b, c, d in ((SW, NW, NE, FOLD),):
        m.quad(*[(*p, SOFFIT) for p in (a, b, c, d)], DARK)
    m.tri(*[(*p, SOFFIT) for p in (SW, FOLD, S)], DARK)

    for w, top in ((south, RAIL), (plaza, RAIL), (dekalb, PARAPET),
                   (party, PARAPET), (west, PARAPET)):
        w.panel(w.length/2, SOFFIT, w.length, top-SOFFIT, CLAY[1], 0)
    fold = m.wall(SW, FOLD)
    fold.panel(fold.length/2, TERRACE, fold.length, PARAPET-TERRACE, CLAY[1], 0)
    cladding(m, south, SOFFIT, RAIL-.25, 0)
    cladding(m, plaza, SOFFIT, RAIL-.25, 2)
    cladding(m, dekalb, SOFFIT, PARAPET-.25, 1, 0, 13.6)
    cladding(m, west, SOFFIT, PARAPET-.25, 3, 5.5)
    cladding(m, fold, TERRACE, PARAPET-.25, 4)
    for w, top in ((south, RAIL), (plaza, RAIL), (dekalb, PARAPET),
                   (west, PARAPET), (fold, PARAPET)):
        w.panel(w.length/2, top-.27, w.length, .27, DARK, .1)

    # Second floor strip: clay screen, glass, then a screen round the corner.
    z, top = 8.4, 12.6
    louvre(m, west, 9.2, 13.4, z, top)
    panes(m, west, 13.4, 23.8, z, top, 6, 1, [(1, 0), (4, 0)])
    louvre(m, west, 23.8, west.length, z, top)
    frame(m, west, 9.2, west.length, z, top, right=False)
    louvre(m, south, 0, 8.4, z, top)
    frame(m, south, 0, 8.4, z, top, left=False)
    # A small window and the tall slot stack above it.
    louvre(m, west, 6.7, 9.7, 14.5, 17.8)
    panes(m, west, 9.7, 13, 14.5, 17.8, 2, 1, [(1, 0)])
    frame(m, west, 6.7, 13, 14.5, 17.8)
    louvre(m, west, 21.6, 24.3, 15.4, 26)
    panes(m, west, 24.3, 27, 15.4, 26, 2, 4, [(0, 1), (1, 2)])
    frame(m, west, 21.6, 27, 15.4, 26)

    # The display window turns the plaza corner.
    z, top = 8.7, 18.4
    a = south.length-5.3
    panes(m, south, a, south.length, z, top, 3, 3, [(0, 0), (1, 1), (2, 0), (1, 2)])
    frame(m, south, a, south.length, z, top, right=False)
    panes(m, plaza, 0, 5.6, z, top, 3, 3, [(0, 1), (1, 0), (2, 2)])
    louvre(m, plaza, 5.6, 10, z, top, .62)
    frame(m, plaza, 0, 10, z, top, left=False)
    # Three staggered bands towards DeKalb Avenue. The top one folds back
    # above the terrace.
    k = plaza.length
    louvre(m, dekalb, .5, 2.7, 8.4, 12.3)
    panes(m, dekalb, 2.7, 7.6, 8.4, 12.3, 3, 1, [(1, 0)])
    frame(m, dekalb, .5, 7.6, 8.4, 12.3)
    panes(m, dekalb, 17.3-k, 21.4-k, 15.1, 18.2, 2, 1, [(0, 0)])
    louvre(m, dekalb, 21.4-k, 24.6-k, 15.1, 18.2)
    frame(m, dekalb, 17.3-k, 24.6-k, 15.1, 18.2)
    panes(m, dekalb, 0, 8.6, 22.5, 25.5, 5, 1, [(1, 0), (3, 0)])
    frame(m, dekalb, 0, 8.6, 22.5, 25.5, left=False)
    a = fold.length-6.5
    panes(m, fold, a, fold.length, 22.5, 25.5, 4, 1, [(2, 0)])
    frame(m, fold, a, fold.length, 22.5, 25.5, right=False)

    # Zinc joints where the later podium meets both street walls.
    west.panel(2.75, 0, 5.5, PARAPET, ZINC, .13)
    dekalb.panel((13.6+dekalb.length)/2, 0, dekalb.length-13.6, PARAPET, ZINC, .13)


def roofs(m):
    tray(m, HIGH, [.4, .4, .3, .4], ROOF, PARAPET, DARK, MEMBRANE)
    low = tray(m, [SW, S, FOLD], [.4, .4, 0], TERRACE, RAIL, DARK, pavers("aaa69e"))
    # Planting follows the two open edges of the terrace.
    for a, b, lo, hi in ((low[0], low[1], .33, .93), (low[1], low[2], .1, .86)):
        w = m.wall(a, b)
        span = (hi-lo)*w.length
        w.box((lo+hi)*w.length/2, TERRACE, span, 1, .5, "7a8757", -.6)
        if m.detail:
            n = round(span/1.25)
            for i in range(n):
                shrub(m, *w.xy(lo*w.length+(i+.5)*span/n, -.65), TERRACE+.45,
                      .5+.1*(i % 3), ("6d8b4c", "8a9a5b", "59783f")[i % 3], 6)

    # Raised roofs at the joints, with a slot of open steel between them.
    for ring in ([(-13.45, 9.02), (-5.2, 8.6), (-4.9, 13.95), (-13.05, 14.45)],
                 [(11.6, 6.6), (18.65, 6.55), (22.2, 12.2), (11.9, 12.85)]):
        m.sides(ring, ROOF, ring, 31.7, ZINC)
        tray(m, ring, [.3]*4, 30.9, 31.7, ZINC, MEMBRANE)

    # The plant room has a louvred grey lid and pale screen walls.
    a = radians(-3.6)
    m.box(.35, 5.35, ROOF, 17.2, 7.3, 5.4, metal("a9afb1"), a, "7f8b93", bottom=False)
    room = m.walls([(-8.45, 2.25), (8.71, 1.17), (9.17, 8.45), (-8, 9.53)])
    if m.detail:
        for w in room:
            for j in range(1, 7):
                w.panel(w.length/2, ROOF+.75*j, w.length, .13, "7c8588", .06)
        for i in range(1, 12):
            m.box(.35+(i-6)*1.42, 5.35-(i-6)*.09, 32.7, .12, 7.2, .12, "6b777f", a, bottom=False)
    # An open steel grid shelters the units on the south side of the room.
    z = 30.3
    path = [(-8.6, 1.9), (-8.6, -7), (8.7, .5), (14.3, 6.3)]
    m.rail([(*p, z) for p in path], .16, STEEL, 4)
    for x, y, w, d, h in ((-6.1, -.6, 3, 3, 1.7), (-1.7, .1, 3.2, 2.2, 1.5),
                          (-10.3, 3, 1.5, 8.4, 1.25), (-6.4, -4.3, 2.6, 1.6, 1.1),
                          (-9.2, 11.6, 3.6, 2.9, 4.5), (16, 9.4, 2.4, 2, 4.8)):
        m.box(x, y, ROOF, w, d, h, metal("b9bdbb"), a, bottom=False)
    if not m.detail:
        return
    for x, y in path+[(-3, -4.6), (3, -2)]:
        m.beam((x, y, ROOF), (x, y, z), .11, STEEL, 4)
    for x in (-5, -1.5, 2, 5.5):
        m.beam((x, 1.7-(x+8)*.06, z), (x, -7+(x+8.6)*.434, z), .09, STEEL, 4)
    for y in (-1, -4):
        m.beam((-8.6, y, z), (-8.6+(y+7)/.434, y, z), .09, STEEL, 4)
    for x in (-3.5, 0, 3.5, 7, 10):
        m.beam((x, 8.8-x*.06, z), (x+.2, 13-x*.06, z), .11, STEEL, 4)
    for x, y in ((-6.1, -.6), (-1.7, .1)):
        m.column(x, y, ROOF+(1.7 if x < -5 else 1.5), .8, .2, "59636a", 10)
    # Low curb screening the walkway above Albee Square West.
    for x, y, w, d in ((-11.7, -1, .2, 13), (-9.2, -7.5, 5, .2)):
        m.box(x, y, ROOF, w, d, .95, "cfcbc3", bottom=False)


def build(m):
    wedge(m)
    roofs(m)
