"""The Lexington: bowed green bays between brick piers, an upper loggia and a side court."""
from math import pi, cos, sin
from art import brick, glass, warm, metal, lit, edges
from details import shrub, planter

PLACE = dict(
    name="The Lexington at Market Square",
    at=[-77.0232904, 38.8950366],
    angle=0,
    group="building",
    detail=60,
    replace=[[-.1, -.1, 4, 4]],
    view=[4, 0, 17.5, 19.0, 57, -52],
)

# Tower limits come from the survey outline. The low court fills the west side.
W, E, S, N = -4.93, 15.5, -15.54, 15.3
WEST, COURT_S, SPLIT = -15.77, -14.65, 5.7
FIRST, STOREY = 3.4, 2.8           # floor k starts at level(k)
DECK, WING, ROOF = 6.2, 14.35, 37.02

wall = brick("d8b09c")
joint = "bd9684"
trim = "e2d3bf"
granite = "8b8580"
green = metal("36524e")
dark = glass("6f929a")
shade = glass("58777f")
room = warm("708a8a")
gravel = "aaa79e"
screen = "cdb8a9"
beam = "dccbb2"


def level(k):
    return FIRST + STOREY*(k-2)


def pane(face, floor, col):
    """The same rooms are occupied at both levels of detail."""
    n = (face*47 + floor*29 + col*17 + floor*col*7 + face*floor*5) % 23
    return room if n < 5 else (shade if n % 3 == 0 else dark)


def opening(w, s, z, width, h, paint, lights=2):
    if not w.model.detail:
        w.panel(s, z, width, h, paint, .07)
        return
    w.panel(s, z, width, h, green, .05)
    light = (width-.12*(lights+1))/lights
    for i in range(lights):
        u = s-width/2+.12+light/2+i*(light+.12)
        w.panel(u, z+.1, light, h*.66-.1, paint, .1)
        w.panel(u, z+h*.66+.09, light, h*.34-.19, paint, .1)
    w.box(s, z-.13, width+.24, .2, .13, trim, .05)


def curve(c, width, reach, n=6):
    """Shallow bow in wall coordinates, from one jamb to the other."""
    return [(c-width/2*cos(pi*i/n), reach*sin(pi*i/n)**.8) for i in range(n+1)]


def course(w, z, h, out, bows, paint=trim, ends=0):
    """A string course that swells around each bow."""
    line = [(-ends, out)]
    for c, width, reach in bows:
        line += [(s, d+out) for s, d in curve(c, width+.3, reach)]
    line += [(w.length+ends, out)]
    ring = [w.xy(*p) for p in line] + [w.xy(w.length+ends, -.05), w.xy(-ends, -.05)]
    w.model.prism(ring, z, z+h, paint, bottom=True)


def bow(w, face, c, width, reach, low, high, col):
    m = w.model
    line = curve(c, width, reach)
    ring = [w.xy(*p) for p in line]
    m.prism(ring, level(low)+.1, level(high+1), green, cap=False)
    for f in range(low, high+1):
        for i, (a, b) in enumerate(zip(ring, ring[1:])):
            v = m.wall(a, b)
            v.panel(v.length/2, level(f)+.62, v.length-.17, 1.92,
                    pane(face, f, col+(i+f % 2)//3), .045)
            if m.detail:
                v.panel(v.length/2, level(f)+1.86, v.length-.1, .09, green, .07)
    if m.detail:
        for f in range(low, high+1):
            for a, b in zip(ring, ring[1:]):
                v = m.wall(a, b)
                v.box(v.length/2, level(f)+.3, v.length, .1, .12, green, .04)


def flat_bay(w, face, c, width, low, high, col):
    w.box(c, level(low)+.25, width, .3, level(high+1)-level(low)-.3, green, .1)
    n = 4
    for f in range(low, high+1):
        for i in range(n):
            u = c+width*((i+.5)/n-.5)
            w.panel(u, level(f)+.62, width/n-.17, 1.92, pane(face, f, col+i//2), .3)
            if w.model.detail:
                w.panel(u, level(f)+1.86, width/n-.1, .09, green, .33)


def shopfront(w, c, width):
    """Arched ground-floor opening with a plain fascia. Signs are left blank."""
    m = w.model
    n = 10 if m.detail else 5
    z, spring, top = .25, 4.35, 5.75
    def arc(r, out):
        return [w.pt(c-(width/2+r)*cos(pi*i/n), spring+(top-spring+r)*sin(pi*i/n), out)
                for i in range(n+1)]
    fill, rim = arc(0, .1), arc(.36, .09)
    mid = w.pt(c, spring, .1)
    for a, b in zip(fill, fill[1:]):
        m.tri(mid, b, a, dark)
    if m.detail:
        edge = arc(0, .09)
        for a, b, p, q in zip(edge, edge[1:], rim, rim[1:]):
            m.quad(a, b, q, p, trim)
        for u in (-.25, 0, .25):
            w.panel(c+u*width, spring, .1, (top-spring)*(.84 if u else .98), green, .15)
    w.panel(c, z, width, spring-z, green, .1)
    w.panel(c, 3.25, width-.1, .85, "26322f", .2)
    for u, warmth in ((-.33, room), (0, warm("9a8a68")), (.33, dark)):
        w.panel(c+u*width, z+.35, width*.27, 2.5, warmth, .16)


def facade(w, face, narrow, wide, bays, *, bows=True, hide=None, street=True):
    """Punched windows on the brick field, floors 2 to 11."""
    def covered(f, s):
        return hide and s < hide[0] and level(f) < hide[1]
    for f in range(2, 12):
        if not street and f < 3:
            continue
        col = 0
        for s, width in [(s, 1.2) for s in narrow]+[(s, 2.35) for s in wide]:
            col += 1
            if not covered(f, s):
                opening(w, s, level(f)+.68, width, 1.78, pane(face, f, col),
                        3 if width > 2 else 2)
        if f in (3, 11):
            for c, width in bays:
                for t in (-1, 1):
                    col += 1
                    if not covered(f, c):
                        opening(w, c+t*width*.23, level(f)+.68, 1.5, 1.78,
                                pane(face, f, col))
    if w.model.detail:
        for f in range(2 if street else 4, 12):
            if f in (4, 11):
                continue
            a = hide[0] if hide and level(f) < hide[1] else 0
            w.panel((a+w.length)/2, level(f)+.12, w.length-a, .07, joint, .02)


def loggia(w, face, glazed, open_bays, solid=()):
    """Two-storey top stage. Corner blocks are drawn once by the tower."""
    m = w.model
    z, top, d = level(12), 36.0, 1.35
    gaps = sorted([(c-b/2, c+b/2) for c, b in list(glazed)+list(open_bays)])
    a = d
    for lo, hi in gaps+[(w.length-d, None)]:
        if lo-a > .05:
            w.box((a+lo)/2, z, lo-a, d, top-z, wall, -d/2, top=False)
            w.box((a+lo)/2, top-.42, lo-a+.12, .2, .42, trim, .03)
            if m.detail and lo-a > 1.1:       # paired pilasters
                for u in (a+.24, lo-.24):
                    w.box(u, z+.1, .44, .2, top-z-.5, wall, .07)
        a = hi
    for j, (c, b) in enumerate(glazed):
        w.box(c, z, b, .3, top-z, green, -.22, top=False)
        n = 4 if b > 3 else 2
        for f in (12, 13):
            for i in range(n):
                w.panel(c+b*((i+.5)/n-.5), level(f)+.45, b/n-.18, 1.86,
                        pane(face, f, 3*j+i//2), -.03)
    for j, (c, b) in enumerate(open_bays):
        for f in (12, 13):
            w.panel(c, level(f)+.2, b-.35, 2.1, pane(face, f, 9+j), -d+.06)
        if m.detail:
            w.box(c, z+.95, b, .07, .08, green, -.12)
            for i in range(round(b/.3)):
                w.box(c-b/2+.15+i*.3, z, .045, .045, .95, green, -.12, top=False)


def grown(d):
    return [(W-d, S-d), (E+d, S-d), (E+d, N+d), (W-d, N+d)]


def tower(m):
    plan = grown(0)
    south, east, north, west = m.walls(plan)
    m.prism(plan, -2, level(12), wall, "b9a899")
    # Recessed walls behind the open bays, with one shared corner block each.
    m.prism(grown(-1.35), level(12), 36.0, "b98f7d", cap=False)
    for x in (W+.675, E-.675):
        for y in (S+.675, N-.675):
            m.box(x, y, level(12), 1.35, 1.35, 36-level(12), wall, top=False, bottom=False)
            m.box(x, y, 35.58, 1.49, 1.49, .42, trim, top=False)

    c = east.length/2
    n4, bays = [c-12.9, c-4.05, c+4.05, c+12.9], [(c-8.4, 5.4), (c+8.4, 5.4)]
    facade(east, 0, n4, [c], bays)
    q = south.length/2
    sb = [(q, 3.8)]
    facade(south, 1, [q-8.35, q+8.35], [q-4.7, q+4.7], sb)
    facade(west, 2, n4, [c], bays, hide=(9.9, WING), street=False)
    opening(north, 2.45, level(11)+.68, 1.2, 1.78, pane(3, 11, 1))

    swell = [(b, d, .85) for b, d in bays]
    for k, (b, d) in enumerate(bays):
        bow(east, 0, b, d, .85, 4, 10, 6+2*k)
    bow(south, 1, q, 3.8, .67, 4, 10, 6)
    flat_bay(west, 2, bays[0][0], 5.0, 6, 10, 6)
    flat_bay(west, 2, bays[1][0], 5.0, 4, 10, 8)
    for z, h, out in ((level(4)-.2, .36, .17), (level(11)-.18, .42, .24)):
        course(east, z, h, out, swell, ends=out)
        course(south, z, h, out, [(q, 3.8, .67)])
    # The west belt stops at the taller rear wing.
    west.box((9.6+west.length)/2, level(4)-.2, west.length-9.6, .22, .36, trim, .06)
    west.box(c, level(11)-.18, west.length, .3, .42, trim, .09)
    north.box(q, level(11)-.18, north.length, .3, .42, trim, .09)

    top_open = [(c-12.4, 1.9), (c-4.35, 1.75), (c, 2.7), (c+4.35, 1.75), (c+12.4, 1.9)]
    loggia(east, 0, [(b, 4.4) for b, _ in bays], top_open)
    loggia(south, 1, [(q, 4.2)], [(q-7.6, 1.9), (q-4.4, 1.9), (q+4.4, 1.9), (q+7.6, 1.9)])
    loggia(west, 2, [(b, 4.4) for b, _ in bays], top_open)
    loggia(north, 3, [(2.85, 2.2)], [])
    if m.detail:
        for s in (7.2, 11.2, 15.2):
            north.box(s, level(12)+.1, .8, .2, 4.9, wall, .07)

    # Architrave, frieze and projecting cornice wrap around the sunken roof.
    m.prism(grown(.08), 36.0, 36.42, trim, cap=False, bottom=True)
    m.sides(plan, 36.42, plan, 37.25, wall)
    inner = grown(-.38)
    m.sides(grown(.42), 37.25, grown(.5), 37.72, trim)
    m.cap(grown(.5), 37.72, trim, [inner])
    for (a, b), (d, e) in zip(edges(plan), edges(grown(.42))):
        m.quad((*b, 37.25), (*a, 37.25), (*d, 37.25), (*e, 37.25), trim)
    m.sides(inner[::-1], ROOF, inner[::-1], 37.72, "bfae9d")
    m.cap(inner, ROOF, gravel)
    return east, south, west


def rooftop(m):
    """Screened plant with two open wells on either side of a roofed core."""
    x0, x1, y0, y1, t = .1, 10.1, -10.1, 10.2, .32
    z, top = ROOF, 41.75
    cx, cy = (x0+x1)/2, (y0+y1)/2
    for x in (x0+t/2, x1-t/2):
        m.box(x, cy, z, t, y1-y0, top-z, screen, bottom=False)
    for y in (y0+t/2, -3.3, 3.1, y1-t/2):
        m.box(cx, y, z, x1-x0-2*t, t, top-z, screen, bottom=False)
    m.box(cx, -.1, z, x1-x0-2*t, 6.08, top-z-.3, screen, top=gravel, bottom=False)
    for y, w, d, h, tone in ((6.7, 5.0, 2.9, 2.7, "b9bfba"), (-5.9, 1.6, 4.0, 2.4, "8d9799")):
        x = cx-.6 if y > 0 else cx-2.6
        m.box(x, y, z, w, d, h, tone, bottom=False)
    m.box(cx, 0, top-.3, 1.6, 1.8, .55, "7a8080", bottom=False)
    m.column(cx+2.9, 7.9, z, .38, 42.8-z, metal("a8b0b0"), 8)
    m.box(3.1, -12.7, z, 2.6, .9, .9, "d5d2c8", bottom=False)
    if m.detail:
        for i in range(3):
            for j in (-1, 1):
                m.column(cx-.6+(i-1)*1.55, 6.7+j*.7, z+2.7, .6, .1, "555e60", 10)
        m.box(cx+1.7, 4.6, z, 2.0, 2.2, 2.0, metal("aab3b4"), bottom=False)
        m.box(cx+1, -5.3, z, 1.1, 1.3, 1.5, "a5785a", bottom=False)
        m.box(cx+3, -7.5, z, .9, 1.4, 1.6, "b9bcb4", bottom=False)
        for y in (-13.0, -11.7, -7.4, -6.2, -5, 5.2, 6.4, 7.8, 12.8):
            m.column(11.2, y, z, .28, .75, "d6d7d1", 7)
        for y in (-7.5, -1.2, .1, 2.3, 4.0, 6.5, 9.6):
            m.column(-1.0, y, z, .28, .75, "d6d7d1", 7)


def court(m):
    """Lower rear wing and the terrace behind the D Street wall."""
    low = [(WEST, COURT_S), (W, COURT_S), (W, SPLIT), (WEST, SPLIT)]
    m.prism(low, -2, DECK, wall, "d3c9b6")
    rear = [(WEST, SPLIT), (W, SPLIT), (W, N), (WEST, N)]
    m.prism(rear, -2, WING, wall, gravel)
    cx, width = (WEST+W)/2, W-WEST
    # Parapets have their own exposed tops and leave the roof visible.
    m.box(cx, SPLIT+.16, WING, width, .32, .55, trim, bottom=False)
    m.box(cx, N-.16, WING, width, .32, .55, trim, bottom=False)
    m.box(WEST+.16, (SPLIT+N)/2, WING, .32, N-SPLIT-.64, .55, trim, bottom=False)
    rear_wall = m.wall((WEST, SPLIT), (W, SPLIT))
    for f in (3, 4, 5):
        for i, s in enumerate((2.6, 7.6)):
            opening(rear_wall, s, level(f)+.68, 2.35, 1.78, pane(4, f, i), 3)

    street = m.wall((WEST, COURT_S), (W, COURT_S))
    street.box(width/2, DECK, width, .34, .85, wall, -.17, top=trim)
    street.box(width/2, DECK-.4, width, .24, .34, trim, .08)
    street.panel(3.0, 0, 4.1, 3.3, "465150", .06)     # estimated service opening
    for i, s in enumerate((6.8, 9.2)):
        opening(street, s, .95, 1.5, 1.9, pane(4, 1, i+2))
        opening(street, s, level(2)+.5, 1.5, 1.6, pane(4, 2, i))
    opening(street, 3.0, level(2)+.5, 2.35, 1.6, pane(4, 2, 5), 3)

    # Pergola on brick piers, visible over the street wall.
    xs = [WEST+1.0, WEST+3.8, WEST+6.6, W-1.4]
    for x in xs:
        for y in (-13.7, -9.4):
            m.box(x, y, DECK, .55, .55, 2.55, wall, top=False, bottom=False)
    for y in (-13.7, -9.4):
        m.box(cx-.1, y, DECK+2.55, width-1.0, .24, .3, beam)
    for i in range(13 if m.detail else 7):
        x = WEST+.7+i*(width-1.6)/(12 if m.detail else 6)
        m.box(x, -11.55, DECK+2.85, .14, 5.3, .22, beam, bottom=False)
    for x, y in ((-11.6, -5.9), (-8.4, -7.0), (-12.6, -2.5)):
        m.column(x, y, DECK+2.15, 1.55, .62, "a9c650", 8, .08)
        if m.detail:
            m.column(x, y, DECK, .05, 2.2, "8b6a4a", 5)
            m.column(x, y, DECK+.7, .62, .08, "a67c55", 9)
            for k in range(4):
                a = pi/4+k*pi/2
                m.box(x+cos(a), y+sin(a), DECK, .45, .45, .48, "a67c55", a)
    for x, y, r in ((WEST+.8, -7.3, .75), (WEST+.8, -4.2, .65), (WEST+.9, .4, .8),
                    (WEST+3.2, 4.6, .75), (WEST+6.2, 4.6, .65)):
        shrub(m, x, y, DECK, r, "567d48", 7 if m.detail else 5)
    m.light(-10.3, -4.5, DECK+2, 5, "ffbd82")


def street_level(m, east, south, west):
    c, q = east.length/2, south.length/2
    for w in (east, south):
        w.box(w.length/2, -2, w.length, .14, 3.0, granite, .05)
    for s in (c-8.4, c+8.4):
        shopfront(east, s, 4.5)
    shopfront(south, q, 4.0)
    for w, points in ((east, (c-12.9, c-4.6, c+4.6, c+12.9)),
                      (south, (q-7.9, q-4.3, q+4.3, q+7.9))):
        for i, s in enumerate(points):
            opening(w, s, 1.15, 1.35, 1.95, dark if i % 2 else shade)
    # Residential entrance under a curved steel and glass canopy.
    east.panel(c, .1, 3.7, 3.2, "4b3b34", .15)
    for u in (-1.2, 0, 1.2):
        east.panel(c+u, .3, .98, 2.65, warm("a48c67"), .2)
    n, half, reach = (8 if m.detail else 4), 3.0, 2.9
    arc = [(-half+2*half*i/n, 3.35+.85*sin(pi*i/n)) for i in range(n+1)]
    roof = metal("718b84")
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        p, r = east.pt(c+a, za, .15), east.pt(c+a, za, reach)
        s, t = east.pt(c+b, zb, reach), east.pt(c+b, zb, .15)
        m.quad(p, r, s, t, roof)
        m.quad(t[:2]+(t[2]-.08,), s[:2]+(s[2]-.08,), r[:2]+(r[2]-.08,), p[:2]+(p[2]-.08,), roof)
    if m.detail:
        for out in (.3, 1.6, reach):
            m.rail([east.pt(c+a, z, out) for a, z in arc], .08, green, 4)
        for u in (-half, half):
            m.beam(east.pt(c+u, 3.35, .1), east.pt(c+u, 3.35, reach), .09, green, 4)
        for u in (-2.7, 2.7):
            planter(m, *east.xy(c+u, 1.0), 0, .55, "a9674a", "4f7a43")
    # Dish-shaped lanterns on the brick piers.
    for w, points in ((east, (c-11.45, c-5.35, c+5.35, c+11.45)), (south, (q-3.1, q+3.1))):
        for s in points:
            if m.detail:
                x, y = w.xy(s, .55)
                m.beam(w.pt(s, 3.3, .05), (x, y, 3.3), .04, green, 4)
                m.column(x, y, 2.98, .15, .2, lit("ffe0a8"), 7)
                m.column(x, y, 3.16, .36, .14, green, 9, .1)
            m.light(*w.xy(s, .75), 2.9, 3.2, "ffbd7a")
    m.light(*east.xy(c, 1.6), 3.0, 4.6, "ffc27e")


def build(m):
    east, south, west = tower(m)
    rooftop(m)
    court(m)
    street_level(m, east, south, west)
