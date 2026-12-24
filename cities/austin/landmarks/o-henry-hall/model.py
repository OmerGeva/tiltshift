"""O. Henry Hall · Austin, Texas. The former federal courthouse and post office.

Local x follows West Sixth, y follows Colorado. Zero is the grade beside the
middle of the building. Sixth Street lies about 0.8 m lower.
"""
from math import cos, pi, sin
from art import ashlar, edges, glass, metal, standing_seam, window

PLACE = {'name': 'O. Henry Hall',
 'at': [-97.7438418, 30.2686457],
 'angle': -18.76,
 'group': 'building',
 'order': 72,
 'view': [1.6, -2, 7, 20.1, 44, 48],
 'detail': 60,
 'replace': [[0, 0.3, 3, 3]],
 'anchor': [3.25, 1.75, 23.4]}

W, E, S, N = -7.0, 10.5, -13.9, 17.2        # outer walls
BACK, LOW, HIGH = -4.0, -5.6, 9.1           # recessed wall and ends of the loggia
STONE = "eaddbd"
TRIM = "f3e9cf"
SHADE = "a89b7f"
BASE = ashlar("b9ad98")
FRAME = "4a5148"
DARK = glass("3b464a")
ROOM = window("5c5a4e")
CEILING = "93a7ad"
WHITE = "d8d6cf"


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def offset(ring, k):
    """Mitred offset of a counterclockwise ring with square corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        qx, qy = ring[(i+1) % len(ring)]
        sign = lambda v: (v > 0)-(v < 0)
        ax, ay, bx, by = sign(x-px), sign(y-py), sign(qx-x), sign(qy-y)
        out.append((x+k*(ay+by), y-k*(ax+bx)))
    return out


def band(m, ring, z, h, out, tint, inner=0, under=True):
    """A projecting course. Its hidden back face is left out."""
    a, b = offset(ring, out), offset(ring, inner)
    m.sides(a, z, a, z+h, tint)
    for (p, q), (u, v) in zip(edges(a), edges(b)):
        m.quad((*p, z+h), (*q, z+h), (*v, z+h), (*u, z+h), tint)
        if under:
            m.quad((*q, z), (*p, z), (*u, z), (*v, z), tint)


def parapet(m, ring, z, h, out, tint, thick=.32):
    band(m, ring, z, h, out, tint, out-thick, under=False)
    b = offset(ring, out-thick)
    for p, q in edges(b):
        m.quad((*q, z), (*p, z), (*p, z+h), (*q, z+h), tint)


def bow(width, spring, rise, n):
    """Points on a shallow three-centre curve, from left to right."""
    return [(-width/2*cos(pi*i/n), spring+rise*sin(pi*i/n)**.82) for i in range(n+1)]


def arcade(m, w, start, span, n, floor, sill, spring, rise, top, opening, depth, *, doors=()):
    """Open segmental arches with real piers and soffits."""
    bay, steps = span/n, 10 if m.detail else 4
    levels = (0, -depth) if m.detail else (0,)
    for i in range(n+1):
        a = start if i == 0 else start+i*bay-(bay-opening)/2
        b = start+span if i == n else start+i*bay+(bay-opening)/2
        w.box((a+b)/2, floor, b-a, depth, top-floor, STONE, -depth/2, top=False)
        if m.detail:
            w.box((a+b)/2, spring-.16, b-a+.16, depth+.2, .24, TRIM, -depth/2)
            w.box((a+b)/2, floor, b-a+.12, depth+.16, .34, TRIM, -depth/2)
    for i in range(n):
        s = start+(i+.5)*bay
        curve = bow(opening, spring, rise, steps)
        for (u, z), (v, y) in zip(curve, curve[1:]):
            for out in levels:
                m.quad(w.pt(s+u, z, out), w.pt(s+v, y, out), w.pt(s+v, top, out), w.pt(s+u, top, out), STONE)
            m.quad(w.pt(s+u, z), w.pt(s+u, z, -depth), w.pt(s+v, y, -depth), w.pt(s+v, y), TRIM)
        if m.detail:
            hood = bow(opening+.62, spring, rise+.33, steps)
            for (u, z), (v, y), (a, c), (b, d) in zip(curve, curve[1:], hood, hood[1:]):
                m.quad(w.pt(s+u, z, .06), w.pt(s+v, y, .06), w.pt(s+b, d, .06), w.pt(s+a, c, .06), TRIM)
        if i not in doors:
            w.box(s, floor, opening, depth*.62, sill-floor, STONE, -depth/2, top=TRIM)


def opening(m, w, s, z, wide, high, on=False, arched=True, mull=1, sill=True):
    """A deep-set sash. The same rooms stay lit at both detail levels."""
    pane = ROOM if on else DARK
    if not m.detail:
        if arched:
            w.arch(s, z, wide, high, pane, .08, 4)
        else:
            w.panel(s, z, wide, high, pane, .08)
        return
    draw = w.arch if arched else w.panel
    if arched:
        w.arch(s, z, wide+.5, high+.25, TRIM, .05, 8)
        w.arch(s, z, wide, high, FRAME, .1, 8)
        w.arch(s, z+.1, wide-.2, high-.2, pane, .15, 8)
    else:
        w.panel(s, z, wide, high, FRAME, .06)
        w.panel(s, z+.08, wide-.16, high-.16, pane, .11)
    for i in range(mull):
        w.panel(s+wide*((i+1)/(mull+1)-.5), z+.08, .08, high-.2, FRAME, .17)
    if arched:
        w.panel(s, z+high-wide/2-.05, wide-.24, .1, FRAME, .18)
    else:
        w.panel(s, z+high*.5, wide-.17, .07, FRAME, .13)
    if sill:
        w.box(s, z-.16, wide+.34, .3, .16, TRIM, .1)


def tripartite(m, w, s, z, wide, spring, rise, on):
    """The broad ground-floor windows in the Colorado Street pavilions."""
    steps = 10 if m.detail else 4
    layers = [(wide, 0, ROOM if on else DARK, .15)]
    if m.detail:
        layers = [(wide+.76, .38, TRIM, .05), (wide+.2, .1, FRAME, .1)]+layers
    for width, grow, tint, out in layers:
        points = [(-width/2, z), (width/2, z)]+bow(width, spring, rise+grow, steps)[::-1]
        for a, b in zip(points[1:], points[2:]):
            m.tri(w.pt(s+points[0][0], z, out), w.pt(s+a[0], a[1], out), w.pt(s+b[0], b[1], out), tint)
    if m.detail:
        for u in (-wide/6, wide/6):
            w.box(s+u, z, .19, .2, spring+rise*.85-z, FRAME, .2)
        w.panel(s, spring-.1, wide, .15, FRAME, .32)
        w.panel(s, z+(spring-z)*.48, wide, .08, FRAME, .22)
        w.box(s, z-.2, wide+.7, .36, .2, TRIM, .12)


def pierced(m, w, z, h, out, groups):
    """Grouped openings in the stone balustrades."""
    if not m.detail:
        return
    for i in range(groups):
        s = w.length*(i+.5)/groups
        for j in range(5):
            w.panel(s+(j-2)*.36, z, .19, h, SHADE, out)


def build(m):
    body = [(W, S), (E, S), (E, N), (W, N), (W, HIGH), (BACK, HIGH), (BACK, LOW), (W, LOW)]
    north, south = rect(W, E, HIGH, N), rect(W, E, S, LOW)
    centre = rect(BACK, E, LOW, HIGH)
    porch = rect(-5.2, 9.3, -17.3, S)

    m.sides(body, -2.2, body, 11.5, STONE)
    for ring in (north, south):
        m.sides(ring, 11.5, ring, 15.6, STONE)
    m.sides(centre, 11.5, centre, 18.3, STONE)

    # Rough limestone basement, then two continuous string courses.
    shell = rect(W, E, S, N)
    band(m, shell, -2.2, 2.75, .22, BASE, under=False)
    band(m, shell, .55, .3, .3, TRIM, under=False)
    for z, h, out in ((5.45, .34, .26), (11.02, .3, .32)):
        band(m, body, z, h, out, TRIM)

    walls = m.walls(body)
    # Colorado Street loggia, its floors, ceilings and open balustrades.
    front = m.wall((W+.14, HIGH), (W+.14, LOW))
    for z, h, top in ((-1.8, 2.65, "aaa295"), (5.42, .4, "bbb29f"), (11.05, .3, WHITE)):
        m.box((W+BACK)/2+.1, (LOW+HIGH)/2, z, BACK-W-.1, HIGH-LOW, h, CEILING if z > 0 else BASE, top=top)
    arcade(m, front, 0, front.length, 3, .85, 1.75, 3.95, .86, 5.45, 3.95, .72, doors=(1,))
    arcade(m, front, 0, front.length, 3, 5.79, 6.72, 9.2, .92, 11.05, 3.95, .72)
    for z, h, out in ((5.4, .4, .16), (10.98, .37, .4)):
        front.box(front.length/2, z, front.length, .5, h, TRIM, out-.25)
    front.box(front.length/2, 11.35, front.length, .3, .38, TRIM, .1)
    pierced(m, front, 11.41, .22, .27, 6)
    for i in range(3):
        s = (i+.5)*front.length/3
        if m.detail:
            for j in range(5):
                front.panel(s+(j-2)*.55, 6.05, .3, .42, SHADE, -.1)
        opening(m, walls[5], s, .9 if i == 1 else 1.8, 1.7, 3.55 if i == 1 else 2.6, i == 1, sill=False)
        opening(m, walls[5], s, 5.85, 1.6, 3.5, i == 0, sill=False)
    m.box(W-.35, 1.75, -.7, 1.2, 3.4, 1.25, "bab2a3")
    m.box(W-.8, 1.75, -.7, 1.0, 3.4, .95, "bab2a3")

    # Two-storey portico toward Sixth Street.
    cx, cy = 2.05, (S-17.3)/2
    for z, h, top in ((-2.4, 3.25, "aaa295"), (5.42, .4, "bbb29f"), (11.05, .3, WHITE)):
        m.box(cx, cy-.05, z, 14.3, 3.2, h, CEILING if z > 0 else BASE, top=top)
    sides = m.walls(porch)
    for k in (0, 1, 3):
        w, n = sides[k], 3 if k == 0 else 1
        # End walls stop behind the front piers, so no corner is drawn twice.
        start = .72 if k == 1 else 0
        span = w.length-(.72 if k else 0)
        bay = 3.75 if k == 0 else 1.65
        arcade(m, w, start, span, n, .85, 1.75, 3.95, .86 if k == 0 else .7, 5.45, bay, .72,
               doors=(1,) if k == 0 else ())
        arcade(m, w, start, span, n, 5.79, 6.72, 9.2, .92 if k == 0 else .7, 11.05, bay, .72)
        if m.detail:
            for i in range(n):
                s = start+(i+.5)*span/n
                for j in range(5 if k == 0 else 3):
                    w.panel(s+(j-(2 if k == 0 else 1))*.52, 6.05, .3, .42, SHADE, -.1)
        pierced(m, w, 11.41, .22, .4, 6 if k == 0 else 1)
    band(m, porch, .55, .3, .16, TRIM, under=False)
    band(m, porch, 5.4, .4, .16, TRIM, -.1)
    band(m, porch, 10.98, .37, .5, TRIM, -.1)
    parapet(m, porch, 11.35, .38, .35, TRIM)
    # The flight descends to the lower Sixth Street sidewalk.
    count = 9 if m.detail else 3
    for i in range(count):
        z = .85-(i+1)*1.65/(count+1)
        m.box(cx, -17.3-(i+.5)*2.7/count, -1.6, 3.5, 2.7/count, z+1.6, "a9a294", bottom=False)
    for x in (cx-2.03, cx+2.03):
        for y, d, z in ((-18.0, 1.4, 1.35), (-19.45, 1.5, .55)):
            m.box(x, y, -1.6, .55, d, z+1.6, STONE, top=TRIM, bottom=False)
    for i in range(3):
        s = cx-W+(i-1)*4.83
        opening(m, walls[0], s, .9 if i == 1 else 1.8, 1.7, 3.55 if i == 1 else 2.6, i != 0, sill=False)
        opening(m, walls[0], s, 5.85, 1.6, 3.5, i == 2, sill=False)

    # Colorado Street pavilions: one broad opening, two arches, five lights.
    for k in (3, 7):
        w, s = walls[k], walls[k].length/2
        tripartite(m, w, s, 1.75, 3.5, 4.0, .72, k == 7)
        for j in (-1, 1):
            opening(m, w, s+j*1.16, 6.85, 1.6, 3.15, k == 3 and j == 1)
            w.panel(s+j*1.1, -.35, .8, .72, DARK, .27)
        for j in range(5):
            opening(m, w, s+(j-2)*1.06, 12.35, .74, 1.55, (k, j) in ((3, 3), (7, 0), (7, 1)), False, 0, False)
        if m.detail:
            w.box(s, 12.17, 5.5, .28, .18, TRIM, .1)
            w.box(s, 13.94, 5.5, .22, .16, TRIM, .1)

    # Quieter alley and rear elevations, with a regular estimated rhythm.
    for k, stations in ((1, (2.3, 6.0, 10.2, 13.85, 17.5, 21.15, 25.1, 28.8)), (2, (3.0, 8.75, 14.5))):
        for i, s in enumerate(stations):
            opening(m, walls[k], s, 1.8, 1.4, 2.8, (i*3+k) % 8 == 2)
            opening(m, walls[k], s, 6.85, 1.4, 3.05, (i*5+k) % 7 == 3)
            if k == 2 or i in (0, 1, 6, 7):
                for j in (-1, 1):
                    opening(m, walls[k], s+j*.5, 12.35, .74, 1.55, i == 1 and j == 1, False, 0, False)
    for i in range(3):
        for j in (-1, 1):
            opening(m, walls[0], cx-W+(i-1)*4.83+j*.5, 12.5, .74, 1.4, i == 2, False, 0, False)

    # The former courtroom rises above the pavilions on both long sides.
    high = m.walls(centre)
    for k in (1, 3):
        w = high[k]
        for i in range(5):
            s = w.length/2+(i-2)*2.52
            opening(m, w, s, 12.0, 1.55, 3.75, i == (3 if k == 3 else 1))
            if m.detail:
                w.arch(s, 15.05, 0.5, .5, TRIM, .045, 3)
                w.box(s+1.26, 11.6, .5, .2, 2.95, TRIM, .06)
                w.box(s+1.26, 14.5, .68, .3, .22, TRIM, .08)
        if m.detail:
            w.box(w.length/2-6.3, 11.6, .5, .2, 2.95, TRIM, .06)

    # Pavilion entablatures and shallow white roofs behind stone parapets.
    for ring, outer in ((north, N), (south, S)):
        band(m, ring, 14.25, .2, .14, TRIM)
        band(m, ring, 14.72, .4, .82, TRIM)
        parapet(m, ring, 15.12, .73, .5, STONE)
        for k, w in enumerate(m.walls(ring)):
            if (outer == N and k == 0) or (outer == S and k == 2):
                continue
            pierced(m, w, 15.3, .32, .53, 3 if k % 2 else 6)
            if m.detail:
                n = round(w.length/.42)
                for j in range(n):
                    w.panel((j+.5)*w.length/n, 14.5, .2, .2, SHADE, .07)
        inner = HIGH if outer == N else LOW
        apex = ((W+E)/2, inner, 16.45)
        a, b, c, d = [(*p, 15.5) for p in offset(ring, .2)]
        if outer == N:
            faces = ((b, c), (c, d), (d, a))
        else:
            faces = ((d, a), (a, b), (b, c))
        for p, q in faces:
            m.tri(p, q, apex, WHITE)

    # Main frieze, brackets, deep cornice, gutter and metal pyramid roof.
    band(m, centre, 16.05, .22, .2, TRIM)
    band(m, centre, 17.72, .52, 1.08, TRIM)
    parapet(m, centre, 18.24, .81, .82, STONE)
    band(m, centre, 18.25, .05, .52, "aaa79d", -.1, under=False)
    for k, w in enumerate(high):
        pierced(m, w, 18.46, .34, .85, 5)
        if m.detail:
            n = 19
            for j in range(n):
                s = (j+.5)*w.length/n
                w.box(s, 17.3, .24, .74, .42, TRIM, .37)
                if j % 2 == 0:
                    w.arch(s, 16.52, .52, .52, SHADE, .05, 5)
    m.sides(centre, 18.3, centre, 18.72, "898b88")
    peak = (3.25, 1.75, 22.85)
    for (a, b) in edges(centre):
        m.tri((*a, 18.72), (*b, 18.72), peak, standing_seam("696d6e"))
    if m.detail:
        for p in centre:
            m.beam((*p, 18.75), peak, .09, metal("7e8383"), 4)
    # Service hatch on the south slope and small vents seen from above.
    m.box(7.0, -4.35, 18.9, 1.5, 1.6, 2.55, metal("5c6060"), top="414647")
    if m.detail:
        for x, y in ((-1.2, 14.4), (1.4, 13.8), (6.4, 15.2), (-2.6, -10.2), (2.4, -7.9), (4.9, -9.8)):
            m.box(x, y, 15.55, .5, .5, 1.05, "aaa9a4", bottom=False)

    # Restrained lanterns inside the open galleries.
    for i in range(3):
        y = HIGH-(i+.5)*(HIGH-LOW)/3
        m.light(-4.55, y, 4.2, 3.6, "ffc98b", m.detail)
        m.light(cx+(i-1)*4.83, -14.45, 4.2, 3.6, "ffc98b", m.detail)
