"""Memorial Tower · Louisiana State University, Baton Rouge.

Local +X is the parade-ground front, +Y the north wing. Z is above the
terrace around the building. The plan is symmetrical about both axes.
"""
from math import cos, pi, sin

from art import circle, glass, lit, lit_stone, metal, rectangle, warm, washed

PLACE = dict(name="Memorial Tower", at=[-91.17891173, 30.41447592], angle=2.4,
             group="attraction", view=[0, 0, 23.5, 19.0, 60, -58], detail=52,
             anchor=[0, 0, 53.5], replace=[])

STUCCO = "d8c39a"      # exposed-aggregate finish of the base
TOWER = "e5d7b6"       # paler corner piers above the roof
TRIM = lit_stone("e9dcbb")
SHADE = "ad976f"
MAUVE = "bf9f91"
CLAY = "cf9f7a"
ROOF = "bfc0ba"
STEP = "cdbb99"
VOID = "4c4236"
FRAME = "39352f"
PANE = glass("40494a")
ROOM = warm("6d6047")
BRONZE = metal("5d4a38")

BX, BY = 16.6, 17.1    # central block
PORCH, DEEP = 10.0, 3.0  # width and depth of each recessed portico
FLOOR = .6
SHAFT0, SHAFT1 = 14.1, 36.0


def half(z):
    """Half width of the shaft, which narrows slightly as it rises."""
    return 3.05-.14*(z-SHAFT0)/(SHAFT1-SHAFT0)


def arc(s, w, top, n):
    return [(s-w/2*cos(pi*i/n), top-w/2+w/2*sin(pi*i/n)) for i in range(n+1)]


def pierced(m, ring, z0, z1, thick, openings, paint, inner, n):
    """Wall ring with real round-headed openings, reveals and inner faces.

    openings(k) lists centre offset, width, sill and crown for wall k.
    """
    for k, w in enumerate(m.walls(ring)):
        c = w.length/2
        holes = [(c+s, a, b, t) for s, a, b, t in openings(k)]
        for out, tint in ((0, paint), (-thick, inner)):
            def quad(*p):
                p = [w.pt(s, z, out) for s, z in p]
                m.quad(*(p if out == 0 else p[::-1]), tint)
            s0 = 0
            for s, a, sill, top in holes:
                quad((s0, z0), (s-a/2, z0), (s-a/2, z1), (s0, z1))
                quad((s-a/2, z0), (s+a/2, z0), (s+a/2, sill), (s-a/2, sill))
                path = arc(s, a, top, n)
                for (u, v), (p, q) in zip(path, path[1:]):
                    quad((u, v), (p, q), (p, z1), (u, z1))
                s0 = s+a/2
            quad((s0, z0), (w.length, z0), (w.length, z1), (s0, z1))
        for s, a, sill, top in holes:
            # Counterclockwise from outside, so reveals face the opening.
            path = [(s+a/2, sill), (s-a/2, sill)]+arc(s, a, top, n)
            path.append((s+a/2, sill))
            for (u, v), (p, q) in zip(path[1:], path[2:]):
                m.quad(w.pt(u, v), w.pt(p, q), w.pt(p, q, -thick), w.pt(u, v, -thick), paint)
            m.quad(w.pt(s-a/2, sill), w.pt(s-a/2, sill, -thick),
                   w.pt(s+a/2, sill, -thick), w.pt(s+a/2, sill), paint)


def pillar(m, x, y, z, top, r, paint, n):
    """Plain Tuscan column with a plinth and capital."""
    if m.detail:
        m.box(x, y, z, r*2.7, r*2.7, .16, paint, bottom=False)
        m.lathe(x, y, [(r*1.27, z+.16), (r*1.22, z+.32), (r, z+.42), (r*.86, top-.5),
                       (r*.98, top-.42), (r*.9, top-.36), (r*1.2, top-.17)], paint, n)
        m.box(x, y, top-.17, r*2.6, r*2.6, .17, paint, top=False)
    else:
        m.column(x, y, z, r, top-z, paint, 6, r*.88, cap=False)


def portico(m, side):
    """Recess dressing, steps and paired columns of one long front."""
    w = m.wall((side*BX/2, -side*BY/2), (side*BX/2, side*BY/2))
    c = w.length/2
    for s in (-3.4, -2.0, 2.0, 3.4):
        x, y = w.xy(c+s, -.62)
        pillar(m, x, y, FLOOR, 6.75, .43, STUCCO, 12)
    # Floor of the recess and its projecting platform, then steps between cheeks.
    w.box(c, -.6, PORCH, DEEP+.35, FLOOR+.6, STEP, -DEEP/2+.175)
    for i in range(3):
        w.box(c, -.6, PORCH, .4, .6+.45-.15*i, STEP, .55+.4*i)
    for e in (-1, 1):
        w.box(c+e*(PORCH/2+BY/2)/2, -.6, (BY-PORCH)/2+.3, 1.55, 1.2, STUCCO, .77)
    # Tall doorway at the back of the recess.
    w.panel(c, FLOOR, 2.0, 3.65, PANE, -DEEP+.06)
    w.panel(c, FLOOR+2.75, 1.75, .7, ROOM, -DEEP+.09)
    if m.detail:
        for s in (-1, 1):
            w.box(c+s*1.2, FLOOR, .4, .24, 3.85, TRIM, -DEEP+.1)
            w.panel(c+s*.5, FLOOR+.1, .07, 2.6, FRAME, -DEEP+.1)
        w.box(c, FLOOR+3.85, 3.2, .5, .32, TRIM, -DEEP+.2)
        w.panel(c, FLOOR+2.62, 2, .12, FRAME, -DEEP+.11)
        w.panel(c, FLOOR, .1, 2.65, FRAME, -DEEP+.11)
        # Hanging lantern.
        x, y = w.xy(c, -1.6)
        m.beam((x, y, 5.1), (x, y, 6.9), .025, FRAME, 4)
        m.column(x, y, 4.62, .15, .42, lit("ffc978"), 6, .22)
        m.column(x, y, 5.04, .27, .18, FRAME, 6, .05)
        # Plain sunk panels on the end piers, with blank bronze tablets.
        for e in (-1, 1):
            s = c+e*(PORCH/2+BY/2)/2
            for z, h in ((1.35, 3.55), (5.1, 1.5)):
                for d in (-1, 1):
                    w.box(s+d*1.07, z, .07, .08, h, SHADE, .02)
                    w.box(s, z+(h if d > 0 else 0)-.035, 2.2, .08, .07, SHADE, .02)
            w.panel(s, 1.9, 1.05, .8, BRONZE, .05)
    x, y = w.xy(c, -1.6)
    m.light(x, y, 4.6, 6.5, "ffbf78", False)


def block(m):
    x, y, p, q = BX/2, BY/2, PORCH/2, BX/2-DEEP
    # One notched footprint makes the solid piers and both porches.
    plan = [(-x, -y), (x, -y), (x, -p), (q, -p), (q, p), (x, p),
            (x, y), (-x, y), (-x, p), (-q, p), (-q, -p), (-x, -p)]
    m.prism(plan, -.6, 6.75, STUCCO, cap=False)
    m.box(0, 0, 6.75, BX, BY, 3.95, STUCCO, top=ROOF)
    m.box(0, 0, 9.0, BX+.95, BY+.95, .35, TRIM)
    if m.detail:
        m.box(0, 0, 8.72, BX+.45, BY+.45, .28, TRIM, top=False)
        m.box(0, 0, 7.45, BX+.2, BY+.2, .2, TRIM)
        m.box(0, 0, 7.28, BX+.1, BY+.1, .17, TRIM, top=False)
    for k, w in enumerate(m.walls(rectangle(0, 0, BX, BY))):
        c = w.length/2
        # Low parapet at the corners, stepping up twice toward the middle.
        w.box(c, 10.7, w.length-.02, .5, .15, TRIM, -.26)
        w.box(c, 9.35, 9.9, .8, 1.9, STUCCO, -.28, TRIM)
        w.box(c, 11.25, 7.6, .7, .25, TRIM, -.28)
        if m.detail and k % 2:
            # Empty inscription panel with a raised frame.
            for d in (-1, 1):
                w.box(c+d*2.75, 9.72, .1, .1, 1.12, TRIM, .15)
                w.box(c, 10.25+d*.53, 5.6, .1, .1, TRIM, .15)
            w.panel(c, 9.77, 5.4, 1.0, "cfb88c", .14)
    # Small roof units.
    m.box(-1.3, 6.0, 10.7, 2.8, 2.0, .5, "a9aca8", bottom=False)
    m.box(6.9, -.2, 10.7, 1.5, 1.5, .45, "e9e9e2", bottom=False)


def wing(m, side):
    """A four-bay flat-roofed gallery with engaged columns."""
    end = 20.45 if side > 0 else 20.7
    y0, wide = BY/2-.05, 10.2
    y = side*(y0+end)/2
    long = end-y0
    m.box(0, y, -.6, wide, long, 7.5, STUCCO, top=ROOF, bottom=False)
    m.box(0, y+side*.15, -.6, wide+.5, long+.2, 1.25, STUCCO, bottom=False)
    m.box(0, y+side*.13, 5.45, wide+.8, long+.27, .3, TRIM)
    for w in m.walls(rectangle(0, y, wide, long)):
        flank = abs(w.length-long) < .01
        if not flank and (w.a[1]*side) < end-.1:
            continue
        w.box(w.length/2, 6.9, w.length-.02, .45, .2, TRIM, -.22)
        if m.detail:
            w.box(w.length/2, 5.02, w.length+.24, .3, .17, TRIM, .02)
        if not flank:
            continue
        # Distance from the block to the first bay depends on wall direction.
        outward = w.sn == 0 or (w.b[1]-w.a[1])*side > 0
        for i in range(4):
            u = .35+2.62*(i+.5)
            s = u if outward else w.length-u
            on = (i*3+(1 if outward else 0)+(2 if side > 0 else 0)) % 7 == 1
            w.panel(s, 1.35, 1.25, 3.05, PANE, .05)
            if on:
                w.panel(s, 1.45, 1.1, 1.9, ROOM, .075)
            if m.detail:
                for d in (-1, 1):
                    w.box(s+d*.65, 1.3, .1, .12, 3.15, FRAME, .06)
                w.box(s, 4.4, 1.4, .12, .09, FRAME, .06)
                w.panel(s, 1.35, .08, 3.05, FRAME, .1)
                w.panel(s, 3.4, 1.25, .1, FRAME, .11)
                w.box(s, 1.16, 1.6, .26, .16, TRIM, .1)
            s = .35+2.62*(i+1)
            s = s if outward else w.length-s
            if i < 3:
                pillar(m, *w.xy(s, .08), .65, 5.05, .27, STUCCO, 8)
            else:
                w.box(s, .65, .6, .3, 4.4, STUCCO, .08)
    # Shallow entrance bay in the middle of the end wall.
    m.box(0, side*(end+.35), -.6, 6.4, .8, 7.1, STUCCO, top=TRIM, bottom=False)
    a, b = (3.2, end+.75), (-3.2, end+.75)
    w = m.wall(a, b) if side > 0 else m.wall((b[0], -b[1]), (a[0], -a[1]))
    w.panel(3.2, .45, 1.7, 3.2, PANE, .05)
    w.box(3.2, -.6, 4.4, .8, .9, STEP, .4)
    w.box(3.2, -.6, 3.6, .45, 1.05, STEP, .22)
    w.box(3.2, 5.5, 6.7, .5, .3, TRIM, .1)
    if m.detail:
        for d in (-1, 1):
            w.box(3.2+d*1.02, .45, .3, .2, 3.4, TRIM, .08)
            w.box(3.2+d*2.65, .3, .6, .2, 4.9, STUCCO, .08)
        w.box(3.2, 3.85, 2.8, .4, .24, TRIM, .15)
        w.panel(3.2, .45, .09, 3.2, FRAME, .09)
        w.panel(3.2, 2.85, 1.7, .1, FRAME, .1)


def dial(m, w, s, z, r):
    """Four working faces, with plain hour marks in place of numerals."""
    if m.detail:
        w.clock(s, z, r, .1, washed("fbf0d6"), "4b3d35", 10, 9)
        n = 24
        for i in range(n):
            a, b = 2*pi*i/n, 2*pi*(i+1)/n
            ring = [w.pt(s+q*sin(t), z+q*cos(t), .13)
                    for q, t in ((r*.5, a), (r*.5, b), (r*.6, b), (r*.6, a))]
            m.quad(*ring[::-1], "b77358")
        return
    n = 14
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        m.tri(w.pt(s, z, .1), w.pt(s+r*sin(b), z+r*cos(b), .1),
              w.pt(s+r*sin(a), z+r*cos(a), .1), washed("fbf0d6"))
    for a, q in ((2*pi*10.15/12, .5), (2*pi*9/60, .72)):
        m.beam(w.pt(s, z, .17), w.pt(s+r*q*sin(a), z+r*q*cos(a), .17), .09, "4b3d35", 3)


def shaft(m):
    m.box(0, 0, 10.7, 9.0, 8.8, .7, STUCCO, bottom=False)
    m.box(0, 0, 11.4, 6.9, 6.9, 2.3, TOWER, bottom=False, top=False)
    m.box(0, 0, 13.7, 7.1, 7.1, .4, TRIM)
    a, b, sunk, pier = half(SHAFT0), half(SHAFT1), .17, 1.0
    m.prism(rectangle(0, 0, 2*(a-sunk), 2*(a-sunk)), SHAFT0, SHAFT1, MAUVE, cap=False,
            roof=rectangle(0, 0, 2*(b-sunk), 2*(b-sunk)))
    for x in (-1, 1):
        for y in (-1, 1):
            m.prism(rectangle(x*(a-pier/2), y*(a-pier/2), pier, pier), SHAFT0, SHAFT1, TOWER,
                    cap=False, roof=rectangle(x*(b-pier/2), y*(b-pier/2), pier, pier))
    # Wall planes just outside the sunk field at each height.
    def face(z):
        h = 2*(half(z)-sunk)
        return m.walls(rectangle(0, 0, h, h))
    for w in face(29.4):
        w.box(w.length/2, 29.4, 2*(half(29.4)-pier)+.02, .3, .75, TOWER, 0)
    for w in face(30):
        c = w.length/2
        w.box(c, 34.35, 2*(half(34)-pier)+.02, .36, 1.65, TOWER, -.03)
        w.panel(c, 30.15, 2*(half(30)-pier), 4.2, CLAY, .03)
        dial(m, w, c, 32.25, 1.72)
        if m.detail:
            for d in (-1, 1):
                for e in (-1, 1):
                    m.beam(w.pt(c+d*1.6, 32.25+e*1.76, .02), w.pt(c+d*1.6, 32.25+e*1.76, .12),
                           .25, "b98362", 8)
                    path = [w.pt(c+d*1.6+.25*cos(2*pi*i/8), 32.25+e*1.76+.25*sin(2*pi*i/8), .12)
                            for i in range(8)]
                    for i in range(1, 7):
                        m.tri(path[0], path[i], path[i+1], "dcb08c")
    for z in (15.9, 21.6, 27.3):
        for w in face(z):
            w.panel(w.length/2, z, .42, 1.9, PANE, .06)
            if m.detail:
                w.box(w.length/2, z-.1, .6, .16, .1, SHADE, .05)
    m.box(0, 0, 36.0, 6.15, 6.15, .4, TRIM, top=False)
    m.box(0, 0, 36.4, 6.65, 6.65, .5, TRIM)
    if m.detail:
        m.box(0, 0, 35.3, 5.98, 5.98, .16, TRIM)


def crown(m):
    n = 8 if m.detail else 4
    # Belfry with a pair of arches on each side.
    size = 5.3
    ring = rectangle(0, 0, size, size)
    pierced(m, ring, 36.9, 42.0, .55,
            lambda k: ((-.62, .98, 37.95, 41.05), (.62, .98, 37.95, 41.05)), TOWER, VOID, n)
    if m.detail:
        for w in m.walls(ring):
            c = w.length/2
            w.box(c, 37.75, 2.6, .3, .2, TRIM, .04)
            pillar(m, *w.xy(c, .02), 37.95, 40.55, .15, TRIM, 7)
            path = arc(c, 2.75, 41.6, 10)
            m.rail([w.pt(s, z, .03) for s, z in path], .055, TRIM, 4)
            for d in (-1, 1):
                w.box(c+d*2.28, 37.2, .7, .14, 4.8, TOWER, .02)
    m.box(0, 0, 36.9, size+.22, size+.22, .3, TRIM, bottom=False)
    m.box(0, 0, 41.98, size+.3, size+.3, .2, TRIM, top=False)
    m.box(0, 0, 42.18, 6.0, 6.0, .37, TRIM)
    m.box(0, 0, 42.55, 5.15, 5.15, 1.1, TOWER, bottom=False)
    for x in (-1, 1):
        for y in (-1, 1):
            prof = ([(.2, 43.65), (.13, 43.85), (.4, 44.2), (.44, 44.46), (.3, 44.6),
                     (.34, 44.66), (.09, 44.8), (0, 44.95)] if m.detail else
                    [(.17, 43.65), (.44, 44.42), (0, 44.95)])
            m.lathe(x*2.12, y*2.12, prof, TRIM, 10 if m.detail else 5)
    # Open octagonal lantern, broad faces on the four fronts.
    octagon = lambda across: circle(0, 0, across/2/cos(pi/8), 8, pi/8)
    m.prism(octagon(4.55), 43.65, 44.2, TOWER)
    # circle() begins at the first corner, so odd walls face the axes.
    pierced(m, octagon(4.3), 44.2, 47.0, .38,
            lambda k: ((0, .86, 44.75, 46.45),) if k % 2 else (), TOWER, VOID, n)
    m.prism(octagon(4.5), 46.85, 47.1, TRIM, cap=False, bottom=True)
    m.prism(octagon(4.85), 47.1, 47.5, TRIM, bottom=True)
    # Glazed drum, shallow dome and finial.
    k = 16 if m.detail else 10
    m.column(0, 0, 47.5, 1.72, 1.4, PANE, k, cap=False)
    for i in range(k if m.detail else 0):
        t = 2*pi*i/k
        m.beam((1.73*cos(t), 1.73*sin(t), 47.5), (1.73*cos(t), 1.73*sin(t), 48.9), .05, "8c9088", 4)
    if m.detail:
        m.column(0, 0, 47.5, 1.85, .2, TRIM, k)
    m.prism(circle(0, 0, 1.98, k), 48.75, 48.95, TRIM, bottom=True)
    m.dome(0, 0, 48.95, 1.88, 1.65, "e4e6d8", k, 6 if m.detail else 3)
    m.lathe(0, 0, [(.42, 50.45), (.34, 50.75), (.2, 50.95), (.2, 51.15), (.34, 51.35), (.33, 51.55),
                   (.12, 51.75), (.17, 51.92), (.05, 52.1), (0, 52.6)] if m.detail else
            [(.4, 50.45), (.2, 51.05), (.34, 51.4), (.08, 51.8), (0, 52.6)],
            TRIM, 8 if m.detail else 5)


def build(m):
    block(m)
    for side in (-1, 1):
        portico(m, side)
        wing(m, side)
    shaft(m)
    crown(m)
