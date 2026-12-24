"""211 Seventh, formerly Southwest Tower · Austin, Texas.

Local +X follows East 7th Street toward San Jacinto. Zero is the terrain at
the place point. Lidar elevations are 2017 survey values less 153.6 m.
"""
from art import brick, glass, metal, rectangle, turf, warm, window
from details import shrub

PLACE = dict(name="211 Seventh", at=[-97.7406936, 30.2682093], angle=-17.4435,
             group="building", order=90, view=[1, 1, 18, 18.35, 38, 246],
             detail=67, replace=[[0, 0, 3, 3]], anchor=[-16.7, 7.4, 60])

BUFF = brick("cdbb98")
TRIM = "d6c6a6"
SHADE = "b9a785"
PANE = glass("3f3a35")
FRAME = metal("37322e")
ROOF = "e3e1d8"
DECK = "c4bca5"
STUCCO = "cbb990"
BASE = "b2916f"
DARK = "3a342d"

# Tower: outside of the projecting top storey, from roof returns.
W, S, E, N = -42.5, -3.9, 9.05, 18.65
TOP, TERRACE = 51.2, 49.6
RISE = 3.73
SECOND = TOP-12*RISE           # bottom of the second storey's spandrel
SHAFT, GLAZED = .45, .98       # the shaft and glass lie inside the crown
LOW = -4.6                     # buried under the falling side streets
CORNER, PIER = 2.05, 1.65


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def tower_ring(inset):
    return rect(W+inset, S+inset, E-inset, N-inset)


def band(m, w, a, b, z0, z1, h, back, paint, out=0, top=None):
    """A spandrel between two points on a wall, which may follow a ramp."""
    p = [w.pt(a, z0, out), w.pt(b, z1, out), w.pt(b, z1+h, out), w.pt(a, z0+h, out)]
    q = [w.pt(a, z0, back), w.pt(b, z1, back), w.pt(b, z1+h, back), w.pt(a, z0+h, back)]
    m.quad(*p, paint)
    m.quad(p[3], p[2], q[2], q[3], top or paint)
    m.quad(q[0], q[1], p[1], p[0], paint)


def upright(m, w, s, width, z, top, out, back, paint, lower=None):
    """Three visible sides of a pier. 'lower' tapers its foot into the wall."""
    a, b = s-width/2, s+width/2
    o = out if lower is None else lower
    for (u, i, j), (v, k, l) in (((a, o, out), (b, o, out)),
                                 ((a, back, back), (a, o, out)),
                                 ((b, o, out), (b, back, back))):
        m.quad(w.pt(u, z, i), w.pt(v, z, k), w.pt(v, top, l), w.pt(u, top, j), paint)


def bays(index, length):
    """Openings between piers: six equal bays, or narrow-wide-narrow ends."""
    if index in (0, 2):
        pitch = (length-CORNER)/6
        centres = [CORNER/2+pitch*j for j in range(1, 6)]
    else:
        centres = [CORNER+3.4+PIER/2, length-CORNER-3.4-PIER/2]
    stops = [CORNER]+[v for c in centres for v in (c-PIER/2, c+PIER/2)]+[length-CORNER]
    return centres, list(zip(stops[::2], stops[1::2]))


def occupied(face, floor, bay):
    return (face*17+floor*floor*5+floor*3+bay*11+bay*floor*7) % 9 in (0, 4)


def tower(m):
    glazed = tower_ring(GLAZED)
    m.sides(glazed, LOW, glazed, TOP-RISE, PANE)
    walls = m.walls(tower_ring(0))
    for i, w in enumerate(walls):
        centres, openings = bays(i, w.length)
        inner = GLAZED+.02, w.length-GLAZED-.02
        # Spandrels run behind the slightly prouder brick piers.
        for k in range(11):
            z = SECOND+k*RISE
            if i == 0 and z+1.2 < 19.4:       # the annex covers the east half
                spans = [(inner[0], 21.9)]
            else:
                spans = [inner]
            for a, b in spans:
                band(m, w, a, b, z, z, 1.2, -GLAZED, TRIM, -SHAFT-.13, SHADE)
        for c in centres:
            upright(m, w, c, PIER, LOW, 42.55, -SHAFT, -GLAZED, BUFF)
            upright(m, w, c, PIER, 42.55, 43.6, 0, -GLAZED, SHADE, lower=-SHAFT)
            upright(m, w, c, PIER, 43.6, TOP-RISE, 0, -GLAZED, BUFF)
        for j, (a, b) in enumerate(openings):
            blank = i == 0 and j in (2, 3)     # service core on the rear wall
            if blank:
                w.panel((a+b)/2, 14, b-a, 33.45, BUFF, -SHAFT-.11)
                continue
            # Sloped brick soffit above the ground-floor windows.
            if i != 0 or j == 0:
                z, edge = SECOND-.95, -SHAFT-.13
                m.quad(w.pt(a, z, -GLAZED+.02), w.pt(b, z, -GLAZED+.02),
                       w.pt(b, SECOND, edge), w.pt(a, SECOND, edge), SHADE)
            panes = 5 if b-a > 5 else 3
            step = (b-a)/panes
            for k in range(11):
                z = SECOND+k*RISE+1.2
                if occupied(i, k, j) and not (i == 0 and z < 19.4 and j > 1):
                    # One or two rooms, never the entire opening.
                    n = 1+(k+j) % 2
                    first = (2*k+j+i) % (panes-n+1)
                    w.panel(a+step*(first+n/2), z, step*n-.08, RISE-1.2,
                            window(("d3b27b", "c5aa82", "d9bd8e")[(k+j) % 3]), -GLAZED+.035)
            if m.detail:
                for p in range(panes+1):
                    s = min(b-.05, max(a+.05, a+p*step))
                    w.panel(s, LOW, .09, TOP-RISE-LOW, FRAME, -GLAZED+.07)
    # Paired corner piers have a shallow notch down the arris in close views.
    for sx in (0, 1):
        for sy in (0, 1):
            def block(inset):
                x0, x1 = (W+inset, W+CORNER) if not sx else (E-CORNER, E-inset)
                y0, y1 = (S+inset, S+CORNER) if not sy else (N-CORNER, N-inset)
                r = rect(x0, y0, x1, y1)
                if not m.detail:
                    return r
                k = sy*2+(sx if not sy else 1-sx)
                x, y = r[k]
                dx, dy = (.3 if not sx else -.3), (.3 if not sy else -.3)
                turn = [(x, y+dy), (x+dx, y+dy), (x+dx, y)]
                return r[:k]+(turn if k in (0, 2) else turn[::-1])+r[k+1:]
            lower, upper = block(SHAFT), block(0)
            m.prism(lower, LOW, 42.55, BUFF, cap=False)
            m.prism(lower, 42.55, 43.6, SHADE, cap=False, roof=upper)
            m.prism(upper, 43.6, TOP-RISE, BUFF, cap=False)
    # Deep blank band and parapet. A ring leaves the roof visibly recessed.
    outer, inner = tower_ring(0), tower_ring(.42)
    m.sides(outer, TOP-RISE, outer, TOP, TRIM)
    for a, b, c, d in zip(outer, outer[1:]+outer[:1], glazed[1:]+glazed[:1], glazed):
        m.quad((*d, TOP-RISE), (*c, TOP-RISE), (*b, TOP-RISE), (*a, TOP-RISE), SHADE)
    m.cap(outer, TOP, TRIM, holes=[inner])
    m.sides(inner[::-1], TERRACE, inner[::-1], TOP, SHADE)
    m.cap(inner, TERRACE, ROOF)


def rooftop(m):
    # Stepped lift and plant enclosure, with the cooling tower to its north.
    plan = [(-20.5, -.7), (-11.1, -.7), (-11.1, 2.45), (-7.4, 2.45),
            (-7.4, 7.7), (-26.2, 7.7), (-26.2, 2.45), (-20.5, 2.45)]
    m.prism(plan, TERRACE, 55.2, STUCCO, ROOF)
    teal = metal("8fa5a5")
    m.box(-15.8, 12.3, TERRACE+.5, 9, 5.2, 1.5, "4d5553", top=False)
    m.box(-15.8, 12.3, TERRACE+2, 9.3, 5.5, 3.5, teal, bottom=False)
    for x in (-18.1, -13.5):
        m.column(x, 12.3, TERRACE+5.5, 1.95, .5, teal, 16 if m.detail else 8, cap="394446")
        if m.detail:
            for a in (0, 1.5708):
                m.box(x, 12.3, TERRACE+6.01, 3.4, .26, .05, "aebbba", a+.5, bottom=False)
            m.column(x, 12.3, TERRACE+6.02, .4, .12, "aebbba", 8)
    for j in range(5):
        x = -35.7+j*2.15
        m.box(x, -.7, TERRACE+.25, 1.4, 1.7, 1.2, metal("b7b8b1"), bottom=False)
        if m.detail:
            m.column(x, -.7, TERRACE+1.45, .52, .07, "535c5b", 8)
    if m.detail:
        for x, y, w, d, h in ((-29.6, 5.2, 1.1, 1.1, 1.2), (-4.1, 3.7, 1, 1, .8),
                              (-1.4, 9.9, .7, .7, .7), (3.6, 1.6, .8, .8, .6)):
            m.box(x, y, TERRACE, w, d, h, "b9bab2", bottom=False)
        m.beam((-7.4, 5.2, TERRACE+.35), (-4.1, 3.7, TERRACE+.35), .2, "c9c9c2", 5)
    m.wire((-9.2, 6.4, 55.2), (-9.2, 6.4, 60.4), .05, "777d7c")


def street(m):
    """Lobby and shopfront details follow the grade along East 7th."""
    w = m.walls(tower_ring(0))[2]
    _, openings = bays(2, w.length)
    for j, (a, b) in enumerate(openings):
        # Wall two runs west, so the grade falls as its bay number rises.
        ground = 1.88-.4*j
        c = (a+b)/2
        if j in (2, 3):
            w.panel(c, ground+.1, 2.6, 2.7, warm("9c7650"), -GLAZED+.04)
        elif j in (0, 5):
            w.panel(c+1.2, ground+.7, 2.2, 2.2, window("b79867"), -GLAZED+.04)
        if m.detail:
            w.panel(c, ground+2.95, b-a, .13, FRAME, -GLAZED+.09)
            if j not in (2, 3):
                band(m, w, a, b, ground-.6, ground-.6, 1, -GLAZED, SHADE, -.7)
            else:
                for u in (-1.35, 0, 1.35):
                    w.panel(c+u, ground, .12, 2.95, FRAME, -GLAZED+.1)
                x, y = w.xy(c, -.3)
                m.light(x, y, 5, 4.2, "ffc78c")
    # Lower-level doors on Brazos.
    w = m.walls(tower_ring(0))[3]
    _, openings = bays(3, w.length)
    a, b = openings[1]
    w.panel((a+b)/2, -1.2, 2.4, 2.6, window("a98a60"), -GLAZED+.04)


def annex(m):
    x0, y0, x1, y1, roof = -20.6, -21.1, 8.5, S+GLAZED, 19.3
    ring = rect(x0, y0, x1, y1)
    m.sides(ring, LOW, ring, roof+.35, BUFF)
    inner = rect(x0+.3, y0+.3, x1-.3, y1)
    m.cap(ring, roof+.35, TRIM, holes=[rect(x0+.3, y0+.3, x1-.3, y1-.01)])
    m.sides(inner[::-1], roof, inner[::-1], roof+.35, SHADE)
    m.cap(inner, roof, ROOF)
    south, east, _, west = m.walls(ring)
    # Rear windows are kept simple because no street view confirms every bay.
    for k in range(4):
        z = 1.9+k*4.1
        for j, s in enumerate((17.6, 24.5)):
            south.panel(s, z, 5.2, 2.25, PANE, .05)
            if (k+j) % 3 == 1:
                south.panel(s-1.3, z, 1.6, 2.25, window("c9aa77"), .08)
            if m.detail:
                band(m, south, s-2.8, s+2.8, z-.2, z-.2, .2, 0, TRIM, .16)
                for q in (-1.73, 0, 1.73):
                    south.panel(s+q, z, .09, 2.25, FRAME, .11)
    south.panel(5, -2.4, 4, 3.5, metal("6b6257"), .05)
    for s in (9, 13.7):
        east.panel(s, 14.9, 3.6, 2.3, PANE, .05)
        if m.detail:
            east.panel(s, 14.9, .09, 2.3, FRAME, .1)
    if m.detail:
        for j in range(6):
            m.box(-10+j*2.6, -6.2, roof, 1.25, 1, .95, metal("b9bab2"), bottom=False)
        m.box(-12.4, -18.9, roof, .7, .7, .7, "9d9f99", bottom=False)


GW, GS, GE, GN = 9.05, -21.2, 42.1, 16.15
UPPER, LOWER, STOREY = 13.0, 11.65, 2.95       # split-level parking decks
RAMP = (-6.5, 1.8)


def garage(m):
    ring = rect(GW, GS, GE, GN)
    core = rect(GW, GS+.55, GE-.55, GN-.55)
    m.sides(core, LOW, core, LOWER, DARK)
    south, east, north, _ = m.walls(ring)
    # Carry the dark interior up to the higher south deck and along the ramp.
    x, y, r, q = GE-.55, GS+.55, *RAMP
    m.quad((GW, y, LOWER), (x, y, LOWER), (x, y, UPPER), (GW, y, UPPER), DARK)
    m.quad((x, y, LOWER), (x, r, LOWER), (x, r, UPPER), (x, y, UPPER), DARK)
    m.tri((x, r, LOWER), (x, q, LOWER), (x, r, UPPER), DARK)
    for floor in range(6):
        hi, lo = UPPER-floor*STOREY, LOWER-floor*STOREY
        h = 1.5
        def tint(z):
            return STUCCO if z > 3.2 else BASE
        band(m, south, 0, south.length, hi-.5, hi-.5, h, -.55, tint(hi))
        if lo > 0:
            band(m, north, 0, north.length, lo-.5, lo-.5, h, -.55, tint(lo))
        a, b = RAMP[0]-GS, RAMP[1]-GS
        for s, t, p, q in ((0, a, hi, hi), (a, b, hi, lo), (b, east.length, lo, lo)):
            band(m, east, s, t, p-.5, q-.5, h, -.55, tint(lo))
    # Solid bases meet the sloping sidewalks.
    for w, a, b, top in ((north, 0, north.length, 2.5), (east, RAMP[1]-GS, east.length, .1),
                         (south, 0, south.length, -2.1), (east, 0, RAMP[0]-GS, -2.1)):
        w.panel((a+b)/2, LOW, b-a, top-LOW, BASE, .01)
    # Piers stop beneath the continuous parapet and frame wide openings.
    for w, count, level in ((south, 4, UPPER), (east, 5, None), (north, 4, LOWER)):
        for j in range(count+1):
            s = .5+(w.length-1)*j/count
            top = level
            if top is None:
                y = GS+s
                t = min(1, max(0, (y-RAMP[0])/(RAMP[1]-RAMP[0])))
                top = UPPER+(LOWER-UPPER)*t
            upright(m, w, s, 1, LOW, top+.6, .07, -.55, STUCCO)
        if m.detail:
            # Slender security bars pass behind every spandrel.
            n = round(w.length/.82)
            for j in range(1, n):
                w.panel(w.length*j/n, LOW, .075, LOWER-.3-LOW, "8b7859", -.32)
    # Vehicle portals near the tower and midway down San Jacinto.
    north.panel(north.length-4.3, 1.4, 5.6, 2.8, "29251f", .035)
    east.panel(20.4, -1.7, 5.6, 2.9, "29251f", .035)
    for w, s, z in ((north, north.length-4.3, 3.7), (east, 20.4, .75)):
        w.panel(s, z, 1.7, .14, warm("d9a966"), .06)
    # Two open decks, the short cross ramp and their inside parapet faces.
    x0, x1 = GW, GE-.35
    y0, y1 = GS+.35, GN-.35
    a, b = RAMP
    m.quad((x0, y0, UPPER), (x1, y0, UPPER), (x1, a, UPPER), (x0, a, UPPER), DECK)
    m.quad((x0, a, UPPER), (x1, a, UPPER), (x1, b, LOWER), (x0, b, LOWER), DECK)
    m.quad((x0, b, LOWER), (x1, b, LOWER), (x1, y1, LOWER), (x0, y1, LOWER), DECK)
    m.quad((x1, y0, UPPER), (x0, y0, UPPER), (x0, y0, UPPER+1), (x1, y0, UPPER+1), SHADE)
    m.quad((x0, y1, LOWER), (x1, y1, LOWER), (x1, y1, LOWER+1), (x0, y1, LOWER+1), SHADE)
    for c, d, p, q in ((y0, a, UPPER, UPPER), (a, b, UPPER, LOWER), (b, y1, LOWER, LOWER)):
        m.quad((x1, d, q), (x1, c, p), (x1, c, p+1), (x1, d, q+1), SHADE)
    # Stair rooms and the divider appear in both the photo and roof returns.
    m.box(38.05, -1.35, LOWER, 8, 6.3, 14.1-LOWER, STUCCO, top=DECK, bottom=False)
    m.box(26, a, UPPER-.1, 16.1, .3, 1.2, STUCCO, bottom=False)
    m.box(10.25, 9.7, LOWER, 2.4, 5, 2.55, TRIM, top=ROOF, bottom=False)
    m.box(10.05, -18.3, UPPER, 3.1, 5.5, 4.7, BUFF, top=ROOF, bottom=False)
    if m.detail:
        paint = "e9e6da"
        def stripe(x, y, z, length):
            m.quad((x-.06, y, z), (x+.06, y, z), (x+.06, y+length, z), (x-.06, y+length, z), paint)
        for j in range(11):
            x = 13.4+j*2.65
            stripe(x, 10.6, LOWER+.03, 5.1)
            stripe(x, y0+.2, UPPER+.03, 5.1)
            if x < 33:
                stripe(x, -12.2, UPPER+.03, 5.1)
                stripe(x, 2.2, LOWER+.03, 4.6)
    for x, y, z in ((24, 7.6, LOWER), (24, -13.5, UPPER)):
        m.light(x, y, z+3.6, 9, "ffcf98", True)
        if m.detail:
            m.column(x, y, z, .09, 3.6, "5f625f", 6)


def corner_house(m):
    """605 Brazos shares the city's outline, so its low mass stays in place."""
    x0, y0, x1, y1 = -42.5, -21.5, -24.4, -9
    wall, roof = brick("a98b6d"), "80684e"
    eave, ridge, mid = 7.2, 8.75, (y0+y1)/2
    ring = rect(x0, y0, x1, y1)
    m.sides(ring, LOW, ring, eave, wall)
    m.quad((x0, y0, eave), (x1, y0, eave), (x1, mid, ridge), (x0, mid, ridge), roof)
    m.quad((x1, y1, eave), (x0, y1, eave), (x0, mid, ridge), (x1, mid, ridge), roof)
    m.tri((x0, y1, eave), (x0, y0, eave), (x0, mid, ridge), wall)
    m.tri((x1, y0, eave), (x1, y1, eave), (x1, mid, ridge), wall)
    m.box((x1-20.6)/2, -15.3, LOW, -20.6-x1, 12.4, 11.1-LOW, wall, top="b7b1a4", bottom=False)
    west = m.walls(ring)[3]
    for k, z in enumerate((-1.9, 3.1)):
        for j in range(3):
            s = 2.6+j*3.65
            west.panel(s, z, 1.7, 2.35, window("bd9c6b") if j == k else PANE, .05)
            if m.detail:
                west.panel(s, z-.16, 2, .16, TRIM, .1)
    # Narrow planted court between the house and tower.
    m.quad((-42.2, -9, -1.95), (-20.6, -9, -1.2), (-20.6, -3, -.75), (-42.2, -3, -1.85),
           turf("668450"))
    m.box(-42.35, -6.2, LOW, .3, 5.1, 2.45-LOW-1.8, TRIM, bottom=False)
    if m.detail:
        for x in (-38.5, -31, -24):
            shrub(m, x, -7.7, -.9, .8)


def build(m):
    tower(m)
    rooftop(m)
    street(m)
    annex(m)
    garage(m)
    corner_house(m)
