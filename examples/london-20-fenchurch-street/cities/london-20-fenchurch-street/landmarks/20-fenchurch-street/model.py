"""20 Fenchurch Street, London. A tower that widens as it rises, wrapped by white fins."""
from math import pi, sin
from art import ashlar, glass, lit, metal, warm

PLACE = dict(
    name="20 Fenchurch Street", at=[-0.0835318, 51.5113016], angle=-10,
    group="attraction", view=[0, -4, 78, 17.05, 60, 38], detail=58,
    # The mask follows the overhanging top, which is wider than the base.
    # It stops short of the lanes on each side.
    replace=[[(-27, -38.7), (27, -38.7), (27, 28), (-27, 28)]],
    lot=dict(ground=[-27.4, -39, 27.4, 28.4], surface="plaza"))

WHITE = metal("e9edef")
SHELL = metal("dfe5e8")
SIDE = glass("5b7182")
NORTH = glass("4e708a")
SOUTH = glass("5c666e")
ROOF = glass("536470")
LOBBY = glass("6f8795")
BLACK = metal("2b3137")
LINE = metal("748390")
SHADE = metal("a5aeb4")
GARDEN = glass("6f98a2")
ROOM = warm("7b8387")

FLOOR, FIRST = 4.0, 10.0
SILL = {-1: 134.0, 1: 142.0}      # top of the office glazing, south and north
FINS = 24                         # broader and fewer than the real blades


def crest(v):
    return 160 - 12*((1-v)/2)**1.9


def eave(v):
    return crest(v) - 7.6


def half(z, v):
    """East and west faces belly outward in plan and in section."""
    t = min(z/142, 1)
    return 19.1 + 7.2*sin(t*pi/2) + (3.1-.4*t)*(1-v*v)


def front(z, side):
    """Both ends curve outward. The tower bows mainly to the south."""
    t = min(z/142, 1.08)
    return -24.3-12*t**1.8 if side < 0 else 24.3+2.8*t**1.8


def flank(side, v, z, out=0.):
    y0, y1 = front(z, -1), front(z, 1)
    return side*(half(z, v)+out), y0+(y1-y0)*(v+1)/2, z


def vault(v, u, out=0.):
    """Shallow arch between tight east and west shoulders. u runs -1 to 1."""
    e = eave(v)
    x, y, _ = flank(1, v, e)
    return u*(x+out), y, e+(crest(v)-e)*(1-abs(u)**2.35)+out


def face(side, u, z, out=0.):
    """North and south walls, hollowed slightly toward the core."""
    y = front(z, side) - side*(.8+1.2*z/150)*(1-u*u)
    return u*(half(z, side)-.25), y+side*out, z


def patch(m, at, us, zs, tint, flip=False):
    for a, b in zip(us, us[1:]):
        for c, d in zip(zs, zs[1:]):
            q = [at(a, c), at(b, c), at(b, d), at(a, d)]
            m.quad(*(q[::-1] if flip else q), tint)


def steps(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


def loop(v, nz, nu):
    """Profile of one fin from the west pavement, over the roof, to the east."""
    zs = steps(5, eave(v), nz)
    us = [-1+2*i/nu for i in range(nu+1)]
    return ([("w", z) for z in zs[:-1]] + [("r", u) for u in us]
            + [("e", z) for z in zs[-2::-1]])


def spot(p, v, out):
    kind, t = p
    return vault(v, t, out) if kind == "r" else flank(-1 if kind == "w" else 1, v, t, out)


def ribbon(m, v, path, width, depth, tint, sides):
    """A blade standing proud of the skin, with a broad outer edge."""
    dv = width/60
    lo, hi = v-dv/2, v+dv/2
    for p, q in zip(path, path[1:]):
        a, b, c, d = spot(p, lo, depth), spot(p, hi, depth), spot(q, hi, depth), spot(q, lo, depth)
        m.quad(b, a, d, c, tint)
        if sides:
            m.quad(a, spot(p, lo, 0), spot(q, lo, 0), d, tint)
            m.quad(spot(p, hi, 0), b, c, spot(q, hi, 0), tint)


def skin(m):
    n = 7 if m.detail else 5
    vs = steps(-1, 1, 4)
    for s in (-1, 1):
        for a, b in zip(vs, vs[1:]):
            for i in range(n):
                q = [flank(s, v, z) for v, z in (
                    (a, eave(a)*i/n), (b, eave(b)*i/n), (b, eave(b)*(i+1)/n), (a, eave(a)*(i+1)/n))]
                m.quad(*(q if s > 0 else q[::-1]), SIDE)
    us = steps(-1, 1, 8 if m.detail else 6)
    patch(m, lambda u, v: vault(v, u), us, vs, ROOF)
    for side, tint in ((-1, SOUTH), (1, NORTH)):
        patch(m, lambda u, z: face(side, u, z), steps(-1, 1, 4),
              [0, 6] + steps(FIRST, SILL[side], n), tint, side > 0)


def garden(m):
    """Open southern terrace and the gridded north window under the arch."""
    us = steps(-1, 1, 8 if m.detail else 6)
    for side, inset in ((-1, 5.0), (1, .8)):
        sill = SILL[side]
        base = sill + (3 if side < 0 else 4.6)
        # Solid parapet to the south, dark plant louvres to the north.
        patch(m, lambda u, z: face(side, u, z, .15), steps(-1, 1, 4), [sill, base],
              SHELL if side < 0 else BLACK, side > 0)
        v = side*(1-2*inset/62)

        def pane(u, t, out=0.):
            x, y, top = vault(v, u)
            return x*.985, y+side*out, base+(top-.35-base)*t
        patch(m, pane, us, [0, 1], GARDEN, side > 0)
        for a, b in zip(us, us[1:]):
            q = [face(side, a, base, .15), face(side, b, base, .15), pane(b, 0), pane(a, 0)]
            m.quad(*(q if side < 0 else q[::-1]), SHADE)
            q = [vault(side, a), vault(side, b), vault(v, b), vault(v, a)]
            m.quad(*([(x, y, z-.3) for x, y, z in (q[::-1] if side < 0 else q)]), SHELL)
        if m.detail:
            for i in range(1, 16):
                u = -1+i/8
                m.wire(pane(u, 0, .12), pane(u, 1, .12), .11, WHITE)
            for t in (.33, .66):
                for a, b in zip(us, us[1:]):
                    m.wire(pane(a, t, .12), pane(b, t, .12), .09, WHITE)
        # A few planted-room lights, identical at both scales.
        for i in (1, 3, 4, 6, 8):
            u = -1+i/5+.04
            q = [pane(u, .08, .1), pane(u+.1, .08, .1), pane(u+.1, .3, .1), pane(u, .3, .1)]
            m.quad(*(q if side < 0 else q[::-1]), ROOM)


def frames(m):
    """The continuous white hoop around the north and south elevations."""
    for side in (-1, 1):
        path = loop(side, 7 if m.detail else 5, 8 if m.detail else 6)
        path = [("w", 0)] + path + [("e", 0)]
        inner = side*(1-2*1.5/60)

        def rim(p, deep=0.):
            x, y, z = spot(p, side, .7)
            kind, t = p
            if deep:
                if kind == "r":
                    z -= deep
                    x *= 1-deep/28*abs(t)**6
                else:
                    x -= deep*(1 if x > 0 else -1)
            return x, y+side*.55, z
        for p, q in zip(path, path[1:]):
            a, b, c, d = rim(p), spot(p, inner, .7), spot(q, inner, .7), rim(q)
            m.quad(*((b, a, d, c) if side < 0 else (a, b, c, d)), WHITE)
            a, b, c, d = rim(p), rim(p, 1.7), rim(q, 1.7), rim(q)
            m.quad(*((a, b, c, d) if side < 0 else (d, c, b, a)), WHITE)
            if m.detail:
                a, b, c, d = spot(p, inner, .7), spot(p, inner, 0), spot(q, inner, 0), spot(q, inner, .7)
                m.quad(*((a, b, c, d) if side < 0 else (b, a, d, c)), WHITE)


def fins(m):
    # The overview merges neighboring blades to keep the facade steady.
    count = FINS if m.detail else FINS//2
    for i in range(count):
        v = -1+2*(i+.5)/count
        path = loop(v, 7 if m.detail else 5, 8 if m.detail else 6)
        ribbon(m, v, path, .72 if m.detail else 1.3, .75, WHITE, m.detail)


def roof(m):
    """White end plates and the central track that carries the cleaning cranes."""
    def plate(u, v):
        return vault(v, u, .95)
    n = 8 if m.detail else 6
    patch(m, plate, steps(-1, 1, n), steps(-.965, -.83, 1), SHELL)
    patch(m, plate, steps(-1, 1, n), steps(.76, .965, 1), SHELL)
    patch(m, plate, steps(-.13, .13, 1), steps(-.83, .76, 6 if m.detail else 4), SHELL)
    # Cranes parked low on the track. Same reach and top in the overview.
    for v, turn in ((-.12, 1), (.42, -1)):
        x, y, z = vault(v, 0, .95)
        m.column(x, y, z-.1, 1.05, 1.0, SHADE, 8 if m.detail else 5)
        m.beam((x, y, z+.75), (x+turn*8.4, y-3.2, z+1.1), .32, WHITE, 5 if m.detail else 3)
        m.beam((x, y, z+.75), (x-turn*3.1, y+1.2, z+.9), .45, SHADE, 5 if m.detail else 3)


def floors(m):
    """Storey lines, sun louvres and window divisions."""
    if not m.detail:
        # Fewer, broader bands hold the same tone from far away.
        for side, tint, h in ((-1, SHADE, 2.6), (1, LINE, .7)):
            for k in range(0, int((SILL[side]-FIRST)/FLOOR), 2):
                z = FIRST+k*FLOOR
                patch(m, lambda u, w: face(side, u, w, .2), steps(-1, 1, 4), [z, z+h], tint, side > 0)
        return
    for s in (-1, 1):
        for k in range(32):
            z = FIRST+k*FLOOR
            patch(m, lambda v, w: flank(s, v, w, .12), steps(-1, 1, 4), [z, z+.5], LINE, s < 0)
    k = 0
    while FIRST+k*FLOOR < SILL[-1]-1:
        z = FIRST+k*FLOOR
        for dz in (.1, 2.1):
            patch(m, lambda u, w: face(-1, u, w, .38), steps(-1, 1, 4), [z+dz, z+dz+.85], SHADE)
        k += 1
    for k in range(33):
        z = FIRST+k*FLOOR
        patch(m, lambda u, w: face(1, u, w, .12), steps(-1, 1, 4), [z, z+.42], BLACK, True)
    for i in range(1, 16):
        u = -1+i/8
        for a, b in zip(steps(FIRST, SILL[1], 5), steps(FIRST, SILL[1], 5)[1:]):
            m.wire(face(1, u, a, .2), face(1, u, b, .2), .075, BLACK)


def occupied(k, j, face_id):
    """A fixed scatter without visible rows or columns."""
    n = (k*73856093) ^ (j*19349663) ^ (face_id*83492791)
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    return ((n ^ (n >> 16)) & 1023) < 95


def rooms(m):
    """The same scattered occupied bays at both levels of detail."""
    for k in range(32):
        z = FIRST+k*FLOOR+.95
        for j in range(16):
            for side in (-1, 1):
                if z+2.2 < SILL[side] and occupied(k, j, side+2):
                    u = -.94+1.88*j/16
                    # Southern light escapes between two louvre blades.
                    low, high = (z, z+1.1) if side < 0 else (z, z+2.0)
                    patch(m, lambda a, w: face(side, a, w, .27), [u, u+.09], [low, high], ROOM, side > 0)
        for j in range(FINS):
            for s in (-1, 1):
                if occupied(k, j, s+6):
                    step = 2/FINS
                    v = -1+step*(j+.68)
                    if j < FINS-1 and z+2.2 < eave(v)-12:
                        patch(m, lambda a, w: flank(s, a, w, .2), [v, v+step*.64], [z, z+2.0], ROOM, s < 0)


def street(m):
    """Glazed lobbies, the dark louvred band and deep edge columns."""
    m.box(0, 0, 0, 45.4, 50.6, .1, ashlar("b9b7b0"), bottom=False)
    for side in (-1, 1):
        patch(m, lambda u, z: face(side, u, z, .22), steps(-1, 1, 4), [6, FIRST], BLACK, side > 0)
        patch(m, lambda u, z: face(side, u, z, .22), steps(-1, 1, 4), [.1, 5.7], LOBBY, side > 0)
        for i in (1, 2, 4, 5):
            u = -1+i/3
            x, y, _ = face(side, u, 0, .5)
            m.box(x, y, 0, .8, .8, 6.2, WHITE, bottom=False)
        for i in (0, 2, 3, 5):
            u = -.93+i*.31
            patch(m, lambda a, z: face(side, a, z, .32), [u, u+.2], [.9, 3.4], ROOM, side > 0)
        if m.detail:
            for z in (6.6, 7.7, 8.8):
                patch(m, lambda u, w: face(side, u, w, .4), steps(-1, 1, 4), [z, z+.3], LINE, side > 0)
            for i in range(1, 18):
                u = -1+i/9
                m.wire(face(side, u, .1, .34), face(side, u, 6, .34), .06, BLACK)
            # Blank portal canopy, with no name panel.
            x, y, _ = face(side, 0, 5, 1.0)
            m.box(x, y, 4.5, 9.5, 2.2, .28, WHITE)
        m.light(0, front(0, side)+side*.6, 4.2, 9, "ffd7a0")


def build(m):
    skin(m)
    garden(m)
    floors(m)
    rooms(m)
    fins(m)
    frames(m)
    roof(m)
    street(m)
