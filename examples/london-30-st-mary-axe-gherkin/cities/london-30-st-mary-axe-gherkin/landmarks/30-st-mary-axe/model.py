"""30 St Mary Axe, a round office tower wrapped in a two-storey diagrid."""
from math import cos, hypot, radians, sin
from art import ashlar, circle, glass, metal, warm

BASE, WAIST, CROWN, TOP = 24.6, 28.07, 157.7, 179.8
FLOOR = 4.15
TIER = 2*FLOOR
TIERS = 19
N = 36

PLACE = dict(name="30 St Mary Axe", at=[-0.080277778, 51.514444444],
             group="attraction", view=[0, 0, 86, 16.72, 60, -70], detail=54,
             replace=[[(round(x, 2), round(y, 2)) for x, y in circle(0, 0, BASE, 24)]],
             lot=dict(ground=[(round(x, 2), round(y, 2)) for x, y in circle(0, 0, 26.1, 24)],
                      surface="plaza"))

OFFICE = [glass(c) for c in ("7899a8", "86a6b2", "6b8c9e", "92b0b9")]
ATRIUM = [glass(c) for c in ("26384a", "2c4053", "223244")]
DOME = [glass(c) for c in ("34495c", "2d4054", "3d5468")]
LATTICE = metal("dbe4e4")
MULLION = metal("a9bcc4")
SMOKED = metal("52687a")
RAIL = metal("c7b88f")
LOBBY = glass("33434d")
STONE = ashlar("8f9496")
ROOM = [warm("7d959d"), warm("8d9fa2")]


def radius(z):
    """Gentle swell to level 17, a long taper, then a rounded glass dome."""
    swell = 17*FLOOR
    if z <= swell:
        return WAIST-(WAIST-BASE)*(1-z/swell)**2
    if z > CROWN:
        return radius(CROWN)*(1-min(1, (z-CROWN)/(TOP-CROWN))**1.1)**.5
    t = (z-swell)/(TOP-swell)
    return WAIST*(1-t*t)**.63


def node(k, i, out=0):
    """Corner i of ring k. Corners are ten degrees apart, rings two storeys."""
    z = k*TIER
    r, a = radius(z)+out, radians(10*i)
    return snap((r*cos(a), r*sin(a), z))


def pick(*key):
    v = 17
    for n in key:
        v = (v*131+n*977+61) % 10007
    return v


def snap(p):
    """A 10 cm grid keeps the repeated corners compact."""
    return tuple(round(v*10)/10 for v in p)


def ribbon(m, path, width, out, tint):
    """A flat cover strip that follows the glass from corner to corner."""
    rows = []
    for j, p in enumerate(path):
        a, b = path[max(0, j-1)], path[min(len(path)-1, j+1)]
        d = [q-v for v, q in zip(a, b)]
        r = hypot(p[0], p[1]) or 1
        x, y = p[0]/r, p[1]/r
        s = (y*d[2], -x*d[2], x*d[1]-y*d[0])
        f = width/2/hypot(*s)
        rows.append([snap((p[0]+x*out+g*f*s[0], p[1]+y*out+g*f*s[1], p[2]+g*f*s[2]))
                     for g in (1, -1)])
    for (a, b), (c, d) in zip(rows, rows[1:]):
        m.quad(a, c, d, b, tint)


def hoop(m, z, r, h, proud, tint, n=N):
    m.lathe(0, 0, [(r, z), (r+proud, z+.1), (r+proud, z+h), (r-.2, z+h+.05)], tint, n)


def skin(m):
    for k in range(1, TIERS):
        for i in range(N):
            # Six dark bands, two bays wide, climb clockwise by one bay a tier.
            column = (i+k) % N
            dark = column % 6 < 2
            a, b, c, d = node(k, i), node(k, i+1), node(k+1, i), node(k+1, i-1)
            tones = ATRIUM if dark else OFFICE
            m.tri(a, b, c, tones[pick(k, i) % len(tones)])
            m.tri(a, c, d, tones[pick(k, i, 3) % len(tones)])
            for part in range(4):
                if pick(k, column, part, 7) % 100 < (2 if dark else 8):
                    room(m, a, b, c, d, part, ROOM[pick(k, i, part) % 2])


def room(m, a, b, c, d, part, tint):
    """One occupied bay, a storey high and half a cell wide."""
    u, v = .09+.46*(part % 2), .09+.5*(part//2)

    def at(u, v):
        p = [(1-v)*((1-u)*a[n]+u*b[n])+v*((1-u)*d[n]+u*c[n]) for n in range(3)]
        g = 1+.3/hypot(p[0], p[1])
        return snap((p[0]*g, p[1]*g, p[2]))
    m.quad(at(u, v), at(u+.36, v), at(u+.36, v+.31), at(u, v+.31), tint)


def lattice(m):
    for i in range(0, N, 2):
        ribbon(m, [node(k, i-k) for k in range(TIERS+1)], .72, .42, LATTICE)
    # Strips the other way stop at the dark bands.
    for i in range(0, N, 2):
        run = []
        for k in range(TIERS+1):
            dark = k and (i+2*k) % 6 == 0
            run.append(node(k, i+k))
            if dark or k == TIERS:
                if len(run) > 1:
                    ribbon(m, run, .72, .39, LATTICE)
                run = []
    if not m.detail:
        return
    for k in range(1, TIERS):
        for i in range(N):
            column = (i+k) % N
            tint = SMOKED if column % 6 < 2 else MULLION
            if column % 2:
                m.wire(node(k, i, .35), node(k+1, i-1, .35), .07, tint)
            if column % 2 or column % 6 == 0:
                m.wire(node(k, i, .35), node(k+1, i+1, .35), .07, tint)


def street(m):
    """Open triangles between the raking legs lead to a recessed arcade."""
    inner = circle(0, 0, 21.4, N, radians(5))
    for i in range(0, N, 2):
        foot = node(0, i)
        left, mid, right = node(1, i-1), node(1, i), node(1, i+1)
        dark = i % 6 == 0
        tint = ATRIUM[0] if dark else OFFICE[pick(i) % 4]
        m.tri(foot, mid, left, tint)
        m.tri(foot, right, mid, tint)
    for i, wall in enumerate(m.walls(inner)):
        door = i in (17, 18)  # Main doors, toward St Mary Axe on the west.
        s = wall.length/2
        wall.panel(s, 0, wall.length, TIER, LOBBY, 0)
        if door or pick(i, 5) % 9 < 2:
            wall.panel(s, .5, wall.length*.74, 3.1, warm("d8bd8c"), .08)
        if m.detail:
            wall.panel(0, 0, .26, TIER, MULLION, .1)
            wall.panel(s, 4.0, wall.length, .5, STONE, .12)
    for a in (180, 60, -60):
        x, y = 23.1*cos(radians(a)), 23.1*sin(radians(a))
        m.light(x, y, 4, 8, "ffd6a0")


def crown(m):
    levels = [CROWN, 163.4, 168.6, 173.1, 176.6, 178.7]
    half = N//2

    def at(k, i):
        r, a = radius(levels[k]), radians(20*i+10*(k+1))
        return snap((r*cos(a), r*sin(a), levels[k]))
    for k in range(len(levels)-1):
        for i in range(half):
            a, b, c, d = at(k, i), at(k, i+1), at(k+1, i), at(k+1, i-1)
            m.tri(a, b, c, DOME[pick(k, i, 2) % 3])
            m.tri(a, c, d, DOME[pick(k, i, 4) % 3])
            # Every other bar ends partway up, so the tip stays glassy.
            if k < 2 or k < 4 and i % 2 == 0:
                ribbon(m, [a, c], .24, .12, MULLION)
            if k < 2 or k < 4 and (i-k) % 2 == 0:
                ribbon(m, [a, d], .24, .13, MULLION)
    # The lens is the one piece of curved glass.
    m.lathe(0, 0, [(radius(z), z) for z in (178.7, 179.2, 179.55, TOP)],
            glass("466074"), 18 if m.detail else 9)
    hoop(m, CROWN-.35, radius(CROWN), .7, .55, RAIL)
    hoop(m, 162.2, radius(162.2), .3, .32, RAIL, half)


def build(m):
    street(m)
    skin(m)
    lattice(m)
    crown(m)
