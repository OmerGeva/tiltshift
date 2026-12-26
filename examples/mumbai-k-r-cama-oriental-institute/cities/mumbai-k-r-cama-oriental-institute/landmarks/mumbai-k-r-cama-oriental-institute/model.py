"""K. R. Cama Oriental Institute, Bombay Samachar Marg, Fort, Mumbai.

The street front is on -Y and the church side is on -X. The outer envelope
follows one machine-inferred roof outline. Heights and openings are estimates.
"""
from math import cos, pi, sin
from art import glass, metal, standing_seam, warm


ENVELOPE = [[-7.65, -17.9], [7.65, -17.9], [7.65, -9.55], [4.5, -9.55], [4.5, 17.9], [-7.65, 17.9]]
PLACE = dict(name="K. R. Cama Oriental Institute", at=[72.8336724, 18.9271846],
             group="attraction", angle=84, view=[0, -3, 9, 18.9, 58, -57],
             detail=54, replace=[ENVELOPE],
             lot=dict(ground=[[-8.2, -19.3], [8.2, -19.3], [8.2, -9], [5.1, -9], [5.1, 18.4], [-8.2, 18.4]],
                      surface="plaza"))

CREAM = "e8d3a2"
PALE = "f0dfb6"
SHADE = "cdb685"
MAROON = "6b2f35"
FRAME = "d9d6cf"
GLASS = glass("3d4a55")
LIT = warm("8d7a5f")
DARK = "2b2526"
STONE = "bda98a"
MARBLE = "c9ccc8"
ROOF = "a89f90"
SHEET = standing_seam("5a5450")
STEEL = metal("8f9294")

FRONT, BACK, LEFT, RIGHT, REAR_RIGHT, STEP = -17.4, 17.4, -7., 7., 3.85, -10.05
R = 1.3
EAVE = 16.6


def curve(out, n):
    """The front with its two rounded corners, from the left flank to the right."""
    r = R+out
    a = [(LEFT+R-r*cos(pi/2*i/n), FRONT+R-r*sin(pi/2*i/n)) for i in range(n+1)]
    return a+[(-x, y) for x, y in a[::-1]]


def ribbon(m, low, z, high, top, tint):
    for a, b, c, d in zip(low, low[1:], high[1:], high):
        m.quad((*a, z), (*b, z), (*c, top), (*d, top), tint)


def lit(j, i, f):
    return (j*31+i*17+f*43+i*f*13+j*f*7) % 29 < 4


def front(m):
    """A flat wall with real reveals. Openings are (centre, sill, width, height, depth)."""
    w = m.wall((LEFT+R, FRONT), (RIGHT-R, FRONT))
    mid = w.length/2
    holes = [(0, .9, 3.5, 4.75, 1.5), (0, 9., 4.1, 1.7, .55), (0, 13.8, 3.7, 1.3, .4),
             (-5.1, 2.8, .75, 2.6, .35), (5.1, 2.8, .75, 2.6, .35)]
    ss = sorted({0, w.length, *(round(mid+h[0]+k*h[2]/2, 4) for h in holes for k in (-1, 1))})
    zs = sorted({0, EAVE, *(round(v, 4) for h in holes for v in (h[1], h[1]+h[3]))})
    for a, b in zip(ss, ss[1:]):
        for c, d in zip(zs, zs[1:]):
            s, z = (a+b)/2-mid, (c+d)/2
            if not any(abs(s-h[0]) < h[2]/2 and h[1] < z < h[1]+h[3] for h in holes):
                w.panel((a+b)/2, c, b-a, d-c, CREAM, 0)
    for s, z, wide, h, deep in holes:
        l, r, t = mid+s-wide/2, mid+s+wide/2, z+h
        m.quad(w.pt(l, z), w.pt(l, z, -deep), w.pt(l, t, -deep), w.pt(l, t), SHADE)
        m.quad(w.pt(r, z, -deep), w.pt(r, z), w.pt(r, t), w.pt(r, t, -deep), SHADE)
        m.quad(w.pt(l, z), w.pt(r, z), w.pt(r, z, -deep), w.pt(l, z, -deep), PALE)
        m.quad(w.pt(l, t, -deep), w.pt(r, t, -deep), w.pt(r, t), w.pt(l, t), SHADE)

    # Entrance: half-raised shutter, paired columns and plain bracket capitals.
    w.panel(mid, .9, 3.5, 2.5, DARK, -1.5)
    w.panel(mid, 3.4, 3.5, 2.25, "8e9498", -1.42)
    for k in (-1, 1):
        x, y = w.xy(mid+k*1.3, -.62)
        m.column(x, y, .9, .23, 3.5, STONE, 12 if m.detail else 6, .19, cap=False)
        m.box(x, y, 4.4, .56, .56, .3, STONE)
        m.box(x-k*.2, y, 4.7, .95, .5, .95, STONE)
        if m.detail:
            m.box(x, y, .9, .6, .6, .22, STONE, bottom=False)
        # Maroon jambs, stepped surround and wainscot lines.
        w.box(mid+k*1.92, 0, .34, .22, 5.99, MAROON, .05)
        w.box(mid+k*3.3, 2.55, .26, .16, 3.95, MAROON, .04)
        w.box(mid+k*4.5, 2.55, 2.14, .16, .24, MAROON, .04)
        w.box(mid+k*3.03, 0, 1.3, 1.25, .62, "a87b72", .62)
        w.box(mid+k*3.03, .62, 1.1, 1.05, .6, MAROON, .54)
        # Plain round bosses stand in for the carved rosettes.
        m.beam(w.pt(mid+k*2.65, 6.75, 0), w.pt(mid+k*2.65, 6.75, .09), .24, MAROON, 12 if m.detail else 6)
        n = 12 if m.detail else 6
        c = w.pt(mid+k*2.65, 6.75, .09)
        rim = [w.pt(mid+k*2.65+.24*cos(2*pi*i/n), 6.75+.24*sin(2*pi*i/n), .09) for i in range(n)]
        for a, b in zip(rim, rim[1:]+rim[:1]):
            m.tri(c, a, b, MAROON)
    w.box(mid, 5.65, 3.5, .22, .34, MAROON, .05)
    w.box(mid, 7.4, 5.9, .18, .24, MAROON, .05)
    for i in range(5):
        w.box(mid, 0, 4.7, 1.5-.3*i, .18*(i+1), MARBLE, (1.5-.3*i)/2)
    if m.detail:
        for z in (3.7, 4., 4.3, 4.6, 4.9, 5.2):
            w.panel(mid, z, 3.5, .05, "6f7579", -1.39)
        for k in (-1, 1):
            m.rail([w.pt(mid+k*1.35, 1.0, 1.4), w.pt(mid+k*1.35, 1.85, .1)], .03, DARK, 4)
            m.beam(w.pt(mid+k*1.35, .1, 1.4), w.pt(mid+k*1.35, 1.0, 1.4), .03, DARK, 4)

    # Four-part reading-room window.
    for i in range(4):
        s = mid-1.53+i*1.02
        w.panel(s, 9., 1.02, 1.7, LIT if i == 2 else GLASS, -.54)
        if m.detail:
            for z in (9.4, 9.8, 10.2):
                w.panel(s, z, .9, .05, FRAME, -.5)
    for i in range(5):
        w.panel(mid-2.0+i*1.0, 9., .11, 1.7, FRAME, -.49)
    if m.detail:
        for z in (9., 10.6):
            w.panel(mid, z, 4.1, .1, FRAME, -.48)
    # Upper three lights between two small piers.
    for s, wide in ((-1.38, .72), (0, 1.3), (1.38, .72)):
        w.panel(mid+s, 13.8, wide, 1.3, GLASS, -.39)
        if m.detail:
            w.panel(mid+s, 14.42, wide, .06, FRAME, -.35)
            w.panel(mid+s, 13.8, .06, 1.3, FRAME, -.34)
    for k in (-1, 1):
        w.box(mid+k*.83, 13.8, .38, .4, 1.3, PALE, -.2)
        w.box(mid+k*.83, 14.98, .5, .46, .12, PALE, -.17)
        w.panel(mid+k*5.1, 2.8, .75, 2.6, LIT if k > 0 else GLASS, -.34)
        if m.detail:
            for z in (3.4, 4.05, 4.7):
                w.panel(mid+k*5.1, z, .75, .06, FRAME, -.3)
    # An unadorned tapered plaque marks the relief. The figure is left out.
    for z, wide in ((12.02, .7), (12.3, 1.7), (12.58, 2.6)):
        w.box(mid, z, wide, .14, .28, MAROON, .05)
    m.light(*w.pt(mid, 3.6, .9), 6.5, "ffd096")


def cornice(m):
    n = 7 if m.detail else 3
    base = curve(0, n)
    # The curved corners below, joined to the flat wall.
    for part in (base[:n+1], base[n+1:]):
        ribbon(m, part, 0, part, EAVE, CREAM)
    plinth = curve(.06, n)
    # Split the wainscot around the steps.
    for part, end in ((plinth[:n+1], (-2.1, FRONT-.06)), (plinth[n+1:], (2.1, FRONT-.06))):
        path = part+[end] if end[0] < 0 else [end]+part
        ribbon(m, path, 0, path, 1.4, MAROON)
        ribbon(m, path, 1.4, curve(0, n)[:n+1]+[(-2.1, FRONT)] if end[0] < 0 else [(2.1, FRONT)]+curve(0, n)[n+1:], 1.4, MAROON)
    # Roll, cavetto and fillet follow the curve.
    roll, low, high, lip = curve(.2, n), curve(.08, n), curve(.47, n), curve(.5, n)
    ribbon(m, base, 16.35, roll, 16.42, MAROON)
    ribbon(m, roll, 16.42, roll, 16.66, MAROON)
    ribbon(m, roll, 16.66, low, 16.7, MAROON)
    mids = curve(.17, n)
    ribbon(m, low, 16.7, mids, 17.3, SHADE if m.detail else "b08a72")
    ribbon(m, mids, 17.3, high, 17.7, SHADE if m.detail else "b08a72")
    ribbon(m, high, 17.7, lip, 17.7, MAROON)
    ribbon(m, lip, 17.7, lip, 17.88, MAROON)
    inner = curve(-.12, n)
    ribbon(m, lip, 17.88, inner, 17.88, MAROON)
    # Close the profile where each end meets the flank eaves.
    y = FRONT+R
    profile = [(.0, 16.35), (.2, 16.42), (.2, 16.66), (.17, 17.3), (.47, 17.7), (.5, 17.88), (-.12, 17.88)]
    for (a, z), (b, t) in zip(profile, profile[1:]):
        m.quad((RIGHT+a, y, z), (RIGHT-.12, y, z), (RIGHT-.12, y, t), (RIGHT+b, y, t), MAROON)
        m.quad((LEFT+.12, y, z), (LEFT-a, y, z), (LEFT-b, y, t), (LEFT+.12, y, t), MAROON)
    if m.detail:
        # Upright flutes along the front and around both corners.
        flat = m.wall((LEFT+R, FRONT), (RIGHT-R, FRONT))
        count = 36
        spots = [(flat.xy(flat.length*(i+.5)/count), (0, -1)) for i in range(count)]
        for i in range(6):
            t = pi/2*(i+.5)/6
            for k in (-1, 1):
                spots.append(((k*(RIGHT-R+R*sin(t)), FRONT+R-R*cos(t)), (k*sin(t), -cos(t))))
        for (x, y), (u, v) in spots:
            def at(side, out, z):
                return (x+u*out-v*side, y+v*out+u*side, z)
            for o1, z1, o2, z2 in ((.1, 16.7, .2, 17.3), (.2, 17.3, .485, 17.69)):
                m.quad(at(-.075, o1, z1), at(.075, o1, z1), at(.075, o2, z2), at(-.075, o2, z2), MAROON)
        for z in (13.55, 15.5):
            for a, b in ((0, 3.6), (7.8, 11.4)):
                flat.panel((a+b)/2, z, b-a, .06, SHADE, .012)
    # Parapet, open behind, with a maroon coping.
    outer, inside = curve(-.12, n), curve(-.42, n)
    outer = [(LEFT+.12, STEP)]+outer+[(RIGHT-.12, STEP)]
    inside = [(LEFT+.42, STEP)]+inside+[(RIGHT-.42, STEP)]
    ribbon(m, outer, 16.8, outer, 19.18, CREAM)
    ribbon(m, inside[::-1], 16.8, inside[::-1], 19.3, SHADE)
    ribbon(m, outer, 19.18, outer, 19.3, MAROON)
    ribbon(m, outer, 19.3, inside, 19.3, MAROON)
    for k in (-1, 1):
        m.quad((k*6.88, STEP, 16.8), (k*6.58, STEP, 16.8), (k*6.58, STEP, 19.3), (k*6.88, STEP, 19.3), CREAM) if k > 0 else \
            m.quad((-6.58, STEP, 16.8), (-6.88, STEP, 16.8), (-6.88, STEP, 19.3), (-6.58, STEP, 19.3), CREAM)


def flanks(m):
    ring = [(RIGHT, FRONT+R), (RIGHT, STEP), (REAR_RIGHT, STEP), (REAR_RIGHT, BACK), (LEFT, BACK), (LEFT, FRONT+R)]
    faces = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for f in faces:
        f.panel(f.length/2, 0, f.length, EAVE, CREAM, 0)
        f.panel(f.length/2, 0, f.length, 1.4, MAROON, .04)
    # Broad roof slab, deeper along the flanks.
    slab = [(-7.65, FRONT+R), (7.65, FRONT+R), (7.65, STEP+.5), (4.5, STEP+.5), (4.5, 17.9), (-7.65, 17.9)]
    m.prism(slab, EAVE, 16.82, MAROON, ROOF)
    m.cap(slab[::-1], EAVE, SHADE)
    m.cap(curve(-.2, 7 if m.detail else 3), 16.82, ROOF)

    def opening(f, s, z, w, h, on, hood=False):
        f.panel(s, z, w, h, LIT if on else GLASS, .04)
        if m.detail:
            f.panel(s, z, .06, h, FRAME, .06)
            f.panel(s, z+h*.62, w, .06, FRAME, .06)
            f.box(s, z-.12, w+.2, .2, .12, PALE, .06)
            if hood:
                f.box(s, z+h+.08, w+.3, .5, .07, MAROON, .25)

    for j, f in enumerate(faces):
        if j == 1:
            continue
        if j in (2, 4):
            # Measured from the back: eight narrow bays, then wider rooms.
            bays = [(1.7+i*2.32, .8, 1) for i in range(8)]
            bays += [(s, 1.15, 0) for s in (20.9, 23.9, 27.3, 30.5) if s < f.length-2]
        else:
            n = 2 if j == 0 else 3
            bays = [(f.length*(i+.5)/n, 1.15, 0) for i in range(n)]
        if j == 2:
            # The north wall runs from front to back.
            bays = [(f.length-s, w, t) for s, w, t in bays]
        for i, (s, w, tall) in enumerate(bays):
            if tall:
                opening(f, s, 2.1, w, 5.6, lit(j, i, 0))
                if m.detail:
                    f.panel(s, 4.75, w, .5, CREAM, .075)
            else:
                opening(f, s, 2.4, w, 1.6, lit(j, i, 0))
                opening(f, s, 6.2, w, 1.6, lit(j, i, 1))
            opening(f, s, 10., w, 1.6, lit(j, i, 2))
            opening(f, s, 13.7, w, 1.6, lit(j, i, 3))
        if j in (2, 4):
            for i in range(9):
                s = .54+i*2.32 if j == 4 else f.length-.54-i*2.32
                f.box(s, 1.4, .42, .3, 7., PALE, .1)
        if m.detail and j == 4:
            for s in (19.4, 25.6, 32.):
                m.beam(f.pt(s, .3, .12), f.pt(s, EAVE, .12), .06, SHADE, 5)


def roof(m):
    # Set-back attic with a shallow sheet roof, stair tower and slim roof pipes.
    x0, x1, y0, y1, top, ridge = -6.35, 3.2, -9., 16.9, 20.35, 21.35
    c = (x0+x1)/2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, 16.82, ring, top, CREAM)
    for y, k in ((y0, 1), (y1, -1)):
        a, b = ((x0, y, top), (x1, y, top)) if k > 0 else ((x1, y, top), (x0, y, top))
        m.tri(a, b, (c, y, ridge), CREAM)
    e0, e1, f0, f1 = x0-.35, x1+.35, y0-.2, y1+.2
    m.quad((e0, f1, top), (e0, f0, top), (c, f0, ridge+.07), (c, f1, ridge+.07), SHEET)
    m.quad((e1, f0, top), (e1, f1, top), (c, f1, ridge+.07), (c, f0, ridge+.07), SHEET)
    m.quad((e0, f0, top-.01), (e0, f1, top-.01), (e1, f1, top-.01), (e1, f0, top-.01), SHADE)
    for j, f in enumerate(m.walls(ring)):
        if j in (0, 2):
            continue
        for i in range(8):
            s = 1.7+i*2.9
            on = lit(j+4, i, 4)
            f.panel(s, 17.75, 1.05, 1.5, LIT if on else GLASS, .04)
            if m.detail:
                f.panel(s, 17.75, .06, 1.5, FRAME, .06)
                f.box(s, 19.36, 1.35, .55, .08, MAROON, .28)
                f.box(s, 17.63, 1.2, .2, .12, PALE, .06)
    # The tower rises through the front of the attic on the church side.
    m.box(-4.25, -9.3, 16.82, 4.3, 4.2, 5.6, CREAM, bottom=False)
    m.box(-4.25, -9.3, 22.42, 4.8, 4.7, .2, MAROON, top=ROOF)
    tower = m.wall((-6.4, -11.4), (-2.1, -11.4))
    tower.panel(3.2, 16.9, .9, 2.1, "5d5149", .04)
    side = m.wall((-6.4, -7.2), (-6.4, -11.4))
    side.panel(2.1, 20.6, .7, 1., GLASS, .04)
    for y in (-3.4, -.2, 3.1):
        m.wire((-6.75, y, 16.82), (-6.75, y, 21.9), .05, STEEL)
    for x in (-5.1, -3.9):
        m.wire((x, -8.6, 22.62), (x, -8.6, 23.4), .035, STEEL)
    m.wire((-5.1, -8.6, 23.4), (-3.9, -8.6, 23.4), .035, STEEL)


def build(m):
    front(m)
    cornice(m)
    flanks(m)
    roof(m)
