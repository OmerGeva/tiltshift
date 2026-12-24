"""Russell Senate Office Building: four marble ranges around a court.

Plan coordinates generalize the District roof outline. Storey heights are
estimates. The arcaded ground floor carries two storeys behind the columns.
"""
from math import hypot
from art import ashlar, warm, glass, metal, standing_seam, water, edges, rectangle
from architecture import pillar, steps
from details import flag, pediment

PLACE = dict(
    name='Russell Senate Office Building',
    at=[-77.00691804, 38.89286102],
    angle=0,
    group='civic',
    order=68,
    detail=62,
    replace=[[4.5, -4.71, 4, 4]],
    view=[-3.45, -2.5, 14.87, 17.382, 53, 32],
)

marble = ashlar("ece7db")
limestone = ashlar("e0d3b8")
granite = ashlar("aaa8a3")
trim = "f3eee2"
shade = "c9c2b3"
shaft = "f1ecdf"
copper = standing_seam("8ab8ab")
deck = "7c8685"
dark = [glass("46525e"), glass("3d4a57"), glass("505a62")]
room = warm("6a6455")

# Plinth, belt course, column feet, entablature, cornice, parapet.
PLINTH, BELT, FOOT, HEAD, CORNICE, TOP = 2.3, 8.55, 10.0, 19.6, 21.0, 24.4
EAVE, RIDGE = 22.5, 26.9

ROOFLINE = [(-66.5,-70.3),(-43.5,-70.3),(-43.5,-69.6),(43.9,-69.6),(43.9,-70.3),
            (67.1,-70.3),(67.1,-64.9),(69.1,-64.9),(69.1,-45),(67.3,-45),
            (67.3,-9.1),(69.1,-9.1),(69.1,10.7),(67.3,10.7),(67.3,47.2),
            (69.1,47.2),(69.1,65.9),(67.1,65.9),(67.1,70.2),(-34.3,70.2),
            (-35.1,67.8),(-38.1,68.2),(-44.4,46.2),(-41.6,45.3),(-65.4,-39),
            (-68.2,-38.3),(-74.2,-60)]
# The court runs clockwise, so its walls also face outward to the right.
COURT = [(-18.5,39.3),(-10.4,43.8),(43.7,43.8),(43.8,-44),(-10.9,-44.1),
         (-15.1,-37.8),(-13.3,-36.6),(-27.3,-17.7),(-29,-18.9),(-33.7,-14.2)]


def inset(ring, d):
    """Mitred offset toward the left of every edge."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        u, v = x-a, y-b
        p, q = c-x, e-y
        k, l = hypot(u, v), hypot(p, q)
        n1, n2 = (-v/k, u/k), (-q/l, p/l)
        f = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+f*(n1[0]+n2[0]), y+f*(n1[1]+n2[1])))
    return out


def band(m, outer, inner, z, top, tint, cap=None, under=False):
    """A hollow storey: street face, court face, and one shared top."""
    m.sides(outer, z, outer, top, tint)
    m.sides(inner, z, inner, top, tint if tint is not marble else limestone)
    m.cap(outer, top, cap or tint, [inner])
    if under:
        n = len(m.faces)
        m.cap(outer, z, tint, [inner])
        m.faces[n:] = [(a, c, b, t) for a, b, c, t in m.faces[n:]]


def pane(i, row, seed):
    return room if (i*i+3*i*(row+1)+5*row+seed) % 11 < 2 else dark[(i+row) % 3]


def opening(w, s, z, width, h, tint, out=0., arched=False):
    m = w.model
    if arched:
        w.arch(s, z, width, h, tint, out+.09, 8 if m.detail else 3)
    else:
        w.panel(s, z, width, h, tint, out+.09)
    if m.detail:
        w.panel(s, z-.24, width+.5, .24, trim, out+.14)
        w.panel(s, z, .11, h, trim, out+.14)
        w.panel(s, z+h*.5, width, .11, trim, out+.15)


def rooms(w, a, b, n, seed, *, out=0., pilasters=False, ground=True):
    """Arched ground floor with two rows of tall sashes above."""
    m = w.model
    step = (b-a)/n
    for i in range(n):
        s = a+(i+.5)*step
        if ground:
            opening(w, s, 3.2, 1.9, 4.2, pane(i, 0, seed), 0, True)
        opening(w, s, 10.6, 1.75, 3.35, pane(i, 1, seed), out)
        opening(w, s, 15.7, 1.75, 2.75, pane(i, 2, seed), out)
    if pilasters:
        for i in range(n+1):
            s = min(max(a+i*step, a+.55), b-.55)
            if m.detail:
                w.box(s, FOOT-.9, .95, .5, HEAD-FOOT+.9, trim, .16)
            else:
                w.panel(s, FOOT-.9, .95, HEAD-FOOT+.9, trim, .3)


def pavilion(w, c, seed, door=False):
    """One great arched window in a columned recess, between two bays."""
    m = w.model
    for k in (-1, 1):
        s = c+k*7.2
        opening(w, s, 3.2, 1.9, 4.2, pane(k+2, 0, seed), 0, True)
        opening(w, s, 10.6, 1.75, 3.5, pane(k+2, 1, seed))
        if m.detail:
            m.tri(w.pt(s-1.55, 14.5, .3), w.pt(s+1.55, 14.5, .3), w.pt(s, 15.5, .3), trim)
            w.box(s, 14.3, 3.1, .4, .2, trim, .15)
            w.panel(s, 16.3, 2.3, 2.3, shade, .06)
        for e in (5.1, 9.7):
            if m.detail:
                w.box(c+k*e, FOOT-.9, .95, .5, HEAD-FOOT+.9, trim, .16)
            else:
                w.panel(c+k*e, FOOT-.9, .95, HEAD-FOOT+.9, trim, .3)
    portal(w, c, seed, door)


def portal(w, c, seed, door):
    m = w.model
    if m.detail:
        w.arch(c, 10.3, 3.9, 8.3, trim, -1.47, 10)
    opening(w, c, 10.4, 3.2, 7.7, room if seed % 2 else dark[0], -1.5, True)
    for k in (-1, 1):
        pillar(m, *w.xy(c+k*2.85, -.75), FOOT, HEAD-FOOT, .68, shaft, trim)
    w.box(c, FOOT-.9, 6.6, .5, .9, trim, .1)
    w.panel(c, PLINTH, 2.5, 5, room if door else dark[1], .1)
    if m.detail:
        w.box(c, 7.45, 4.3, 1.1, .5, trim, .45)
        for k in (-1, 1):
            w.panel(c+k*1.45, PLINTH, .4, 5.1, trim, .15)


def recessed(ring, cuts):
    """Set part of a storey back from the wall. Keys are edge numbers."""
    out = []
    for i, (a, b) in enumerate(edges(ring)):
        out.append(a)
        if i in cuts:
            s, t, d = cuts[i]
            k = hypot(b[0]-a[0], b[1]-a[1])
            u, v = (b[0]-a[0])/k, (b[1]-a[1])/k
            for q, e in ((s, 0), (s, d), (t, d), (t, 0)):
                out.append((a[0]+u*q-v*e, a[1]+v*q+u*e))
    return out


def parapet(w, a, b, n):
    m = w.model
    c, span = (a+b)/2, b-a
    if not m.detail:
        m.box(*w.xy(c, -.45), CORNICE+.8, span+.2, .85, TOP-CORNICE-.8, marble,
              w.angle, trim, bottom=False)
        return
    w.box(c, CORNICE+.8, span, .6, TOP-CORNICE-1.05, marble, -.45)
    w.box(c, TOP-.25, span+.2, .85, .25, trim, -.45)
    if n:
        # Openings between solid piers, each with pale balusters.
        for i in range(n):
            s = a+(i+.5)*span/n
            size = span/n*.56
            w.panel(s, 22.6, size, 1.15, "a49f94", -.11)
            for j in range(3):
                w.panel(s+size*((j+.5)/3-.5), 22.6, .3, 1.15, trim, -.07)


def corners(m, ring):
    """Square piers close the parapet where a wall steps back."""
    for i, (x, y) in enumerate(inset(ring, .45)):
        (a, b), (p, q), (c, d) = ring[i-1], ring[i], ring[(i+1) % len(ring)]
        if (p-a)*(d-q)-(q-b)*(c-p) < -.5:
            m.box(x, y, CORNICE+.8, .95, .95, TOP-CORNICE-.78, trim,
                  m.wall((a, b), (p, q)).angle, bottom=False)


def roof(m):
    outline = [(-66.5,-70.3),(67.2,-70.3),(67.2,70.2),(-34.6,70.2),(-72.1,-62.8)]
    inner = [COURT[0], COURT[1], COURT[2], COURT[3], COURT[4], (-33.5,-14.3)]
    # The short corner face dies into one hip point at the rotunda deck.
    hipped = inset([(-74.24,-70.3)]+outline[1:4], 10.4)
    crest = hipped+hipped[:1]
    ridge = inset(inner, 8.3)
    m.sides(inset(outline, 2), EAVE, crest, RIDGE, copper)
    m.sides(inset(inner, 1.7), EAVE, ridge, RIDGE, copper)
    m.cap(hipped, RIDGE, deck, [ridge])
    # The First Street gables cross the east roof behind each pediment.
    for x, e, k in ((69, 65.2, 56.8), (43.4, 45.4, 52)):
        for y in (-9.1, 10.7):
            a, b, c, d = (x, y, EAVE), (x, .8, 26.95), (k, .8, 26.95), (e, y, EAVE)
            if (x > 60) == (y < 0):
                m.quad(a, d, c, b, copper)
            else:
                m.quad(a, b, c, d, copper)
    # Pale ventilators stand on both slopes.
    spots = [(x, -63.5) for x in (-25, -4, 17, 37, 45)]
    spots += [(x, -48.6) for x in (2, 13, 34)]
    spots += [(x, 64) for x in (-32, -14, 3, 23, 44, 57)]
    spots += [(x, 50) for x in (3, 23, 44)]
    spots += [(61.5, y) for y in (-30, -9.5, 11.5, 31)]
    spots += [(48.6, y) for y in (-30, -9.5, 11.5, 31)]
    spots += [(-59.7+.2823*t, -39+t) for t in (0, 20, 40, 60, 71)]
    spots += [(-37.9+.2823*t, -10+t) for t in (0, 11, 31)]
    for x, y in spots:
        m.box(x, y, 23.6, 1.5, 1.7, 2.9, "eeeae0", bottom=False)
        if m.detail:
            m.box(x, y, 26.5, 1.9, 2.1, .2, "a8b0ad")
    # Low oculus over the rotunda and three roof lights over the caucus room.
    m.column(-57.4, -55.4, 25, 2.9, 2.3, "9aa19e", 16 if m.detail else 10)
    m.column(-57.4, -55.4, 27.3, 2.5, .5, glass("6c8798"), 16 if m.detail else 10, .4)
    turn = -.936
    for k in (-1, 0, 1):
        x, y = -40.2+k*3.35, -42.6-k*4.55
        m.box(x, y, RIDGE, 4.9, 5, .5, "c3c9c4", turn, bottom=False)
        a = rectangle(x, y, 4, 4, turn)
        m.prism(a, RIDGE+.5, RIDGE+1.05, glass("5f7887"), roof=rectangle(x, y, .8, .8, turn))
    m.box(53.8, 58.4, RIDGE-1, 4.6, 3.4, 2.1, "8b9290", bottom=False)
    if m.detail:
        for x, y in ((8, 57.2), (-18, 57), (-43, 12), (-49, -12), (6, -56.6), (54.5, 24)):
            m.box(x, y, RIDGE, 1.7, 1.3, .75, "a7adaa", bottom=False)


def build(m):
    wall = inset(ROOFLINE, .9)
    court = inset(COURT, .6)
    n = len(wall)
    size = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in edges(wall)]
    niche = {i: (size[i]/2-3.7, size[i]/2+3.7, 1.5) for i in (0, 4, 21, 25, 26)}
    niche[2] = (0, size[2], 2.9)

    base = inset(ROOFLINE, .75)
    m.sides(base, -6, base, PLINTH, granite)
    m.sides(court, -6, court, PLINTH, granite)
    band(m, wall, court, PLINTH, BELT, marble)
    band(m, inset(ROOFLINE, .55), inset(COURT, .3), BELT, FOOT-.9, trim, under=m.detail)
    # The First Street columns stand clear on the projecting ground floor.
    upper = recessed(wall, niche)
    drop = {wall[i] for i in (7, 8, 15, 16)}
    upper = [p for p in upper if p not in drop]
    m.sides(upper, FOOT-.9, upper, HEAD, marble)
    m.sides(court, FOOT-.9, court, HEAD, limestone)
    band(m, wall, court, HEAD, CORNICE, marble, under=True)
    band(m, ROOFLINE, COURT, CORNICE, CORNICE+.8, trim, under=True)
    # Flat copper gutter behind the parapet also fills the pavilion jogs.
    m.cap(inset(ROOFLINE, 1.5), EAVE-.02, copper, [inset(COURT, 1.2)])

    f = m.walls(wall)
    # Constitution Avenue: seventeen pairs make the documented 34 columns.
    south = f[2]
    step = south.length/17
    for j in range(17):
        s = (j+.5)*step
        if m.detail:
            south.box(s, FOOT-.9, 3.5, 1.6, .9, trim, -.75)
        for k in (-1, 1):
            pillar(m, *south.xy(s+k*.88, -.75), FOOT, HEAD-FOOT, .66, shaft, trim)
    south.box(south.length/2, FOOT-.9, south.length, .4, .8, trim, -.5)
    rooms(south, step*.5, south.length-step*.5, 16, 4, out=-2.9)
    for j in range(1, 17, 2):
        m.light(*south.xy(j*step, -1.5), 12.6, 9.5, "ffd29c")

    for i, seed in ((0, 1), (4, 2), (21, 5), (25, 4)):
        pavilion(f[i], f[i].length/2, seed, i in (0, 4))
    corner = f[26]
    portal(corner, corner.length/2, 7, True)

    # Delaware Avenue, then C Street with its two arched end bays.
    rooms(f[23], .8, f[23].length-.8, 18, 3, pilasters=True)
    north = f[18]
    rooms(north, 21.5, north.length-21.5, 12, 6, pilasters=True)
    for c, seed in ((10.8, 3), (north.length-10.8, 8)):
        for k in (-1, 1):
            opening(north, c+k*7.2, 3.2, 1.9, 4.2, pane(k+2, 0, seed), 0, True)
            opening(north, c+k*7.2, 10.6, 1.75, 3.35, pane(k+2, 1, seed))
            opening(north, c+k*7.2, 15.7, 1.75, 2.75, pane(k+2, 2, seed))
        north.arch(c, 10.3, 4, 8.3, trim, .06, 10 if m.detail else 5)
        opening(north, c, 10.4, 3.2, 7.7, room if seed == 3 else dark[0], .05, True)
        opening(north, c, 3.2, 1.9, 4.2, dark[1], 0, True)
        for k in (-1, 1):
            pillar(m, *north.xy(c+k*2.85, .1), FOOT, HEAD-FOOT, .68, shaft, trim)

    # First Street: columned pavilions flank a pedimented carriage entrance.
    for i, seed in ((7, 2), (15, 9)):
        w = f[i]
        span = w.length
        rooms(w, 2.9, span-2.9, 3, seed, out=-1.8)
        for j in range(4):
            s = 2.3+(span-4.6)*j/3
            for k in (-1, 1):
                pillar(m, *w.xy(s+k*.78, -.85), FOOT, HEAD-FOOT, .64, shaft, trim)
        w.box(span/2, FOOT-.9, span, .4, .9, trim, -.4)
        m.light(*w.xy(span/2, -1), 12.4, 7, "ffcf94")
    for i, seed in ((9, 5), (13, 7)):
        rooms(f[i], .6, f[i].length-.6, 7, seed, pilasters=True)
    gate = f[11]
    c = gate.length/2
    inside = m.walls(court)
    yard = inside[2]
    d = 43.0
    for w, s, seed in ((gate, c, 1), (yard, d, 6)):
        rooms(w, s-7.5, s+7.5, 3, seed, pilasters=w is gate, ground=False)
        for k in (-1, 0, 1):
            w.arch(s+k*4.7, 1.2 if w is yard else -1, 3.3, 6.6 if w is yard else 8.7,
                   dark[1], .1, 10 if m.detail else 5)
            m.light(*w.xy(s+k*4.7, .8), 3.8, 4.5, "ffc987")
        pediment(w, s, CORNICE+.8, 19.8, 4.35, marble if w is gate else limestone, trim, .75)

    # Bedford limestone court fronts are plain apart from the center.
    rooms(inside[1], 1, inside[1].length-1, 10, 2)
    rooms(yard, 1, d-10.4, 7, 4)
    rooms(yard, d+10.4, yard.length-1, 7, 8)
    rooms(inside[3], 1, inside[3].length-1, 10, 5)
    rooms(inside[6], 1, inside[6].length-1, 4, 7)
    rooms(inside[9], 1, inside[9].length-1, 11, 9)
    rooms(inside[0], 1.4, inside[0].length-1.4, 1, 3)

    for i, w in enumerate(f):
        if i not in (10, 11, 12):
            parapet(w, 0, w.length, max(1, round(w.length/5.1)) if w.length > 9 else 0)
            if m.detail and w.length > 9:
                # Shadowed gaps suggest the modillions under the cornice.
                k = round(w.length/1.9)
                for j in range(k):
                    w.panel((j+.5)*w.length/k, CORNICE-.5, .75, .5, shade, .06)
    for i, w in enumerate(inside):
        if i == 2:
            parapet(w, 0, d-9.9, 6)
            parapet(w, d+9.9, w.length, 6)
        else:
            parapet(w, 0, w.length, max(1, round(w.length/5.4)) if w.length > 9 else 0)
    if m.detail:
        corners(m, wall)
        corners(m, court)
    roof(m)

    # Raised terraces and the main corner stair. Extents are estimates.
    corner.box(corner.length/2, -5, 15.5, 4.2, 5+PLINTH, marble, 2.1)
    steps(corner, corner.length/2, PLINTH, 12, 5.4, 2.6, trim, out=4.2, base=-5, count=12)
    f[0].box(f[0].length/2, -5, f[0].length-1, 4.4, 5+PLINTH, marble, 2.2)
    for i in (7, 15):
        w = f[i]
        w.box(w.length/2, -6, w.length, 5.1, 6+PLINTH, granite, 2.55)
        w.box(w.length/2, PLINTH, w.length, .45, .95, trim, 4.85)
    f[25].box(f[25].length/2, -5, f[25].length-1, 4.2, 5+PLINTH, marble, 2.1)
    # Court fountain at the head of the surveyed half-round walk.
    if m.detail:
        m.column(13.2, .9, -2, 3.1, 4.1, marble, 12, cap=trim)
        m.column(13.2, .9, 2.1, 2.6, .06, water("7fb4c4"), 12)
        m.column(13.2, .9, 2.1, .35, 1, trim, 8, 1.1)
    m.light(*corner.xy(corner.length/2, 1.6), 5, 9, "ffcc84")

    flag(m, -64.3, -61.2, 23.6, 11.63)
