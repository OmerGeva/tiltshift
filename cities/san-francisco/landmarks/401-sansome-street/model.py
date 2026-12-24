"""401 Sansome Street. Buff brick arcade of 1906 at Sacramento Street.

Local metres, +X along Sacramento toward Sansome. Datum is the mean
Sacramento sidewalk. See source.json for measured and estimated values.
"""
from math import asin, cos, pi, sin
from art import Model, brick, edges, glass, metal, warm

PLACE = {'name': '401 Sansome Street',
 'at': [-122.4016341, 37.7940705],
 'angle': 9.33,
 'group': 'building',
 'view': [1.5, -1, 7.5, 20.4, 52, 300],
 'detail': 42,
 'replace': [[0, 0, 12, 5]]}

W, E, S, N = -15.55, 14.72, -5.07, 5.0     # finished wall faces
DEEP = .3                                  # windows sit behind the brick face
BRICK, SHADE, PALE = brick("cbae82"), "a88d67", brick("d6bb90")
STONE, STONE_TOP = "b5a78e", "bcb19c"
FRAME, IRON = "57503f", "4b4a48"
PANE, BLACK, GREEN = glass("4a565c"), "303338", "2f5a3a"
LAMP = warm("545b5a")
# (bay, storey) of occupied rooms. Bays count west to east, then south to north.
SACRAMENTO = {(1, 2), (4, 1), (5, 1), (7, 3), (2, 4)}
SANSOME = {(1, 3), (2, 1), (0, 4)}
PUB = {2, 4, 5}


def arc(s, spring, r, rise, n):
    """Points on a circular arch from its right springing to its left."""
    k = (r*r+rise*rise)/(2*rise)
    half = pi/2 if rise >= r else asin(r/k)
    return [(s+k*sin(half*(1-2*i/n)), spring+rise-k+k*cos(half*(1-2*i/n)))
            for i in range(n+1)]


def plate(m, wall, lo, hi, holes, out, paint, depth):
    """One brick face with real openings and their returns."""
    flat = Model()
    flat.cap([(0, lo), (wall.length, lo), (wall.length, hi), (0, hi)], 0, paint, holes)
    for a, b, c, _ in flat.faces:
        m.tri(*(wall.pt(p[0], p[1], out) for p in (a, b, c)), paint)
    for hole in holes:
        for (s, z), (t, y) in edges(hole):
            m.quad(wall.pt(t, y, out), wall.pt(s, z, out),
                   wall.pt(s, z, out-depth), wall.pt(t, y, out-depth), paint)


def sash(m, wall, s, z, w, h, pane):
    """A one-over-one window in a dark timber frame."""
    wall.panel(s, z, w, h, pane, .04)
    if m.detail:
        for side in (-1, 1):
            wall.panel(s+side*(w/2-.05), z, .1, h, FRAME, .07)
        for y in (z, z+h*.52, z+h-.1):
            wall.panel(s, y, w, .1, FRAME, .075)


def facade(m, a, b, bays, margin, lit, street):
    """Wall runs left to right as seen from the street, at the window plane."""
    wall = m.wall(a, b)
    pitch = (wall.length-2*margin)/bays
    at = [margin+pitch*(i+.5) for i in range(bays)]
    half = pitch*.335
    steps = 10 if m.detail else 5
    doors = {0, 6} if street else {0, 2}
    # Ground storey with segmental heads.
    holes = []
    for i, s in enumerate(at):
        sill = .03 if i in doors else .82
        holes.append([(s-half, sill), (s+half, sill)] + arc(s, 3.38, half, .42, 4))
    plate(m, wall, -1.2, 4.72, holes, DEEP+.1, BRICK, DEEP+.1)
    for i, s in enumerate(at):
        sill = .03 if i in doors else .82
        pane = LAMP if (i in PUB if street else i == 1) else PANE
        wall.panel(s, sill, 2*half, 3.8-sill, PANE, .02)
        wall.panel(s, max(sill, .9)+.08, 2*half-.3, 1.95, pane, .05)
        if m.detail:
            wall.panel(s, 3.0, 2*half, .13, FRAME, .09)
            wall.panel(s, sill, .09, 3.0-sill, FRAME, .09)
            for e in (-1, 1):
                wall.panel(s+e*(half-.05), sill, .1, 3.4-sill, FRAME, .09)
            # Alternate raised voussoirs over each opening.
            for j in range(-3, 4):
                t = j*.2
                p, q = s+half*1.0*t*1.55, s+half*1.0*t*2.05
                y = 3.86-.42*(t/.62)**2*.8
                c = DEEP+.15
                m.quad(wall.pt(p-.09, y, c), wall.pt(p+.09, y, c),
                       wall.pt(q+.11, y+.56, c), wall.pt(q-.11, y+.56, c), PALE)
    if m.detail:
        # Rusticated courses, confined to the piers.
        ends = [0] + [x for s in at for x in (s-half, s+half)] + [wall.length]
        for j in range(5):
            for p, q in zip(ends[::2], ends[1::2]):
                wall.panel((p+q)/2, .62+j*.56, q-p, .06, SHADE, DEEP+.115)
    # A giant arcade ties the second and third storeys together.
    holes = [[(s-half, 5.3), (s+half, 5.3)] + arc(s, 10.72, half, half, steps) for s in at]
    plate(m, wall, 4.72, 12.4, holes, DEEP, BRICK, DEEP)
    for i, s in enumerate(at):
        w = 2*half-.24
        sash(m, wall, s, 5.62, w, 2.32, LAMP if (i, 2) in lit else PANE)
        pane = LAMP if (i, 3) in lit else PANE
        r = half-.14
        ring = [(s-r, 9.36), (s+r, 9.36)] + arc(s, 10.72, r, r, steps)
        flat = Model()
        flat.cap(ring, 0, pane)
        for p, q, c, _ in flat.faces:
            m.tri(*(wall.pt(x[0], x[1], .04) for x in (p, q, c)), pane)
        wall.box(s, 9.12, 2*half, .2, .2, STONE, .1)
        if m.detail:
            wall.box(s, 8.02, 2*half, .16, .16, STONE, .08)
            wall.box(s, 5.42, 2*half, .18, .16, STONE, .09)
            wall.panel(s, 8.36, 2*half-.45, .6, SHADE, .05)
            wall.panel(s, 8.44, 2*half-.61, .44, PALE, .075)
            wall.panel(s, 9.36, .09, 1.36+r, FRAME, .07)
            wall.panel(s, 10.5, 2*r, .1, FRAME, .075)
            # Two raised brick orders around the arch.
            for r1, r2, out, tint in ((half+.02, half+.2, .06, PALE), (half+.3, half+.42, .1, PALE)):
                p, q = arc(s, 10.72, r1, r1, 12), arc(s, 10.72, r2, r2, 12)
                for j in range(12):
                    c = DEEP+out
                    m.quad(wall.pt(*p[j], c), wall.pt(*q[j], c), wall.pt(*q[j+1], c), wall.pt(*p[j+1], c), tint)
    if m.detail:
        for i in range(bays+1):
            s = margin+pitch*i
            wide = pitch-2*half-.42
            wall.box(s, 5.1, wide, .12, 5.5, PALE, DEEP+.05)
            wall.box(s, 10.6, wide+.12, .18, .13, STONE, DEEP+.08)
    # Smaller square windows under the cornice.
    holes = [[(s-half*.86, 12.98), (s+half*.86, 12.98), (s+half*.86, 14.62), (s-half*.86, 14.62)] for s in at]
    plate(m, wall, 12.4, 16.2, holes, DEEP, BRICK, DEEP)
    for i, s in enumerate(at):
        sash(m, wall, s, 12.98, half*1.72, 1.64, LAMP if (i, 4) in lit else PANE)
    if m.detail:
        wall.box(wall.length/2, 14.98, wall.length, .1, .1, STONE, DEEP+.04)
        if not street:
            wall.panel(wall.length/2, 15.2, wall.length*.6, .5, SHADE, DEEP+.03)
            wall.panel(wall.length/2, 15.27, wall.length*.6-.16, .36, PALE, DEEP+.05)
    return wall, at, half


def corner(m, z, h, out, paint, top=None):
    """A course on both streets, mitred by overlap-free lengths."""
    inner = .5
    m.box((W+E+out)/2, S+(inner-out)/2, z, E+out-W, inner+out, h, paint, top=top)
    m.box(E+(out-inner)/2, (S+inner+N)/2, z, inner+out, N-S-inner, h, paint, top=top)


def awnings(m, wall, at, half):
    """Plain sloping canvas and one barrel canopy, without lettering."""
    face = DEEP+.12
    for first, last, paint in ((1, 1, "57675c"), (2, 5, BLACK)):
        a, b = at[first]-half-.35, at[last]+half+.35
        hi, lo, reach = 4.42, 3.3, face+1.45
        p, q, r, t = wall.pt(a, hi, face), wall.pt(b, hi, face), wall.pt(b, lo, reach), wall.pt(a, lo, reach)
        m.quad(t, r, q, p, paint)
        m.quad(wall.pt(a, lo-.32, reach), wall.pt(b, lo-.32, reach), r, t, paint)
        for s, flip in ((a, 1), (b, -1)):
            tri = [wall.pt(s, lo, face), wall.pt(s, lo, reach), wall.pt(s, hi, face)]
            m.tri(*tri[::flip], BLACK)
    s, r, reach, foot = at[6], half+.28, face+1.55, 3.0
    top = arc(s, foot+.45, r, .85, 8 if m.detail else 4)
    path = [(s+r, foot)] + top + [(s-r, foot)]
    for (x, z), (y, v) in zip(path, path[1:]):
        m.quad(wall.pt(x, z, face), wall.pt(x, z, reach), wall.pt(y, v, reach), wall.pt(y, v, face), GREEN)
        m.tri(wall.pt(s, foot, reach), wall.pt(x, z, reach), wall.pt(y, v, reach), GREEN)


def fire_escape(m, wall, s):
    """Three iron landings and their stair flights on the west bay."""
    lo, hi = DEEP+.06, DEEP+1.05
    levels = (5.25, 9.05, 12.75)
    for z in levels:
        wall.box(s, z, 2.75, hi-lo, .1, IRON, (lo+hi)/2)
        if not m.detail:
            continue
        for y in (z+.5, z+.95):
            m.rail([wall.pt(s-1.37, y, lo), wall.pt(s-1.37, y, hi), wall.pt(s+1.37, y, hi), wall.pt(s+1.37, y, lo)], .03, IRON, 4)
        for j in range(8):
            t = s-1.37+j*2.74/7
            m.beam(wall.pt(t, z, hi), wall.pt(t, z+.95, hi), .022, IRON, 3)
    if m.detail:
        for z, y in zip(levels, levels[1:]):
            for out in (hi-.12, hi-.5):
                m.beam(wall.pt(s-1.0, z+.1, out), wall.pt(s+.85, y, out), .04, IRON, 4)
            for j in range(1, 9):
                t = j/9
                x, h = s-1.0+1.85*t, z+.1+(y-z-.1)*t
                m.beam(wall.pt(x, h, hi-.5), wall.pt(x, h, hi-.12), .03, IRON, 3)
        for t in (s+.75, s+1.15):
            m.beam(wall.pt(t, 2.6, hi-.1), wall.pt(t, 5.25, hi-.1), .035, IRON, 4)
            m.beam(wall.pt(t, 12.8, hi-.1), wall.pt(t, 16.6, hi-.1), .03, IRON, 4)


def roof(m):
    """Surveyed fall toward the west, party walls and rooftop plant."""
    white, deck = "c9cac6", lambda x: 15.8+.5*(x-W)/(E-W)
    inner = [(W+.3, S+.5), (E-.5, S+.5), (E-.5, 3.5), (W+.3, 3.5)]
    m.quad(*[(x, y, deck(x)) for x, y in inner], white)
    m.box(W+.15, (S+.5+3.5)/2, 15.5, .3, 3.0-S, 1.65, BRICK, top=STONE_TOP)
    m.box((W+E-.5)/2, 3.8, 15.5, E-.5-W, .6, 1.8, BRICK, top=STONE_TOP)
    # The survey line continues to the next deck behind this party wall.
    m.box((W+E-.5)/2, 4.55, 15.5, E-.5-W, .9, 1.0, BRICK, top="b3b2b4")
    # Low platforms, cabinets and brick-coloured flues.
    m.box(-14.0, 2.25, 15.7, 2.5, 2.5, 1.55, "b5b2aa", top=white)
    m.box(-1.2, 1.15, 15.9, 6.6, 2.9, .7, "a5a59f", top="b9bab5")
    m.box(4.85, 2.15, 15.9, 2.2, 2.2, .9, "b5b2aa", top=white)
    m.box(-3.0, 1.0, 16.6, 1.9, 1.45, 1.8, metal("a9adab"))
    m.box(-1.35, 1.0, 16.6, .7, 1.3, 2.2, metal("bfc2be"))
    m.box(1.55, .9, 16.6, 1.25, 1.1, 1.4, metal("a9adab"))
    # Glazed gable over the light court beside the north wall.
    a, b, y0, y1 = 6.25, 9.35, 1.25, 5.0
    mid = (a+b)/2
    m.box(mid, (y0+y1)/2, 15.8, b-a, y1-y0, 2.35, "b8b1a3", top=False)
    p = [(a, y0, 18.15), (b, y0, 18.15), (b, y1, 18.15), (a, y1, 18.15)]
    u, v = (mid, y0, 19.25), (mid, y1, 19.25)
    m.quad(p[0], u, v, p[3], PANE)
    m.quad(p[1], p[2], v, u, PANE)
    m.tri(p[0], p[1], u, "b8b1a3")
    m.tri(p[2], p[3], v, "b8b1a3")
    for x, y, w, d in ((-10.45, 2.4, .8, 1.6), (10.1, 2.6, .9, 1.05), (-11.65, -.6, .7, 1.0)):
        m.box(x, y, 15.7, w, d, 4.2, BRICK)
        if m.detail:
            m.box(x, y, 19.9, w+.16, d+.16, .2, STONE)
    if m.detail:
        for j in range(1, 6):
            y = y0+(y1-y0)*j/6
            for x in (a, b):
                m.beam((x, y, 18.18), (mid, y, 19.28), .035, "d0cec4", 3)
        # Cable tray to the south parapet.
        m.beam((6.4, -.5, 16.3), (10.8, -2.6, 16.38), .08, "9a9c98", 4)
        m.beam((10.8, -2.6, 16.38), (10.8, S+.5, 16.38), .08, "9a9c98", 4)
        for x, y in ((-6.5, -2.1), (2.8, -3.0), (12.2, 1.4), (-9.2, -3.1)):
            m.column(x, y, 15.8, .13, .85, metal("8e9290"), 8)


def terrace(m, wall, at):
    """Bar-height tables along the open pub windows."""
    for s in at[2:6]:
        x = 1.35
        wall.box(s, 1.02, 1.9, .5, .07, "8d6845", x)
        for e in (-.7, .7):
            wall.box(s+e, -.05, .08, .08, 1.07, IRON, x)
        for e in (-.6, 0, .6):
            wall.box(s+e, .68, .3, .3, .06, "6f5038", x+.5)
            wall.box(s+e, -.05, .13, .13, .73, IRON, x+.5)


def build(m):
    m.sides([(W, S+DEEP), (E-DEEP, S+DEEP), (E-DEEP, N), (W, N)], -1.2,
            [(W, S+DEEP), (E-DEEP, S+DEEP), (E-DEEP, N), (W, N)], 15.9, BRICK)
    south, bays, half = facade(m, (W, S+DEEP), (E, S+DEEP), 9, .72, SACRAMENTO, True)
    facade(m, (E-DEEP, S), (E-DEEP, N), 3, .6, SANSOME, False)
    # Returns close the recessed window plane at the two party lines.
    for z, y, out in ((-1.2, 4.72, .1), (4.72, 16.2, 0)):
        m.quad((W, S+DEEP, z), (W, S-out, z), (W, S-out, y), (W, S+DEEP, y), BRICK)
        m.quad((E+out, N, z), (E-DEEP, N, z), (E-DEEP, N, y), (E+out, N, y), BRICK)
    # Ground face stands proud, so close its small outer corner.
    m.quad((E, S-.1, -1.2), (E+.1, S-.1, -1.2), (E+.1, S-.1, 4.72), (E, S-.1, 4.72), BRICK)
    m.quad((E+.1, S-.1, -1.2), (E+.1, S, -1.2), (E+.1, S, 4.72), (E+.1, S-.1, 4.72), BRICK)
    corner(m, 4.7, .2, .24, STONE)
    corner(m, 4.9, .22, .42, STONE, STONE_TOP)
    corner(m, 12.4, .18, .16, STONE)
    corner(m, 12.58, .22, .34, STONE, STONE_TOP)
    corner(m, 15.9, .28, .24, STONE)
    corner(m, 16.62, .3, 1.0, STONE)
    corner(m, 16.92, .28, 1.12, STONE, STONE_TOP)
    corner(m, 16.18, .44, .12, SHADE)
    if m.detail:
        for j in range(40):
            m.box(W+.4+j*(E-W-.4)/39, S-.52, 16.22, .32, .8, .4, STONE)
        for j in range(13):
            m.box(E+.52, S+.35+j*(N-S-.7)/12, 16.22, .8, .32, .4, STONE)
    awnings(m, south, bays, half)
    fire_escape(m, south, bays[0])
    roof(m)
    if m.detail:
        terrace(m, south, bays)
        for i in (2, 3, 4, 5):
            s = bays[i]+(bays[1]-bays[0])/2
            south.box(s, 2.62, .16, .16, .26, LAMP, DEEP+.2)
        # Small tricolour above the main entrance.
        a, b = south.pt(bays[5]+.9, 4.95, .7), south.pt(bays[5]+.9, 6.0, 2.0)
        m.beam(a, b, .03, "d9d5ca", 4)
        for k, tint in enumerate(("3c8a5b", "f0eee6", "d98443")):
            lo, hi = (1.05+k*.4, 1.05+k*.4+.4)
            q = [south.pt(bays[5]+.9+t, 5.72-dz, 1.7) for t, dz in
                 ((lo-1.05, .75+.22*k), (hi-1.05, .97+.22*k), (hi-1.05, .22+.22*k), (lo-1.05, .22*k))]
            m.quad(*q, tint)
    m.light(*south.pt(bays[3], .3, 1.3), 4.5, "ffbf84")
    m.light(*south.pt(bays[5], .3, 1.3), 3.8, "ffbf84")
