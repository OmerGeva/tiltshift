"""American History: marble piers held clear of the wall by dark glass, on a flag-lined terrace."""
from art import rectangle, warm, metal, glass, washed, pavement, leaf

PLACE = dict(
    name='National Museum of American History',
    at=[-77.03005645, 38.89123229],
    angle=1.07,
    group='museum',
    order=19,
    detail=62,
    # The museum, then its two glazed ramp canopies at the south corners.
    replace=[[1.57, 0, 4, 4], [-79.2, -55.3, 4, 4], [82.8, -55.8, 4, 4]],
    view=[1.8, -3, 8, 17.62, 54, -30.07],
)

marble = "e9e1d2"
wall = "ddd4c5"
recess = washed("d9d0c0")
joint = "ddd5c6"
trim = "f4eee1"
granite = "cdc4b5"
paving = pavement("ddd4c5")
pane = glass("35414a")
room = warm("56564f")
gravel = "c8bda5"

X = 1.8               # centre of the surveyed roof
W, D = 150.6, 66.6    # surveyed roof plan
BASE, EAVE, TOP = .4, 15.6, 17.1
REVEAL = 1.75

# West, east, south and north limits of the planted beds against the walls.
BEDS = [(-76.1, -18, -36.1, -33), (21.2, 79.7, -36.2, -33),
        (-76.1, -17.7, 33, 36), (21.4, 80, 33, 35.8)]
BEDS += [(x-3.8, x+3.8, -38.2, -36.1) for x in (-67.3, -52.2, -36.9, -21.8, 25.1, 40.5, 55.6, 70.7)]
BEDS += [(a, b, c, d) for a, b in ((-78.2, -73.2), (76.8, 81.8))
         for c, d in ((-31.3, -22.1), (-14.2, -4.7), (4.1, 13.4), (21.9, 31.2))]
PLOTS = [(-71.1, -63.4), (-55.7, -48.2), (-40.6, -33.1), (-25.3, -17.4),
         (21.6, 29.1), (36.4, 44.3), (52.2, 59.5), (67.4, 74.8)]


def block(m, a, b, c, d, z, top, tint, cap=None):
    m.prism([(a, c), (b, c), (b, d), (a, d)], z, top, tint, cap)


def terrace(m):
    ring = [(-85.4, -45.5), (-72.9, -45.5), (-72.9, -50.4), (76.5, -50.4), (76.5, -45.5),
            (89, -45.5), (89, 45.3), (60.4, 45.3), (60.4, 42.1), (27.3, 42.1),
            (27.3, 40.6), (-24, 40.6), (-24, 42.1), (-56.2, 42.1), (-56.2, 45.3), (-85.4, 45.3)]
    m.prism(ring, -8, BASE, granite, paving)
    # The deck shelters the Constitution Avenue doors.
    block(m, -24, 27.3, 40.6, 42.1, -.75, BASE, granite, paving)
    m.quad((-24, 42.1, -.75), (27.3, 42.1, -.75), (27.3, 40.6, -.75), (-24, 40.6, -.75), granite)
    front = m.wall((27.3, 40.6), (-24, 40.6))
    for a, b, n in ((-24, -13, 5), (-2.8, 6.6, 6), (16.4, 27.3, 5)):
        step = (b-a)/n
        for i in range(n):
            front.panel(27.3-a-step*(i+.5), -6, step-.22, 5.1, room if i in (1, 3) else pane, .07)
    for x in (-18, 1.9, 21):
        m.light(x, 43, -2.6, 6, "ffd799")
    # Side stairs descend behind the outer wall.
    for a, b in ((-56.2, -24), (60.4, 27.3)):
        n = 16 if m.detail else 4
        for i in range(n):
            u, v = a+(b-a)*i/n, a+(b-a)*(i+1)/n
            block(m, min(u, v), max(u, v), 42.1, 45, -8, BASE-(i+1)*4.4/n, granite)
    # Low parapets.
    for a, b, c, d in ((-56.2, -24, 44.95, 45.3), (27.3, 60.4, 44.95, 45.3),
                       (-24, 27.3, 41.75, 42.1), (-85.4, -56.2, 44.95, 45.3), (60.4, 89, 44.95, 45.3),
                       (-85.4, -85.05, -45.5, 44.95), (88.65, 89, -45.5, 44.95)):
        low = -8 if c == 44.95 and (a, b) in ((-56.2, -24), (27.3, 60.4)) else -.75
        block(m, a, b, c, d, low, 1.35, granite, trim)
    # The Mall side meets the lawns at grade.
    for a, b in ((-17, 15.8), (-62.6, -56.7), (60.2, 66.3)):
        m.quad((a, -56, -.6), (b, -56, -.6), (b, -50.4, BASE), (a, -50.4, BASE), paving)
    for a, b, c, d in BEDS:
        block(m, a, b, c, d, BASE, .85, trim, leaf("7f9d62"))
    for a, b in PLOTS:
        block(m, a, b, -49.3, -45.5, BASE, .85, trim, leaf("7f9d62"))
    for x in (-79.2, 82.8):
        block(m, x-5, x+5, -60.2, -50.8, -6, 1, granite)
        block(m, x-4.4, x+4.4, -59.6, -51.4, 1, 1.35, "c3cbc8", glass("73a5a8"))
        if m.detail:
            for i in range(1, 5):
                m.box(x-4.4+i*1.76, -55.5, 1.35, .16, 8.2, .09, "b9c9c7")


def flags(m):
    """Plain color fields stand in for the state flags."""
    colors = ("3f5d93", "3f5d93", "c4524b", "e9e3d2", "36518a", "d9ae4b", "4a6fa5", "3f5d93", "b8483f")
    spots = [(-82.4+7.65*i, 41.4) for i in range(23)]
    spots += [(x, -43.5+8.8*i) for x in (-84.6, 88.2) for i in range(9)]
    for i, (x, y) in enumerate(spots):
        m.beam((x, y, BASE), (x, y, 10.4), .09, "e8e6df", 4 if m.detail else 3)
        a, b = (x+.08, y, 10.1), (x+1.75, y+.5, 9.75)
        m.quad((a[0], a[1], a[2]-1.35), (b[0], b[1], b[2]-1.35), b, a, colors[(i*5+i//4) % 9])


def facade(m):
    core = rectangle(X, 0, W-2*REVEAL-.6, D-2*REVEAL-.6)
    m.prism(core, BASE-1, 16.6, wall, "b9b3a7")
    for side, w in enumerate(m.walls(core)):
        long = side % 2 == 0
        n, pitch, size = (9, 15.3, 7.6) if long else (3, 17.8, 9.3)
        mid = w.length/2
        for k in range(n+1):
            s = mid+(k-n/2)*pitch
            w.panel(s, BASE, size, EAVE-BASE, marble, REVEAL)
            if m.detail:
                # Wide joints suggest the large marble slabs.
                for i in range(1, 6):
                    w.panel(s, BASE+i*2.53, size, .07, joint, REVEAL+.03)
                for i in range(1, 4):
                    w.panel(s+size*(i/4-.5), BASE, .07, EAVE-BASE, joint, REVEAL+.05)
            # The gray glass turns the corner between each pier and the wall behind.
            for turn in (-1, 1):
                u = s+turn*size/2
                near, back = (REVEAL, 0) if turn > 0 else (0, REVEAL)
                def strip(z, top, tint, off=0):
                    v = u+turn*off
                    m.quad(w.pt(v, z, near), w.pt(v, z, back), w.pt(v, top, back), w.pt(v, top, near), tint)
                h = (EAVE-BASE)/5
                strip(BASE, EAVE, pane)
                for j in range(5):
                    if (k*7+j*5+side*3+turn) % 11 < 2:
                        strip(BASE+j*h+.25, BASE+(j+1)*h-.25, room, .04)
                    if m.detail and j:
                        strip(BASE+j*h-.11, BASE+j*h+.11, "77756f", .07)
            # Solid cornice over a pier, open slots over a recess.
            w.box(s, EAVE, size, REVEAL, TOP-EAVE, marble, REVEAL/2, top=trim)
            if k < n:
                c, gap = s+pitch/2, pitch-size
                w.panel(c, BASE, gap, EAVE-BASE, recess, .04)
                if m.detail:
                    for i in range(1, 5):
                        w.box(c+gap*(i/5-.5), EAVE+.2, .5, REVEAL, 1.2, marble, REVEAL/2)
                else:
                    a, b = c-gap/2, c+gap/2
                    m.quad(w.pt(a, 16.9, REVEAL), w.pt(b, 16.9, REVEAL), w.pt(b, 16.9), w.pt(a, 16.9), "918a80")
        w.box(mid, EAVE, w.length+2*REVEAL+.6, .5, TOP-EAVE, marble, REVEAL+.05, top=trim)
        w.box(mid, 16.3, w.length, .5, TOP-16.3, marble, -.25, top=trim)
        # Close the short overhang beyond the last pier.
        for s in (.15, w.length-.15):
            w.box(s, EAVE, .7, REVEAL, TOP-EAVE, marble, REVEAL/2, top=trim)
        if side == 0:
            for i in range(4):
                w.panel(mid+(i-1.5)*1.8, BASE, 1.62, 3.5, room if i in (1, 2) else pane, .08)
            w.box(mid, 4.1, pitch-size, 1.5, .32, trim, .75)
            m.light(*w.xy(mid, 2.4), 3.6, 7, "ffd799")


def parapet(m, ring, z, top, tint, out=.3):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length+2*out, .6, top-z, tint, out-.3, top=trim)


def roof(m):
    plan = rectangle(X, 0, 123, 46)
    m.prism(plan, 16.6, 20.5, marble, gravel)
    for side, w in enumerate(m.walls(plan)):
        n = 44 if side % 2 == 0 else 16
        w.row(n, 17.15, 1.65, 1.7, lambda i: room if (i*7+side*5) % 17 < 3 else pane, margin=1, out=.06)
    parapet(m, plan, 19.1, 21.1, marble)
    # Upper tier: two closed wings around an open equipment court.
    for a, b in ((-45.7, -20.9), (22, 49.3)):
        ring = [(a, -7.8), (b, -7.8), (b, 7.8), (a, 7.8)]
        m.prism(ring, 20.5, 25.7, marble, gravel)
        parapet(m, ring, 25.3, 26.4, marble, 0)
    block(m, -20.9, 22, 7.2, 7.8, 20.5, 26.4, marble, trim)
    block(m, -20.9, 22, -7.8, -7.2, 20.5, 23.2, marble, trim)
    m.box(.5, 0, 20.5, 42.8, 14.4, .15, "6d7274")
    for a, b, n in ((-19, -11.2, 2), (-9.8, 1.6, 3)):
        block(m, a, b, -5.6, 5.6, 20.6, 24.8, metal("8e989b"), "a7afaf")
        for i in range(n):
            for y in (-2.7, 2.7):
                x = a+(b-a)*(i+.5)/n
                m.column(x, y, 24.8, 1.6, .5, metal("b9c0bf"), 12 if m.detail else 6, cap="454e54")
                if m.detail:
                    m.box(x, y, 25.3, 2.9, .24, .06, "a9b1b2", .6)
                    m.box(x, y, 25.31, .24, 2.9, .06, "a9b1b2", .6)
    block(m, 3.4, 7.8, -5.4, 5.4, 20.6, 24.3, "a5a9a4")
    block(m, 11, 19.5, -1.5, 4.2, 20.6, 23.6, "c7cac5")
    if m.detail:
        for i in range(6):
            m.box(5.6, -4.5+1.8*i, 24.3, 4.1, .5, .16, "7a8183")
        for x in (-10.4, 13.5):
            for a, b in ((-23, -8), (8, 23)):
                block(m, x-.25, x+.25, a, b, 20.5, 20.68, "aaa79c")
    # Skylight over the central atrium, then the smaller roof lights.
    block(m, -2.9, 6.5, -13.6, -7.8, 20.5, 23.4, "eeece4", glass("9fc0c2"))
    if m.detail:
        for i in range(5):
            m.box(-2.9+9.4*i/4, -10.7, 23.4, .2, 5.8, .1, "f5f3ec")
        for y in (-13.5, -7.9):
            m.box(1.8, y, 23.4, 9.6, .2, .1, "f5f3ec")
    for x, y, w in ((-44, 13.6, 6), (-15, 14, 6), (21.6, 14.5, 6), (48.4, 14.5, 4.4),
                    (-50.5, -15, 4), (-29.4, -15, 6), (-22.5, -15, 4.2),
                    (26.5, -14, 4), (33.3, -14, 6.3), (54.8, -13.4, 3.8)):
        m.box(x, y, 20.5, w, 2.4, 1.35, "b8bdba", top=glass("9fb1b5"))
    # Stair heads on the lower roof.
    m.box(-68, 18.4, 16.6, 5, 7, 2.1, wall, top="85908f")
    m.box(72, 20.2, 16.6, 4, 5, 2.1, wall, top="c2c8c4")


def build(m):
    terrace(m)
    flags(m)
    facade(m)
    roof(m)
