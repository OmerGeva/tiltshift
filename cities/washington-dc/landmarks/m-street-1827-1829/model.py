"""Painted Victorian pair with unequal gabled bays, a shared stoop and stepped rear wings."""
from math import pi, sin, cos
from art import brick, glass, warm, metal, shingle

PLACE = dict(
    name='1827–1829 M Street NW',
    at=[-77.042876, 38.9059024],
    angle=0,
    group='landmark',
    detail=62,
    replace=[[0, 0, 3, 3]],
    view=[-1, -10, 6.2, 20.05, 49, -47],
)

GREY = brick("b3b5b2")
SIDE = brick("c3c1ba")
TRIM = "dddfdd"
BAND = "9c9f9e"
SLATE = shingle("837d73")
ROOF = "555860"
IRON = metal("30343a")
DARK = [glass("3c4a57"), glass("465664"), glass("35424f")]
ROOM = [warm("665c50"), warm("5b5a58")]


def pane(key, occupied=False):
    return ROOM[key % 2] if occupied else DARK[key % 3]


def opening(w, s, z, width, h, rise, paint, out):
    """Sash outline with a flat, segmental or round head."""
    w.panel(s, z, width, h-rise, paint, out)
    if not rise:
        return
    n = 8 if w.model.detail else 4
    mid = w.pt(s, z+h-rise, out)
    for i in range(n):
        p, q = (w.pt(s+width/2*cos(pi*j/n), z+h-rise+rise*sin(pi*j/n), out) for j in (i, i+1))
        w.model.tri(mid, p, q, paint)


def sash(w, s, z, width, h, fill, rise=0, lights=1):
    m = w.model
    opening(w, s, z-.06, width+.36, h+.26, rise+(.1 if rise else 0), TRIM, .07)
    opening(w, s, z, width, h, rise, fill, .12)
    if m.detail:
        w.box(s, z-.17, width+.5, .22, .14, TRIM, .11)
        w.panel(s, z+(h-rise)*.52, width, .08, TRIM, .17)
        for i in range(1, lights):
            w.panel(s+width*(i/lights-.5), z, .1, h-rise*.55, TRIM, .17)
        if rise:
            w.panel(s, z+h-rise-.05, width, .1, TRIM, .17)
            w.box(s, z+h-.02, .22, .2, .32, TRIM, .12)


def dentils(w, z, tint=TRIM, margin=.12):
    """Bracketed brick frieze, shared by the bays and party walls."""
    if not w.model.detail or w.length < .7:
        return
    n = max(2, round((w.length-2*margin)/.42))
    for i in range(n):
        s = margin+(w.length-2*margin)*(i+.5)/n
        w.box(s, z, .17, .2, .3, tint, .1)


def band(m, ring, z, h, out, tint, faces):
    walls = m.walls(ring)
    for i in faces:
        w = walls[i]
        w.box(w.length/2, z, w.length+out, out+.04, h, tint, out/2-.02)


def gable(m, x0, x1, front, back, z, rise, over=.2):
    """Street-facing pediment with a short ridge running back to the flat roof."""
    c = (x0+x1)/2
    m.tri((x0, front, z), (x1, front, z), (c, front, z+rise), GREY)
    m.tri((x1, back, z), (x0, back, z), (c, back, z+rise), SIDE)
    k = rise/(c-x0)
    e, f, top = z-over*k+.1, front-over, z+rise+.1
    m.quad((x0-over, f, e), (c, f, top), (c, back, top), (x0-over, back, e), SLATE)
    m.quad((c, f, top), (x1+over, f, e), (x1+over, back, e), (c, back, top), SLATE)
    m.beam((x0-over, f, e), (c, f, top), .1, TRIM, 4)
    m.beam((c, f, top), (x1+over, f, e), .1, TRIM, 4)
    if m.detail:
        w = m.wall((x0, front), (x1, front))
        w.box(w.length/2, z+.02, w.length-.1, .2, .13, TRIM, .08)
        for j in range(1, 4):
            t = j/4.6
            w.panel(w.length/2, z+rise*t, w.length*(1-t)-.35, .05, BAND, .05)


def flat(m, x0, y0, x1, y1, top, paint=SIDE, cap=ROOF, lip=.2, base=-1):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, base, top, paint, cap)
    if lip and m.detail:
        for w in m.walls(ring)[1:]:
            w.box(w.length/2, top, w.length, .16, lip, "b9b9b4", -.1)
    return m.walls(ring)


def main_block(m):
    x0, x1, y0, y1, a, b = -7.26, 5.13, -13.05, -2, 12.05, 11.2
    m.quad((x0, y0, -1), (x1, y0, -1), (x1, y0, a), (x0, y0, a), GREY)
    m.quad((x1, y0, -1), (x1, y1, -1), (x1, y1, b), (x1, y0, a), SIDE)
    m.quad((x1, y1, -1), (x0, y1, -1), (x0, y1, b), (x1, y1, b), SIDE)
    m.quad((x0, y1, -1), (x0, y0, -1), (x0, y0, a), (x0, y1, b), SIDE)
    m.quad((x0, y0, a), (x1, y0, a), (x1, y1, b), (x0, y1, b), ROOF)
    for x in (x0+.1, x1-.1):
        m.beam((x, y0+.1, a+.08), (x, y1, b+.08), .11, "b7b5af", 4)
    f = m.wall((x0, y0), (x1, y0))
    # Door bay between the two projections, then the narrow slip to the east.
    door, slip = -2.02-x0, 4.02-x0
    for c, width in ((door, 2.3), (slip, 2.22)):
        f.box(c, 11.72, width+.1, .4, .33, TRIM, .15)
        f.box(c, 11.05, width, .16, .16, TRIM, .06)
        for z in (4.72, 8.25):
            f.box(c, z, width, .16, .2, BAND, .06)
        if m.detail:
            n = 5
            for i in range(n):
                f.box(c+width*((i+.5)/n-.5), 11.4, .18, .24, .32, TRIM, .1)
    sash(f, door, 5.25, .86, 2.35, pane(1, True))
    sash(f, door, 8.75, .86, 1.95, pane(2))
    sash(f, slip, 2.1, .95, 2.25, pane(0), .42)
    sash(f, slip, 5.3, .95, 2.3, pane(2), .42)
    sash(f, slip, 8.75, .95, 2.2, pane(1, True), .45)
    if m.detail:
        # Pointed hood over the middle slip window.
        m.rail([f.pt(slip-.8, 7.72, .16), f.pt(slip, 8.2, .16), f.pt(slip+.8, 7.72, .16)], .07, TRIM, 4)
    # Raised entrance to 1829.
    opening(f, door, 1.5, 1.62, 3.05, .42, TRIM, .07)
    opening(f, door, 1.5, 1.25, 2.72, .3, glass("3a3a3b"), .12)
    f.panel(door, 3.62, 1.05, .34, warm("8b7355"), .17)
    if m.detail:
        f.panel(door, 1.55, 1.02, 1.95, "dfddd4", .16)
        f.panel(door, 1.95, .66, 1.4, glass("40505c"), .2)
        f.box(door-1.02, 3.0, .16, .2, .36, warm("ffd08a"), .15)
    m.light(-3.0, -13.5, 3.2, 3.5, "ffc383")
    # Exposed upper wall over the low neighbour, and the rear windows.
    r = m.wall((x1, y1), (x0, y1))
    for i, s in enumerate((2.2, 5.1, 7.6, 10.4)):
        sash(r, s, 9.0, .95, 1.55, pane(i, i == 2))


def west_bay(m):
    """Full-height rectangular bay with the larger slate gable."""
    ring = [(-6.8, -14.5), (-3.24, -14.5), (-3.24, -13.0), (-6.8, -13.0)]
    m.prism(ring, -1, 11.95, GREY, ROOF)
    faces = m.walls(ring)
    for z, h, out in ((1.35, .16, .12), (4.72, .2, .14), (8.25, .2, .14), (11.62, .32, .28)):
        band(m, ring, z, h, out, TRIM if z > 11 else BAND, (0, 1, 3))
    gable(m, -6.8, -3.24, -14.5, -11.6, 11.93, 1.55)
    f, e, w = faces[0], faces[1], faces[3]
    c = f.length/2
    sash(f, c, 1.85, 1.9, 2.55, pane(1, True), .38, 2)
    sash(f, c, 5.25, 1.75, 2.6, pane(0), .4, 2)
    sash(f, c, 8.75, 1.65, 2.35, pane(2), .55, 2)
    sash(f, c, .46, 1.5, .66, pane(0), .15, 2)
    for side in (e, w):
        for i, (z, h) in enumerate(((5.25, 2.3), (8.75, 2.0))):
            sash(side, side.length/2, z, .62, h, pane(i+1))
    for side in (f, e, w):
        dentils(side, 11.28)
    if m.detail:
        f.panel(c, 12.32, .24, .62, TRIM, .09)
        m.column(-5.02, -14.68, 13.45, .13, .25, TRIM, 6)


def east_bay(m):
    """Two canted storeys carry a shallower third-floor bay and small gable."""
    ring = [(-.75, -13.0), (-.75, -13.62), (.2, -14.53), (1.83, -14.53), (2.78, -13.62), (2.78, -13.0)]
    m.prism(ring, -1, 8.38, GREY, "6d706f")
    walls = m.walls(ring)
    front = range(0, 5)
    for z, h, out in ((1.35, .16, .12), (4.72, .2, .14), (8.2, .32, .28)):
        band(m, ring, z, h, out, TRIM if z > 8 else BAND, front)
    for i in (1, 2, 3):
        w = walls[i]
        c = w.length/2
        width = 1.0 if i == 2 else .8
        sash(w, c, 1.95, width, 2.5, pane(i, i == 2), .38 if i == 2 else 0)
        sash(w, c, 5.25, width, 2.25, pane(i+1, i == 3))
        dentils(w, 7.85)
    sash(walls[2], .815, .46, .95, .66, pane(1), .18)
    top = [(-.6, -13.95), (2.63, -13.95), (2.63, -13.0), (-.6, -13.0)]
    m.prism(top, 8.36, 11.95, GREY, ROOF)
    band(m, top, 11.62, .32, .26, TRIM, (0, 1, 3))
    f = m.wall(*top[:2])
    c = f.length/2
    # Tall middle light and a blind round head, framed by slim pilasters.
    sash(f, c, 8.85, 1.7, 2.4, pane(0, True), .8, 3)
    for s in (.17, f.length-.17):
        f.box(s, 8.5, .24, .2, 3.1, TRIM if m.detail else GREY, .06)
    dentils(f, 11.3)
    gable(m, -.6, 2.63, -13.95, -11.9, 11.93, 1.4)


def forecourt(m):
    """Brown stoop, basement areas and the barrel canopy beside the east bay."""
    stone = "9a7161"
    m.box(-2.02, -13.5, -.6, 2.3, .95, 2.08, stone)
    n = 8 if m.detail else 4
    for i in range(n):
        m.box(-2.02, -13.97-2.4*(i+.5)/n, -.6, 2.1, 2.4/n, .6+1.48*(1-(i+.5)/n), stone)
    for x in (-3.09, -.95):
        if m.detail:
            m.rail([(x, -13.1, 2.4), (x, -13.97, 2.4), (x, -16.4, .95)], .04, IRON, 4)
            for i in range(9):
                t = i/8
                m.beam((x, -13.97-2.43*t, 1.48*(1-t)), (x, -13.97-2.43*t, 2.4-1.45*t), .024, IRON, 3)
    for x0, x1 in ((-7.2, -3.25), (-.8, 2.6)):
        m.box((x0+x1)/2, -16.4, -.6, x1-x0, .24, 1.05, "b4aca3")
        if m.detail:
            m.beam((x0, -16.4, 1.12), (x1, -16.4, 1.12), .035, IRON, 4)
            k = round((x1-x0)/.32)
            for i in range(k+1):
                x = x0+(x1-x0)*i/k
                m.beam((x, -16.4, .45), (x, -16.4, 1.12), .02, IRON, 3)
    canopy = "3c4b5d"
    n, c, r, z = 8, 3.97, 1.05, 2.05
    arc = [(c+r*cos(pi*i/n), z+.95*sin(pi*i/n)) for i in range(n+1)]
    ya, yb = -17.45, -13.1
    for (xa, za), (xb, zb) in zip(arc, arc[1:]):
        m.quad((xa, ya, za), (xa, yb, za), (xb, yb, zb), (xb, ya, zb), canopy)
        m.quad((xb, ya+.02, zb), (xb, yb, zb), (xa, yb, za), (xa, ya+.02, za), "2b3543")
        m.tri((c, ya, z), (xa, ya, za), (xb, ya, zb), canopy)
        if m.detail:
            m.beam((xa, ya-.02, za), (xb, ya-.02, zb), .035, "66788a", 3)
    for x in (c-r, c+r):
        m.box(x, -15.27, z-.24, .06, 4.35, .26, canopy)
        for y in (-17.3, -15.3):
            m.beam((x, y, -.4), (x, y, z), .045, IRON, 4)
    m.box(c, ya, z-.24, 2*r, .06, .26, canopy)
    f = m.wall((-7.26, -13.05), (5.13, -13.05))
    f.panel(11.2, .05, 1.25, 1.75, warm("6e5743"), .09)
    m.light(c, -15.2, 1.7, 3.8, "ffbd7c")


def rear(m):
    """Middle ell and long alley wing. Lower tiers have estimated heights."""
    mid = flat(m, -5.75, -2.02, 5.18, 3.35, 8.3)
    for i, s in enumerate((1.3, 3.8, 7.2, 9.6)):
        sash(mid[2], s, 5.35, .95, 1.75, pane(i, i == 1))
    low = flat(m, -6.2, 3.33, -.97, 5.95, 3.7)
    sash(low[2], 3.8, 1.0, .9, 1.6, pane(1))
    flat(m, -3.4, 5.93, -.97, 10.64, 3.3, cap="b8bab7", lip=0)
    wing = flat(m, -.99, 3.33, 5.38, 19.44, 4.5)
    n = wing[2]
    n.panel(1.7, .05, 1.15, 2.2, "6b716f", .08)
    sash(n, 4.3, 1.4, 1.1, 1.6, pane(2))
    w = wing[3]
    for i, s in enumerate((2.0, 5.0, 7.7)):
        sash(w, s, 1.5, .95, 1.6, pane(i, i == 1))


def rooftop(m):
    """Chimney, vents and television mast placed by eye from the overhead view."""
    unit = metal("a9afb0")
    m.box(.95, -4.3, 11.0, .95, .62, 1.35, brick("9b8f86"))
    m.box(.95, -4.3, 12.35, 1.1, .76, .12, "c5c1b8")
    m.box(-2.1, -9.75, 11.55, .8, .75, .85, unit)
    m.column(-3.55, -8.55, 11.45, .34, .75, unit, 8)
    m.column(-3.55, -8.55, 12.2, .46, .18, unit, 8)
    # The mast is part of the survey-height silhouette at both scales.
    m.beam((.72, -5.6, 11.1), (.72, -5.6, 13.75), .045, IRON, 4)
    m.beam((.72, -7.8, 13.55), (.72, -5.2, 13.55), .035, IRON, 4)
    for i in range(6 if m.detail else 3):
        t = i/(5 if m.detail else 2)
        reach = 1.35-.85*t
        y = -7.7+2.3*t
        m.beam((.72-reach, y, 13.55), (.72+reach, y, 13.55), .025, IRON, 3)
    # Rear exhausts, long duct and condenser row.
    m.box(1.75, 15.9, 4.5, 2.5, .95, .8, metal("c1c6c6"))
    for x, y in ((-.2, 18.2), (-.2, 15.6), (-.1, 10.3)):
        m.column(x, y, 4.5, .42, .75, unit, 8)
        m.column(x, y, 5.25, .56, .2, unit, 8)
    for i in range(3):
        x, y = 3.2+i*.52, 4.9+i*.78
        m.box(x, y, 4.5, .75, .7, .85, metal("8e9697"), -.6)
        if m.detail:
            m.column(x, y, 5.36, .27, .04, "3c4246", 8)
    m.box(-2.3, 9.3, 3.3, 1.1, 1.6, .75, metal("d0d2cf"))
    if m.detail:
        m.column(-3.6, 1.7, 8.3, .05, .8, IRON, 5)
        # Shallow satellite dish near the west edge.
        m.lathe(-3.6, 1.7, [(.12, 9.0), (.55, 9.12), (.85, 9.35)], "a4aaad", 10)
        m.box(2.3, 2.2, 8.3, .9, .6, .5, unit)


def build(m):
    main_block(m)
    west_bay(m)
    east_bay(m)
    forecourt(m)
    rear(m)
    rooftop(m)
