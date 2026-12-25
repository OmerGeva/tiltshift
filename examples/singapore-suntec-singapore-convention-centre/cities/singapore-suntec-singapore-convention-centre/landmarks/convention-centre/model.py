"""Suntec Singapore Convention & Exhibition Centre, 1 Raffles Boulevard.

+Y runs north-east along Nicoll Highway, so the Raffles Boulevard front faces -Y.
The roof is one square lattice, 10 by 12 modules of 14.4 m. Odd nodes are
pyramid tips and even nodes are their feet. On the perimeter the odd nodes
become open masts over a folded eave.
"""
from math import cos, sin, tau
from art import ashlar, glass, metal, standing_seam, warm, washed

NX, NY, MX, MY = 10, 12, 14.4, 173/12
VALLEY, FOOT, TIP, KNEE = 33.6, 40.8, 48., 37.8   # estimated heights
SOFFIT, BAND = 10.5, 30.6
INSET = .9

WHITE = ashlar("dddcd5")
FASCIA = metal("e4e4df")
TUBE = metal("ecece7")
TILE = standing_seam("d2cfc4")
SHADE = standing_seam("bcb9ae")
LATTICE = metal("8b8a83")
GRID = metal("b9b8b0")
LOUVRE = metal("3d454b")
GLASS = glass("536b72")
DARK = glass("34434c")
FIN = metal("9dbbb2")
MEMBRANE = washed("eeebdf")
SOFF = metal("b7b8b3")
LIT = warm("b7a88b")


def node(p, q):
    return (p-NX/2)*MX, (q-NY/2)*MY


def rim():
    """Eave points, counterclockwise from the west corner: p, q, height."""
    path = [(p, 0) for p in range(1, NX)] + [(NX-.5, .5)]
    path += [(NX, q) for q in range(1, NY)] + [(NX-.5, NY-.5)]
    path += [(p, NY) for p in range(NX-1, 0, -1)] + [(.5, NY-.5)]
    path += [(0, q) for q in range(NY-1, 0, -1)] + [(.5, .5)]
    return [(p, q, KNEE if p % 1 else (VALLEY if (p+q) % 2 else FOOT)) for p, q in path]


def outline(d):
    """The chamfered plan, moved inward by d."""
    x, y = NX/2*MX-d, NY/2*MY-d
    cx, cy = MX-.42*d, MY-.42*d
    return [(-x+cx, -y), (x-cx, -y), (x, -y+cy), (x, y-cy),
            (x-cx, y), (-x+cx, y), (-x, y-cy), (-x, -y+cy)]


def site(e, n, d):
    """The plan with a little allowance on its south-east and north-east sides.

    The inferred footprint is good to several metres. This lets the mask take
    the map's own copy of the overhanging roof along with the building.
    """
    return [(x+(e if x > 0 else -d), y+(n if y > 0 else -d)) for x, y in outline(INSET)]


PLACE = dict(name="Suntec Singapore Convention & Exhibition Centre",
             at=[103.85717595, 1.29349856], group="attraction", angle=-30,
             view=[0, -6, 18, 17.55, 60, 72], detail=80, replace=[site(5.4, 5.4, 0)],
             lot=dict(ground=site(6, 6, 2.1), surface="plaza"))


def roof(m):
    def level(p, q):
        return TIP if (p+q) % 2 else FOOT

    def at(p, q, z=None, up=0):
        return (*node(p, q), (level(p, q) if z is None else z)+up)

    # Pyramids share their feet, with no surface doubled below them.
    tips = [(p, q) for p in range(1, NX) for q in range(1, NY) if (p+q) % 2]
    ring = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for p, q in tips:
        feet = [(p+a, q+b) for a, b in ring]
        for i in range(4):
            a, b = feet[i], feet[(i+1) % 4]
            if any(u in (0, NX) or v in (0, NY) for u, v in (a, b)):
                continue   # the folded eave strip owns these planes
            m.tri(at(*a), at(*b), at(p, q), SHADE if (p*3+q*5+i) % 11 < 2 else TILE)
    # Folded strips between the outermost tips and the zigzag eave.
    for side in range(4):
        n = NX if side % 2 == 0 else NY

        def edge(k, depth):
            return ((k, depth), (NX-depth, k), (n-k, NY-depth), (depth, n-k))[side]
        for k in range(1, n):
            if k % 2:
                v, inner = edge(k, 0), edge(k, 1)
                for s in (-1, 1):
                    if not 1 <= k+s <= n-1:
                        continue
                    o, h = edge(k+s, 0), edge(k+s, 1)
                    face = [at(*v, VALLEY), at(*o), at(*h), at(*inner)]
                    m.quad(*(face if s > 0 else face[::-1]), TILE)
    for (p, q), a, b in (((.5, .5), (1, 0), (0, 1)), ((NX-.5, .5), (NX, 1), (NX-1, 0)),
                         ((NX-.5, NY-.5), (NX-1, NY), (NX, NY-1)), ((.5, NY-.5), (0, NY-1), (1, NY))):
        foot = (1 if p < 1 else NX-1, 1 if q < 1 else NY-1)
        m.tri(at(p, q, KNEE), at(*a, VALLEY), at(*foot), TILE)
        m.tri(at(*b, VALLEY), at(p, q, KNEE), at(*foot), TILE)

    def tube(a, b, r):
        if m.detail:
            m.beam(a, b, r, TUBE, 4)
        else:
            m.wire(a, b, r, TUBE)

    # The exposed frame: tips joined on the diagonal, legs down to the feet.
    masts = [(p, q) for p, q, z in rim() if z == VALLEY]
    every = set(tips+masts)
    for p, q in sorted(every):
        for a in (-1, 1):
            if (p+a, q+1) in every:
                tube(at(p, q, up=.2), at(p+a, q+1, up=.2), .24)
    for p, q in tips:
        for a, b in ring:
            tube(at(p, q, up=.2), at(p+a, q+b, up=.35), .21)
    for p, q in masts:
        out = next((a, b) for a, b in ring if not (0 <= p+a <= NX and 0 <= q+b <= NY))
        ix, iy = -out[0], -out[1]
        side = (-iy, ix)
        top = at(p, q)
        feet = []
        for s in (-1, 1):
            f = (p+s*side[0], q+s*side[1])
            if f in ((0, 0), (NX, 0), (NX, NY), (0, NY)):   # the corner is cut away
                f = (.5 if f[0] == 0 else NX-.5, .5 if f[1] == 0 else NY-.5)
                feet.append(at(*f, KNEE, .55))
            else:
                feet.append(at(*f, FOOT, .55))
        for f in feet:
            tube(top, f, .36)
        tube(*feet, .27)
        tube(top, at(p+ix, q+iy, up=.4), .27)
        m.wire(top, at(p, q, VALLEY), .07, TUBE)
        if m.detail:
            m.column(top[0], top[1], TIP-.35, .48, .85, TUBE, 6)
        # A single tensioned sheet, slender at the mast and wide over the roof.
        rows, cols = (5, 4) if m.detail else (2, 2)

        def cloth(i, j, d):
            t, s = i/rows, 2*j/cols-1
            wide, deep = .77*t**1.45*s, .55*t-.1*t*(1-s*s)
            x, y = node(p+side[0]*wide+ix*deep, q+side[1]*wide+iy*deep)
            return x, y, FOOT+2.7+(TIP-1.1-FOOT-2.7)*(1-t)**1.6+d
        for i in range(rows):
            for j in range(cols):
                a, b, c, d = (i, j), (i+1, j), (i+1, j+1), (i, j+1)
                for loop, lift in (((a, b, c, d), .04), ((d, c, b, a), -.04)):
                    pts = [cloth(*v, lift) for v in loop]
                    if i:
                        m.quad(*pts, MEMBRANE)
                    else:
                        m.tri(*([pts[0], pts[1], pts[2]] if lift > 0 else [pts[1], pts[2], pts[3]]), MEMBRANE)


def disc(m, face, s, z, r):
    """A blank roundel in place of the emblem."""
    c = face.pt(s, z, .62)
    n = 16 if m.detail else 8
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(c, face.pt(s+r*cos(a), z+r*sin(a), .62), face.pt(s+r*cos(b), z+r*sin(b), .62), WHITE)


def bay(m, face, k, kind, first):
    """One half bay between the soffit and the white string course."""
    n, w = 4, face.length/4
    tall = BAND-SOFFIT
    lattice = kind == "lattice"
    face.panel(face.length/2, SOFFIT+.8, face.length, tall-.8, LATTICE if lattice else GLASS if kind == "front" else DARK, 0)
    for i in range(n):
        s = (i+.5)*w
        for f in range(4):
            if not lattice and (k*7+i*5+f*11+k*f) % 17 < 2:
                face.panel(s, 11.75+f*4.7, w-.45, 3.9, LIT, .05)
    if not m.detail:
        if kind != "back":
            face.panel(face.length/2, 12.1, face.length-.5, 8.2, glass("6f8b87"), .03)
        return
    if lattice:
        for f in range(7):
            face.panel(face.length/2, 21.4+f*1.3, face.length, .24, GRID, .07)
        for i in range(9):
            face.panel((i+.5)*face.length/9, 21.2, .24, 9.4, GRID, .1)
    else:
        for f in range(1, 5):
            face.panel(face.length/2, 11.3+f*4.7-.35, face.length, .22, GRID, .1)
        for i in range(n):
            face.panel((i+.5)*w+w/2-.1, 11.3, .2, 19.3, GRID, .13)
    if kind != "back":
        for i in range(7):
            face.panel((i+.5)*face.length/7, 11.9, .72, 8.7, FIN, .42)


def walls(m):
    eave = rim()
    inner = []
    for p, q, z in eave:
        x, y = node(p, q)
        if p % 1:
            inner.append((x-(INSET*.71 if x > 0 else -INSET*.71), y-(INSET*.71 if y > 0 else -INSET*.71), z))
            continue
        x += INSET*((p == 0)-(p == NX))
        y += INSET*((q == 0)-(q == NY))
        # Meet the cut corner on its own inset line.
        if q in (0, NY) and p in (1, NX-1):
            x += .37*(1 if p == NX-1 else -1)
        if p in (0, NX) and q in (1, NY-1):
            y += .37*(1 if q == NY-1 else -1)
        inner.append((x, y, z))
    count = len(eave)
    for k in range(count):
        (p, q, za), (pp, qq, zb) = eave[k], eave[(k+1) % count]
        a, b = inner[k], inner[(k+1) % count]
        oa, ob = node(p, q), node(pp, qq)
        # White folded fascia and its shallow underside.
        m.quad((*oa, za-1.15), (*ob, zb-1.15), (*ob, zb), (*oa, za), FASCIA)
        m.quad((*a[:2], za-1.15), (*b[:2], zb-1.15), (*ob, zb-1.15), (*oa, za-1.15), SOFF)
        face = m.wall(a[:2], b[:2])
        # Louvred gable, following the fold.
        m.quad((*a[:2], BAND+.9), (*b[:2], BAND+.9), (*b[:2], zb-1.1), (*a[:2], za-1.1), LOUVRE)
        if m.detail:
            for i in range(1, 7):
                t = i/7
                face.panel(t*face.length, BAND+.9, .16, za+(zb-za)*t-1.15-BAND-.9, metal("6b757a"), .06)
        face.panel(face.length/2, BAND, face.length, .9, WHITE, .12)
        face.panel(face.length/2, SOFFIT, face.length, .8, WHITE, .12)
        corner = bool(p % 1 or pp % 1)
        west = (p <= 1 and pp <= 1)
        if corner and west and max(q, qq) < 2:
            face.panel(face.length/2, SOFFIT+.8, face.length, BAND-SOFFIT-.8, LATTICE if p % 1 == 0 else GLASS, 0)
        else:
            north_end = q == NY and pp <= 1
            kind = "lattice" if west or north_end else "front" if q == 0 or qq == 0 else "back"
            bay(m, face, k, kind, corner)
    # Clad piers stand on every foot of the eave.
    for k, (p, q, z) in enumerate(eave):
        if p % 1 or z != FOOT:
            continue
        x, y, _ = inner[k]
        ns = q in (0, NY)
        m.box(x, y, 0, 1.7 if ns else 1.35, 1.35 if ns else 1.7, FOOT-1.2, WHITE, top=False, bottom=False)
    return inner


def corners(m, inner):
    n = len(inner)
    mids = [i for i, v in enumerate(rim()) if v[0] % 1]
    south, east, north, west = mids[0], mids[1], mids[2], mids[3]
    # The great corner screen above Nicoll Highway, left blank with its stone frame.
    face = m.wall(inner[west-1][:2], inner[(west+1) % n][:2])
    s = face.length/2
    face.box(s, SOFFIT, 15.8, .9, BAND-SOFFIT+.2, WHITE, .35)
    face.panel(s, 15.7, 12.6, 14, metal("667078"), .86)
    face.panel(s, 15.95, 12.1, 13.5, glass("26343f"), .93)
    face.panel(s, 11.4, 10.6, 3.2, ashlar("cfccc1"), .86)
    if m.detail:
        for i in (-1, 1):
            m.box(*face.xy(s+i*3.6, -1), 0, 1, 1, SOFFIT, WHITE, face.angle, top=False, bottom=False)
    face = m.wall(inner[north-1][:2], inner[north+1][:2])
    disc(m, face, face.length/2, 26.2, 2.5)
    disc(m, m.wall((-71.1, 14.42), (-71.1, -14.42)), 14.42, 27, 2.)
    disc(m, m.wall((-14.4, -85.6), (14.4, -85.6)), 7.2, 27, 2.)


def arcade(m):
    """Set-back lobbies below the exhibition halls, reached by the drop-offs."""
    m.cap(outline(INSET)[::-1], SOFFIT, SOFF)
    lobby = outline(9.5)
    for j, face in enumerate(m.walls(lobby)):
        face.panel(face.length/2, 0, face.length, SOFFIT, DARK, 0)
        n = max(3, round(face.length/7.2))
        w = face.length/n
        for i in range(n):
            s = (i+.5)*w
            if (i*5+j*3) % 7 < 2:
                face.panel(s, .5, w-.7, 4, LIT, .06)
            if m.detail:
                face.panel(s+w/2-.12, 0, .24, SOFFIT, GRID, .1)
        face.panel(face.length/2, 5, face.length, .5, WHITE, .14)
        if j % 2 == 0:
            for t in (.2, .5, .8):
                m.light(*face.xy(face.length*t, 4), .2, 9, "ffd7a0")
        if m.detail and j % 2 == 0:
            for i in range(1, n, 2):
                m.column(*face.xy(i*w, 2.6), 0, .55, SOFFIT, WHITE, 8, cap=False)


def build(m):
    arcade(m)
    corners(m, walls(m))
    roof(m)
