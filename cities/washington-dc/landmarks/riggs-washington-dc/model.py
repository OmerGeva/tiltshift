"""Rock-faced granite arcades of the Washington Loan and Trust building, now a hotel."""
from math import sin, cos, pi
from art import (ashlar, brick, clear_glass, edges, glass, lit, metal, pavers, rectangle,
                 standing_seam, warm)
from details import shrub

PLACE = dict(
    name='Riggs Washington DC',
    at=[-77.0243321, 38.8970633],
    angle=0,
    group='hotel',
    order=94,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[1, 1, 17.5, 18.75, 54, 212],
)

granite = ashlar("b9b4aa")
rough = ashlar("c7c2b8")
smooth = "cbc6bb"
shade = "a5a097"
party = brick("96705f")
copper = metal("5b6264")
dark = glass("33434f")
room = warm("4a5358")
seam = standing_seam("858b90")
white = "e9e9e4"

# Survey outline. Party walls stand 6 cm clear of the adjoining buildings.
SW, SE, NE, NW = (-19.07, -17.86), (19.1, -18.1), (18.99, 18.12), (-19.14, 17.99)
TERRACE, COPING = 32.9, 34.0


def pane(i, j, side):
    """The same few occupied rooms at both scales."""
    return room if (i*37+j*23+side*11+i*j*5) % 13 < 2 else dark


def rect(w, a, b, z, top, out, tint):
    w.panel((a+b)/2, z, b-a, top-z, tint, out)


def opening(w, a, b, c, width, z, top, sill, head, depth, arch=False, n=8):
    """One wall cell from a to b, with a real reveal around its opening."""
    m = w.model
    l, r = c-width/2, c+width/2
    rect(w, a, l, z, top, 0, granite)
    rect(w, r, b, z, top, 0, granite)
    rect(w, l, r, z, sill, 0, granite)
    path = [(l, sill), (r, sill)]
    if arch:
        n = n if m.detail else 4 if width > 1.5 else 2
        curve = [(c+width/2*cos(pi*i/n), head-width/2+width/2*sin(pi*i/n)) for i in range(n+1)]
        for (s, h), (t, k) in zip(curve, curve[1:]):
            m.quad(w.pt(t, k), w.pt(s, h), w.pt(s, top), w.pt(t, top), granite)
        path += curve
    else:
        rect(w, l, r, head, top, 0, granite)
        path += [(r, head), (l, head)]
    for p, q in edges(path):
        if p != q and (m.detail or depth > .5):
            m.quad(w.pt(*p), w.pt(*q), w.pt(*q, -depth), w.pt(*p, -depth), smooth)
    rect(w, l, r, sill, head, -depth, shade)


def voussoirs(w, c, head, width, thick, out=.09):
    m = w.model
    if not m.detail:
        return
    n = 9 if width > 1.5 else 5
    r, z = width/2, head-width/2
    def at(i, q):
        return w.pt(c+q*cos(pi*i/n), z+q*sin(pi*i/n), out)
    for i in range(n):
        m.quad(at(i, r), at(i, r+thick), at(i+1, r+thick), at(i+1, r),
               rough if i % 2 == 0 else granite)


def pair(w, c, z, h, width, out, tints):
    """Two sashes either side of a smooth granite mullion."""
    size = width/2-.13
    for k, tint in zip((-1, 1), tints):
        s = c+k*width/4
        w.panel(s, z, size, h, tint, out)
        if w.model.detail:
            w.panel(s, z+h*.49, size, .08, "535b5e", out+.03)


def cornice(w, z, h, out, tint=smooth):
    w.box(w.length/2, z, w.length+out*2, out+.2, h, tint, (out-.2)/2)


def teeth(w, z, h, width, step, out):
    if w.model.detail:
        n = round((w.length-.4)/step)
        for i in range(n):
            w.box(.2+(w.length-.4)*(i+.5)/n, z, width, out, h, smooth, out/2)


def awning(w, c, z, r, reach):
    """Dark quarter-round hood above a street arch."""
    m = w.model
    n, rows = (8, 3) if m.detail else (4, 1)
    def at(i, j):
        a, b = pi*i/n, pi/2*j/rows
        return w.pt(c+r*cos(a), z+r*sin(a)*cos(b), .1+reach*sin(a)*sin(b))
    for i in range(n):
        for j in range(rows):
            m.quad(at(i, j+1), at(i, j), at(i+1, j), at(i+1, j+1), "30363a")
        m.tri(w.pt(c, z, .1), at(i+1, rows), at(i, rows), "23282b")


def canopy(w, c, z, width, reach, rise):
    """Arched metal and glass porch, hung from the granite by two rods."""
    m = w.model
    n = 8 if m.detail else 4
    def at(i, out):
        return w.pt(c-width/2*cos(pi*i/n), z+rise*sin(pi*i/n), out)
    for i in range(n):
        m.quad(at(i, reach), at(i+1, reach), at(i+1, .1), at(i, .1), clear_glass("a9c4c8"))
        m.quad(at(i, .1), at(i+1, .1), at(i+1, reach), at(i, reach), clear_glass("a9c4c8"))
    for k in (-1, 1):
        w.box(c+k*width/2, z-.18, .16, reach, .26, copper, reach/2)
        w.model.wire(w.pt(c+k*width/2, z, reach*.9), w.pt(c+k*width/2, z+1.9, .1), .03, copper)
    ribs = 5 if m.detail else 2
    for j in range(ribs):
        m.rail([at(i, .12+(reach-.12)*j/(ribs-1)) for i in range(n+1)], .06, copper, 4)
    w.box(c, z-.18, width, .16, .2, copper, reach)
    m.light(*w.xy(c, reach*.55), z-.1, 5.5, "ffc685")


def street(w, bays, side, entry, awnings):
    """Four stacked arcades. A bay is its start, end, opening centre and width."""
    m = w.model
    L, first, last = w.length, bays[0][0], bays[-1][1]
    for a, b in ((0, first), (last, L)):
        rect(w, a, b, -3, 32.1, 0, granite)
    for i, (a, b) in enumerate(bays):
        c, door = (a+b)/2, i == entry
        size = min(2.36, (b-a)*.67)
        # Street arcade, with a plain two-tier bay at the south end of 9th Street.
        if side and i == 0:
            opening(w, a, b, c, 1.75, -3, 4.25, 2.05, 3.9, .28)
            pair(w, c, 2.1, 1.75, 1.65, -.24, (dark, dark))
            opening(w, a, b, c, 1.75, 4.25, 7.2, 4.7, 6.5, .28)
            pair(w, c, 4.75, 1.7, 1.65, -.24, (dark, dark))
        else:
            wide, head = (2.75, 6.65) if door and not side else (2.2, 6.1)
            sill = (.05 if side else .72) if door else 1.55
            opening(w, a, b, c, wide, -3, 7.2, sill, head, .62, True)
            glow = room if door or (i+side) % 3 == 0 else dark
            w.arch(c, sill+.08, wide-.16, head-sill-.16, glow, -.56, 8 if m.detail else 4)
            voussoirs(w, c, head, wide, .48)
            if m.detail:
                for k in (-1, 1):
                    w.panel(c+k*wide*.18, sill+.08, .1, head-sill-wide*.55, "484c4b", -.5)
                w.panel(c, head-wide/2-.07, wide-.1, .15, "484c4b", -.48)
                if door and not side:
                    for k in (-1, 1):
                        for q in (0, .24):
                            m.column(*w.xy(c+k*(wide/2+.13+q), .15), .72, .1, 4.5, smooth, 6)
                        m.light(*w.xy(c+k*(wide/2+.75), .4), 4.4, 2.3, "ffc885", True)
        # Cross-shaped granite transoms in the second-floor windows.
        opening(w, a, b, c, 1.95, 7.2, 9.35, 7.5, 9.15, .3)
        for k in (-1, 1):
            tint = pane(2*i+k, 1, side)
            w.panel(c+k*.5, 7.55, .8, .92, tint, -.25)
            w.panel(c+k*.5, 8.65, .8, .45, tint, -.25)
        # Third to sixth floors rise through one tall round-headed recess.
        opening(w, a, b, c, size, 10.3, 23.0, 10.55, 22.15, .6, True)
        voussoirs(w, c, 22.15, size, .5)
        for j in range(3):
            pair(w, c, 10.8+3.08*j, 2.15, size-.16, -.54,
                 (pane(2*i, j+2, side), pane(2*i+1, j+2, side)))
            if m.detail:
                w.box(c, 10.62+3.08*j, size, .14, .15, smooth, -.51)
        w.arch(c, 20.05, size-.22, 1.98, pane(i, 5, side), -.54, 8 if m.detail else 4)
        if m.detail:
            w.panel(c, 20.78, size-.22, .08, "535b5e", -.5)
            for k in (-1, 1):
                s = c+k*(size/2+.02)
                m.column(*w.xy(s, .04), 10.55, .12, 10.05, smooth, 5, cap=False)
                w.box(s+k*.12, 20.5, .5, .24, .3, smooth, .05)
        # Paired rectangular windows between the two-storey piers.
        opening(w, a, b, c, size, 23.45, 28.85, 23.75, 28.4, .38)
        for j in range(2):
            pair(w, c, 23.95+2.4*j, 1.9, size-.12, -.32,
                 (pane(2*i, j+7, side), pane(2*i+1, j+7, side)))
        if m.detail:
            for k in (-1, 1):
                m.column(*w.xy(c+k*(size/2+.02), .03), 23.75, .1, 4.65, smooth, 5, cap=False)
    # Two small arches on the ninth floor to every large bay below.
    n = 2*len(bays)
    step = (last-first)/n
    for i in range(n):
        a, c = first+i*step, first+(i+.5)*step
        opening(w, a, a+step, c, 1.12, 29.35, 32.1, 29.6, 31.45, .42, True, 6)
        w.arch(c, 29.65, 1.02, 1.74, pane(i, 9, side), -.36, 6 if m.detail else 2)
        if m.detail:
            voussoirs(w, c, 31.45, 1.12, .3, .06)
            w.panel(c, 30.5, 1.02, .07, "535b5e", -.32)
        if m.detail and i:
            for k in (-1, 1):
                m.column(*w.xy(a+k*.13, .05), 29.6, .1, 1.2, smooth, 5, cap=False)
            w.box(a, 30.76, .56, .26, .2, smooth, .06)
    # Belt courses divide the elevation 2-4-2-1. The frieze stays blank.
    rect(w, 0, L, 9.35, 9.95, .03, smooth)
    rect(w, 0, L, 23.0, 23.45, 0, granite)
    rect(w, 0, L, 28.85, 29.35, 0, granite)
    rect(w, 0, L, 32.1, COPING, 0, granite)
    if m.detail:
        w.box(L/2, -3, L, .14, 4.3, granite, .07)
    else:
        rect(w, 0, L, .9, 1.3, .05, smooth)
    cornice(w, 9.95, .35, .38)
    cornice(w, 23.05, .3, .26)
    cornice(w, 29.02, .33, .36)
    cornice(w, 33.5, COPING-33.5, .72)
    teeth(w, 9.78, .17, .2, .48, .24)
    teeth(w, 28.76, .26, .22, .52, .26)
    teeth(w, 32.75, .75, .32, .92, .5)
    for i in awnings:
        a, b = bays[i]
        awning(w, (a+b)/2, 4.95, 1.28, .95)


def body(m):
    """Brick rear walls around the light court, below the roof terrace."""
    ring = [SW, SE, NE, NW, (-19.1, 1.2), (-4, 1.2), (-4, -1.8), (2.6, -1.8), (2.6, -10.2),
            (-19.08, -10.2)]
    m.cap(ring, TERRACE, pavers("85827c"))
    for i, w in enumerate(m.walls(ring)):
        if i in (1, 2):
            continue
        rect(w, 0, w.length, -3 if i in (0, 3, 9) else 8.4, TERRACE, 0, party)
        if i in (0, 3, 9):
            w.box(w.length/2, TERRACE, w.length, .4, .8, party, -.2, top=smooth)
        else:
            w.box(w.length/2, TERRACE, w.length, .25, .35, smooth, -.13)
        if i in (4, 6, 7, 8):
            n = max(1, round(w.length/3.5))
            for k in range(n):
                for j in range(7):
                    w.panel(w.length*(k+.5)/n, 10+3.15*j, 1.3, 1.9, pane(k, j, i), .05)
    m.box(-8.2, -4.5, 8, 21.6, 11.3, .45, "706e69", bottom=False)


def conservatory(m):
    """Set-back rooftop room, with a seamed metal skirt and pale flat roof."""
    plan = [(-12.4, 1.2), (-4, 1.2), (-4, -1.8), (2.6, -1.8), (2.6, -12.4),
            (15.1, -12.4), (15.1, 13.5), (-12.4, 13.5)]
    crown = [(-9.8, 1.2), (-4, 1.2), (-4, -1.8), (2.6, -1.8), (2.6, -10.2),
             (12.4, -10.2), (12.4, 10.8), (-9.8, 10.8)]
    m.sides(plan, TERRACE, plan, 35.8, glass("516871"))
    m.prism(plan, 35.8, 38.0, seam, white, roof=crown)
    for i, w in enumerate(m.walls(plan)):
        if i in (5, 6, 7):
            w.box(w.length/2, 35.66, w.length+.5, .5, .2, copper, .12)
            n = round(w.length/1.9)
            step = w.length/n
            for j in range(n):
                if (j*5+i) % 7 < 2:
                    w.panel((j+.5)*step, 33.1, step-.2, 2.4, warm("6a7476"), .04)
                if m.detail:
                    w.panel(j*step+.06, TERRACE, .12, 2.8, copper, .07)
            if m.detail:
                w.panel(w.length/2, 34.95, w.length, .09, copper, .08)
        else:
            rect(w, 0, w.length, TERRACE, 35.8, .04, "b9b9b3")
    m.box(-.8, 2.6, 38, 6.2, 6.8, 2.3, "d7d8d3", top=white, bottom=False)
    m.box(4.1, 5.2, 38, 1.3, 1.1, .9, metal("aab2b4"), bottom=False)
    m.box(-9, 4.1, 38, .9, 2.7, .9, metal("aab2b4"), bottom=False)
    if m.detail:
        m.box(5.2, -6.2, 38, 1.2, 1.2, .8, metal("aab2b4"), bottom=False)
        m.box(-2.2, 4.3, 40.3, 1.6, 1.4, .8, metal("aab2b4"), bottom=False)


def rooftop(m):
    """Terrace furniture by the parapets and the exposed plant on the south wing."""
    for a, b, i in ((SE, NE, 0), (NE, NW, 1)):
        w = m.wall(a, b)
        # Inner face of the granite parapet.
        w.box(w.length/2, TERRACE, w.length, .75, COPING-TERRACE, smooth, -.39)
        w.box(w.length/2, TERRACE, w.length-6, .6, .65, "3f4443", -1.25, top="56704c")
        if m.detail:
            for j in range(10):
                s = 4.2+(w.length-8.4)*j/9
                x, y = w.xy(s, -2.35)
                m.column(x, y, TERRACE, .06, .72, "6b7072", 4, cap=False)
                m.column(x, y, TERRACE+.72, .4, .06, white, 8)
                for k in (-1, 1):
                    m.box(*w.xy(s+k*.75, -2.35), TERRACE, .42, .42, .48, "474b4c", w.angle, bottom=False)
                if j % 3 == 1:
                    shrub(m, *w.xy(s+1.3, -1.25), TERRACE+.6, .42, "6d7c4b", 6)
    m.box(-13.9, 14.7, TERRACE, 2.9, 3.2, 2.7, copper, bottom=False)
    m.box(-14.2, 9.6, TERRACE, 2.2, 5.4, 1.5, "c3c6c2", bottom=False)
    m.box(-15.1, 4.6, TERRACE, 1.9, 2.6, 1.8, metal("8f979a"), bottom=False)
    # Pale bulkhead at the south end, west of the 9th Street terrace.
    m.box(9.5, -15.4, TERRACE, 5.9, 3.7, 3.1, "c9c8c1", top=white, bottom=False)
    # Twin-fan cooling tower, air handlers and ducts.
    m.box(-14.9, -14.3, TERRACE+.4, 5.8, 3.3, 3.3, metal("9ca5a7"))
    for x in (-16.3, -13.5):
        m.column(x, -14.3, TERRACE+3.7, 1.25, .45, metal("c2c8c8"), 14 if m.detail else 8, cap="40494d")
        if m.detail:
            for k in range(3):
                m.box(x, -14.3, TERRACE+4.17, 2.1, .13, .04, "a7afb0", k*pi/3, bottom=False)
    m.box(-1.5, -15.7, TERRACE, 3.7, 2.2, 2.1, metal("b8bebc"), bottom=False)
    m.box(3.3, -13.7, TERRACE, 2.5, 1.4, 1.5, metal("5f9a8e"), bottom=False)
    m.box(-4.6, -11.2, TERRACE+1.1, 12.2, .7, .7, metal("c7ccca"))
    if m.detail:
        for x, y, a, b, h in ((-9.2, -15.8, 2.2, 1, 1.2), (-7.6, -13.2, 1.3, 1.7, 1.6),
                              (-3.1, -13, 2.4, 1, 1), (-5.3, -16.2, 1, 1.4, 1.9),
                              (2.8, -16.2, 1.7, 1.3, 1.1)):
            m.box(x, y, TERRACE, a, b, h, metal("949d9f"), bottom=False)
        for x in (-2.4, -.6):
            m.column(x, -15.7, TERRACE+2.1, .62, .15, "4d565a", 10)


def build(m):
    body(m)
    conservatory(m)
    rooftop(m)
    ninth, f = m.wall(SE, NE), m.wall(NE, NW)
    east = [(1.6+3.67*i, 1.6+3.67*(i+1)) for i in range(9)]
    # Four original bays, the wider entrance, then five bays of the 1927 wing.
    cuts = [1.6+3.55*i for i in range(5)]
    west = [cuts[-1]+4.3]
    pitch = (f.length-1.6-west[0])/5
    west += [west[0]+pitch*i for i in range(1, 6)]
    cuts += west
    street(ninth, east, 1, 4, (1, 2, 3, 5, 6, 7, 8))
    street(f, list(zip(cuts, cuts[1:])), 0, 4, ())
    canopy(f, sum(cuts[4:6])/2, 3.75, 3.15, 4.75, 1.05)
    canopy(ninth, sum(east[4])/2, 3.35, 2.3, 1.7, .8)
