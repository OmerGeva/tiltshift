"""The Curtis Center, a full block between Independence and Washington Squares.

Walnut Street is on -Y and Sixth Street, with the marble portico, on +X.
"""
from math import cos, pi, sin
from zlib import crc32
from art import (ashlar, brick, glass, lit, metal,
                 rectangle, standing_seam, warm)

PLACE = dict(name="Curtis Center", at=[-75.15181818, 39.94819597],
             group="attraction", angle=-9.2, view=[4, 0, 24, 17.75, 56, -102],
             detail=100, replace=[[-59.4, -36.3, 59.4, 36.3]],
             lot=dict(ground=[-60.6, -37.5, 61, 37.5], surface="plaza"))

MARBLE = ashlar("e6dfd0")
TRIM = "e9e3d6"
SHADE = "c9c1b1"
BRICK = brick("7c554b")
STEP = "bdb7ab"
ROOF = "bcbcb5"
PALE = "d9d8d0"
DARK_ROOF = standing_seam("625c56")
DUCT = metal("b9b1a0")
STEEL = metal("7f8787")
IRON = metal("33423f")
PANE = glass("3d4c57")
DARK = glass("28323a")
SOFFIT = "5b5552"
FANLIGHT = glass("33414a")

CORNICE = 13.1      # deck over the marble base and portico
FLOOR = 5.42        # six brick storeys up to the marble crown
CROWN = 45.6


def block(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)


def slab(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    """A projecting course, whose underside can be seen from the street."""
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top)


def pane(side, i, f, base=PANE):
    """The same occupied rooms at both levels of detail."""
    n = crc32(f"{side}/{i}/{f}".encode()) % 100
    return warm(("6f6b62", "766d5d", "686761")[n % 3]) if n < 14 else base


def sash(m, wall, s, z, w, h, tint, frame=TRIM, out=.05):
    """Chicago-style triple window with a marble head and sill."""
    if not m.detail:
        if frame is TRIM:
            wall.panel(s, z-.2, w+.5, h+.6, frame, out)
        wall.panel(s, z, w, h, tint, out+.12)
        return
    wall.panel(s, z-.22, w+.5, h+.68, frame, out)
    wall.panel(s, z, w, h, tint, out+.07)
    for t in (-.27, .27):
        wall.panel(s+t*w, z, .17, h, frame, out+.13)
    wall.panel(s, z+h*.52, w, .1, frame, out+.13)


def arched(m, wall, s, z, w, h, tint, out=.05, grille=False):
    n = 8 if m.detail else 4
    if m.detail:
        wall.arch(s, z-.1, w+.8, h+.5, TRIM, out, n)
    wall.arch(s, z, w, h, tint, out+.08, n)
    if m.detail:
        wall.panel(s, z+h-w/2, w, .13, IRON, out+.15)
        for t in (-.22, .22):
            wall.panel(s+t*w, z, .1, h-w/2, IRON, out+.15)
        wall.panel(s, z+h-.05, .42, .75, SHADE, out+.18)
        if grille:
            wall.panel(s, z, w+.5, .95, IRON, out+.42)


def brick_bays(m, wall, spots, side, w, h=3.35, floors=6, first=CORNICE+.55, pitch=FLOOR, start=0):
    for f in range(floors):
        for i, s in enumerate(spots):
            sash(m, wall, s, first+f*pitch, w, h, pane(side, i+start, f))


def base_bays(m, wall, spots, side):
    """Paired rectangular windows above a round-headed ground floor."""
    for i, s in enumerate(spots):
        sash(m, wall, s, 8.35, 2.9, 2.75, pane(side, i, 8, DARK), SHADE)
        arched(m, wall, s, 2.3, 2.75, 5, pane(side, i, 9, DARK))
        if m.detail:
            wall.panel(s, .25, 1.5, .75, DARK, .08)


def crown_bays(m, wall, spots, side, z, w=2.45, h=4.45, balcony=True):
    for i, s in enumerate(spots):
        arched(m, wall, s, z, w, h, pane(side, i, 7, FANLIGHT))
        if m.detail and balcony:
            wall.box(s, z-.12, w+.75, .8, .16, IRON, .36)
            wall.panel(s, z+.04, w+.75, .82, IRON, .76)


def spaced(centre, pitch, n):
    return [centre+pitch*(i-(n-1)/2) for i in range(n)]


def parapet(m, x0, x1, y0, y1, z, h, t=.55, sides="wesn"):
    """Low balustrade. Shadowed gaps suggest the turned balusters."""
    spans = dict(w=((x0, y1), (x0, y0)), e=((x1, y0), (x1, y1)),
                 s=((x0, y0), (x1, y0)), n=((x1, y1), (x0, y1)))
    for key in sides:
        wall = m.wall(*spans[key])
        wall.box(wall.length/2, z, wall.length, t, h, TRIM, -t/2)
        if m.detail:
            n = max(2, round(wall.length/4.6))
            for i in range(n):
                s = wall.length*(i+.5)/n
                wall.panel(s, z+.32, wall.length/n-1, h-.62, SHADE, .05)


def base(m):
    # The marble base wraps the block. The Sixth Street porch cuts into it.
    ring = [(-58.95, -35.7), (58.95, -35.7), (58.95, -18.45), (54.6, -18.45),
            (54.6, 18.45), (58.95, 18.45), (58.95, 35.7), (-58.95, 35.7)]
    m.prism(ring, 0, 12.35, MARBLE, cap=False)
    slab(m, -59.4, 59.4, -36.25, 36.25, 12.35, CORNICE, TRIM, ROOF)
    if m.detail:
        for x0, x1, y0, y1 in ((-59.12, 59.12, -35.92, 35.92),):
            block(m, x0, x1, y0, -35.7, 0, 1.45, STEP)
            block(m, x0, x1, 35.7, y1, 0, 1.45, STEP)
            block(m, x0, -58.95, -35.7, 35.7, 0, 1.45, STEP)
        for y in (-27.18, 27.18):
            block(m, 58.95, 59.12, y-8.74, y+8.74, 0, 1.45, STEP)
        # Architrave line over the second-storey windows.
        for wall in m.walls(rectangle(0, 0, 117.9, 71.4)):
            if wall.a[0] != wall.b[0] or wall.a[0] < 0:
                wall.panel(wall.length/2, 11.38, wall.length, .16, SHADE, .06)

    south = m.wall((-58.95, -35.7), (58.95, -35.7))
    north = m.wall((58.95, 35.7), (-58.95, 35.7))
    west = m.wall((-58.95, 35.7), (-58.95, -35.7))
    for side, wall in ((0, south), (1, north)):
        mid = wall.length/2
        for j, c in enumerate((-50.35, 50.35)):
            base_bays(m, wall, spaced(mid+c, 5.05, 3), side*3+j)
        for i, s in enumerate(spaced(mid, 4.25, 18)):
            # Two entrances with canopies interrupt the Walnut Street shopfronts.
            door = side == 0 and i in (4, 5, 12, 13)
            sash(m, wall, s, 8.35, 2.95, 2.75, pane(side+7, i, 1, DARK), SHADE)
            sash(m, wall, s, .55 if door else 1.7, 3.1, 4.1 if door else 5.45,
                 lit("c79a64") if door else pane(side+7, i, 0, DARK), IRON if door else SHADE)
            if m.detail:
                wall.box(s-2.125, 1.45, .62, .3, 9.9, TRIM, .1)
        for u in (-40.1, 40.1):
            sash(m, wall, mid+u, .5, 1.75, 3.5, DARK, IRON)
            if m.detail:
                sash(m, wall, mid+u, 8.35, 1.6, 2.75, DARK, SHADE)
    for j, (y0, y1) in enumerate(((-35.7, -18.45), (18.45, 35.7))):
        wall = m.wall((58.95, y0), (58.95, y1))
        base_bays(m, wall, spaced(wall.length/2, 5.05, 3), 13+j)
    # Seventh Street has a tall central arch between three-part shopfronts.
    mid = west.length/2
    for j, c in enumerate((-26.7, 26.7)):
        base_bays(m, west, spaced(mid+c, 5.05, 3), 10+j)
    for i, s in enumerate(spaced(mid, 5.1, 7)):
        if i == 3:
            west.arch(s, .9, 5.5, 9.9, SOFFIT, .06, 10 if m.detail else 6)
            west.panel(s, .95, 4.4, 4.5, lit("d6a263"), .16)
            if m.detail:
                west.box(s, 0, 5.5, 2, .45, STEP, .7)
                west.box(s, .45, 5.5, 1.1, .45, STEP, .4)
                west.panel(s, 4.1, 4.4, .45, IRON, .22)
                for t in (-1.1, 0, 1.1):
                    west.panel(s+t, .95, .12, 4.5, IRON, .22)
                west.arch(s, 6.4, 1.7, 1.7, DARK, .14, 8)
                for t in (-3.35, 3.35):
                    west.box(s+t, .9, .95, .5, 10.6, TRIM, .15)
        else:
            sash(m, west, s, 8.35, 3.3, 2.75, pane(12, i, 1, DARK), SHADE)
            sash(m, west, s, 1.7, 3.3, 5.45, pane(12, i, 0, DARK), SHADE)

    for x in (-17.7, 14.8):   # Walnut Street canopies
        block_y = (-39.4, -35.75)
        slab(m, x-4.6, x+4.6, *block_y, 4.25, 4.7, IRON, metal("4b5956"))
        if m.detail:
            for u in (-4.1, 4.1):
                m.column(x+u, -39, 0, .13, 4.25, metal("a08a5c"), 6, cap=False)
        m.light(x, -37.4, 1.9, 4, "ffc27d")


def portico(m):
    # Porch floor and steps, then seven openings between paired columns.
    slab(m, 54.6, 59.1, -18.45, 18.45, 0, 1.5, STEP)
    steps = 5 if m.detail else 2
    for i in range(steps):
        z = 1.5*(steps-i)/(steps+1)
        block(m, 59.1+1.55*i/steps, 59.1+1.55*(i+1)/steps, -7.6, 7.6, 0, z, STEP)
    slab(m, 54.6, 59.15, -18.45, 18.45, 11.05, 12.35, MARBLE)
    pitch = 5.22
    edge = 3.5*pitch
    ys = [-edge+.45, edge-.45]
    for i in range(1, 7):
        ys += [-edge+i*pitch-.78, -edge+i*pitch+.78]
    for y in sorted(ys):
        m.column(58.15, y, 1.5, .62, 9.0, TRIM, 14 if m.detail else 5, .53, cap=False)
        if m.detail:
            m.box(58.15, y, 1.5, 1.45, 1.45, .28, TRIM, bottom=False)
            m.box(58.15, y, 10.42, 1.2, 1.55, .63, TRIM)
            for t in (-.68, .68):   # volutes
                m.beam((57.48, y+t, 10.6), (58.82, y+t, 10.6), .24, TRIM, 6)
    wall = m.wall((54.6, -18.45), (54.6, 18.45))
    for i, s in enumerate(spaced(wall.length/2, pitch, 7)):
        if i == 3:
            wall.panel(s, 1.5, 3, 4.6, lit("d09a5c"), .09)
            wall.arch(s, 7, 3, 2.6, warm("a08a68"), .09, 8 if m.detail else 5)
            if m.detail:
                for t in (-1.5, -.5, .5, 1.5):
                    wall.panel(s+t, 1.5, .14, 4.6, IRON, .15)
                wall.panel(s, 4.4, 3, .3, IRON, .15)
        else:
            arched(m, wall, s, 1.9, 2.5, 4.7, pane(15, i, 0, DARK), grille=True)
            sash(m, wall, s, 8.05, 2.7, 2.5, pane(15, i, 1, DARK), SHADE)
    if m.detail:
        front = m.wall((59.4, -18.45), (59.4, 18.45))
        for s in spaced(front.length/2, 1.3, 28):
            front.panel(s, 12.18, .5, .16, TRIM, .03)
        for y in (-8.2, 8.2):   # bronze lamp standards beside the steps
            m.column(59.75, y, 0, .55, 1.55, STEP, 8)
            m.column(59.75, y, 1.55, .19, 3, IRON, 6, .1)
            m.column(59.75, y, 4.55, .2, .7, lit("ffd596"), 6, .33)
            m.column(59.75, y, 5.25, .38, .4, IRON, 6, .05)
    parapet(m, 55.6, 59.25, -18.45, 18.45, CORNICE, 1.55, .4, "e")
    for y in (-13, 0, 13):
        m.light(56.4, y, 5.5, 7, "ffcf96")


def crown(m, x0, x1, y0, y1, z, top, sides):
    """Marble upper storey, bracketed cornice and balustrade."""
    block(m, x0, x1, y0, y1, z, top-2.3, MARBLE, False)
    slab(m, x0-.6, x1+.6, y0-.6, y1+.6, top-2.3, top-1.55, TRIM, ROOF)
    parapet(m, x0-.1, x1+.1, y0-.1, y1+.1, top-1.55, 1.55, .5, sides)


def corner(m, y0, y1, side, outer):
    """One of the two square pavilions that frame the Sixth Street porch."""
    x0, x1 = 41.8, 58.75
    block(m, x0, x1, y0, y1, CORNICE, CROWN, BRICK, False)
    crown(m, x0, x1, y0, y1, CROWN, 54.5, "wesn")
    block(m, x0-.12, x1+.12, y0-.12, y1+.12, CROWN-.35, CROWN+.12, TRIM)
    faces = [m.wall((x1, y0), (x1, y1)),
             m.wall((x0, y0), (x1, y0)) if outer < 0 else m.wall((x1, y1), (x0, y1))]
    for j, wall in enumerate(faces):
        spots = spaced(wall.length/2, 5.05, 3)
        brick_bays(m, wall, spots, side+j, 3.25)
        crown_bays(m, wall, spots, side+j, CROWN+.65)


def ends(m):
    corner(m, -35.5, -18.45, 20, -1)
    corner(m, 18.45, 35.5, 23, 1)
    # The Sixth Street centre sits back about three metres, with a lower cornice.
    block(m, 41.8, 55.55, -18.45, 18.45, CORNICE, 44.25, BRICK, False)
    block(m, 41.8, 55.55, -18.45, 18.45, 44.25, 49.75, MARBLE, False)
    slab(m, 41.8, 56.1, -18.45, 18.45, 49.75, 50.5, TRIM, ROOF)
    block(m, 55.5, 55.68, -18.45, 18.45, 43.95, 44.35, TRIM)
    parapet(m, 48, 55.75, -18.45, 18.45, 50.5, 1.5, .5, "e")
    wall = m.wall((55.55, -18.45), (55.55, 18.45))
    spots = spaced(wall.length/2, 5.22, 7)
    brick_bays(m, wall, spots, 26, 3.05, h=3.2, pitch=5.18)
    crown_bays(m, wall, spots, 26, 44.75, 2.4, 4.3)
    if m.detail:
        for s in spaced(wall.length/2, 5.22, 6):
            for t in (-.62, .62):
                wall.panel(s+t, 44.8, .55, 3.1, DARK, .08)

    # The western range runs the full length of Seventh Street.
    x0, x1 = -58.75, -41.8
    block(m, x0, x1, -35.5, 35.5, CORNICE, CROWN, BRICK, False)
    crown(m, x0, x1, -35.5, 35.5, CROWN, 54.5, "wsn")
    block(m, x0-.12, x1+.12, -35.62, 35.62, CROWN-.35, CROWN+.12, TRIM)
    west = m.wall((x0, 35.5), (x0, -35.5))
    mid = west.length/2
    for c, n, pitch, k in ((-26.7, 3, 5.05, 0), (0, 7, 5.1, 3), (26.7, 3, 5.05, 10)):
        spots = spaced(mid+c, pitch, n)
        brick_bays(m, west, spots, 30, 3.25, start=k)
        crown_bays(m, west, spots, 30+k, CROWN+.65)
    for j, wall in enumerate((m.wall((x0, -35.5), (x1, -35.5)), m.wall((x1, 35.5), (x0, 35.5)))):
        spots = spaced(wall.length/2, 5.05, 3)
        brick_bays(m, wall, spots, 34+j, 3.25)
        crown_bays(m, wall, spots, 34+j, CROWN+.65)


def ranges(m):
    """Long workshop fronts on Walnut and Sansom, with open stair slots."""
    for sign, side in ((-1, 40), (1, 43)):
        y = 35.35*sign
        inner = 33.2*sign
        lo, hi = sorted((y, inner))
        top = 46.2
        # Back wall of the four open stair balconies.
        for x in (-40.1, 40.1):
            a, b = sorted((inner, 31*sign))
            block(m, x-1.7, x+1.7, a, b, CORNICE, 47.2, SOFFIT, ROOF)
            for f in range(1, 7 if m.detail else 1):
                z = CORNICE+f*FLOOR
                m.box(x, (y+inner)/2, z-.25, 3.4, 2.1, .25, SHADE)
                m.box(x, y, z, 3.4, .1, 1, metal("6d8679"), bottom=False)
            slab(m, x-1.7, x+1.7, lo, hi, 44.4, 47.2, BRICK, ROOF)
        block(m, -38.4, 38.4, min(lo, 31*sign), max(hi, 31*sign), CORNICE, top, BRICK, False)
        block(m, -38.4, 38.4, min(lo, 31*sign), max(hi, 31*sign), top, 50.7, MARBLE, False)
        a, b = sorted((35.45*sign, 34*sign))
        slab(m, -38.4, 38.4, a-.12*(sign < 0), b+.12*(sign > 0), top-.35, top+.1, TRIM)
        wall = m.wall((-38.4, y), (38.4, y)) if sign < 0 else m.wall((38.4, y), (-38.4, y))
        spots = spaced(wall.length/2, 4.25, 18)
        brick_bays(m, wall, spots, side, 2.8, h=3.3)
        for i, s in enumerate(spots):
            sash(m, wall, s, top+.7, 3.1, 2.9, pane(side, i, 6))
        # Broad metal eaves slope back to the set-back storey behind.
        eave = 36.75 if sign < 0 else 36.2
        x0, x1, back = -38.6, 38.6, 31.8*sign
        z0, z1 = (50.75, 52.5) if sign < 0 else (50.3, 52.7)
        tint = metal("9b9789")
        e = eave*sign
        q = [(x0, e, z0+.65), (x1, e, z0+.65), (x1, back, z1), (x0, back, z1)]
        m.quad(*(q if sign < 0 else q[::-1]), tint)
        face = [(x0, e, z0), (x1, e, z0), (x1, e, z0+.65), (x0, e, z0+.65)]
        m.quad(*(face if sign < 0 else [face[1], face[0], face[3], face[2]]), metal("5e6663"))
        under = [(x0, back, z0), (x1, back, z0), (x1, e, z0), (x0, e, z0)]
        m.quad(*(under if sign < 0 else under[::-1]), SOFFIT)
        for x, d in ((x0, -1), (x1, 1)):
            end = [(x, e, z0), (x, back, z0), (x, back, z1), (x, e, z0+.65)]
            m.quad(*(end if d*sign > 0 else end[::-1]), SOFFIT)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .5, STEEL, 12 if m.detail else 4, cap=metal("424a4c"))
    if m.detail:
        for i in range(3):
            a = i*pi/3+.3
            dx, dy = r*.9*cos(a), r*.9*sin(a)
            nx, ny = -sin(a)*.17, cos(a)*.17
            m.quad((x-dx-nx, y-dy-ny, z+.56), (x+dx-nx, y+dy-ny, z+.56),
                   (x+dx+nx, y+dy+ny, z+.56), (x-dx+nx, y-dy+ny, z+.56), PALE)


def atrium(m):
    """Glazed vault over the former light court, on its measured profile."""
    x0, x1 = -34, 20
    profile = [(-9.2, 57.2), (-7.2, 59.5), (-4.6, 61.2), (-1.8, 62.2), (.8, 62.35),
               (3.4, 61.7), (5.9, 60.2), (8.6, 57.6)]
    for (a, za), (b, zb) in zip(profile, profile[1:]):
        m.quad((x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb), glass("6f8a8c"))
    for x, flip in ((x0, True), (x1, False)):
        for (a, za), (b, zb) in zip(profile, profile[1:]):
            p = [(x, a, 56.8), (x, b, 56.8), (x, b, zb), (x, a, za)]
            m.quad(*(p[::-1] if flip else p), glass("5d7779"))
    for a, z in profile[1:-1]:
        m.wire((x0, a, z+.08), (x1, a, z+.08), .09, PALE)
    n = 18 if m.detail else 6
    for i in range(n+1):
        x = x0+(x1-x0)*i/n
        for (a, za), (b, zb) in zip(profile, profile[1:]):
            if m.detail or i in (0, n):
                m.wire((x, a, za+.08), (x, b, zb+.08), .08, PALE)
    m.light(-7, 0, 63, 14, "e8d9b0")
    block(m, 20.1, 23.6, -5, 4.6, 56.8, 60.9, DARK_ROOF)


def hipped(m, x, y, w, d, z, eave, top):
    m.box(x, y, z, w, d, eave-z, PALE, top=False, bottom=False)
    m.prism(rectangle(x, y, w+.5, d+.5), eave, top, DARK_ROOF, cap=False,
            roof=rectangle(x, y, .3, .3))


def roof(m):
    # Main deck, with the taller set-back storeys at each end.
    block(m, -57.6, 44, -31.8, 33.2, 50.4, 57, PALE, ROOF)
    # Studio windows look over the lower eaves.
    for side, wall in ((50, m.wall((-41, -31.8), (28, -31.8))), (51, m.wall((28, 33.2), (-41, 33.2))),
                       (52, m.wall((-57.6, 33.2), (-57.6, -31.8)))):
        n = round(wall.length/4.25)
        for i, s in enumerate(spaced(wall.length/2, 4.25, n-1)):
            wall.panel(s, 54.4, 3.1, 1.9, pane(side, i, 0), .09)
    block(m, 28, 44, -32.6, 33.6, 52.5, 58, PALE, ROOF)
    block(m, 44, 53.4, -18.3, 18.3, 50.5, 56.1, PALE, "d6d5cd")
    block(m, 43.5, 52.4, -33.4, -22.6, 52.9, 56.1, PALE)
    block(m, 43.5, 52.4, 22.6, 33.4, 52.9, 56.1, PALE)
    # Western elevator and plant range.
    block(m, -49.4, -35, -24, 18.6, 57, 62.1, PALE, ROOF)
    block(m, -49.4, -30, -28, -17.6, 57, 62.05, PALE, ROOF)
    block(m, -49.4, -36, 18.6, 32.8, 57, 58.7, PALE, ROOF)
    block(m, -47, -40, 18.8, 32.2, 57, 67.2, PALE, DARK_ROOF)
    block(m, -45.4, -39, 7.2, 12.6, 62.1, 68.2, DUCT)
    block(m, -44.6, -40, 8, 11.8, 68.2, 70.15, STEEL)
    block(m, -44.4, -37.2, -16.4, 3.4, 62.1, 65.1, DUCT, DARK_ROOF)
    # Plant north of the glass vault.
    block(m, -34.6, -13.2, 9, 19.4, 57, 61.1, PALE, ROOF)
    block(m, -26.4, -21, 11, 17.8, 61.1, 62.7, STEEL)
    for x in (-25, -22.4):
        for y in (12, 14.4, 16.8):
            fan(m, x, y, 62.7, 1.05)
    block(m, -10, 28, 22, 25.6, 57, 59, PALE, ROOF)
    block(m, -.8, 15.6, 13.5, 20.6, 57, 63.4, STEEL)
    for x in (1.3, 5.2, 9.6, 13.5):
        fan(m, x, 17, 63.4, 1.75)
    if m.detail:
        block(m, 15.8, 19, 13.6, 16.4, 57, 60, DUCT)
        block(m, 5, 11.5, 27, 30.6, 57.4, 59.2, metal("8a6c5a"))
        for x in (15, 18, 21, 24):
            m.beam((x, 26.6, 59.6), (x, 32, 59.6), .16, DUCT, 4)
    # Wide ducts climbing to each penthouse.
    m.beam((-31, 14.5, 60.6), (-39.5, 10, 64.4), .95, DUCT, 6)
    m.beam((18.5, 17.4, 58.9), (30.5, 28.4, 61), .9, DUCT, 6)
    # South side coolers and the two dark monitor roofs.
    block(m, -20.3, -13.8, -15.2, -9.4, 57, 62.9, PALE, DARK_ROOF)
    for x0, x1 in ((-30, -21.6), (-11.4, -2.6)):
        block(m, x0, x1, -13, -9.6, 57.6, 59.4, STEEL)
        if m.detail:
            for i in range(4):
                fan(m, x0+1.1+i*(x1-x0-2.2)/3, -11.3, 59.4, .72)
    block(m, 3.6, 7.4, -15.8, -13, 57, 60.1, STEEL)
    block(m, -30, -18, -26, -21, 57, 59.3, PALE, "e2e1da")
    block(m, -14, -8.8, -31.2, -27.6, 57, 58.6, STEEL)
    block(m, -10.4, .2, -26.6, -24.4, 57.2, 60, DUCT)
    m.sides([(-5.6, -25), (28, -25), (28, -20.8), (-5.6, -20.8)], 57,
            [(-5.6, -25), (28, -25), (28, -20.8), (-5.6, -20.8)], 59.6, PALE)
    m.quad((-5.6, -25, 59.6), (28, -25, 59.6), (28, -20.8, 60.6), (-5.6, -20.8, 60.6), DARK_ROOF)
    m.quad((28, -20.8, 59.6), (-5.6, -20.8, 59.6), (-5.6, -20.8, 60.6), (28, -20.8, 60.6), PALE)
    # Eastern penthouse behind the porch, and its two hipped stair heads.
    block(m, 36, 44.4, -21.6, 18, 57, 61.4, PALE, "d6d5cd")
    block(m, 28.4, 36, -5.6, 1, 57, 59.7, PALE)
    block(m, 28.4, 36, -15, -10.6, 57, 59.6, PALE)
    block(m, 30, 41.5, -26, -22.6, 58, 61.5, DUCT)
    if m.detail:
        block(m, 29.4, 32, 9.6, 16.8, 57, 58.6, PALE)
        block(m, 29, 35.6, 2.4, 6.6, 57, 59.2, DUCT)
        for x in (40, 42):
            for y in (8, 10, 12, 16):
                m.column(x, y, 61.4, .35, .7, STEEL, 6)
    hipped(m, 38, 22.6, 5.4, 5.2, 58, 61.6, 63.4)
    hipped(m, 38, -.6, 3.4, 5.6, 61.4, 62.1, 63.5)
    hipped(m, 39, -14.6, 2.8, 2.8, 61.4, 62, 62.9)
    m.column(-39.4, -20, 62, .75, 4.4, STEEL, 8 if m.detail else 5, .7)
    # The tall flagpole on the Sixth Street axis.
    m.column(43.5, 0, 61.4, .22, 28.7, PALE, 6 if m.detail else 4, .1)
    x, z = 43.65, 84.4
    for i in range(7 if m.detail else 1):
        n = 7 if m.detail else 1
        h = 4.2/n
        tint = "b34a49" if i % 2 == 0 else "ece8dd"
        for flip in (False, True):
            p = [(x, 0, z+i*h), (x+7, 1.1, z+i*h), (x+7, 1.1, z+i*h+h), (x, 0, z+i*h+h)]
            m.quad(*(p[::-1] if flip else p), tint)
    for d in (-.06, .06):
        p = [(x, d, z+2.1), (x+2.9, .455+d, z+2.1), (x+2.9, .455+d, z+4.2), (x, d, z+4.2)]
        m.quad(*(p[::-1] if d > 0 else p), "354766")


def build(m):
    base(m)
    portico(m)
    ends(m)
    ranges(m)
    atrium(m)
    roof(m)
