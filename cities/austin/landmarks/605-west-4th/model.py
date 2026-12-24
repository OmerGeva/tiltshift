"""605 West 4th Street · Austin, Texas. Three office floors over a creekside garage."""
from art import glass, metal, pavers, window

PLACE = {'name': '605 West 4th Street',
 'at': [-97.7499543, 30.2677143],
 'angle': -18.0,
 'group': 'building',
 'order': 99,
 'view': [-2, 1, 6.5, 19.05, 56, 143],
 'detail': 67,
 'replace': [[-1, -1, 3, 3]],
 'anchor': [-1, 0, 18.4]}

# Levels above the 4th Street sidewalk, from classified 2017 returns.
SOFFIT, SECOND, THIRD, ROOF, PARAPET = 4.7, 5.6, 9.7, 13.7, 14.2
FIRST, FOOT = .95, -8
W, E, S, N = -14.8, 16.87, -19.5, 18.06
WING, ELBOW = -20.44, 5.95
CORE = 13.3                       # west side of the raised northeast bay
RECESS = -13.4                    # first floor wall behind the west ledge

STUCCO = "d3d0c6"
TRIM = "bdbdb7"
DARK = metal("4a5357")
PALE = metal("d3d7d6")
PANE = glass("456473")
VOID = "2b3032"


def occupied(face, floor, bay):
    """A sparse, repeatable set of working rooms."""
    return (face*5+floor*7+bay*11) % 13 in (1, 6)


def glazing(m, wall, face, start, stop, count, share=.86):
    """Two floors of tall windows between slim piers on part of one wall."""
    step = (stop-start)/count
    for floor, z in enumerate((SECOND, THIRD)):
        z, h = z-.05, 3.35
        if not m.detail:
            wall.panel((start+stop)/2, z, stop-start-step*(1-share), h, PANE, .06)
        for i in range(count):
            s = start+step*(i+.5)
            on = occupied(face, floor, i)
            if m.detail:
                wall.panel(s, z, step*share, h, window("587580") if on else PANE, .06)
                wall.panel(s, z+2.45, step*share, .09, DARK, .1)
                if step > 2.2:
                    wall.panel(s, z, .08, h, DARK, .1)
            elif on:
                wall.panel(s, z, step*share, h, window("587580"), .12)


def shades(m, wall, start, stop, count):
    """The broken line of pale sunshades that edges the west roof."""
    step = (stop-start)/count
    for z in (THIRD-.72, ROOF-.42):
        if not m.detail:
            wall.box((start+stop)/2, z, stop-start, .62, .12, PALE, .37)
            continue
        for i in range(count):
            wall.box(start+step*(i+.5), z, step*.72, .62, .1, PALE, .37)


def shell(m):
    ring = [(W, S), (E, S), (E, N), (WING, N), (WING, ELBOW),
            (RECESS, ELBOW), (RECESS, 4.75), (W, 4.75)]
    t = .32
    inner = [(W+t, S+t), (E-t, S+t), (E-t, N-t), (WING+t, N-t), (WING+t, ELBOW+t),
             (RECESS+t, ELBOW+t), (RECESS+t, 4.75-t), (W+t, 4.75-t)]
    m.sides(ring, SOFFIT, ring, PARAPET, STUCCO)
    m.cap(ring[::-1], SOFFIT, "aaa79d")
    m.cap(inner, ROOF, "cccbc4")
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, "d0cec5")
    m.cap(ring, PARAPET, PALE, holes=[inner[::-1]])
    south, east, north, west, _, _, _, long = m.walls(ring)
    glazing(m, south, 0, 1.2, south.length-1.2, 9, .62)
    glazing(m, east, 1, 2.2, 19.4, 5, .5)
    glazing(m, north, 2, E-CORE+.5, north.length-.6, 12)
    glazing(m, west, 3, .5, west.length-.5, 5)
    glazing(m, long, 4, .5, long.length-.5, 10)
    shades(m, west, .5, west.length-.5, 7)
    shades(m, long, .5, long.length-.5, 14)
    # Slim stair window on the closed northeast bay.
    north.panel(1.75, SECOND, .8, 7.3, PANE, .06)
    if m.detail:
        for wall in (north, west, long, south):
            wall.panel(wall.length/2, THIRD-.42, wall.length, .1, TRIM, .045)
            wall.panel(wall.length/2, SOFFIT+.02, wall.length, .16, TRIM, .045)


def ground_floor(m):
    ring = [(RECESS, S+.02), (E-.02, S+.02), (E-.02, N-.45), (RECESS, N-.45)]
    m.sides(ring, FOOT, ring, SOFFIT, "aaa79e")
    south, east, north, west = m.walls(ring)
    # Storefront, lobby and vehicle door under the continuous canopy.
    first = E-CORE
    north.panel(first+4.1, .15, 6.2, 3.3, VOID, .05)
    if m.detail:
        for i in range(1, 7):
            north.panel(first+4.1, .15+i*.47, 6.2, .05, "555c5e", .08)
    start, stop, count = first+8.2, north.length-.4, 7
    step = (stop-start)/count
    if not m.detail:
        north.panel((start+stop)/2, .35, stop-start, 3.35, PANE, .05)
    for i in range(count):
        on = i in (1, 5)
        if m.detail or on:
            north.panel(start+(i+.5)*step, .35, step*.9, 3.35,
                        window("587580") if on else PANE, .05 if m.detail else .1)
    north.box((first+north.length)/2-2.3, 3.86, 21.8, 1.5, .24, DARK, 1.2)
    # First floor glass is set behind a ledge above the open garage.
    length = 24.25
    for i in range(8):
        s = west.length-(i+.5)*length/8
        on = i in (2, 7)
        west.panel(s, FIRST+.1, length/8*.88, 3.25, window("587580") if on else PANE, .05)
    m.box((W+RECESS)/2, (S+4.75)/2, FIRST-.4, RECESS-W, length, .4, TRIM)
    for low, high in ((-2.2, .35), (-5.5, -2.85)):
        west.panel(west.length-length/2, low, length-.5, high-low, VOID, .05)
    for i in range(5):
        m.box(W+.3, S+.35+i*(length-.7)/4, FOOT, .5, .55, FIRST-.4-FOOT, "aaa79e",
              top=False, bottom=False)
    if m.detail:
        m.box(W+.32, (S+4.75)/2, -2.55, .2, length, .8, "aaa79e")
        top = FIRST+1.05
        m.beam((W+.08, S+.1, top), (W+.08, 4.65, top), .035, DARK, 4)
        for i in range(15):
            y = S+.1+i*(length-.2)/14
            m.beam((W+.08, y, FIRST), (W+.08, y, top), .025, DARK, 4)
        for i in range(6):
            south.panel(3+i*5.1, 2, 2.5, 1.7, PANE, .05)


def porch(m):
    """Entry deck beneath the two cantilevered office floors."""
    y0 = 11.2
    m.box((WING+RECESS)/2, (y0+N)/2, FOOT, RECESS-WING, N-y0, .2-FOOT, "b5b1a5",
          top=pavers("c4beaf"), bottom=False)
    m.box(-15.75, 16.9, .2, 4.7, 2.2, .7, "b5b1a5", top=pavers("c4beaf"), bottom=False)
    for x, y in ((WING+.55, N-.55), (WING+.55, ELBOW+.6)):
        m.column(x, y, FOOT, .24, SOFFIT-FOOT, "c6c4bb", 12 if m.detail else 6, cap=False)
    m.box(RECESS-.03, 13.4, .25, .06, 2.4, 3.2, window("6f8186"), bottom=False)
    if m.detail:
        for i in range(4):
            m.box(-18.27-i*.32, 16.9, .2, .32, 2.2, .7-(i+1)*.15, "b5b1a5", bottom=False)
        top = 1.28
        m.beam((WING+.1, y0+.1, top), (WING+.1, N-.1, top), .035, DARK, 4)
        m.beam((WING+.1, y0+.1, top), (RECESS-.1, y0+.1, top), .035, DARK, 4)
        for i in range(8):
            y = y0+.1+i*(N-y0-.2)/7
            m.beam((WING+.1, y, .2), (WING+.1, y, top), .025, DARK, 4)


def rooftop(m):
    z = ROOF
    # Raised bay, access hatch and the low enclosure on the south edge.
    m.box((CORE+E-.32)/2, (2.4+N-.32)/2, z, E-.32-CORE, N-.32-2.4, .42, "d0cec5",
          top="d5d4cd", bottom=False)
    m.box(-9.6, 7.4, z, 2.9, 4.4, .68, "bfc4c4", top="a5afb5", bottom=False)
    m.box(-8.7, -17.75, z, 5.6, 2.5, .78, "d0cec5", top="d5d4cd", bottom=False)
    # Low supply ducts between the packaged units.
    duct = metal("b5bcbf")
    for x, y, w, d in ((-2.4, -9.9, 2.1, 15), (-3.7, 3.5, 2, 8.4), (3.6, -11.6, 2.4, 1.6),
                       (-5.9, -.95, 6.4, 1.3), (2.35, 8.2, 2, 3.8)):
        m.box(x, y, z+.32, w, d, 1.0 if y < 8 else 1.6, duct)
    units = ((1.85, -5.35, 2.5, 4.1, 17.6, 3), (6.85, -11.35, 2.5, 4.1, 17.6, 3),
             (7.35, -6.6, 4.6, 2.5, 16.6, 3), (-8.9, -3.85, 2.5, 4.1, 16.5, 3),
             (-7.4, 1.15, 2.6, 3.7, 16.5, 2), (10.85, 1.9, 2.5, 4.2, 16.7, 3),
             (2.35, 4.4, 3.6, 2.6, 16.5, 2))
    for x, y, w, d, top, fans in units:
        m.box(x, y, z+.3, w, d, top-z-.3, "d4d6d1", top="e6e7e2", bottom=False)
        if not m.detail:
            continue
        m.box(x, y, z, w-.3, d-.3, .3, VOID, top=False, bottom=False)
        m.box(x, y, z+.75, w+.05, d+.05, (top-z)*.33, "8c9495", top=False, bottom=False)
        for i in range(fans):
            for side in (-1, 1):
                q = ((i+.5)/fans-.5)*.86
                a, b = (x+q*w, y+side*d*.23) if w > d else (x+side*w*.23, y+q*d)
                m.column(a, b, top, .47, .1, "3d4548", 10)
    if not m.detail:
        return
    # Dark walkway pads on the pale membrane.
    for x, y, length, along_x in ((2.8, 12.8, 14.4, 1), (9.7, 8.6, 7.6, 0), (.1, 8.4, 6.6, 0),
                                  (-6.6, 9.5, 5.4, 0), (-11.2, -5.4, 15.5, 0),
                                  (12.6, -5.9, 7, 0), (-7.3, -15.6, 6.4, 1),
                                  (2.6, -14.3, 5.2, 1), (6.4, -.6, 5, 1)):
        n = round(length/1.25)
        for i in range(n):
            q = (i+.5)/n*length-length/2
            m.box(x+q*along_x, y+q*(1-along_x), z, 1.05 if along_x else .62,
                  .62 if along_x else 1.05, .06, "6d7170", bottom=False)
    for x, y in ((12, 8), (6, 14.6), (-12.4, 14), (13.5, -14), (-4.6, -13.5), (6.2, 10.4)):
        m.column(x, y, z, .11, .75, "c9ccca", 6)


def build(m):
    shell(m)
    ground_floor(m)
    porch(m)
    rooftop(m)
    for x in (-5.5, 2.5, 10.5):
        m.light(x, N+.7, 3.72, 4.2, "ffc98a", m.detail)
    m.light(-17, 14.4, SOFFIT-.2, 4.6, "ffc98a", m.detail)
