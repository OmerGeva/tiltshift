"""Herbert Hotel, 151-161 Powell Street (1909).

Local metres. +X faces Powell Street, +Y runs uphill toward O'Farrell Street.
Z = 0 is 16.94 m NAVD88, the map's ground at the middle of the lot. The front
sidewalk is 0.4 to 1.0 m lower. See source.json for measured and estimated parts.
"""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="Herbert Hotel", at=[-122.4083346, 37.7861803], angle=8.8,
             group="building", order=82, detail=54,
             view=[13, -1, 12, 19.75, 52, -66],
             # City outline drawn in a little, so neither neighbour qualifies.
             replace=[[[-20.2, -7.2], [20, -7.2], [20, 6.5], [-20.2, 6.5]]])

W, E, S, N = -20.5, 19.5, -7.6, 6.78
CW, CE = -11.7, 9.45              # ends of the two light courts
CS, CN = -6.2, 5.38               # inner walls of the courts
DEEP, COURT = -2.2, 5.3
FRONT = 26.2                      # street parapet
CORNICE = 24.92
SILLS = (5.75, 8.65, 11.8, 14.9, 18.58, 21.35)
LANDINGS = (7.9, 11.35, 14.4, 17.8, 20.85)

BRICK, SIDE = brick("c8b18d"), brick("c3b193")
SOUTH = brick("dcd5c6")
CREAM, SHADE = "e9dfc5", "cbbf9f"
SASH, PANE, ROOM = "eeeae0", glass("43525e"), window("6b7273")
IRON, ROOF = "d6cdb5", "dcdcda"
GREY, DARK = metal("a9aeb0"), metal("5a5f63")

# Front bays: centre and width. A single, a pair and a single stand behind
# the fire escape, with one wider hooded bay at each end.
BAYS = ((1.95, 1.42), (4.95, .92), (6.7, .92), (7.8, .92), (9.55, .92), (12.42, 1.42))
# Occupied rooms, the same at both detail levels: (floor, bay).
LIT = {(0, 5), (1, 1), (2, 4), (3, 0), (4, 2), (5, 5)}
LIT_NORTH = {(1, 2), (3, 5), (5, 0)}
LIT_SOUTH = {(0, 3), (2, 6), (4, 1), (5, 4)}
LIT_REAR = {(1, 0), (4, 2)}


def deck(x):
    """Roof surface. It falls about a metre from the street to the rear."""
    return 25.0+.0245*x


def opening(m, f, s, z, w, h, on):
    f.panel(s, z-.07, w+.2, h+.15, SASH, .035)
    if on:
        f.panel(s, z, w, h, ROOM, .075)
    else:
        f.panel(s, z, w, h, PANE, .075)
    if m.detail:
        f.box(s, z+h*.5-.03, w, .06, .07, SASH, .09, SASH)
        f.box(s, z-.16, w+.3, .2, .1, CREAM, .1)


def shell(m):
    # The street floor fills the lot. Two narrow courts open above it.
    lot = [(W, S), (E, S), (E, N), (W, N)]
    m.sides(lot, DEEP, lot, COURT, BRICK)
    m.cap([(CW, S), (CE, S), (CE, CS), (CW, CS)], COURT, "b9b8b3")
    m.cap([(CW, CN), (CE, CN), (CE, N), (CW, N)], COURT, "b9b8b3")

    ring = [(W, S), (CW-1.2, S), (CW, CS), (CE, CS), (CE, S), (E, S),
            (E, N), (CE, N), (CE, CN), (CW, CN), (CW, N), (W, N)]
    paint = [SOUTH]*5+[BRICK]+[SIDE]*6
    t = .28
    inner = [(W+t, S+t), (CW-1.32, S+t), (CW-.12, CS+t), (CE+t, CS+t), (CE+t, S+t),
             (E-t, S+t), (E-t, N-t), (CE+t, N-t), (CE+t, CN-t), (CW-t, CN-t),
             (CW-t, N-t), (W+t, N-t)]

    def rim(p):
        return deck(p[0])+(.52 if p[1] > 0 else .36)

    for i, p in enumerate(ring):
        j = (i+1) % len(ring)
        q, a, b = ring[j], inner[i], inner[j]
        m.quad((*p, COURT), (*q, COURT), (*q, rim(q)), (*p, rim(p)), paint[i])
        m.quad((*p, rim(p)), (*q, rim(q)), (*b, rim(q)), (*a, rim(p)), "c9c5bb")
        m.quad((*b, deck(b[0])), (*a, deck(a[0])), (*a, rim(p)), (*b, rim(q)), ROOF)

    def slope(*points):
        m.quad(*[(x, y, deck(x)) for x, y in points], ROOF)
    slope(inner[0], inner[1], inner[10], inner[11])
    slope(inner[1], inner[2], inner[9], inner[10])
    slope(inner[2], inner[3], inner[8], inner[9])
    slope(inner[4], inner[5], inner[6], inner[7])


def front(m):
    f = m.wall((E, S), (E, N))
    n = f.length
    mid = n/2
    # Shallow end pavilions.
    for s in (1.8, n-1.8):
        f.box(s, COURT, 3.6, .14, 18.2, BRICK, .07)

    for floor, z in enumerate(SILLS):
        h = 1.72 if floor > 3 else 1.88
        for bay, (s, w) in enumerate(BAYS):
            end = bay in (0, 5)
            g = m.wall((E+.14, S), (E+.14, N)) if end else f
            opening(m, g, s, z, w, h, (floor, bay) in LIT)

    # Hooded windows over the string course, found in the laser returns.
    for s in (1.95, 12.42):
        f.box(s, 20.42, 2.0, .5, .24, CREAM, .35)
        for a, b in ((s-1.06, s), (s, s+1.06)):
            lo, hi = (20.66, 21.1) if a < s-.5 else (21.1, 20.66)
            m.quad(f.pt(a, 20.66, .62), f.pt(b, 20.66, .62), f.pt(b, hi, .62), f.pt(a, lo, .62), CREAM)
            m.quad(f.pt(a, lo, .62), f.pt(b, hi, .62), f.pt(b, hi, .1), f.pt(a, lo, .1), CREAM)

    # String course, heavier across the end bays.
    f.box(mid, 18.08, n, .34, .36, CREAM, .17)
    for s in (1.8, n-1.8):
        f.box(s, 17.38, 3.6, .3, .7, SHADE, .15)
        f.box(s, 18.1, 3.7, .62, .37, CREAM, .31)
    f.box(mid, 5.02, n, .3, .3, CREAM, .15)

    # Deep cornice, with the brick parapet standing above it.
    f.box(mid, 23.45, n, .3, .5, CREAM, .15)
    f.box(mid, 23.95, n, .56, .3, SHADE, .28)
    f.box(mid, 24.42, n, .84, .22, CREAM, .42)
    f.box(mid, 24.62, n, .97, CORNICE-24.62, CREAM, .485)
    f.box(mid, 24.7, n-.04, .72, FRONT-24.82, BRICK, -.34)
    f.box(mid, FRONT-.12, n, .84, .12, CREAM, -.34)
    f.box(mid, 24.24, n-.1, .5, .2, SHADE, .25)

    # Street floor: a broad shopfront, with the hotel door at the uphill end.
    f.panel(mid, DEEP, n, 5.02-DEEP, ashlar("d8cdb8"), .04)
    f.panel(5.75, -.75, 10.1, 3.85, PANE, .1)
    f.panel(5.75, 3.62, 10.1, 1.05, PANE, .1)
    for s in (2.3, 7.5):
        f.panel(s, -.2, 2.0, 2.7, window("77736a"), .125)
    f.box(5.75, 3.1, 10.3, .34, .52, DARK, .17)
    f.panel(12.25, -.5, 1.75, 2.85, PANE, .1)
    f.panel(12.25, -.4, .8, 2.4, window("84765f"), .125)
    f.box(12.25, 2.35, 1.95, .3, .62, DARK, .15)
    f.panel(12.25, 3.05, 1.75, .85, PANE, .1)

    # Blank blade panels. Only their positions follow the real ones.
    f.box(11.2, 8.3, .32, .84, 8.6, "cfd0cd", 1.44)
    f.box(11.2, 7.65, .3, .4, .65, "cfd0cd", 1.44)
    for z in (9.2, 12.4, 15.9):
        f.box(11.2, z, .1, 1.1, .1, DARK, .55)
    f.box(13.6, 2.25, .14, .95, 1.1, DARK, .78)

    escape(m, f)
    if not m.detail:
        return

    # Frieze blocks between the top windows, dentils and modillions.
    for s in (.55, 3.35, 5.82, 8.68, 10.98, n-.55):
        f.box(s, 22.95, .85, .34, .5, CREAM, .2)
    for i in range(48):
        f.box(.2+i*(n-.4)/47, 23.78, .15, .12, .17, CREAM, .35)
    for i in range(20):
        f.box(.3+i*(n-.6)/19, 24.17, .28, .34, .26, CREAM, .71)
    for c in (1.8, n-1.8):
        for e in (-1.5, -.5, .5, 1.5):
            f.box(c+e, 17.45, .26, .26, .66, CREAM, .4)
    for s in (1.95, 12.42):
        for e in (-.88, .88):
            f.box(s+e, 19.75, .22, .4, .68, CREAM, .3)

    for i in range(9):
        f.box(.7+i*10.1/8, -.75, .08, .1, 5.42, DARK, .13)
    f.box(5.75, -1.3, 10.1, .16, .56, "6d6a65", .12)
    for s in (11.37, 12.25, 13.13):
        f.box(s, -.5, .08, .1, 4.4, DARK, .13)


def escape(m, f):
    a, b, out = 4.2, 10.75, .93
    for z in LANDINGS:
        f.box((a+b)/2, z, b-a, out-.08, .07, IRON, out/2+.06)
        # Top and middle rails keep the balconies legible from afar.
        for y in (.48, .95):
            f.box((a+b)/2, z+y, b-a, .05, .05, IRON, out)
            for s in (a, b):
                f.box(s, z+y, .05, out-.1, .05, IRON, out/2+.05)
    levels = (5.35,)+LANDINGS
    for low, high in zip(levels, levels[1:]):
        for e in (0, .5):
            m.beam(f.pt(7.35+e, low+.07, .7), f.pt(5.55+e, high+.05, .7), .035, IRON, 4)
    if not m.detail:
        return
    for z in LANDINGS:
        for i in range(16):
            f.box(a+i*(b-a)/15, z+.07, .035, .035, .88, IRON, out)
        for s in (a, b):
            f.box(s, z+.07, .035, .035, .88, IRON, .5)
    for low, high in zip(levels, levels[1:]):
        for i in range(1, 9):
            t = i/9
            f.box(7.6-1.8*t, low+(high-low)*t, .5, .16, .03, IRON, .7)
    # Gooseneck ladder from the top landing over the cornice.
    for e in (-.2, .2):
        m.beam(f.pt(4.75+e, 20.9, 1.06), f.pt(4.75+e, 25.6, 1.06), .025, IRON, 4)
    for i in range(12):
        f.box(4.75, 21.2+i*.37, .4, .03, .03, IRON, 1.06)


def courts(m):
    south, north = m.wall((CW, CS), (CE, CS)), m.wall((CE, CN), (CW, CN))
    rear = m.wall((W, N), (W, S))
    for f, count, on, tall in ((south, 7, LIT_SOUTH, 1.6), (north, 7, LIT_NORTH, 1.6),
                               (rear, 4, LIT_REAR, 1.7)):
        for floor, z in enumerate(SILLS):
            for i in range(count):
                s = f.length*(i+.5)/count
                opening(m, f, s, z+.1, 1.0, tall, (floor, i) in on)
    # Blank wall panel beside the street, above the lower south neighbour.
    f = m.wall((CE, S), (E, S))
    f.box(5.0, 13.2, 8.7, .16, 11.6, DARK, .1)
    f.panel(5.0, 13.4, 8.3, 11.2, "777d82", .21)
    if m.detail:
        for s in (2.2, 5, 7.8):
            m.beam(f.pt(s, 24.7, .1), f.pt(s, 25.5, 1.2), .03, DARK, 4)
            f.box(s, 25.3, .5, .3, .16, DARK, 1.25)


def rooftop(m):
    """Boxes read from laser returns and moved 0.6 m north to the city outline."""
    def unit(x, y, w, d, top, tint, cap=None):
        z = deck(x-w/2)-.05
        m.box(x, y, z, w, d, top-z, tint, top=cap, bottom=False)

    # Stair head and the sloping enclosure beside it.
    unit(11.1, 5.08, 2.4, 3.3, 28.33, "cfc6b6", "b9b8b4")
    unit(12.7, 5.08, .8, 3.3, 27.4, "cfc6b6", "b9b8b4")
    x0, x1, y0, y1 = 5.4, 9.9, 2.55, 4.5
    base = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    top = [27.55, 26.45, 26.45, 27.55]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*base[i], deck(x0)-.05), (*base[j], deck(x0)-.05),
               (*base[j], top[j]), (*base[i], top[i]), "c5bdb0")
    m.quad(*[(*p, z) for p, z in zip(base, top)], "b4b4b1")
    # Raised pipe, the highest return on the roof.
    m.beam((5.1, 4.5, 29.05), (6.7, 2.2, 29.05), .09, GREY, 5)
    for x, y in ((5.2, 4.36), (6.6, 2.34)):
        m.beam((x, y, 25), (x, y, 29.05), .05, GREY, 4)

    unit(10.0, 1.7, 1.8, 1.2, 27.65, GREY)
    unit(10.4, .5, 1.6, 1.2, 26.35, GREY)
    unit(12.95, .6, 1.5, 1.4, 26.5, GREY)
    unit(16.9, .9, 1.7, 1.7, 27.4, "8d8983")
    unit(-14.6, 2.35, 1.4, 1.6, 25.98, GREY)
    unit(-11.6, 2.5, 2.6, 1.4, 25.95, "8a8f92")
    unit(-17.3, -2.4, 1.5, 1.3, 25.7, GREY)
    unit(-2.85, 3.6, .75, 3.9, 26.15, "bd9580")
    unit(.45, -4.6, .75, 2.9, 26.1, "c9a184")
    unit(-.9, -3.8, 1.9, .8, 26.05, GREY)
    if m.detail:
        for x, y in ((-18, 4.9), (-7.4, -1.5), (3.2, -1.2), (14.6, -4.4), (7.4, -3.6)):
            m.column(x, y, deck(x)-.03, .16, .7, GREY, 8)


def build(m):
    shell(m)
    front(m)
    courts(m)
    rooftop(m)
