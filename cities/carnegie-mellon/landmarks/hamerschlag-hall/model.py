"""Hamerschlag Hall, Carnegie Mellon University. Original geometry.

Local +X runs from the tower down the entrance wing (east by south), +Y along
the north wing. Heights are written as USGS elevation minus 264.57 m, then
settle() moves them onto the pack's 32 m terrain, which is 269.55 m here.
Plan extents and roof levels are lidar measurements. Bays, openings and trim
are interpretations of reference photos, judged by eye.
"""
from math import cos, sin, pi, tau, radians
from art import (ashlar, brick, glass, metal, pavers, rectangle, shingle,
                 standing_seam, warm, window, circle)

PLACE = dict(name="Hamerschlag Hall", at=[-79.946933405, 40.442405456],
             angle=-15.45, group="attraction", view=[16, 0, 19, 18.35, 62, -50],
             detail=52, replace=[])

BRICK = brick("d9caa4")
SHADE = brick("c9b98f")
STONE = ashlar("cbbd9b")
TRIM = "efe6cf"
COPPER = metal("5c9383")
ROOF = standing_seam("a9aea8")
FLAT = "b9b6ab"
TILE = shingle("cf7c4c")
DARK = "35463f"
PANE = glass("35494c")
ROOM = window("50604f")

LAWN = "93b56c"
SETTLE = 269.55-264.57
TERRACE = 22.9            # 287.5 m
PORCH = 24.8              # 289.4 m
WING_EAVE, WING_RIDGE, LINK = 30.05, 33.65, 31.88
HALL_EAVE, HALL_RIDGE, HALL_FLAT = 34.55, 38.95, 36.05
DECK, PARAPET = 38.35, 39.35


def octagon(half, cut):
    """A square with its corners cut off, counterclockwise from the east face."""
    h, c = half, cut
    return [(h, -c), (h, c), (c, h), (-c, h), (-h, c), (-h, -c), (-c, -h), (c, -h)]


def arch_points(s, z, r, n):
    return [(s+r*cos(pi*i/n), z+r*sin(pi*i/n)) for i in range(n+1)]


def opening(m, w, s, z, width, h, on, arched=True, bars=3):
    """Trim, one pane and slim glazing bars. The pane keeps its light in both levels."""
    pane = ROOM if on else PANE
    n = 8 if m.detail else 4
    if arched:
        if m.detail:
            w.arch(s, z-.12, width+.5, h+.37, TRIM, .05, n)
        w.arch(s, z, width, h, pane, .1, n)
    else:
        if m.detail:
            w.panel(s, z-.12, width+.3, h+.27, TRIM, .05)
        w.panel(s, z, width, h, pane, .1)
    if m.detail and bars:
        top = h-width/2 if arched else h
        for i in range(1, bars):
            w.panel(s-width/2+width*i/bars, z, .09, top+(width*.3 if arched else 0), DARK, .14)
        for q in ((.36, .74, 1) if arched else (.5,)):
            w.panel(s, z+top*q-.05, width, .1, DARK, .14)


def ring_arch(m, w, s, z0, spring, r, thick, tint, out, n):
    """A raised archivolt with straight jambs."""
    a, b = arch_points(s, spring, r, n), arch_points(s, spring, r+thick, n)
    for i in range(n):
        m.quad(w.pt(*a[i], out), w.pt(*b[i], out), w.pt(*b[i+1], out), w.pt(*a[i+1], out), tint)
    for side in (-1, 1):
        w.panel(s+side*(r+thick/2), z0, thick, spring-z0, tint, out)


def wing(m, side):
    """North (+1) or south (-1) wing. Mirrored in Y, so faces swap order."""
    end = 36.95 if side > 0 else 37.05

    def quad(*p, tint):
        p = [(x, side*y, z) for x, y, z in p]
        if side < 0:
            p = p[::-1]
        for i in range(1, len(p)-1):
            m.tri(p[0], p[i], p[i+1], tint)

    west, east = -8.2, 7.7
    near, far = 8.6, end-.7
    lo, hi = sorted((side*near, side*far))
    ring = [(west, lo), (east, lo), (east, hi), (west, hi)]
    m.prism(ring, 0, 9.4, STONE, cap=False)
    m.prism(ring, 9.4, 29.35, BRICK, cap=False)
    # Water table and the frieze under the eave.
    grow = [(west-.14, lo-.14), (east+.14, lo-.14), (east+.14, hi+.14), (west-.14, hi+.14)]
    m.prism(grow, 22.4, 22.95, TRIM)
    m.prism(grow, 28.75, 29.4, TRIM, cap=False)

    # Copper eave, then hipped roof with the flat piece beside the tower.
    x0, x1, mid = -8.9, 8.4, -.25
    y0 = 9.3
    lo, hi = sorted((side*y0, side*end))
    m.prism([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], 29.4, WING_EAVE, COPPER, cap=False, bottom=True)
    f, r0, r1 = 4.25, 20.6, end-8.3
    a, b = (x1, y0, WING_EAVE), (x1, end, WING_EAVE)
    c, d = (x0, end, WING_EAVE), (x0, y0, WING_EAVE)
    p, q = (mid, r0, WING_RIDGE), (mid, r1, WING_RIDGE)
    fe0, fe1 = (mid+f, y0, LINK), (mid+f, 16.5, LINK)
    fw0, fw1 = (mid-f, y0, LINK), (mid-f, 16.5, LINK)
    quad(b, q, p, fe1, fe0, a, tint=ROOF)
    quad(d, fw0, fw1, p, q, c, tint=ROOF)
    quad(c, q, b, tint=ROOF)
    quad(fe1, p, fw1, tint=ROOF)
    quad(fe0, fe1, fw1, fw0, tint=FLAT)
    if m.detail:
        m.beam((mid, side*r0, WING_RIDGE), (mid, side*r1, WING_RIDGE), .1, COPPER, 4)
        for x in (x0, x1):
            m.beam((x+(.06 if x < 0 else -.06), side*end, WING_EAVE),
                   (mid, side*r1, WING_RIDGE), .09, COPPER, 4)

    # Five bays, then one in the link. The same rooms are lit at both scales.
    bays = [12.7]+[17.2+3.95*i for i in range(5)]
    bays[-1] = min(bays[-1], end-3.2)
    for face, x in enumerate((west, east)):
        flip = (face == 0) == (side > 0)
        a, b = (x, side*near), (x, side*far)
        w = m.wall(b, a) if flip else m.wall(a, b)
        at = (lambda y: far-y) if flip else (lambda y: y-near)
        for i, y in enumerate(bays):
            on = (i*5+face*3+(side > 0)*2) % 7 == 1
            opening(m, w, at(y), 23.7, 2.15, 4.65, on)
            if face == 0 or side < 0:       # working floors above the yards
                for k, z in enumerate((11.2, 17.0)):
                    if face and (y < 19 or k == 0):
                        continue             # terrace, and the higher east yard
                    opening(m, w, at(y), z, 2.2, 2.7, (i*3+k*4+face+side) % 9 == 2, False)
        if m.detail:
            for y in [14.95]+[y+1.97 for y in bays[1:-1]]:
                w.box(at(y), 22.95, .62, .18, 5.8, BRICK, .09, TRIM)
            for y in (14.95, 27.07):
                w.box(at(y), 9.6, .12, .14, 19.8, DARK, .25)
    ends = m.wall((east, far), (west, far)) if side > 0 else m.wall((west, -far), (east, -far))
    for i in range(3):
        s = ends.length/2+(i-1)*4.15
        opening(m, ends, s, 23.7, 2.15, 4.65, i == (0 if side > 0 else 2))
        if side < 0:
            opening(m, ends, s, 17.0, 2.2, 2.7, i == 1, False)

    # Small roof plant seen in the photographs and the survey.
    if side < 0:
        m.box(-.8, -27.6, 33.1, 1.5, 4.7, 1.4, metal("8f958f"))
        if m.detail:
            m.box(-1.9, -19.6, 32.5, 1.1, 1.1, 1.3, metal("a2654d"))
    elif m.detail:
        for y in (21.6, 24.6, 27.6):
            m.column(-1.3, y, 32.8, .28, 1.9, metal("d4d7d3"), 8)


def hall(m):
    """Entrance wing. A temple front with a deep tiled porch."""
    S, N, E = -9.65, 9.75, 52.3
    mid, R, spring = .05, 3.6, 29.05
    n = 16 if m.detail else 8
    for w in (m.wall((9, S), (E, S)), m.wall((E, N), (9, N))):
        w.panel(w.length/2, TERRACE, w.length, 34-TERRACE, BRICK, 0)
        w.box(w.length/2, TERRACE, w.length, .3, .75, STONE, .1)
        w.box(w.length/2, 32.6, w.length, .24, 1.45, TRIM, .1)
        south = w.a[1] < 0
        for i in range(8):
            t = 5.4+4.65*i
            s = t if south else w.length-t
            opening(m, w, s, 25.2, 2.4, 6.3, i in ((1, 6) if south else (3,)))
            if m.detail:
                e = s+(2.32 if south else -2.32)
                w.box(e, TERRACE+.75, .8, .22, 8.95, BRICK, .11, TRIM)

    # Front wall around the arch.
    f = m.wall((E, S), (E, N))
    c = mid-S
    zr = lambda s: HALL_EAVE-.35+(HALL_RIDGE-HALL_EAVE)*(1-abs(s-c)/10.45)
    for a, b in ((0, c-R), (c+R, f.length)):
        m.quad(f.pt(a, TERRACE), f.pt(b, TERRACE), f.pt(b, zr(b)), f.pt(a, zr(a)), BRICK)
    arc = arch_points(c, spring, R, n)
    for (s0, z0), (s1, z1) in zip(arc, arc[1:]):
        m.quad(f.pt(s1, z1), f.pt(s0, z0), f.pt(s0, zr(s0)), f.pt(s1, zr(s1)), BRICK)
    ring_arch(m, f, c, TERRACE, spring, R, .95, TRIM, .1, n)
    # Paired corner pilasters carry the broken pediment.
    for side in (-1, 1):
        for d in (5.75, 8.35):
            f.box(c+side*d, TERRACE, 1.95, .42, 10.4, BRICK, .21)
            if m.detail:
                f.box(c+side*d, 32.5, 2.2, .6, .5, TRIM, .25)
                f.box(c+side*d, TERRACE, 2.2, .6, .6, TRIM, .25)
        f.box(c+side*7.35, 33.0, 5.5, .75, .85, TRIM, .3)
        f.box(c+side*7.55, 33.85, 5.9, 1.3, .7, COPPER, .35)
    if m.detail:
        for i in range(-2, 3):
            z = (33.95, 33.35, 32.9)[abs(i)]
            f.panel(c+i*1.45, z, 1.0, (2.5, 1.95, 1.45)[abs(i)], SHADE, .06)

    # Porch. Barrel vault, half dome and curved tiled wall.
    back = 48.6
    dome = 5 if m.detail else 3
    for (s0, z0), (s1, z1) in zip(arc, arc[1:]):
        y0, y1 = S+s0, S+s1
        m.quad((E, y1, z1), (back, y1, z1), (back, y0, z0), (E, y0, z0), TILE)
    for y, turn in ((mid-R, 1), (mid+R, -1)):
        p = [(E, y, TERRACE), (back, y, TERRACE), (back, y, spring), (E, y, spring)]
        m.quad(*(p[::-1] if turn > 0 else p), BRICK)
    k = 12 if m.detail else 8

    def shell(i, j):
        a, t = pi/2+pi*i/k, pi/2*j/dome
        return (back+R*cos(a)*cos(t), mid+R*sin(a)*cos(t), spring+R*sin(t))
    for i in range(k):
        for j in range(dome):
            m.quad(shell(i+1, j), shell(i, j), shell(i, j+1), shell(i+1, j+1), TILE)
        a, b = shell(i, 0), shell(i+1, 0)
        m.quad((*b[:2], PORCH), (*a[:2], PORCH), a, b, TILE if i % 4 in (1, 2) else BRICK)
    if m.detail:
        for i in range(0, k+1, 3):
            m.rail([shell(i, j) for j in range(dome+1)], .11, TRIM, 4)
        m.rail([(x*1.0, y, spring) for x, y, _ in (shell(i, 0) for i in range(k+1))], .16, TRIM, 4)
    m.cap([(49, mid-R), (49, mid+R)]+[shell(i, 0)[:2] for i in range(k+1)], PORCH, pavers("cfc6b2"))
    # Entrance and the fan window above it.
    m.box(45.85, mid, PORCH, 1.1, 3.3, 4.5, TRIM)
    d = m.wall((46.4, mid-1.65), (46.4, mid+1.65))
    d.panel(1.65, PORCH, 1.9, 3.5, warm("6b5a40"), .04)
    d.arch(1.65, PORCH+4.5, 2.5, 1.6, ROOM, -.1, 8 if m.detail else 4)
    if m.detail:
        d.panel(1.65, PORCH, .1, 3.5, DARK, .08)
        d.panel(1.65, PORCH+2.6, 1.9, .1, DARK, .08)
    steps = 12 if m.detail else 3
    for i in range(steps):
        x1 = 53-4*i/steps
        m.box((49+x1)/2, mid, TERRACE, x1-49, 2*R-.02, 1.9*(i+1)/steps, "d8cfba", bottom=False)

    # Roof planes at the measured ridge and eaves. Hipped only at the tower.
    y0, y1, x0, x1 = -10.42, 10.52, 9.3, 53.0
    g = 6.95
    for y, wall in ((y0, S), (y1, N)):
        m.box((x0+E)/2, (y+wall)/2, 34.0, E-x0, abs(y-wall), HALL_EAVE-34.0, COPPER)
    e0, e1 = HALL_EAVE, HALL_RIDGE
    hip = 20.4
    south = [(x1, y0, e0), (x1, mid, e1), (hip, mid, e1), (13.5, mid-g, HALL_FLAT),
             (x0, mid-g, HALL_FLAT), (x0, y0, e0)]
    north = [(x0, y1, e0), (x0, mid+g, HALL_FLAT), (13.5, mid+g, HALL_FLAT),
             (hip, mid, e1), (x1, mid, e1), (x1, y1, e0)]
    for face in (south, north):
        for i in range(1, 5):
            m.tri(face[0], face[i], face[i+1], ROOF)
    m.tri((13.5, mid+g, HALL_FLAT), (13.5, mid-g, HALL_FLAT), (hip, mid, e1), ROOF)
    m.quad((x0, mid-g, HALL_FLAT), (13.5, mid-g, HALL_FLAT),
           (13.5, mid+g, HALL_FLAT), (x0, mid+g, HALL_FLAT), FLAT)
    # Raking cornices.
    for y, turn in ((y0, 1), (y1, -1)):
        for z, h, out, tint in ((-.5, .62, 53.05, COPPER), (-1.05, .55, 52.75, TRIM)):
            a = [(y, e0+z), (mid, e1+z), (mid, e1+z+h), (y, e0+z+h)]
            if turn < 0:
                a = [a[1], a[0], a[3], a[2]]
            m.quad(*[(out, *p) for p in a], tint)
            m.quad((E, *a[0]), (E, *a[1]), (out, *a[1]), (out, *a[0]), tint)
            m.quad((out, *a[3]), (out, *a[2]), (E, *a[2]), (E, *a[3]), tint)
            if tint is COPPER:       # the lip stands just above the roof
                m.quad((E, *a[1]), (E, *a[0]), (E, *a[3]), (E, *a[2]), tint)
    if m.detail:
        m.beam((hip, mid, e1), (x1, mid, e1), .11, COPPER, 4)
        m.light(49.5, mid, 29.5, 7, "ffc98a")


def tower(m):
    body, mid = octagon(9.35, 6.45), octagon(9.6, 6.55)
    m.prism(mid, 0, 9.4, STONE)
    m.prism(body, 9.4, 37.2, BRICK, cap=False)
    m.prism(mid, 22.4, 22.95, TRIM)
    m.prism(mid, 34.35, 34.85, TRIM)
    # Projecting cornice and solid balustrade around the measured terrace.
    m.prism(octagon(9.7, 6.5), 36.6, 37.2, TRIM, cap=False, bottom=True)
    m.prism(octagon(10.15, 6.65), 37.2, 37.75, TRIM, bottom=True)
    outer, inner = octagon(10.0, 6.6), octagon(9.6, 6.4)
    m.prism(outer, 37.75, PARAPET, BRICK, cap=False)
    m.cap(outer, PARAPET, TRIM, [inner])
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, SHADE)
    m.cap(inner, DECK, FLAT)
    faces = m.walls(body)
    for i, w in enumerate(faces):
        c = w.length/2
        if m.detail:                       # brackets and plain frieze panels
            count = 12 if i % 2 == 0 else 5
            for j in range(count):
                w.box(w.length*(j+.5)/count, 36.05, .34, .5, .6, TRIM, .25)
            for j in range(4 if i % 2 == 0 else 2):
                k = 4 if i % 2 == 0 else 2
                if i == 4 and j in (1, 2):
                    continue
                w.panel(w.length*(j+.5)/k, 35.05, w.length/k-.7, .85, SHADE, .05)
        if i == 4:                         # great arch toward Junction Hollow
            sp = 30.2
            w.arch(c, 23.0, 4.5, sp+2.25-23.0, SHADE, .05, 14 if m.detail else 6)
            ring_arch(m, w, c, 23.0, sp, 2.25, .5, TRIM, .14, 14 if m.detail else 6)
            for j in range(3):
                s = c+(j-1)*1.4
                opening(m, w, s, 23.3, 1.1, 2.4, j == 1, False, 2)
                opening(m, w, s, 26.1, 1.1, 2.0, j == 0, False, 2)
                opening(m, w, s, 28.7, 1.1, 2.7, j == 2, True, 2)
            for s in (c-4.6, c+4.6):
                opening(m, w, s, 23.2, .9, 5.2, s < c, False, 2)
                opening(m, w, s, 30.0, .9, 2.3, s > c, False, 2)
                if m.detail:
                    for e in (-1.1, 1.1):
                        w.box(s+e, 22.95, .7, .2, 11.4, BRICK, .1)
            # A blank roundel stands in for the relief.
            for r, out, tint in ((1.35, .3, TRIM), (.85, .36, SHADE)):
                k = 20 if m.detail else 8
                p = [w.pt(c+r*cos(tau*j/k), 34.7+r*sin(tau*j/k), out) for j in range(k)]
                for j in range(1, k-1):
                    m.tri(p[0], p[j], p[j+1], tint)
        elif i in (2, 6):                  # high windows above the wing roofs
            for j in range(4):
                opening(m, w, c+(j-1.5)*2.6, 32.45, .95, 1.5, j == (1 if i == 2 else 2), False, 2)
        elif i % 2:
            west = i in (3, 5)
            for s in (c-1.05, c+1.05):
                opening(m, w, s, 30.4, .9, 2.4, i == 5 and s > c, False, 2)
                if west:
                    opening(m, w, s, 23.2, .9, 5.2, i == 3 and s < c, False, 2)
            if west and m.detail:
                for s in (.25, c, w.length-.25):
                    w.box(s, 22.95, .45, .2, 11.4, BRICK, .1)

    # Second octagon, measured top 306.2 to 306.7 m.
    tier = octagon(6.95, 4.0)
    m.prism(tier, DECK, 41.1, BRICK, cap=False)
    m.prism(octagon(7.35, 4.2), 41.1, 41.65, TRIM, bottom=True)
    m.prism(octagon(6.85, 3.95), 41.65, 42.05, TRIM)
    for i, w in enumerate(m.walls(tier)):
        if i % 2 == 0 and i:
            opening(m, w, w.length/2, 39.1, 1.3, 1.4, i == 4, False, 2)
        if m.detail:
            for s in (.35, w.length-.35):
                w.box(s, DECK, .55, .2, 2.7, TRIM, .1)
    drum(m)


def drum(m):
    """The chimney's open arcade, with the old flue and helical stair inside."""
    n = 28 if not m.detail else 48
    m.lathe(0, 0, [(5.75, 42.05), (5.6, 42.7), (5.2, 42.75), (5.05, 43.45), (4.6, 43.55), (4.6, 43.95)], TRIM, n)
    ro, ri, z0, spring, top = 4.5, 3.85, 43.95, 49.6, 51.4
    bays, half = 12, radians(9.3)
    rise = 4.5*half
    k = 8 if m.detail else 4
    at = lambda r, a, z: (r*cos(a), r*sin(a), z)
    for b in range(bays):
        c = tau*b/bays
        curve = [(c-half*cos(pi*i/k), spring+rise*sin(pi*i/k)) for i in range(k+1)]
        a, e = c+half, c+tau/bays-half
        m.quad(at(ro, a, z0), at(ro, e, z0), at(ro, e, top), at(ro, a, top), BRICK)
        m.quad(at(ri, e, z0), at(ri, a, z0), at(ri, a, top), at(ri, e, top), SHADE)
        # Jambs, then the arch and its soffit.
        m.quad(at(ro, e, z0), at(ri, e, z0), at(ri, e, spring), at(ro, e, spring), SHADE)
        m.quad(at(ri, a, z0), at(ro, a, z0), at(ro, a, spring), at(ri, a, spring), SHADE)
        for (p, zp), (q, zq) in zip(curve, curve[1:]):
            m.quad(at(ro, p, zp), at(ro, q, zq), at(ro, q, top), at(ro, p, top), BRICK)
            m.quad(at(ri, q, zq), at(ri, p, zp), at(ri, p, top), at(ri, q, top), SHADE)
            m.quad(at(ri, p, zp), at(ri, q, zq), at(ro, q, zq), at(ro, p, zp), SHADE)
        if m.detail:
            v = c+pi/bays
            m.box(ro*cos(v), ro*sin(v), z0, .3, .8, 5.7, BRICK, v)
            m.box(ro*cos(v), ro*sin(v), z0+5.7, .42, 1.0, .3, TRIM, v)
    m.cap(circle(0, 0, 4.6, 24), z0, FLAT)
    m.column(0, 0, z0, 2.1, top-z0, brick("b59f76"), 16, cap=False)
    if m.detail:
        turn = 30
        for i in range(turn):
            a, b = tau*1.4*i/turn, tau*1.4*(i+1)/turn
            za, zb = z0+.4+6.6*i/turn, z0+.4+6.6*(i+1)/turn
            p, q, r, s = at(2.1, a, za), at(3.1, a, za), at(3.1, b, zb), at(2.1, b, zb)
            m.quad(p, q, r, s, "9a8a6b")
            m.quad(s, r, q, p, "9a8a6b")
            m.quad(q, (*q[:2], za+.35), (*r[:2], zb+.35), r, "9a8a6b")
            m.quad(r, (*r[:2], zb+.35), (*q[:2], za+.35), q, "9a8a6b")
    # Frieze, measured gallery at 318.0 m, railing and capped flue at 320.9 m.
    m.lathe(0, 0, [(4.62, top), (4.62, 52.35), (4.8, 52.4), (4.8, 52.75), (5.1, 53.0), (5.1, 53.43)], TRIM, n)
    m.cap(circle(0, 0, 5.1, n), 53.43, FLAT)
    if m.detail:
        for i in range(36):
            a = tau*i/36
            m.box(4.72*cos(a), 4.72*sin(a), 51.65, .1, .42, .5, SHADE, a)
        for z in (53.95, 54.45):
            m.edge(circle(0, 0, 4.9, 24), z, .045, DARK, 4)
        for x, y in circle(0, 0, 4.9, 24):
            m.beam((x, y, 53.43), (x, y, 54.45), .045, DARK, 4)
    m.lathe(0, 0, [(2.35, 53.43), (2.35, 55.3), (2.6, 55.45), (2.6, 55.95), (2.1, 56.35)], TRIM, 24 if m.detail else 12)
    m.cap(circle(0, 0, 2.1, 24 if m.detail else 12), 56.35, FLAT)


def terrace(m):
    """Raised lawn on both sides of the entrance wing, at the measured level."""
    w, e, s, n = 7.7, 62.0, -18.7, 19.0
    ring = [(w, s), (e, s), (e, n), (w, n)]
    m.prism(ring, 0, TERRACE-.03, STONE, cap=LAWN)
    path = pavers("d2c8b2")
    m.box(57.2, 0, TERRACE-.03, 9.6, 8.6, .07, path, bottom=False)
    m.box(32.9, 11.0, TERRACE-.03, 39, 2.2, .06, path, bottom=False)
    m.box(32.9, -10.9, TERRACE-.03, 39, 2.2, .06, path, bottom=False)
    for a, b in (((w, s), (e, s)), ((e, s), (e, -4.6)), ((e, 4.6), (e, n)), ((e, n), (w, n))):
        g = m.wall(a, b)
        g.box(g.length/2, TERRACE-.03, g.length, .4, .72, BRICK, -.2)
        g.box(g.length/2, TERRACE+.69, g.length+.1, .56, .18, TRIM, -.2)
    # Lower flight. Survey falls from 287.4 to 286.3 m between x=62 and 66.
    steps = 8 if m.detail else 2
    for i in range(steps):
        x = 66-4*i/steps
        m.box((62+x)/2, 0, 20.6, x-62, 8.4, 1.05+1.22*(i+1)/steps, "d8cfba", bottom=False)
    for y in (-4.6, 4.6):
        m.box(64.1, y, 20.6, 4.4, .7, 2.3, BRICK, bottom=False)
        m.box(64.1, y, 22.9, 4.6, .9, .2, TRIM)


def approach(m):
    """Mall walk at 286.2 m, carried on a low bank until the coarse terrain meets it."""
    z, end = 286.2-264.57, 92
    path = pavers("d2c8b2")
    m.box((65.8+end)/2, 0, z-4, end-65.8, 5.2, 4, STONE, top=path, bottom=False)


def settle(m):
    """Vertices at zero keep following the terrain under the foundation."""
    down = lambda p: p if abs(p[2]) < .01 else (p[0], p[1], p[2]-SETTLE)
    m.faces = [(down(a), down(b), down(c), paint) for a, b, c, paint in m.faces]
    m.lights = [(x, y, z-SETTLE, *rest) for x, y, z, *rest in m.lights]


def build(m):
    terrace(m)
    approach(m)
    tower(m)
    hall(m)
    wing(m, 1)
    wing(m, -1)
    settle(m)
