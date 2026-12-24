"""Moda Center · Rose Quarter, Portland.

Local origin is (14, -48) in the pack frame, where grade is 28.2 m.
The roof plan and its surface are fitted to the public elevation survey.
"""
from math import cos, hypot, pi, sin, tau
from art import (
    along, edges, floodlit, glass, metal,
    scale, warm, window,
)

PLACE = dict(name="Moda Center", at=[-122.666821, 45.531568], angle=0,
             group="attraction", order=1, view=[0, 0, 14, 17.35, 64, -32],
             anchor=[0, 0, 40], detail=90, replace=[])

# Half of the roof plan. The other half is its point reflection.
# (distance along the north-to-east chord, bow outside that chord)
CX, CY = 0, .5
NORTH, EAST = (-9., 89.3), (71., -39.)
BOW = [(0, 0), (7, 7.3), (18, 16.2), (30, 22.6), (42, 26.4), (54, 27.9), (66, 27.9),
       (78, 26.7), (90, 24.6), (102, 21.5), (114, 17.5), (126, 12.6), (138, 6.9), (151.2, 0)]

TAN = "d8c9ab"
TRIM = "e9dcc0"
GREY = floodlit("aaa49e")
SOFFIT = floodlit("c6c8c6")
TEAL = metal("4f6c69")
FASCIA = metal("d3d9d8")
ROOF = "ecece7"
SEAM = "ccd1d0"
LOUVER = metal("80817d")
DARK = metal("343d42")
SILVER = metal("bfc6c7")
PANE = glass("2f6577")
PARAPET, BASE = 20.8, -4.


def roof(x, y):
    """Metres above the local origin. Least-squares fit to the survey."""
    return (36.656+.002444*x+.000538*y
            - .0026266*x*x-.0012709*x*y-.0001433*y*y)


def outline(detail):
    """Counterclockwise plan and, for each edge, whether it is an arc."""
    path = BOW
    if detail:
        path = []
        for i in range(len(BOW)-1):
            p = [BOW[max(0, i-1)], BOW[i], BOW[i+1], BOW[min(len(BOW)-1, i+2)]]
            for t in (0, .5):
                path.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
                                  for a, b, c, d in zip(*p)))
        path.append(BOW[-1])
    length = hypot(EAST[0]-NORTH[0], EAST[1]-NORTH[1])
    ux, uy = (EAST[0]-NORTH[0])/length, (EAST[1]-NORTH[1])/length
    k = length/BOW[-1][0]
    arc = [(NORTH[0]+ux*s*k-uy*t, NORTH[1]+uy*s*k+ux*t) for s, t in path][::-1]
    n = 8 if detail else 4
    west = (-EAST[0], -EAST[1])
    straight = [along(NORTH, west, i/n) for i in range(1, n)]
    half = arc+straight
    bowed = [True]*(len(arc)-1)+[False]*n
    ring = half+[(-x, -y) for x, y in half]
    return [(x+CX, y+CY) for x, y in ring], bowed*2


def shell(a, b, n=72):
    """Plan of a drum. A slightly squared ellipse centred under the roof."""
    out = []
    for i in range(n):
        c, s = cos(tau*i/n), sin(tau*i/n)
        r = (abs(c/a)**2.6+abs(s/b)**2.6)**(-1/2.6)
        out.append((CX+r*c, CY+r*s))
    return out


def on_shell(p, a, b):
    x, y = p[0]-CX, p[1]-CY
    k = (abs(x/a)**2.6+abs(y/b)**2.6)**(-1/2.6)
    return CX+x*k, CY+y*k


def ribbon(m, ring, spans, z, top, tint, out=.12):
    """Facets of the drum given by index range."""
    walls = m.walls(ring)
    for lo, hi in spans:
        for i in range(lo, hi):
            w = walls[i % len(ring)]
            t = tint(i) if callable(tint) else tint
            w.panel(w.length/2, z, w.length, top-z, t, out)


def roof_and_eaves(m):
    ring, bowed = outline(m.detail)
    steps = [1, .925, .75, .55, .35, .17] if m.detail else [1, .925, .6, .3]
    levels = [[(*p, roof(*p)) for p in scale(ring, k, CX*(1-k), CY*(1-k))] for k in steps]
    count = len(ring)
    for j, (a, b) in enumerate(zip(levels, levels[1:])):
        for i in range(count):
            k = (i+1) % count
            m.quad(a[i], a[k], b[k], b[i], "e3e5e1" if j == 0 and bowed[i] else ROOF)
    peak = (CX, CY, roof(CX, CY))
    for i in range(count):
        m.tri(levels[-1][i], levels[-1][(i+1) % count], peak, ROOF)

    # Eaves. Arcs carry a dark upturned visor. The two straight ends have a
    # doubled fascia with a shadow gap, then a deep pale soffit.
    def pulled(p, d):
        k = 1-d/hypot(p[0]-CX, p[1]-CY)
        return CX+(p[0]-CX)*k, CY+(p[1]-CY)*k

    def section(p, arc):
        z = roof(*p)
        q = on_shell(p, 59, 75)
        inner = (*q, PARAPET+.25+.55*max(0, z-4.2-PARAPET))
        if arc:
            lip = along(p, q, .46)
            return [(*p, z), (*p, z-1.35), (*lip, max(z-3.2, PARAPET+.9)),
                    (*lip, max(z-3.8, PARAPET+.3)), inner]
        return [(*p, z), (*p, z-1.05), (*pulled(p, 1.7), z-2.15),
                (*pulled(p, .35), z-2.3), (*pulled(p, .35), z-3.2), inner]
    for i, (a, b) in enumerate(edges(ring)):
        s, t = section(a, bowed[i]), section(b, bowed[i])
        tints = [FASCIA, TEAL, FASCIA, SOFFIT] if bowed[i] else [FASCIA, TEAL, FASCIA, FASCIA, SOFFIT]
        for j, tint in enumerate(tints):
            m.quad(s[j+1], t[j+1], t[j], s[j], tint)
        # Close the exposed ends of the visor at each corner.
        if bowed[i] != bowed[i-1]:
            e = section(a, True)
            for order in (e, e[::-1]):
                m.quad(order[0], order[1], order[2], order[3], TEAL)
        if m.detail and bowed[i] and i % 4 == 1:
            m.beam(s[1], s[2], .3, TEAL, 4)
        # Recessed upper wall. Its top follows the soffit.
        m.quad((s[-1][0], s[-1][1], PARAPET-.1), (t[-1][0], t[-1][1], PARAPET-.1),
               t[-1], s[-1], GREY)
        if m.detail and i % 3 == 0:
            u = on_shell(a, 59.09, 75.09)
            m.wire((*u, PARAPET), (*u, s[-1][2]-.1), .06, "77736f")

    # Long membrane seams cross the short direction of the vault.
    def crossings(y0):
        hits = []
        for (x1, y1), (x2, y2) in edges(ring):
            d1, d2 = y1+.12*x1-y0, y2+.12*x2-y0
            if d1*d2 < 0:
                hits.append(x1+(x2-x1)*d1/(d1-d2))
        return (min(hits), max(hits)) if len(hits) > 1 else None
    for j in range(-6, 7):
        y0 = j*12.7
        span = crossings(y0)
        if not span:
            continue
        n = 14 if m.detail else 7
        xs = [span[0]+(span[1]-span[0])*i/n for i in range(n+1)]
        for x1, x2 in zip(xs, xs[1:]):
            y1, y2 = y0-.12*x1, y0-.12*x2
            m.wire((x1, y1, roof(x1, y1)+.3), (x2, y2, roof(x2, y2)+.3), .13, SEAM)


def glazing(m, ring, spans, bands, lit):
    """The same rooms are occupied near and far."""
    for f, (z, top) in enumerate(bands):
        walls = m.walls(ring)
        for lo, hi in spans:
            for i in range(lo, hi):
                w = walls[i]
                for k in (0, 1):
                    on = ((2*i+k)*7+f*5) % 11 in lit
                    w.panel(w.length*(.25+k*.5), z, w.length/2, top-z,
                            window("4c7c86") if on else PANE, .14)
        if m.detail:
            for lo, hi in spans:
                for i in range(lo, hi):
                    w = walls[i % len(ring)]
                    n = max(2, round(w.length/1.9))
                    for j in range(n):
                        w.panel(w.length*j/n, z, .13, top-z, DARK, .2)
        ribbon(m, ring, spans, top, top+.55, SILVER, .24)


def drum(m):
    ring = shell(62, 78)
    m.prism(ring, BASE, PARAPET-3.35, TAN, cap=False)
    m.sides(ring, PARAPET-3.35, ring, PARAPET-.5, LOUVER)
    rim = scale(ring, 1.004, 0, CY*-.004)
    m.sides(rim, PARAPET-.5, rim, PARAPET+.12, FASCIA)
    # Narrow roof terrace between the parapet and the recessed wall.
    m.cap(rim, PARAPET+.12, "b7b5ae", [shell(58.8, 74.8)[::-1]])
    walls = m.walls(ring)
    if m.detail:
        for w in walls:
            for j in range(5):
                w.panel(w.length/2, 17.72+j*.52, w.length, .2, metal("b5b6b1"), .16)
            w.panel(w.length, BASE, .13, 17.4-BASE, "aa9d85", .05)
    # Cream belts around the precast walls. They stop at glazed openings.
    # Index 0 faces east, 18 north, 36 west and 54 south.
    for z in (4.9, 9.3, 13.45):
        ribbon(m, ring, [(18, 54), (63, 90)] if z < 13 else [(0, 72)], z, z+.5, TRIM, .18)
    # Three glazed concourse levels on the southeast bend.
    south = [(54, 63)]
    glazing(m, ring, south, [(-1.6, 3.2), (4.2, 8.35), (9.5, 12.75)], (1, 3, 6, 8, 9))
    for i in range(54, 64, 3):
        w = walls[i % 72]
        w.box(0, -2.5, 1.25, .6, 15.4, DARK, .4)
    # West concourse, left of the rounded entry, over ground-level shops.
    west = [(29, 35)]
    glazing(m, ring, west, [(.35, 4.05), (5.6, 9.1), (9.95, 12.8)], (2, 5, 9))
    # Open terrace levels farther north, and vehicle doors by the garage.
    ribbon(m, ring, [(26, 29)], 5.7, 8.7, DARK)
    ribbon(m, ring, [(26, 29)], .4, 4.2, DARK)
    ribbon(m, ring, [(66, 68), (70, 72)], .6, 4.5, DARK)
    # Upper vent and slot window at the southeast.
    walls[64].panel(walls[64].length/2, 11.1, walls[64].length*.88, 1.8, PANE, .16)
    walls[65].box(walls[65].length/2, 9.8, 4.4, 1.3, 5.7, FASCIA, .6)
    if m.detail:
        for j in range(8):
            walls[65].panel(walls[65].length/2, 10.2+j*.62, 3.8, .3, LOUVER, 1.29)
    # Recessed stone panels on the southwest, in three rows of three.
    for i in (43, 44):
        w = walls[i]
        for z in (.7, 5.7, 10.1):
            w.panel(w.length/2, z, w.length*.92, 3., "87817b", .2)
            if m.detail:
                for j in (1, 2):
                    w.panel(w.length*j/3, z, .28, 3., TRIM, .25)


def entry(m):
    """The two-tier rounded glass pavilion above the southwest doors."""
    x, y = -52, -13.5

    def bow(r):
        # An open arc, closed inside the drum.
        return [(x+r*cos(pi*(.5+i/20)), y+r*sin(pi*(.5+i/20))) for i in range(21)]
    low, high = bow(14.2), bow(12.3)
    m.prism(bow(12.7), BASE, 4.4, PANE, cap=False)
    m.prism(low, 4.4, 5.9, SILVER, bottom=True)
    m.prism(low, 5.9, 12.9, PANE, cap=False)
    m.prism(low, 12.9, 14., SILVER)
    m.prism(high, 14., 18.7, PANE, cap=False)
    m.prism(high, 18.7, 19.7, SILVER)
    for ring, levels in ((low, ((6.05, 9.2), (9.5, 12.75))), (high, ((14.1, 18.55),))):
        for i in range(20):
            w = m.wall(ring[i], ring[i+1])
            for f, (z, top) in enumerate(levels):
                if (i*5+f*3) % 7 in (1, 2, 4):
                    w.panel(w.length/2, z, w.length*.92, top-z, window("5b8b93"), .05)
                if m.detail:
                    w.panel(0, z-.1, .14, top-z+.2, DARK, .1)
            if m.detail and ring is low:
                w.panel(w.length/2, 9.25, w.length, .17, DARK, .11)
    doors = bow(12.7)
    for i in range(3, 17):
        w = m.wall(doors[i], doors[i+1])
        if i % 3 != 2:
            w.panel(w.length/2, .1, w.length*.82, 2.9, warm("c7b48d") if i % 3 else PANE, .06)
        if m.detail:
            w.panel(w.length/2, 3.05, w.length, .22, SILVER, .1)
            w.panel(0, 0, .16, 4.4, DARK, .1)
    m.light(-68, -13.5, 3.4, 13, "ffe0b0")


def annexes(m):
    # Lower square southwest corner. Survey shoulder at 16 m above grade.
    sw = [(-55, -42), (-55, -65), (-38, -65), (-38, -42)]
    m.prism(sw, BASE, 15.8, TAN, "d6d3ca")
    for w in m.walls(sw)[:2]:
        for z in (4.9, 9.3, 13.45):
            w.panel(w.length/2, z, w.length, .5, TRIM, .09)
        if m.detail:
            n = round(w.length/3.8)
            for i in range(1, n):
                w.panel(w.length*i/n, BASE, .11, 15.6-BASE, "aa9d85", .05)
    # Glass stair between that corner and the stone panels.
    m.box(-56.1, -39.8, BASE, 4.8, 5.2, 11.6-BASE, PANE, top=SILVER)
    for z in (3., 6., 9., 11.6):
        m.box(-56.1, -39.8, z, 5.1, 5.5, .35, SILVER)
    # Northwest service block and its lower step.
    nw = [(-42, 62), (-20, 62), (-20, 85), (-31, 90), (-41, 85)]
    m.prism(nw, BASE, 20.5, TAN, "e4e3dc")
    step = [(-47, 60), (-40, 57), (-40, 77), (-46, 77), (-49, 68)]
    m.prism(step, BASE, 12.2, TAN, "d9d7cf")
    for ring, levels in ((nw, (4.9, 9.3, 13.45)), (step, (4.9, 9.3))):
        for w in m.walls(ring)[1:]:
            for z in levels:
                w.panel(w.length/2, z, w.length, .45, TRIM, .09)
    # Northeast concourse shoulder, partly under the eave.
    ne = [(62, 12), (66, 28), (66, 43), (61, 55), (53, 68), (43, 73), (30, 62)]
    m.prism(ne, BASE, 17.7, TAN, "d3d1c9")
    for i, w in enumerate(m.walls(ne)[1:5]):
        n = max(2, round(w.length/4.2))
        for z in (5.4, 9.8, 13.7):
            w.panel(w.length/2, z-.75, w.length, .45, TRIM, .09)
            w.row(n, z, 2.4, w.length/n*.78, lambda j, i=i, z=z:
                  window("4c7c86") if (i*3+j*5+int(z)) % 9 == 1 else PANE, .4, .1)


def build(m):
    drum(m)
    roof_and_eaves(m)
    entry(m)
    annexes(m)
    # Shielded floods on the parapet wash the wall and soffit.
    if m.detail:
        for p in shell(61, 77, 36):
            m.box(*p, PARAPET+.12, .5, .5, .55, DARK)
