"""The former White House department store, Sutter Street at Grant Avenue.

Local metres: +X east along Sutter Street, +Y north toward Sutter Street.
Heights in this file are survey elevations. Z0 is the map ground at `at`.
The two street fronts are one continuous strip, addressed by the distance t
from the east end of the Sutter Street front, around the corner, to the south
end of the Grant Avenue front. `off` is the distance out from the pier face.
"""
from math import cos, sin, pi

from art import ashlar, glass, metal, window

PLACE = dict(
    name="The White House Building", at=[-122.404752, 37.7894345], angle=9.19,
    group="building", order=99, view=[-14, 4, 13, 18.5, 57, 138], detail=60,
    replace=[[[-41.5, -18.5], [39.5, -18.5], [39.5, 19], [-36, 19], [-41.5, 12]]])

Z0 = 16.65
EAST, WEST, NORTH, SOUTH = 40.2, -43.5, 20.6, -21.2
R = 10.3                                  # radius of the rounded corner
CX, CY = WEST+R, NORTH-R
A = EAST-CX                               # the curve runs from t = A to t = B
B = A+R*pi/2
END = B+CY-SOUTH
FOOT = 13.4                               # below the lowest sidewalk

# Pilaster centres: Sutter Street, the curve, Grant Avenue.
PIERS = ([EAST-x for x in (39.4, 31.35, 23.4, 15.4, 7.4, -1.6, -9.9, -17.7, -25.7, -33.4)]
         + [A+R*pi/2*k for k in (.34, .66)]
         + [B+CY-y for y in (10., 2.4, -5.7, -13.4, -20.6)])
DOOR, CORNER = 4, (9, 10, 11)             # entrance bay, curved bays

STONE = ashlar("e6e2d8")
WHITE = "ebe7de"
TRIM = "f3f0e8"
SHADE = "cfcbc1"
BLACK = metal("25282b")
DARK = glass("3c4a50")
SHOP = glass("5b7773")
ROOF = "c9c8c2"
PLANT = "b3b5b3"
ROOM = window("667a80")
SHOPLIGHT = window("70857f")

# Occupied rooms as (bay, sash) for each storey.
LIT = {
    "shop": {(0, 1), (2, 0), (2, 1), (6, 2), (8, 0), (9, 0), (10, 0), (10, 1), (12, 2), (14, 1)},
    "second": {(1, 2), (5, 0), (7, 1), (10, 1), (13, 0)},
    "third": {(0, 0), (3, 2), (6, 1), (9, 1), (12, 0), (15, 2)},
    "fourth": {(2, 1), (5, 2), (8, 0), (11, 0), (14, 2)},
    "attic": {(1, 0), (4, 1), (7, 2), (10, 0), (13, 1)},
}


def at(t, off):
    if t <= A:
        return EAST-t, NORTH+off
    if t >= B:
        return WEST-off, CY-(t-B)
    a = pi/2+(t-A)/R
    return CX+(R+off)*cos(a), CY+(R+off)*sin(a)


def roof(x, y):
    """Fitted to the survey: a ridge near x = -4 and a slight fall to the north."""
    return 48.7-.0225*max(0, x+4)-.0184*max(0, -4-x)+.0214*(14-y)


def build(m):
    fine = m.detail
    steps = 12 if fine else 9

    def quad(*p, paint):
        m.quad(*[(x, y, z-Z0) for x, y, z in p], paint)

    def knots(t0, t1):
        inner = [A+(B-A)*k/steps for k in range(steps+1)]
        return [t0]+[k for k in inner if t0+.02 < k < t1-.02]+[t1]

    def pane(t0, t1, z0, z1, off, paint):
        k = knots(t0, t1)
        for a, b in zip(k, k[1:]):
            p, q = at(a, off), at(b, off)
            quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), paint=paint)

    def bar(t0, t1, z0, z1, back, off, paint, top=True, bottom=True, ends=True):
        """A moulding, pier or sill that follows the street front."""
        pane(t0, t1, z0, z1, off, paint)
        k = knots(t0, t1)
        for a, b in zip(k, k[1:]):
            p, q, r, s = at(a, off), at(b, off), at(b, back), at(a, back)
            if top:
                quad((*p, z1), (*q, z1), (*r, z1), (*s, z1), paint=TRIM if top is True else top)
            if bottom and (fine or off > .4):
                quad((*s, z0), (*r, z0), (*q, z0), (*p, z0), paint=paint)
        if ends:
            p, s = at(t0, off), at(t0, back)
            quad((*s, z0), (*p, z0), (*p, z1), (*s, z1), paint=paint)
            p, s = at(t1, off), at(t1, back)
            quad((*p, z0), (*s, z0), (*s, z1), (*p, z1), paint=paint)

    def block(x0, x1, y0, y1, z0, z1, paint, top=None):
        m.box((x0+x1)/2, (y0+y1)/2, z0-Z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=False)

    def openings(i, t0, t1, z0, z1, off, count, storey, dark, light, frame, gap=.1):
        """Dark glass, separate lit rooms, then sash bars close up."""
        pane(t0, t1, z0, z1, off, dark)
        w = (t1-t0)/count
        for k in range(count):
            if (i, k) in LIT[storey]:
                pane(t0+k*w+gap, t0+(k+1)*w-gap, z0+gap, z1-gap, off+.09, light)
        if fine:
            for k in range(1, count):
                c = t0+k*w
                bar(c-.07, c+.07, z0, z1, off, off+.16, frame, False, False)

    bays = list(zip(PIERS, PIERS[1:]))

    # Street storeys: slim piers, black shop frames and tall display glass.
    for i, (a, b) in enumerate(bays):
        if i == DOOR:
            continue
        a, b = a+.48, b-.48
        n = 2 if i in CORNER else 3
        openings(i, a, b, FOOT, 23.75, -.42, n, "shop", SHOP, SHOPLIGHT, BLACK)
        bar(a, b, 21.75, 22.0, -.42, -.24, BLACK, ends=False)
        openings(i, a, b, 25.5, 29.2, -.36, n, "second", SHOP, ROOM, BLACK)
        if fine:
            bar(a, b, 28.0, 28.16, -.36, -.2, BLACK, ends=False)
            for z, h in ((23.55, .2), (25.4, .16), (29.05, .16)):
                bar(a, b, z, z+h, -.36, -.16, BLACK, ends=False)
    for i, t in enumerate(PIERS):
        w = .62 if i in (9, 12) else .48
        t0, t1 = max(0, t-w), min(END, t+w)
        bar(t0, t1, FOOT, 24.0, -.45, 0, STONE, False, False)
        bar(t0, t1, 25.1, 29.3, -.45, 0, STONE, False, False)
        if fine:
            bar(t0+.1, t1-.1, 28.3, 29.3, 0, .22, TRIM)
            bar(t0, t1, 22.9, 23.3, 0, .1, TRIM)
    door0, door1 = PIERS[DOOR], PIERS[DOOR+1]
    for a, b in ((0, door0+.4), (door1-.4, END)):
        bar(a, b, 23.7, 24.85, -.45, .02, WHITE)
        bar(a, b, 24.85, 25.12, -.45, .32, TRIM)
    # The upper shop cornice runs unbroken above the entrance.
    bar(0, END, 29.2, 30.5, -.45, .04, WHITE)
    bar(0, END, 30.5, 30.8, 0, .3, SHADE)
    bar(0, END, 30.8, 31.2, -.8, .66, TRIM)

    # Arched entrance on Sutter Street.
    mid, half, spring = (door0+door1)/2, 3.0, 25.9
    pane(door0, door1, FOOT, 29.2, -1.5, BLACK)
    pane(mid-1.9, mid+1.9, FOOT, 21.2, -1.4, SHOPLIGHT)
    for s in (-1, 1):
        a, b = sorted((mid+s*half, mid+s*(door1-mid)))
        bar(a, b, FOOT, 29.2, -1.5, .04, STONE, False, False)
    n = 12 if fine else 8
    for k in range(n):
        c0, c1 = pi-pi*k/n, pi-pi*(k+1)/n
        p, q = [(mid+half*cos(c), spring+half*sin(c)) for c in (c0, c1)]
        pt = [(*at(t, o), z) for t, z, o in ((p[0], p[1], .04), (q[0], q[1], .04),
                                             (q[0], 29.2, .04), (p[0], 29.2, .04))]
        quad(*pt, paint=STONE)
        quad((*at(p[0], -1.5), p[1]), (*at(q[0], -1.5), q[1]), pt[1], pt[0], paint=SHADE)
        if fine:
            o = [(mid+(half+.4)*cos(c), min(29.18, spring+(half+.4)*sin(c))) for c in (c0, c1)]
            quad((*at(p[0], .16), p[1]), (*at(q[0], .16), q[1]),
                 (*at(o[1][0], .16), o[1][1]), (*at(o[0][0], .16), o[0][1]), paint=TRIM)
    # Balcony over the arch.
    bar(door0+.6, door1-.6, 30.9, 31.25, 0, 1.25, TRIM)
    bar(door0+.6, door1-.6, 32.2, 32.4, .85, 1.2, TRIM)
    if fine:
        for k in range(17):
            t = door0+.85+k*(door1-door0-1.7)/16
            bar(t-.1, t+.1, 31.25, 32.2, .92, 1.12, WHITE, False, False)
        for t in (mid-2.6, mid, mid+2.6):
            bar(t-.28, t+.28, 29.6, 30.9, .04, .8, TRIM)
    else:
        bar(door0+.6, door1-.6, 31.25, 32.2, .92, 1.12, WHITE, False, False)

    # Third and fourth storeys between giant pilasters.
    for i, (a, b) in enumerate(bays):
        n = 2 if i in CORNER else 3
        inset = 1.45 if i in CORNER else 1.65
        c, d = a+inset, b-inset
        openings(i, c, d, 31.95, 34.75, -.76, n, "third", DARK, ROOM, TRIM)
        openings(i, c, d, 36.65, 39.35, -.76, n, "fourth", DARK, ROOM, TRIM)
        bar(a, c, 31.2, 40.6, -.8, -.4, WHITE, False, False)
        bar(d, b, 31.2, 40.6, -.8, -.4, WHITE, False, False)
        bar(c, d, 31.2, 31.95, -.8, -.4, WHITE, ends=False)
        bar(c, d, 34.75, 36.65, -.8, -.4, WHITE, ends=False)
        bar(c, d, 39.35, 40.6, -.8, -.4, WHITE, False, ends=False)
        if fine:
            for z in (33.95, 38.55):
                bar(c, d, z, z+.13, -.76, -.6, TRIM, ends=False)
            bar(c-.12, d+.12, 36.4, 36.65, -.4, -.18, TRIM)
            pane(c+.2, d-.2, 35.1, 36.15, -.37, SHADE)
            pane(c+.3, d-.3, 35.2, 36.05, -.34, WHITE)
            # Enriched border, reduced to a plain raised strip.
            for t in (c-.42, d+.24):
                bar(t, t+.18, 31.6, 39.75, -.4, -.3, SHADE, ends=False)
            bar(c-.42, d+.42, 39.75, 39.93, -.4, -.3, SHADE, ends=False)
    for i, t in enumerate(PIERS):
        w = .95 if i in (9, 12) else .78
        t0, t1 = max(0, t-w), min(END, t+w)
        bar(t0, t1, 31.2, 40.6, -.4, .12, STONE, False, False)
        bar(max(0, t0-.1), min(END, t1+.1), 39.95, 40.6, 0, .34, TRIM)
        if fine:
            bar(max(0, t0-.12), min(END, t1+.12), 31.2, 31.75, 0, .28, TRIM)
            for s in (t0+.12, t1-.12):       # volutes, as small plain blocks
                bar(max(0, s-.24), min(END, s+.24), 39.75, 40.25, .1, .48, SHADE)

    # Main entablature and bracketed cornice.
    bar(0, END, 40.6, 41.95, -.8, .16, WHITE)
    bar(0, END, 41.95, 42.45, -.8, .5, SHADE)
    bar(0, END, 42.45, 43.0, -.8, 1.15, TRIM)
    if fine:
        bar(0, END, 41.1, 41.25, .1, .26, TRIM)
        count = 122
        for k in range(count):
            t = END*(k+.5)/count
            bar(t-.17, t+.17, 42.1, 42.45, .5, 1.0, TRIM, False)
        count = 200
        for k in range(count):
            t = END*(k+.5)/count
            bar(t-.14, t+.14, 30.55, 30.8, .3, .5, TRIM, False, False)
        for t in PIERS[1:-1]:                 # roundels over the pilasters
            quad(*[(*at(t+dt, .19), 41.6+dz) for dt, dz in
                   ((0, -.27), (.27, 0), (0, .27), (-.27, 0))], paint=SHADE)

    # Set-back attic behind a balustrade.
    for i, (a, b) in enumerate(bays):
        n = 2 if i in CORNER else 3
        c, d = a+.95, b-.95
        w = (d-c)/n
        pane(a, b, 43.0, 44.75, -.5, WHITE)
        pane(c, d, 44.75, 46.95, -.76, DARK)
        for k in range(n):
            if (i, k) in LIT["attic"]:
                pane(c+k*w+.4, c+(k+1)*w-.4, 44.9, 46.8, -.67, ROOM)
        for k in range(n+1):
            t0 = a if k == 0 else c+k*w-.3
            t1 = b if k == n else c+k*w+.3
            bar(t0, t1, 44.75, 46.95, -.76, -.5, WHITE, False, False)
        if fine:
            for k in range(n):
                t = c+(k+.5)*w
                bar(t-.05, t+.05, 44.75, 46.95, -.76, -.62, TRIM, False, False)
            bar(a, b, 45.95, 46.04, -.76, -.62, TRIM, ends=False)
        if i == DOOR:
            continue
        # Solid pedestals at each pier, pierced in the middle of the bay.
        c, d = a+1.5, b-1.5
        bar(c, d, 43.0, 43.3, 0, .3, WHITE, ends=False)
        bar(a+.6, b-.6, 44.5, 44.78, -.02, .36, TRIM)
        for t0, t1 in ((a+.6, c), (d, b-.6)):
            bar(t0, t1, 43.0, 44.5, 0, .3, WHITE, False, False)
        if fine:
            count = round((d-c)/.42)
            for k in range(count):
                t = c+(d-c)*(k+.5)/count
                bar(t-.09, t+.09, 43.3, 44.5, .06, .24, TRIM, False, False)
        else:
            pane(c, d, 43.3, 44.5, .1, SHADE)
    pane(0, END, 46.95, 47.3, -.5, WHITE)
    bar(0, END, 47.3, 47.75, -.6, -.12, TRIM)
    bar(0, END, 47.75, 49.4, -1.05, -.5, WHITE)
    # Inner face of the parapet.
    k = knots(0, END)
    for a, b in zip(k, k[1:]):
        p, q = at(a, -1.05), at(b, -1.05)
        quad((*q, 47.4), (*p, 47.4), (*p, 49.4), (*q, 49.4), paint=SHADE)
    for t in PIERS:
        t0, t1 = max(0, t-.62), min(END, t+.62)
        bar(t0, t1, 43.0, 44.85, -.5, .42, WHITE)
        bar(t0, t1, 44.85, 49.45, -.5, -.15, STONE, False, False)
        bar(max(0, t0-.08), min(END, t1+.08), 47.3, 47.8, -.5, .08, TRIM)
        bar(max(0, t0-.05), min(END, t1+.05), 49.35, 49.65, -1.1, -.08, TRIM)

    # Low pediment above the entrance, in front of the attic.
    left, right, peak = door0-.75, door1+.75, 45.4
    front, back = 1.3, -.5
    for off, drop, paint in ((front, 0, TRIM), (front+.05, .42, SHADE)):
        m.tri(*[(*at(t, off), z-Z0) for t, z in (
            (left+drop*3, 43.02+drop*.4), (right-drop*3, 43.02+drop*.4), (mid, peak-drop))], paint)
    quad((*at(left, front), 43.02), (*at(mid, front), peak),
         (*at(mid, back), peak), (*at(left, back), 43.02), paint=TRIM)
    quad((*at(mid, front), peak), (*at(right, front), 43.02),
         (*at(right, back), 43.02), (*at(mid, back), peak), paint=TRIM)

    # Party walls to the south and east, with their parapets.
    quad((WEST, SOUTH, FOOT), (EAST, SOUTH, FOOT), (EAST, SOUTH, 49.0), (WEST, SOUTH, 49.0), paint=SHADE)
    quad((EAST, SOUTH, FOOT), (EAST, NORTH, FOOT), (EAST, NORTH, 47.4), (EAST, SOUTH, 47.4), paint=SHADE)
    block(WEST+.5, EAST, SOUTH, SOUTH+.55, 48, 49.75, SHADE, TRIM)
    block(EAST-.5, EAST, SOUTH, NORTH-.6, 47.2, 49.1, SHADE, TRIM)

    # Garage roof, folded along its ridge.
    rim = [at(t, -1) for t in knots(0, END)]
    west = [(-4, NORTH-1)]+[p for p in rim if p[0] < -4]+[(-4, SOUTH)]
    east = [(EAST, SOUTH), (EAST, NORTH-1), (-4, NORTH-1), (-4, SOUTH)]
    for ring in (west, east):
        pts = [(x, y, roof(x, y)-Z0) for x, y in ring]
        for p, q in zip(pts[1:], pts[2:]):
            m.tri(pts[0], p, q, ROOF)

    # Stair and lift houses on the south side, then plant in surveyed places.
    block(-10.4, 16, SOUTH, -11.9, 48, 52.0, SHADE, PLANT)
    block(-1.6, 14.6, SOUTH+.1, -18.2, 52.0, 52.7, SHADE, ROOF)
    block(5.4, 7.2, -19, -14.3, 52.0, 53.8, PLANT)
    block(14.5, 32.6, SOUTH, -14.8, 48, 57.45, WHITE, PLANT)
    block(32.6, EAST-.4, SOUTH, -17.6, 48, 49.65, SHADE, ROOF)
    block(37.5, EAST-.4, -5.4, .6, 47.5, 50.6, PLANT, ROOF)
    for x0, x1, y0, y1, low, u0, u1, v0, v1, top in (
            (-10, -1, 1, 5, 49.9, -8.2, -3, 1.9, 3.5, 53),
            (-10, -1, -6.2, -3.5, 50, -8.4, -3.5, -5.5, -4.3, 52.5),
            (7.5, 16.2, 1.4, 4, 50.1, 10, 12.4, 2, 3.8, 51.9),
            (-24.6, -18, -20.4, -17.6, 49.6, -24, -19.5, -20, -18.1, 52.3)):
        block(x0, x1, y0, y1, 48.2, low, SHADE, PLANT)
        block(u0, u1, v0, v1, low, top, PLANT, SHADE)
        if fine:
            for x in (u0+.8, (u0+u1)/2, u1-.8):
                m.column(x, (v0+v1)/2, top-Z0, .42, .14, BLACK, 8)
    if fine:
        # Coping on the lift house and the low curbed pads across the roof.
        for x0, x1, y0, y1 in ((14.5, 32.6, SOUTH, SOUTH+.3), (14.5, 32.6, -15.1, -14.8),
                               (14.5, 14.8, SOUTH+.3, -15.1), (32.3, 32.6, SOUTH+.3, -15.1)):
            block(x0, x1, y0, y1, 57.4, 57.75, TRIM)
        for x0, x1, y0, y1 in ((-10.4, 14.5, -12.2, -11.9), (-10.4, -10.1, SOUTH, -12.2)):
            block(x0, x1, y0, y1, 52, 52.3, TRIM)
        for x, y in ((-18.7, 6.4), (-3.7, 6.4), (14.7, 6.4), (30.1, 6.4), (-27.2, -1.2),
                     (-11.8, -1.4), (5.8, -1.2), (21.8, -1.2), (32.8, -1.2), (-31.6, -8.8),
                     (-19.3, -8.8), (-3.6, -8.8), (14.1, -8.8), (25.1, -8.8), (30.3, -8.8),
                     (-14.1, -14.1), (-27.2, -16.6)):
            z = roof(x, y)
            block(x-1.6, x+1.6, y-1.4, y+1.4, z-.2, z+.28, "bdbcb7", "d6d5cf")
        for x, y in ((-21.2, 7.9), (-24.2, -8.2)):
            m.column(x, y, roof(x, y)-Z0, .3, .9, PLANT, 8)

    # Light court floor beyond the east wall, inside the same survey outline.
    block(EAST, 43.3, -19.6, 4.4, FOOT, 23.4, SHADE, PLANT)

    # Two blank blade signs where the curve begins, and the corner canopy.
    # They stand clear of the pilasters on short arms.
    x, y = CX-.1, CY+.1
    block(x-.22, x+.22, NORTH+1.2, NORTH+2.6, 26.5, 39.6, BLACK)
    block(WEST-2.6, WEST-1.2, y-.22, y+.22, 26.5, 39.6, BLACK)
    for z in (27.4, 38.2):
        block(x-.08, x+.08, NORTH, NORTH+1.2, z, z+.2, BLACK)
        block(WEST-1.2, WEST, y-.08, y+.08, z, z+.2, BLACK)
    bar(PIERS[10]-.1, PIERS[11]+.1, 22.35, 22.55, 0, 2.3, BLACK, top=glass("8fa3a3"))
