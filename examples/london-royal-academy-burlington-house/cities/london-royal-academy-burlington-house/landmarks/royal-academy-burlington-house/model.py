"""Burlington House, Piccadilly. Street range, forecourt, old house and galleries.

Local origin is the middle of the forecourt. Piccadilly is on negative Y and
runs about three degrees off the courtyard axis. The separate building at
6 Burlington Gardens and the bridge to it are left out.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, lit, metal, rectangle, setts, standing_seam, window


def street(x):
    return -40.0 - .0553*x


PLACE = dict(
    name="Royal Academy of Arts, Burlington House", at=[-0.1392981, 51.5088142], angle=30.4,
    group="attraction", view=[0, 12, 8, 17.75, 52, -8], detail=70,
    replace=[
        [[-32.9, street(-32.9)], [32.9, street(32.9)], [32.9, -25.6], [-32.9, -25.6]],
        [[-32.9, -25.6], [-18.65, -25.6], [-18.65, 24], [-32.9, 24]],
        [[18.65, -25.6], [32.9, -25.6], [32.9, 24], [18.65, 24]],
        [[-32.9, 26.5], [32.9, 26.5], [32.9, 49.5], [-32.9, 49.5]],
        [[-36.9, 49.5], [38, 49.5], [38, 91.4], [-40.1, 91.4]],
    ],
    lot=dict(surface="plaza", ground=[
        [-33.9, street(-33.9)-1.5], [33.9, street(33.9)-1.5], [33.9, 48.5], [39, 48.5],
        [39, 92.4], [-41.2, 92.4], [-37.9, 48.5], [-33.9, 48.5]]))

STONE = ashlar("d6cbb6")
RUSTIC = ashlar("c8bca6")
OLD = ashlar("cbbda3")
TRIM = "e6dfcf"
SHADE = "a59a87"
JOINT = "ada18c"
PINK = "b58f80"
GLASS = glass("39454f")
GLOW = window("f1c27c")
SLATE = standing_seam("676966")
LEAD = standing_seam("929089")
ROOFGLASS = glass("74868a")
STOCK = brick("837a6c")
RED = "a4644e"
IRON = metal("2d3135")
PAVE = setts("a39c92")


def occupied(face, bay, floor):
    return (face*7 + bay*5 + floor*11 + bay*floor*3) % 17 < 3


def pane(face, bay, floor):
    return GLOW if occupied(face, bay, floor) else GLASS


def bar(m, w, s, z, wide, deep, h, tint, out=0.):
    """Upright member with neither end drawn."""
    m.box(*w.xy(s, out), z, wide, deep, h, tint, w.angle, top=False, bottom=False)


def band(m, w, z, h, out, tint=TRIM, a=0., b=None):
    b = w.length if b is None else b
    m.box(*w.xy((a+b)/2, out/2), z, b-a, out, h, tint, w.angle)


def urn(m, x, y, z, k=1.):
    if m.detail:
        m.lathe(x, y, [(.2*k, z), (.42*k, z+.5*k), (.13*k, z+.85*k), (0, z+1.75*k)], TRIM, 5)
    else:
        m.column(x, y, z, .36*k, 1.75*k, TRIM, 3, 0, False)


def parapet(m, w, z, stops, urns=True, k=1., a=0., b=None, every=1):
    """Balustrade as a pierced looking panel between stone piers."""
    b = w.length if b is None else b
    m.box(*w.xy((a+b)/2, -.22), z, b-a, .34, 1.12, TRIM, w.angle, bottom=False)
    for i, (s, t) in enumerate(zip(stops, stops[1:])):
        if m.detail:
            w.panel((s+t)/2, z+.26, t-s-.72, .58, "8f8573", .02)
            n = max(2, round((t-s-.72)/.5))
            for j in range(n):
                w.panel(s+.36+(t-s-.72)*(j+.5)/n, z+.26, .2, .58, TRIM, .05)
    for i, s in enumerate(stops):
        if m.detail:
            bar(m, w, s, z, .62, .56, 1.3, TRIM, -.2)
        if urns and (m.detail or i % 2 == 0):
            urn(m, *w.xy(s, -.2), z+1.2, k)


def grand(m, w, bays, face, plain=(), door=(), a=0., b=None, rich=True):
    """Three storeys by Banks and Barry. Each bay is centre and width."""
    b = w.length if b is None else b
    for i, (s, wide) in enumerate(bays):
        g = min(1.4, wide*.42)
        if i in door:
            w.arch(s, .1, 2.3, 4.5, SHADE, .1, 8)
            w.arch(s, .1, 1.75, 4.1, GLASS, .16, 8)
        else:
            if m.detail:
                w.panel(s, 1.15, g+.44, 3.2, TRIM, .06)
                band(m, w, 4.35, .24, .42, TRIM, s-g/2-.4, s+g/2+.4)
            w.panel(s, 1.45, g, 2.7, pane(face, i, 0), .12)
        if m.detail:
            w.panel(s, 6.35, g+.5, .82, SHADE, .1)
            w.panel(s, 7.25, g+.46, 3.05, TRIM, .06)
            band(m, w, 10.3, .2, .45, TRIM, s-g/2-.42, s+g/2+.42)
            if i in plain:
                w.panel(s, 10.68, g+.3, .55, SHADE, .06)
            else:
                m.tri(w.pt(s-g/2-.42, 10.5, .3), w.pt(s+g/2+.42, 10.5, .3), w.pt(s, 11.08, .3), TRIM)
            w.panel(s, 13.1, g+.4, 2.5, TRIM, .06)
        w.panel(s, 7.35, g, 2.8, pane(face, i, 1), .12)
        w.panel(s, 13.3, g-.08, 2.12, pane(face, i, 2), .12)
    joints = sorted({round(s-d/2, 3) for s, d in bays} | {round(bays[-1][0]+bays[-1][1]/2, 3)})
    joints = [min(max(s, a+.3), b-.3) for s in joints]
    for s in joints:
        if m.detail:
            bar(m, w, s, 6.1, .56, .62, 5.5, TRIM, .02)
            bar(m, w, s, 12.75, .5, .36, 3.7, TRIM, .02)
        else:
            w.panel(s, 6.1, .56, 5.5, TRIM, .1)
    if m.detail:
        for z in (1.0, 2.05, 3.1, 4.15):
            w.panel((a+b)/2, z, b-a, .075, JOINT, .035)
        band(m, w, 0, .75, .16, RUSTIC, a, b)
        band(m, w, 11.6, .5, .3, STONE, a, b)
    band(m, w, 5.4, .55, .4, TRIM, a, b)
    band(m, w, 12.1, .5, .75, TRIM, a, b)
    band(m, w, 16.45, .55, .65, TRIM, a, b)
    return joints


def spread(a, b, n):
    d = (b-a)/n
    return [(a+d*(i+.5), d) for i in range(n)]


def hipped(m, x0, y0, x1, y1, z, rise, tint=SLATE):
    """Hip roof with its ridge on the long axis."""
    d = min(x1-x0, y1-y0)/2
    if x1-x0 > y1-y0:
        p, q = (x0+d, (y0+y1)/2, z+rise), (x1-d, (y0+y1)/2, z+rise)
        m.quad((x0, y0, z), (x1, y0, z), q, p, tint)
        m.quad((x1, y1, z), (x0, y1, z), p, q, tint)
        m.tri((x1, y0, z), (x1, y1, z), q, tint)
        m.tri((x0, y1, z), (x0, y0, z), p, tint)
    else:
        p, q = ((x0+x1)/2, y0+d, z+rise), ((x0+x1)/2, y1-d, z+rise)
        m.quad((x1, y0, z), (x1, y1, z), q, p, tint)
        m.quad((x0, y1, z), (x0, y0, z), p, q, tint)
        m.tri((x0, y0, z), (x1, y0, z), p, tint)
        m.tri((x1, y1, z), (x0, y1, z), q, tint)


def stack(m, x, y, z, w, d, h, tint=STONE):
    m.box(x, y, z, w, d, h, tint, bottom=False)
    if m.detail:
        m.box(x, y, z+h-.35, w+.3, d+.3, .22, TRIM)
        for t in (-.3, .3):
            m.column(x+t*w, y, z+h, .17, .7, "a9694f", 5)


def arch_void(m, front, back, half, spring, top):
    """Open carriage arch, its vault and the wall above it, through the range."""
    n = 12 if m.detail else 6
    pts = [(-half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)]
    f, r = front.length/2, back.length/2
    for (s, z), (t, y) in zip(pts, pts[1:]):
        m.quad(front.pt(f+s, z), front.pt(f+t, y), front.pt(f+t, top), front.pt(f+s, top), STONE)
        m.quad(back.pt(r+s, z), back.pt(r+t, y), back.pt(r+t, top), back.pt(r+s, top), STONE)
        m.quad(front.pt(f+t, y), front.pt(f+s, z), back.pt(r-s, z), back.pt(r-t, y), SHADE)
        if m.detail:
            for w, c in ((front, f), (back, r)):
                k = (half+.55)/half
                m.quad(w.pt(c+s, z, .09), w.pt(c+t, y, .09),
                       w.pt(c+t*k, spring+(y-spring)*k, .09), w.pt(c+s*k, spring+(z-spring)*k, .09), TRIM)


def centrepiece(m):
    ring = [(-7, street(-7)), (7, street(7)), (7, -27.2), (-7, -27.2)]
    for q in (-1, 1):
        i, o = 2.6*q, 7*q
        side = [(min(i, o), street(min(i, o))), (max(i, o), street(max(i, o))),
                (max(i, o), -27.2), (min(i, o), -27.2)]
        m.prism(side, 0, 9.7, RUSTIC, cap=False)
    m.prism(ring, 9.7, 22.0, STONE, cap=LEAD)
    front, back = m.wall(ring[0], ring[1]), m.wall(ring[2], ring[3])
    arch_void(m, front, back, 2.6, 6.55, 9.7)
    for j, w in enumerate((front, back)):
        c = w.length/2
        for q in (-1, 1):
            s = c+q*4.85
            if m.detail:
                w.arch(s, .1, 2.0, 4.4, TRIM, .07, 8)
            w.arch(s, .1, 1.5, 4.0, glass("2b3036"), .13, 8 if m.detail else 4)
            w.panel(s, 7.35, 1.35, 2.8, pane(8+j, q+1, 1), .12)
            w.panel(s, 13.3, 1.3, 2.12, pane(8+j, q+1, 2), .12)
            w.arch(s, 17.9, 1.4, 3.0, pane(8+j, q+1, 3), .12, 8 if m.detail else 4)
            band(m, w, 5.4, .55, .4, TRIM, c+q*4.85-2.15, c+q*4.85+2.15)
            for t in (2.95, 6.65):
                bar(m, w, c+q*t, 6.1, .6, .6, 5.5, TRIM, .02)
                bar(m, w, c+q*t, 12.75, .52, .4, 3.7, TRIM, .02)
                bar(m, w, c+q*t, 17.1, .5, .4, 4.4, TRIM, .02)
            if m.detail:
                w.panel(s, 10.75, 1.9, .6, SHADE, .06)
                w.panel(s, 21.25, 1.7, .35, SHADE, .06)
        for i in (-1, 0, 1):
            w.panel(c+i*1.45, 13.1, 1.0, 2.5, pane(8+j, i+1, 4), .1)
            w.arch(c+i*1.45, 17.9, 1.05, 3.1, pane(8+j, i+4, 5), .12, 8 if m.detail else 4)
        if m.detail:
            for i in (-1.5, -.5, .5, 1.5):
                x, y = w.xy(c+i*1.45, .42)
                m.column(x, y, 12.65, .19, 3.3, TRIM, 6, cap=False)
                bar(m, w, c+i*1.45, 17.8, .24, .3, 2.7, TRIM, .02)
            w.panel(c, 17.12, 4.5, .6, SHADE, .06)
            w.box(c, 8.85, .7, .5, 1.1, TRIM, .2)
        band(m, w, 11.6, 1.0, .7)
        band(m, w, 16.45, .6, .6)
        band(m, w, 21.55, .6, .7)
        parapet(m, w, 22.15, [.3, 2.4, c, w.length-2.4, w.length-.3], k=1.15)
    for a, b in ((ring[1], ring[2]), (ring[3], ring[0])):
        w = m.wall(a, b)
        band(m, w, 21.55, .6, .5)
        parapet(m, w, 22.15, [.4, w.length/2, w.length-.4], False)
        if m.detail:
            for t in (.25, .5, .75):
                w.arch(w.length*t, 18.2, 1.5, 2.8, SHADE, .07, 6)
    m.light(0, -34, 5.4, 6.5, "ffd08d")
    for x in (-4.85, 4.85):
        m.light(x, street(x)-.5, 3.6, 3.6, "ffd79c")


def range_and_wings(m):
    for q in (-1, 1):
        def span(p, r, back, dy=.6):
            lo, hi = sorted((q*p, q*r))
            return [(lo, street(lo)+dy), (hi, street(hi)+dy), (hi, back), (lo, back)]
        m.prism(span(7, 29.8, -25.6), 0, 17, STONE, cap=LEAD)
        m.prism(span(24.8, 29.8, -36, 0), 0, 17, STONE, cap=LEAD)
        end = span(29.8, 32.9, -25.6)
        m.prism(end, 0, 9.3, STONE, cap=LEAD)
        w = m.wall(end[0], end[1])
        c = w.length/2
        w.arch(c, .1, 2.0, 4.4, TRIM, .07, 8)
        w.arch(c, .1, 1.5, 4.0, GLASS, .13, 8)
        band(m, w, 5.4, .5, .35)
        w.panel(c, 6.3, 1.5, 2.0, SHADE if q < 0 else pane(3, 7, 1), .1)
        band(m, w, 8.9, .5, .45)
        parapet(m, w, 9.4, [.3, w.length-.3], False)
        # Street elevation. Six bays and a projecting pavilion on each side.
        body = span(7, 24.8, -25.6)
        w = m.wall(body[0], body[1])
        stops = grand(m, w, spread(0, w.length, 6), 1 if q < 0 else 2)
        parapet(m, w, 17, stops)
        pav = span(24.8, 29.8, -36, 0)
        w = m.wall(pav[0], pav[1])
        grand(m, w, [(w.length/2, w.length)], 3 if q < 0 else 4, plain=(0,))
        parapet(m, w, 17, [.35, w.length-.35], k=1.35)
        for a, b in ((pav[1], pav[2]), (pav[3], pav[0])):
            band(m, m.wall(a, b), 16.45, .55, .5)
        # Kerb and railings guard the basement area.
        lo, hi = sorted((q*7.6, q*29.5))
        a, b = (lo, street(lo)-.95), (hi, street(hi)-.95)
        rail(m, a, b)
        # Courtyard, south side.
        a, b = ((18.65, -25.6), (7, -25.6)) if q > 0 else ((-7, -25.6), (-18.65, -25.6))
        w = m.wall(a, b)
        stops = grand(m, w, spread(0, w.length, 3), 5 if q < 0 else 6)
        parapet(m, w, 17, stops)
        stack(m, q*7.75, -26.5, 17, 1.25, 1.7, 3.5)
        # Wings. The north bay stands back and the fifth is an entrance pavilion.
        x0, x1 = sorted((q*18.65, q*32.9))
        south, north = -25.6, 24.
        m.prism([(x0, south), (x1, south), (x1, north), (x0, north)], 0, 17, STONE, cap=LEAD)
        inner = ((q*18.65, north), (q*18.65, south)) if q > 0 else ((q*18.65, south), (q*18.65, north))
        w = m.wall(*inner)
        bays = spread(.3, w.length-.3, 14)
        entry = 4 if q > 0 else 9
        stops = grand(m, w, bays, 11 if q < 0 else 12, plain=(entry,), door=(entry,))
        parapet(m, w, 17, stops)
        if m.detail:
            s, d = bays[entry]
            for t in (-d/2, d/2):
                bar(m, w, s+t, 0, .7, .7, 5.4, RUSTIC, .1)
            for i in (entry-1, entry+1):
                w.panel(bays[i][0], .12, .7, .5, IRON, .2)
        xr = q*17.35
        rail(m, (xr, -23), (xr, 17))
        end = m.wall((x1, north), (x0, north))
        band(m, end, 16.45, .55, .5)
        parapet(m, end, 17, [.35, end.length/2, end.length-.35])
        for f, z in enumerate((1.45, 7.35, 13.3)):
            for i, s in enumerate((3.6, 7.1, 10.6)):
                end.panel(s, z, 1.35, 2.3, pane(13, i+q, f), .1)
        # Plain brick back beside the lane or the neighboring yard.
        outer = ((x0, north), (x0, south)) if q < 0 else ((x1, south), (x1, north))
        w = m.wall(*outer)
        w.panel(w.length/2, .1, w.length-.3, 16.2, STOCK, .06)
        band(m, w, 16.45, .55, .25)
        parapet(m, w, 17, [.35, w.length-.35], False)
        for i, (s, d) in enumerate(spread(1, w.length-1, 10)):
            for f, z in enumerate((1.6, 7.2, 12.9)):
                w.panel(s, z, 1.2, 2.1, pane(14+q, i, f), .12)
        # Slate roofs behind the balustrades.
        hipped(m, x0+1.1, -37 if q < 0 else -38.2, x1-1.1, north-1.1, 17.05, 2.7)
        lo, hi = sorted((q*8.7, q*20))
        hipped(m, lo, street(hi)+2.4, hi, -26.9, 17.05, 2.7)
        for y in (-18, -2.5, 13):
            stack(m, q*(25.8+3.2), y, 17.6, .95, 2.3, 3.1, STOCK)
        if q < 0:
            # The Linnean library is lit from the roof.
            m.box(-13.6, -32.6, 18.9, 5.4, 2.0, 1.2, ROOFGLASS)
        if m.detail:
            m.box(q*22.7, 4, 17.6, 2.0, 3.0, 1.6, metal("9ba1a3"), bottom=False)
            m.box(q*22.7, -9, 17.6, 1.7, 2.2, 1.4, metal("9ba1a3"), bottom=False)


def rail(m, a, b):
    if not m.detail:
        return
    w = m.wall(a, b)
    m.box(*w.xy(w.length/2), 0, w.length, .28, .45, RUSTIC, w.angle, bottom=False)
    for z in (.75, 1.5):
        m.wire(w.pt(0, z), w.pt(w.length, z), .035, IRON)
    n = int(w.length/1.15)
    for i in range(n+1):
        m.wire(w.pt(w.length*i/n, .45), w.pt(w.length*i/n, 1.68), .03, IRON)


def figure(m, x, y, z):
    m.box(x, y, z, .8, .5, .3, TRIM, bottom=False)
    m.column(x, y, z+.3, .24, .95, "bfb5a3", 6, .3, cap=False)
    m.column(x, y, z+1.25, .3, .3, "bfb5a3", 6, .1, cap=False)
    m.column(x, y, z+1.5, .15, .32, "bfb5a3", 5, .12)


def house(m):
    front, inset, back = 26.5, 30.5, 49.6
    side = 19.5
    m.prism([(-12.2, inset), (12.2, inset), (12.2, back), (-12.2, back)], 0, 17.4, OLD, cap=LEAD)
    w = m.wall((-12.2, inset), (12.2, inset))
    bays = spread(0, 24.4, 7)
    # Ground floor arcade stands forward, with a terrace on its roof.
    ring = [(-12.2, 27.5), (12.2, 27.5), (12.2, inset), (-12.2, inset)]
    m.prism(ring, 0, 5.0, RUSTIC)
    p = m.wall(ring[0], ring[1])
    for i, (s, d) in enumerate(bays):
        p.arch(s, .1, 1.9, 3.7, window("d9ab6d") if i in (2, 3, 4) else glass("30363b"), .12, 8 if m.detail else 4)
        if m.detail:
            p.arch(s, .1, 2.35, 4.0, SHADE, .06, 8)
            p.box(s, 3.75, .45, .3, .7, TRIM, .15)
        w.panel(s, 6.7, 1.3, 2.75, pane(20, i, 1), .12)
        if m.detail:
            w.panel(s, 6.5, 1.75, 3.1, TRIM, .06)
            band(m, w, 9.6, .18, .4, TRIM, s-1.05, s+1.05)
            if i % 2:
                m.tri(w.pt(s-1.05, 9.78, .28), w.pt(s+1.05, 9.78, .28), w.pt(s, 10.4, .28), TRIM)
            else:
                w.panel(s, 9.78, 1.5, .38, TRIM, .28)
        # Seven niches with small abstract figures.
        w.arch(s, 13.15, 1.3, 3.0, "8d8170", .11, 8 if m.detail else 4)
        if m.detail:
            w.arch(s, 13.0, 1.65, 3.3, TRIM, .06, 8)
            figure(m, *w.xy(s, .3), 13.2)
    for i in range(8):
        s = min(max(24.4*i/7, .3), 24.1)
        bar(m, w, s, 5.6, .52, .56, 5.4, TRIM, .05)
        bar(m, w, s, 12.4, .5, .56, 4.2, PINK, .05)
        if m.detail:
            bar(m, p, s, 0, .5, .4, 4.6, TRIM, .02)
    band(m, p, 4.6, .45, .4)
    parapet(m, p, 5.05, [24.4*i/7 for i in range(8)], False)
    # Broad hood on brackets over the three middle doors.
    p.box(12.2, 4.25, 10.4, 1.7, .22, TRIM, .85)
    for z, h, out in ((11.0, .5, .35), (11.5, .5, .75), (16.6, .8, .75)):
        band(m, w, z, h, out)
    parapet(m, w, 17.4, [24.4*i/7 for i in range(8)], False)

    for q in (-1, 1):
        x0, x1 = sorted((q*12.2, q*side))
        m.prism([(x0, front), (x1, front), (x1, back), (x0, back)], 0, 17.9, OLD, cap=LEAD)
        walls = [m.wall((x0, front), (x1, front)),
                 m.wall((x1, front), (x1, back)), m.wall((x0, back), (x0, front))]
        for j, w in enumerate(walls):
            band(m, w, 4.95, .55, .3)
            band(m, w, 11.4, .6, .65)
            band(m, w, 17.1, .8, .7)
            n = 2 if j == 0 else 5
            parapet(m, w, 17.9, [.35+(w.length-.7)*i/n for i in range(n+1)], False)
        w, c = walls[0], 3.65
        w.panel(c, 1.35, 1.5, 2.6, pane(21, q+1, 0), .12)
        # Three part Venetian window, then an open loggia above it.
        for z, dark in ((6.4, pane(22, q+1, 1)), (13.0, glass("2f3439"))):
            w.arch(c, z, 1.45, 3.7, dark, .12, 8 if m.detail else 4)
            for t in (-1.35, 1.35):
                w.panel(c+t, z, .8, 2.55, dark, .12)
            if m.detail:
                w.arch(c, z-.1, 1.85, 4.0, TRIM, .06, 8)
                for t in (-1.9, -.85, .85, 1.9):
                    bar(m, w, c+t, z, .22, .26, 2.6, PINK if z > 10 else TRIM, .1)
                w.panel(c, z-.75, 3.9, .6, SHADE, .06)
        for t in (.4, 1.35, 5.95, 6.9):
            bar(m, w, t, 5.6, .5, .4, 5.7, TRIM, .02)
            bar(m, w, t, 12.1, .5, .4, 4.9, TRIM, .02)
        if m.detail:
            for z in (.9, 1.9, 2.9, 3.9):
                w.panel(c, z, 7.3, .08, JOINT, .035)
            band(m, w, 0, .7, .15, RUSTIC)
        # Inner return, with a further niche and figure.
        w = m.wall((-12.2, inset), (-12.2, front)) if q < 0 else m.wall((12.2, front), (12.2, inset))
        w.arch(2, 13.15, 1.3, 3.0, "8d8170", .1, 8 if m.detail else 4)
        w.panel(2, 6.7, 1.2, 2.75, SHADE, .1)
        if m.detail:
            figure(m, *w.xy(2, .32), 13.2)
        w = walls[1] if q > 0 else walls[2]
        for i, (s, d) in enumerate(spread(1, w.length-1, 5)):
            for f, z in enumerate((6.7, 13.2)):
                if z > 12:
                    w.panel(s, z, 1.2, 2.2, pane(24+q, i, f), .1)
        # Lower service links between the old house and the boundary.
        a, b = sorted((q*side, q*32.9))
        m.prism([(a, 27.6), (b, 27.6), (b, back), (a, back)], 0, 11.4, STOCK, cap=LEAD)
        w = m.wall((a, 27.6), (b, 27.6))
        band(m, w, 10.9, .5, .3)
        for i, (s, d) in enumerate(spread(.5, w.length-.5, 4)):
            for f, z in enumerate((1.4, 6.4)):
                w.panel(s, z, 1.2, 2.4, pane(26+q, i, f), .1)
        hipped(m, a+.8, 28.6, b-.8, back-1, 11.45, 1.9)
    # Upper galleries of 1991: daylight strips in a low lead roof.
    for y in (35.6, 41.2, 46.3):
        m.prism(rectangle(0, y, 21, 3.7), 17.4, 18.25, LEAD, cap=ROOFGLASS, roof=rectangle(0, y, 19.6, 1.7))
    for x in (-15.8, 15.8):
        m.box(x, 42, 17.9, 2.6, 6.5, 1.5, metal("a4a8a6"), bottom=False)
        stack(m, x, 34, 17.9, 1.0, 2.2, 2.2, OLD)
    # Flagstaff. A plain flag carries no device.
    m.column(0, 31.4, 17.4, .1, 9.6, "eeeae0", 5 if m.detail else 3, .06)
    for a, b in (((.08, 31.4), (2.3, 31.1)), ((2.3, 31.1), (.08, 31.4))):
        m.quad((*a, 25.3), (*b, 25.2), (*b, 26.6), (*a, 26.7), "a94a44")


def toplit(m, x0, y0, x1, y1, z, rise=1.7, tint=SLATE):
    """A gallery roof: slopes on four sides and a long glazed lantern."""
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    e = min(w, d)*.29
    top = rectangle(cx, cy, w-2*e, d-2*e)
    m.prism(rectangle(cx, cy, w, d), z, z+rise, tint, roof=top, cap=False)
    m.prism(top, z+rise, z+rise+.55, "b9b4a8", cap=False)
    r = min(w, d)-2*e
    hipped(m, cx-w/2+e, cy-d/2+e, cx+w/2-e, cy+d/2-e, z+rise+.55, r*.24, ROOFGLASS)
    if m.detail:
        long = w > d
        span = (w if long else d)-2*e
        for i in range(1, 6):
            t = -span/2+r/2+(span-r)*(i-1)/4
            for q in (-1, 1):
                a = (cx+t, cy+q*r/2) if long else (cx+q*r/2, cy+t)
                b = (cx+t, cy) if long else (cx, cy+t)
                m.wire((*a, z+rise+.6), (*b, z+rise+.6+r*.24), .045, "d8d8d0")


def galleries(m):
    south, north, top = 49.6, 85.6, 14.2
    west = lambda y: -36.9-(y-49.5)*.0764
    outline = [(west(south), south), (38, south), (38, north), (west(north), north)]
    m.prism(outline, 0, top, STOCK, cap=LEAD)
    for j, (w, n) in enumerate(((m.wall(outline[1], outline[2]), 5),
                                (m.wall(outline[2], outline[3]), 10),
                                (m.wall(outline[3], outline[0]), 5))):
        band(m, w, top-.7, .75, .4, "6e6256")
        for z in (7.6, 9.2, 11.6):
            w.panel(w.length/2, z, w.length, .26, RED, .05)
        d = w.length/n
        for i in range(n+1):
            s = min(max(i*d, .5), w.length-.5)
            bar(m, w, s, 0, .95, .7, top-.7, STOCK, .15)
        for i in range(n):
            for t in (.27, .5, .73) if m.detail else (.5,):
                s = (i+t)*d
                if not m.detail:
                    w.panel(s, 9.9, 1.0, 1.0, "3a3c3d", .1)
                    continue
                for r, out, tint in ((.62, .1, "b9a78c"), (.42, .14, glass("2b2f33"))):
                    ring = [w.pt(s+r*cos(pi*k/4), 10.4+r*sin(pi*k/4), out) for k in range(8)]
                    for k in range(1, 7):
                        m.tri(ring[0], ring[k], ring[k+1], tint)
            if m.detail:
                for k in range(8):
                    w.panel((i+.13+.105*k)*d, top-1.35, .42, .6, "5d5248", .07)
    # Front, middle and back rows of rooms. The hall sits on the center line.
    for x0, x1 in ((-36, -21.6), (-20.8, -6.4), (6.4, 20.8), (21.6, 37)):
        toplit(m, x0, 50.6, x1, 58.4, top)
    m.box(0, 54.5, top, 10.8, 7.4, 1.5, OLD, top=LEAD, bottom=False)
    toplit(m, -5, 51.2, 5, 57.8, top+1.5, .5, LEAD)
    toplit(m, -34.6, 59.4, -9, 72.4, top, 2.2)
    toplit(m, 9, 59.4, 34.6, 72.4, top, 2.2)
    for x0, x1 in ((-38, -24), (-23.2, -9), (9, 23), (23.8, 37)):
        toplit(m, x0, 74.2, x1, 84.4, top, 1.9)
    # Vaulted room in the middle of the back row.
    prev = None
    n = 8 if m.detail else 4
    for i in range(n+1):
        a = pi*i/n
        p = (-7.8*cos(a), top+3.1*sin(a))
        if prev:
            tint = ROOFGLASS if i in (n//4+1, n-n//4) else LEAD
            m.quad((prev[0], 74.2, prev[1]), (prev[0], 84.4, prev[1]), (p[0], 84.4, p[1]), (p[0], 74.2, p[1]), tint)
            m.tri((prev[0], 74.2, prev[1]), (p[0], 74.2, p[1]), (0, 74.2, top), STOCK)
            m.tri((p[0], 84.4, p[1]), (prev[0], 84.4, prev[1]), (0, 84.4, top), STOCK)
        prev = p
    # Octagonal hall under an eight sided glazed dome.
    x, y = 0, 65.9
    m.column(x, y, top, 7.5, 2.7, OLD, 8, phase=pi/8, cap=LEAD)
    m.column(x, y, top+2.7, 7.75, .4, TRIM, 8, phase=pi/8)
    steps = 5 if m.detail else 3
    prof = [(6.6*cos(pi*.46*i/steps), top+3.1+5.0*sin(pi*.46*i/steps)) for i in range(steps+1)]
    for (r, z), (s, t) in zip(prof, prof[1:]):
        m.column(x, y, z, r, t-z, ROOFGLASS, 8, s, False, phase=pi/8)
        if m.detail:
            for k in range(8):
                a = pi/8+k*pi/4
                m.wire((x+r*cos(a), y+r*sin(a), z+.03), (x+s*cos(a), y+s*sin(a), t+.03), .13, "dadcd5")
    m.column(x, y, prof[-1][1], 1.05, .6, LEAD, 8, phase=pi/8)
    # Roof plant along the north parapet.
    for x, w in ((-30.5, 3.4), (-16, 2.6), (15.6, 3.0), (30, 2.6)):
        m.box(x, 73.3, top, w, 1.5, 2.0, metal("a5aaa9"), bottom=False)
    # Low studios of the Schools, below the blank north wall.
    m.prism([(-40.1, north), (38, north), (38, 91.4), (-40.1, 91.4)], 0, 4.3, STOCK, cap=False)
    m.quad((38, 91.4, 4.3), (-40.1, 91.4, 4.3), (-40.1, 88.6, 7.1), (38, 88.6, 7.1), LEAD)
    m.quad((38, 88.6, 7.1), (-40.1, 88.6, 7.1), (-40.1, north, 7.4), (38, north, 7.4), LEAD)
    for x, o in ((38, 1), (-40.1, -1)):
        pts = [(x, north, 4.3), (x, 91.4, 4.3), (x, 88.6, 7.1), (x, north, 7.4)]
        m.quad(*(pts if o > 0 else pts[::-1]), STOCK)
    w = m.wall((38, 91.4), (-40.1, 91.4))
    for i, (s, d) in enumerate(spread(1, w.length-1, 11)):
        w.panel(s, 1.2, 4.2, 1.9, pane(30, i, 0), .08)
        def slope(t, k):
            q = w.pt(s+t, 4.3+2.8*k+.07, -2.8*k+.05)
            return q
        m.quad(slope(-2.2, .14), slope(2.2, .14), slope(2.2, .86), slope(-2.2, .86), ROOFGLASS)


def courtyard(m):
    m.box(0, 0, 0, 33.4, 48.5, .07, PAVE, bottom=False)
    m.box(0, 2, .07, 13.0, 43.5, .03, "c1b9ab", bottom=False)
    # Blank plinth. The bronze on it is a later artwork, so it is left out.
    m.box(0, 5, .1, 4.4, 4.4, .3, TRIM, bottom=False)
    m.box(0, 5, .4, 3.2, 3.2, .3, TRIM, bottom=False)
    m.box(0, 5, .7, 1.75, 1.75, 2.6, TRIM, bottom=False)
    if m.detail:
        m.box(0, 5, 3.3, 2.15, 2.15, .3, TRIM)
    for x in (-15.3, 15.3):
        for y in (-20, -4, 12):
            if m.detail:
                m.column(x, y, .07, .09, 3.6, IRON, 5)
                m.column(x, y, 3.67, .2, .5, lit("ffd9a0"), 5, .28)
            m.light(x, y, 3.9, 6.5, "ffcf90")
    for x in (-9, 0, 9):
        m.light(x, 26.5, 3.0, 4.8, "ffcb88")


def build(m):
    courtyard(m)
    centrepiece(m)
    range_and_wings(m)
    house(m)
    galleries(m)
