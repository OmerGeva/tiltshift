"""Dexter Horton Building, 710 Second Avenue, Seattle.

Local frame: Cherry Street on -Y, Second Avenue on -X, Third Avenue on +X.
Zero is the pavement at Second and Cherry.
"""
from math import cos, hypot, pi, sin
from art import ashlar, edges, glass, metal, rectangle, warm

PLACE = dict(name="Dexter Horton Building", at=[-122.332809, 47.6034713], angle=32,
             group="attraction", view=[0, 0, 29, 18.15, 58, 6], detail=100,
             replace=[[-35.7, -18.25, 35.7, 18.25]],
             lot=dict(ground=[-36.7, -19.25, 36.7, 18.6], surface="plaza"))

TERRACOTTA = ashlar("e9e1cd")
BANDED = "e6dfce"
TRIM = "f0e9d8"
SPANDREL = "dcd3bd"
JOINT = "b3aa96"
STUCCO = "ddd0b3"
GRANITE = ashlar("a9a79f")
SHADE = "8c8677"
GLASS = glass("33414c")
BLIND = "a9aca4"
BRONZE = metal("4a443b")
ROOF = "4b4e51"
DECK = "5a5c5d"
PLANT = metal("b9bdbc")
FAN = metal("3c4144")
SIGN = "26313d"
ROOMS = [warm("f3c98a"), warm("e8b877"), warm("f6d9a6")]

W, S, E, N = -35.7, -18.25, 35.7, 18.25
WINGS = [(W, -21.8), (-15.9, -1.9), (4.2, 17.0), (23.1, E)]
COURTS = [(-21.8, -15.9), (-1.9, 4.2), (17.0, 23.1)]
HEAD = 5.5                      # inner end of every court
SILL, PITCH, PANE = 20.12, 3.385, 2.4
BELT, EAVE, COPING = 47.1, 54.2, 56.95
RECESS = .5


def occupied(i, j, face):
    """The same tenants stay late at both scales."""
    n = (i*73856093 ^ j*19349663 ^ (face+3)*83492791) & 0xffffff
    return (n ^ n >> 7 ^ n >> 13) % 97 < 13


def comb(d):
    """Outline of the wings and spine, moved inward by d."""
    ring = [(W+d, N-d), (W+d, S+d)]
    for a, b in COURTS:
        ring += [(a-d, S+d), (a-d, HEAD+d), (b+d, HEAD+d), (b+d, S+d)]
    return ring + [(E-d, S+d), (E-d, N-d)]


def offset(path, d):
    """Mitred copy of an axis-aligned path. Outside lies on the right."""
    out = []
    for i, (x, y) in enumerate(path):
        dx = dy = 0
        legs = ([(path[i-1], path[i])] if i else []) + ([(path[i], path[i+1])] if i+1 < len(path) else [])
        for a, b in legs:
            u, v = b[0]-a[0], b[1]-a[1]
            n = hypot(u, v)
            dx, dy = dx+v/n*d, dy-u/n*d
        out.append((x+dx, y+dy))
    return out


def ledge(m, path, z, top, d, paint, back=-.5, under=True):
    """A moulding swept along a path, closed at its two ends."""
    a, b = offset(path, d), offset(path, back)
    for i in range(len(path)-1):
        m.quad((*a[i], z), (*a[i+1], z), (*a[i+1], top), (*a[i], top), paint)
        m.quad((*a[i], top), (*a[i+1], top), (*b[i+1], top), (*b[i], top), paint)
        if under:
            m.quad((*b[i], z), (*b[i+1], z), (*a[i+1], z), (*a[i], z), paint)
    m.quad((*b[0], z), (*a[0], z), (*a[0], top), (*b[0], top), paint)
    m.quad((*a[-1], z), (*b[-1], z), (*b[-1], top), (*a[-1], top), paint)


STREET = [(W+1.2, N), (W, N), (W, S), (E, S), (E, N), (E-1.2, N)]
CROWNS = [[(W+1.2, N), (W, N), (W, S), (-21.8, S), (-21.8, S+1.6)],
          [(-15.9, S+1.6), (-15.9, S), (-1.9, S), (-1.9, S+1.6)],
          [(4.2, S+1.6), (4.2, S), (17.0, S), (17.0, S+1.6)],
          [(23.1, S+1.6), (23.1, S), (E, S), (E, N), (E-1.2, N)]]


def pier(m, wall, a, b, z, top, paint=TERRACOTTA, back=-RECESS):
    p, q, r, s = wall.xy(a, back), wall.xy(a), wall.xy(b), wall.xy(b, back)
    for u, v in ((p, q), (q, r), (r, s)):
        m.quad((*u, z), (*v, z), (*v, top), (*u, top), paint)


def shelf(m, wall, a, b, z, top, out, paint, back=-RECESS):
    """Spandrel with a visible sill."""
    p, q, r, s = wall.xy(a, out), wall.xy(b, out), wall.xy(b, back), wall.xy(a, back)
    m.quad((*p, z), (*q, z), (*q, top), (*p, top), paint)
    if m.detail:
        m.quad((*p, top), (*q, top), (*r, top), (*s, top), paint)


def layout(length):
    """Window centres and widths. Broad avenue fronts pair the end windows."""
    if length > 20:
        ends = [2.95, 5.6]
        mid = [8.2+(length-16.4)*(i+.5)/8 for i in range(8)]
        return [(s, 1.7, i in (0, 1, 10, 11)) for i, s in
                enumerate(ends+mid+[length-s for s in ends[::-1]])]
    pitch = (length-2.2)/4
    return [(1.1+pitch*(i+.5), 1.72, i in (0, 3)) for i in range(4)]


def courses(m, wall, a, b):
    """Five deep-jointed courses to each floor on the end blocks."""
    if m.detail:
        for k in range(50):
            wall.panel((a+b)/2, SILL+PANE+.3-4*PITCH/5+k*PITCH/5, b-a-.02, .07, JOINT, .018)


def shaft(m, wall, face):
    """Ten office floors: recessed glass, continuous piers and flat ends."""
    cols = layout(wall.length)
    last = 0
    for i, (s, w, end) in enumerate(cols):
        a, b = s-w/2, s+w/2
        solid = last == 0 or end or cols[i-1][2]
        pier(m, wall, last, a, SILL-.1, EAVE, BANDED if solid else TERRACOTTA)
        if solid:
            courses(m, wall, last, a)
        last = b
        wall.panel(s, SILL, w, EAVE-SILL, GLASS, .04-RECESS)
        for r in range(10):
            z = SILL+r*PITCH
            high = SILL+(r+1)*PITCH if r < 9 else EAVE
            shelf(m, wall, a, b, z+PANE, high, 0 if end else -.2,
                  BANDED if end else SPANDREL)
            if occupied(i, r, face):
                wall.panel(s, z+.1, w-.12, PANE-.12, ROOMS[(i+r) % 3], .1-RECESS)
            elif m.detail and (i*5+r*3+face+i*r) % 7 < 3:
                h = .55+.35*((i+2*r) % 3)
                wall.panel(s, z+PANE-h, w-.1, h, BLIND, .1-RECESS)
            if m.detail:
                if end and r < 9:
                    wall.panel(s, z+PANE+.3, w, .07, JOINT, .018)
                wall.panel(s, z+1.16, w, .1, BRONZE, .14-RECESS)
        if m.detail:
            wall.panel(s, SILL+9*PITCH+PANE+.3, w*.86, .62, JOINT, .02 if end else -.18)
    pier(m, wall, last, wall.length, SILL-.1, EAVE, BANDED)
    courses(m, wall, last, wall.length)
    if m.detail:
        # Capitals beneath the entablature on the middle piers.
        for (s, w, a), (t, _, b) in zip(cols, cols[1:]):
            if not (a and b):
                wall.panel((s+t)/2, 53.05, t-s-w+.16, .5, TRIM, .1)
                wall.panel((s+t)/2, 53.05-.22, t-s-w, .13, SHADE, .04)


LEVELS = [(2.3, 6.0), (7.0, 10.4), (11.4, 14.9), (16.25, 18.75)]


def bay(m, wall, a, b, face, i, levels=LEVELS):
    """One wide opening in the rusticated base."""
    s, w = (a+b)/2, b-a
    wall.panel(s, levels[0][0], w, levels[-1][1]-levels[0][0], GLASS, .04-RECESS)
    z = 0
    for k, (low, high) in enumerate(levels):
        shelf(m, wall, a, b, z, low, -.12, GRANITE if k == 0 else SPANDREL)
        if (i*3+k*5+face) % 7 < 2:
            wall.panel(s+(w/3 if (i+k) % 2 else -w/3), low+.12, w/3-.2, high-low-.24, ROOMS[k % 3], .1-RECESS)
        if m.detail:
            for t in (-w/6, w/6):
                wall.panel(s+t, low, .24, high-low, TRIM if k == 3 else BRONZE, .2-RECESS)
            if k < 3:
                wall.panel(s, high-1.02, w, .12, BRONZE, .18-RECESS)
                wall.panel(s, high+.28, w*.88, .42, JOINT, -.1)
        z = high
    shelf(m, wall, a, b, z, 19.4 if len(levels) == 4 else 15.4, -.02, TERRACOTTA)


def base_pier(m, wall, a, b):
    pier(m, wall, a, b, 1.7, 19.4, BANDED)
    pier(m, wall, a, b, 0, 1.7, GRANITE)
    if m.detail:
        for k in range(21):
            z = 2.42+k*.78
            if not 15.2 < z < 16.3:
                wall.panel((a+b)/2, z, b-a-.02, .1, JOINT, .018)


def base(m, wall, bays, face):
    last = 0
    for i, (a, b) in enumerate(bays):
        base_pier(m, wall, last, a)
        bay(m, wall, a, b, face, i)
        last = b
    base_pier(m, wall, last, wall.length)


def second_avenue(m, wall):
    """Arched entry, giant order and end bay on the bank front."""
    L = wall.length
    n = 12 if m.detail else 6
    c, r, spring = 4.15, 2.45, 6.6
    # Mezzanine across all six bays.
    for i, (a, b) in enumerate([(c-2, c+2)]+[(8.2+5.025*k+.95, 8.2+5.025*(k+1)-.95) for k in range(4)]
                               + [(L-c-2, L-c+2)]):
        wall.panel((a+b)/2, 16.25, b-a, 2.5, GLASS, .04-RECESS)
        shelf(m, wall, a, b, 18.75, 19.4, -.02, TERRACOTTA)
        if i % 3 == 1:
            wall.panel((a+b)/2, 16.35, .85, 2.3, ROOMS[0], .1-RECESS)
        if m.detail:
            for t in (-.62, .62):
                wall.panel((a+b)/2+t, 16.25, .24, 2.5, TRIM, .2-RECESS)
        pier(m, wall, (0 if i == 0 else before), a, 15.4, 19.4, BANDED)
        before = b
    pier(m, wall, before, L, 15.4, 19.4, BANDED)
    # A wall with an open arch, then a deep dark vestibule.
    def at(x, z, out=0):
        return wall.pt(x, z, out)
    left, right = 0, 8.0
    curve = [(c-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (x, z), (u, v) in zip(curve, curve[1:]):
        m.quad(at(x, z), at(u, v), at(u, 10.8), at(x, 10.8), BANDED)
        m.quad(at(x, z, -RECESS), at(u, v, -RECESS), at(u, v), at(x, z), TRIM)
    pier(m, wall, left, c-r, 0, 10.8, BANDED)
    pier(m, wall, c+r, right, 0, 10.8, BANDED)
    wall.arch(c, 0, 2*r, spring+r, GLASS, .04-RECESS, n)
    wall.panel(c, .1, 2.3, 3.1, ROOMS[1], .1-RECESS)
    wall.panel(c, 3.5, 2*r, .35, BRONZE, .16-RECESS)
    if m.detail:
        for t in (-1.35, 0, 1.35):
            wall.panel(c+t, 0, .17, 8.0, BRONZE, .2-RECESS)
        for i in range(n):
            t = pi*(i+.5)/n
            m.quad(*[at(c-q*cos(t+e), spring+q*sin(t+e), .02)
                     for q, e in ((2.6, -.018), (2.6, .018), (3.75, .012), (3.75, -.012))], JOINT)
        for k in range(8):
            for s, w in (((left+c-r)/2, c-r-left), ((right+c+r)/2, right-c-r)):
                wall.panel(s, 1.0+k*.78, w-.04, .1, JOINT, .018)
    pier(m, wall, 0, c-2, 10.8, 15.4, BANDED)
    pier(m, wall, c+2, right, 10.8, 15.4, BANDED)
    shelf(m, wall, c-2, c+2, 10.8, 11.4, 0, TERRACOTTA)
    wall.panel(c, 11.4, 4, 3.5, GLASS, .04-RECESS)
    shelf(m, wall, c-2, c+2, 14.9, 15.4, 0, TERRACOTTA)
    if m.detail:
        for t in (-.67, .67):
            wall.panel(c+t, 11.4, .22, 3.5, TRIM, .2-RECESS)
        wall.panel(c, 13.7, 4, .14, TRIM, .2-RECESS)
    # Three tall columns between the pavilions.
    a, b = right, L-8.0
    wall.panel(L/2, 1.6, b-a, 13.3, GLASS, .04-RECESS)
    for z, high, paint in ((0, 2.3, GRANITE), (6.0, 7.0, SPANDREL), (10.4, 11.4, SPANDREL), (14.9, 15.4, TERRACOTTA)):
        shelf(m, wall, a, b, z, high, -.25, paint)
    for i in range(4):
        s = 8.2+5.025*(i+.5)
        for k, (low, high) in enumerate(LEVELS[:3]):
            if (i+k*2) % 5 == 1:
                wall.panel(s-.82, low+.1, 1.4, high-low-.2, ROOMS[(i+k) % 3], .1-RECESS)
            if m.detail:
                for t in (-1.65, 0, 1.65):
                    wall.panel(s+t, low, .22, high-low, TRIM, .18-RECESS)
                wall.panel(s, high-1.05, 3.5, .14, TRIM, .19-RECESS)
    for i in (1, 2, 3):
        x, y = wall.xy(8.2+5.025*i, -.35)
        m.box(x, y, 0, 1.9, 2.0, 1.7, GRANITE, bottom=False)
        sides = 14 if m.detail else 7
        m.column(x, y, 1.7, .84, 12.7, "a8a59c", sides, .74, cap=False)
        m.column(x, y, 14.4, .78, .55, SHADE, sides, 1.0, cap=False)
        m.box(x, y, 14.95, 2, 2, .45, SHADE)
        if m.detail:
            m.column(x, y, 1.7, 1.0, .35, GRANITE, sides, .86)
    # Southern bay matches Cherry Street.
    for u, v in ((b, L-c-2), (L-c+2, L)):
        pier(m, wall, u, v, 1.7, 15.4, BANDED)
        pier(m, wall, u, v, 0, 1.7, GRANITE)
        if m.detail:
            for k in range(17):
                wall.panel((u+v)/2, 2.42+k*.78, v-u-.02, .1, JOINT, .018)
    bay(m, wall, L-c-2, L-c+2, 2, 2, LEVELS[:3])
    m.light(*wall.xy(c, 1.5), 3.6, 7, "ffcf91")


def mouldings(m):
    ledge(m, STREET, 15.4, 16.2, .28, TRIM, under=False)
    ledge(m, STREET, 19.35, 20.1, .62, TRIM)
    for path in CROWNS:
        ledge(m, path, BELT-.55, BELT, .5, TRIM)
        ledge(m, path, EAVE, EAVE+.95, .4, TERRACOTTA)
        ledge(m, path, EAVE+.95, EAVE+1.7, 1.35, TRIM)
    if not m.detail:
        return
    for wall in m.walls([(W, S), (E, S), (E, N), (W, N)]):
        if abs(wall.a[1]-N) < .1 and abs(wall.b[1]-N) < .1:
            continue
        n = round(wall.length/1.25)
        for i in range(n):
            wall.panel(wall.length*(i+.5)/n, 19.08, .62, .27, SHADE, .05)
    # Modillions under the crowning cornice.
    for path in CROWNS:
        for a, b in zip(path, path[1:]):
            wall = m.wall(a, b)
            if wall.length < 2:
                continue
            n = round(wall.length/1.2)
            for i in range(n):
                s = wall.length*(i+.5)/n
                wall.panel(s+.6, EAVE+.4, .55, .5, SHADE, .42)
                p, q = wall.xy(s-.25, .4), wall.xy(s-.25, 1.15)
                r, t = wall.xy(s+.25, 1.15), wall.xy(s+.25, .4)
                z, h = EAVE+.5, EAVE+.95
                for u, v in ((p, q), (q, r), (r, t)):
                    m.quad((*u, z), (*v, z), (*v, h), (*u, h), TRIM)


def plain(m, wall, cols, rows, w, h, face, z0=SILL+.35, paint=STUCCO):
    """Punched openings. At a distance, one dark strip and wall bands."""
    if not m.detail:
        low, high = min(rows), max(rows)
        for s in cols:
            wall.panel(s, z0+low*PITCH, w, (high-low)*PITCH+h, GLASS, .09)
        a, b = min(cols)-w/2-.05, max(cols)+w/2+.05
        for r in range(low, high):
            wall.panel((a+b)/2, z0+r*PITCH+h, b-a, PITCH-h, paint, .18)
    for i, s in enumerate(cols):
        for r in rows:
            on = occupied(i, r, face)
            if m.detail or on:
                wall.panel(s, z0+r*PITCH, w, h, ROOMS[(i+r) % 3] if on else GLASS, .06 if m.detail else .26)
            if m.detail and not on and (i+r) % 2:
                wall.panel(s, z0+r*PITCH+h*.5, w, .1, BLIND, .1)


def mass(m):
    inner = comb(1.0)
    outline = comb(0)
    # Courts and the rear wall sit on the true line, street fronts are recessed.
    def real(p):
        x, y = p
        x = W+RECESS if x == W else E-RECESS if x == E else x
        return x, S+RECESS if y == S else y
    body = [real(p) for p in outline]
    m.sides(body, 0, body, EAVE, STUCCO)
    for p, q in edges(outline):
        street = p[1] == q[1] == S or p[0] == q[0] in (W, E)
        m.quad((*p, EAVE), (*q, EAVE), (*q, COPING), (*p, COPING), TERRACOTTA if street else STUCCO)
    m.cap(outline, COPING, TRIM, [inner[::-1]])
    m.sides(inner[::-1], 54.6, inner[::-1], COPING, STUCCO)
    m.cap(inner, 54.6, ROOF)
    for a, b in COURTS:
        x, w = (a+b)/2, b-a
        m.box(x, (S+RECESS-11.3)/2, 0, w, -11.3-S-RECESS, 19.55, STUCCO, top=DECK, bottom=False)
        deck = 20.1 if a > 10 else 16.6
        m.quad((a, -11.3, deck), (b, -11.3, deck), (b, HEAD, deck), (a, HEAD, deck), DECK)
        if deck > 19.55:
            m.quad((a, -11.3, 19.5), (b, -11.3, 19.5), (b, -11.3, deck), (a, -11.3, deck), STUCCO)
        # Balustrade across the mouth of each court.
        m.box(x, S+.25, 20.1, w, .45, .22, TRIM, bottom=False)
        m.box(x, S+.25, 21.05, w, .5, .25, TRIM)
        n = 11 if m.detail else 3
        for i in range(n):
            wide = i in (0, n//2, n-1)
            m.box(a+.3+(w-.6)*i/(n-1), S+.25, 20.3, .5 if wide else .22, .3, .77, TRIM, top=False, bottom=False)


def courts(m):
    for k, (a, b) in enumerate(COURTS):
        for j, wall in enumerate((m.wall((a, S), (a, HEAD)), m.wall((b, HEAD), (b, S)))):
            # The glazed facing turns the corner by a short return.
            s = .8 if j == 0 else wall.length-.8
            wall.panel(s, 20, 1.6, EAVE-20, TERRACOTTA, .03)
            cols = [3.1, 6.4, 9.7, 13.0, 16.3, 19.6]
            plain(m, wall, cols if j == 0 else [wall.length-c for c in cols], range(10), 1.35, 2.1, k*2+j)
        end = m.wall((a, HEAD), (b, HEAD))
        plain(m, end, [end.length*.29, end.length*.71], range(10), 1.35, 2.1, k+7)


def rear(m):
    """Plain party wall facing Columbia Street. The painted sign stays blank."""
    wall = m.wall((E, N), (W, N))
    cols = [2.6, 4.9, 9.7, 14.7, 19.2, 21.7, 25.6, 28.0, 32.4, 34.8, 39.2, 41.6, 46.0, 48.5, 52.6, 57.5, 62.3, 66.4, 68.8]
    plain(m, wall, cols, range(1, 10), 1.15, 1.9, 3)
    centre = E-.65
    for i in range(8):
        s = centre-13.9+i*27.8/7
        wall.panel(s, 60.9, 1.1, 1.5, ROOMS[1] if i == 5 else GLASS, .06)
    for s in (9.5, 14.6, 53.8, 59.6):
        wall.panel(s, 58.7, 1.15, 1.6, GLASS, .06)
    wall.panel(centre, 55.35, 29.6, 2.9, TRIM, .1)
    wall.panel(centre, 55.6, 29.1, 2.4, SIGN, .18)


def railings(m):
    """Light guard rails above the avenue cornices, near the north end."""
    for x in (W+.4, E-.4):
        for z in (57.45, 57.95):
            m.wire((x, 6, z), (x, N-.3, z), .03, BRONZE)
        for i in range(6):
            y = 6+i*(N-6.3)/5
            m.wire((x, y, COPING), (x, y, 57.95), .035, BRONZE)


def penthouse(m):
    # The spine roof is almost level with the coping.
    m.box(0, 11.95, 54.6, 69.4, 12.0, 2.2, STUCCO, top=ROOF, bottom=False)
    m.box(-32.0, 13.9, 56.8, 5.4, 8.2, 1.1, STUCCO, top=DECK, bottom=False)
    for a, b, top in ((-29.3, -15.5, 62.45), (-15.5, 16.8, 64.25), (16.8, 30.0, 62.5)):
        x, w = (a+b)/2, b-a
        ring = rectangle(x, 14.825, w, 6.85)
        lip = rectangle(x, 14.825, w-.6, 6.25)
        m.sides(ring, 56.8, ring, top+.3, STUCCO)
        if m.detail:
            m.cap(ring, top+.3, TRIM, [lip[::-1]])
            m.sides(lip[::-1], top, lip[::-1], top+.3, STUCCO)
            m.cap(lip, top, ROOF)
        else:
            m.cap(ring, top+.3, ROOF)
        front = m.wall((a, 11.4), (b, 11.4))
        if m.detail:
            n = round(w/4.6)
            for i in range(n):
                front.panel(w*(i+.5)/n, 58.3, 1.2, 1.5, ROOMS[0] if i == 2 and w > 20 else GLASS, .05)


def equipment(m):
    # Cooling plant above the Second Avenue wing.
    m.box(-32.25, -5.9, 57.3, 2.9, 11.3, 3.6, PLANT)
    m.box(-32.25, -5.9, 56.6, 3.3, 12.2, .35, BRONZE)
    for y in (-11, -5.9, -.8):
        for x in (-33.4, -31.1):
            m.box(x, y, 54.6, .3, .3, 2, BRONZE, top=False, bottom=False)
    if m.detail:
        for y in (-9.6, -5.9, -2.2):
            m.column(-32.25, y, 60.9, 1.15, .06, FAN, 10)
        for side in (m.wall((-33.7, -.25), (-33.7, -11.55)), m.wall((-30.8, -11.55), (-30.8, -.25))):
            for k in range(4):
                side.panel(5.65, 57.7+.75*k, 10.8, .28, FAN, .05)
    # Paired condensers on the third wing and four along the spine.
    for x, y, z in ((9.4, -6.0, 54.6), (9.4, -.3, 54.6), (-15.2, 8.8, 56.8), (-9.0, 8.8, 56.8),
                    (6.1, 8.8, 56.8), (10.6, 8.8, 56.8)):
        m.box(x, y, z, 2.1, 2.1, 59-z, PLANT, bottom=False)
        if m.detail:
            m.column(x, y, 59, .86, .07, FAN, 10)
    # Long pipe rack and the ducts on the lower penthouse roofs.
    m.box(-1.5, 10.55, 57.55, 49, .55, .3, PLANT)
    m.box(-21.4, 13.6, 62.45, 6.4, 1.3, 1.65, PLANT, bottom=False)
    m.box(-24.2, 15.2, 62.45, 1.2, 3.9, 1.65, PLANT, bottom=False)
    m.box(23.0, 16.4, 62.5, 4.6, 1.3, 2.4, PLANT, bottom=False)
    m.box(28.8, 14.4, 62.5, 1.4, 1.4, 2.9, PLANT, bottom=False)
    if m.detail:
        m.box(-1.5, 9.95, 57.5, 49, .3, .22, PLANT)
        for i in range(9):
            m.box(-25+i*5.9, 10.3, 56.8, .2, 1.1, .75, BRONZE, top=False, bottom=False)
        for x, y in ((-8.9, -13.6), (-10.6, .7), (12.7, -8.6), (30.4, -8.3), (-24.8, -6.6)):
            m.box(x, y, 54.6, 1.1, 1.1, .7, TRIM, bottom=False)
        for x, y, z in ((31.4, 12.4, 56.8), (28.9, 9.0, 56.8), (-31.9, 8.4, 56.8)):
            m.box(x, y, z, 2.4, 1.0, 1.2, PLANT, bottom=False)


def build(m):
    mass(m)
    west, east = m.wall((W, N), (W, S)), m.wall((E, S), (E, N))
    shaft(m, west, 0)
    shaft(m, east, 1)
    for k, (a, b) in enumerate(WINGS):
        shaft(m, m.wall((a, S), (b, S)), k+2)
    second_avenue(m, west)
    pitch = east.length/6
    base(m, east, [(pitch*i+.95, pitch*(i+1)-.95) for i in range(6)], 4)
    bays = []
    for k, (a, b) in enumerate(WINGS):
        half = (b-a)/2
        bays += [(a-W+1.35, a-W+half-.8), (a-W+half+.8, b-W-1.35)]
        if k < 3:
            c, d = COURTS[k]
            bays.append((c-W+.85, d-W-.85))
    base(m, m.wall((W, S), (E, S)), bays, 6)
    mouldings(m)
    courts(m)
    rear(m)
    penthouse(m)
    equipment(m)
    if m.detail:
        railings(m)
    m.light(*east.xy(east.length/2, 1.5), 3.6, 6, "ffcf91")
