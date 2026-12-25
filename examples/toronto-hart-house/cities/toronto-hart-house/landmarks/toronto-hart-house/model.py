"""Hart House, University of Toronto, 1911-19.

Four ranges around a quadrangle. X runs along the south front, which faces
Hart House Circle on the negative Y side. The plan follows the City's massing
outline. Heights, roof pitches and openings are estimates. Soldiers' Tower
and the arched screen that links it are separate and stay on the live map.
"""
from math import cos, pi, sin

from art import ashlar, glass, metal, rectangle, shingle, standing_seam, warm

OUTLINE = [
    (-56.8, -26.2), (-54.5, -26.2), (-54.5, -29), (-50.4, -29), (-50.4, -26.9), (-47.2, -26.9),
    (-47.2, -28.7), (-43, -28.7), (-43, -26.9), (-37.4, -26.9), (-37.4, -34.5), (-29, -34.5),
    (-29, -31.4), (-19.8, -31.4), (-19.8, -32.7), (-15.3, -32.7), (-15.3, -31.4), (-5.5, -31.4),
    (-5.5, -32.7), (-1, -32.7), (-1, -31.4), (8.3, -31.4), (8.3, -35.3), (17.1, -35.3),
    (17.1, -26.5), (28.4, -26.5), (28.4, -29.9), (42.9, -29.9), (42.9, -26.6), (53.4, -26.6),
    (53.4, -17.6), (56, -17.6), (56, -13.1), (54.2, -13.1), (54.2, -.2), (53.2, -.2), (53.2, 11.3),
    (55.5, 11.3), (55.5, 12.7), (57.2, 12.7), (57.2, 23.8), (55.7, 23.8), (55.7, 25.3),
    (53.6, 25.3), (53.6, 27.6), (28.4, 27.6), (28.4, 34), (22.8, 34), (22.8, 28.4), (-43, 27.6),
    (-43, 34), (-49, 34), (-49, 27.7), (-53.8, 27.7), (-53.8, -.1), (-56, -.1), (-56, -5.6),
    (-53.8, -5.6), (-53.8, -18.3), (-56.8, -18.3),
]

PLACE = dict(
    name="Hart House",
    at=[-79.39448728, 43.66392838],
    angle=16.06,
    group="attraction",
    view=[0, -2, 8, 18.3, 56, -24],
    detail=95,
    replace=[OUTLINE],
    lot=dict(ground=[(-58, -30.2), (-38.6, -30.2), (-38.6, -36.6), (18.4, -36.6), (18.4, -31),
                     (57.2, -31), (57.2, 10.6), (58.3, 10.6), (58.3, 26), (55, 28.8), (29.5, 28.8),
                     (29.5, 35), (-50.2, 35), (-50.2, 28.8), (-55, 28.8), (-55, .9), (-57.2, .9),
                     (-57.2, -6.8), (-55, -6.8), (-55, -17.2), (-58, -17.2)], surface="plaza"),
)

STONE = ashlar("8e867b")
DARK = ashlar("7a736a")
TRIM = ashlar("d3c7b0")
SILL = "d3c7b0"
FLUE = ashlar("b99a6c")
SLATE = shingle("7c8b88")
GYM = shingle("878d8a")
LEAD = standing_seam("a5a9a6")
COPPER = metal("7fa893")
FLAT = "97938b"
PANE = glass("39454d")
LAMP = warm("5b5a50")
SKY = glass("6d8791")
IRON = metal("2f3234")
DOOR = "4b3a2c"
PAVE = "aaa398"
LAWN = "6f8d50"


def solid(m, face, d, tint, edge=None, back=True):
    """Extrude one convex planar face. Faces always look outward."""
    p, q, r = face[:3]
    a, b = [y-x for x, y in zip(p, q)], [y-x for x, y in zip(p, r)]
    n = (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
    if sum(x*y for x, y in zip(n, d)) > 0:
        face = face[::-1]
    far = [tuple(x+y for x, y in zip(p, d)) for p in face]
    for i in range(1, len(face)-1):
        m.tri(face[0], face[i], face[i+1], tint)
        if back:
            m.tri(far[0], far[i+1], far[i], tint)
    for i in range(len(face)):
        j = (i+1) % len(face)
        m.quad(face[j], face[i], far[i], far[j], edge or tint)


def block(m, x0, y0, x1, y1, z0, z1, tint=STONE, top=FLAT, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def parapet(m, x0, y0, x1, y1, z, h=.8, t=.45, sides="nsew"):
    """A low wall inside the edge of a roof, with a pale coping."""
    for s, r in dict(s=(x0, y0, x1, y0+t), n=(x0, y1-t, x1, y1),
                     w=(x0, y0+t, x0+t, y1-t), e=(x1-t, y0+t, x1, y1-t)).items():
        if s in sides:
            block(m, *r, z, z+h, STONE, TRIM)


def pitched(m, x0, y0, x1, y1, eave, ridge, tint, axis="x"):
    if axis == "x":
        c = (y0+y1)/2
        m.quad((x0, y0, eave), (x1, y0, eave), (x1, c, ridge), (x0, c, ridge), tint)
        m.quad((x1, y1, eave), (x0, y1, eave), (x0, c, ridge), (x1, c, ridge), tint)
    else:
        c = (x0+x1)/2
        m.quad((x1, y0, eave), (x1, y1, eave), (c, y1, ridge), (c, y0, ridge), tint)
        m.quad((x0, y1, eave), (x0, y0, eave), (c, y0, ridge), (c, y1, ridge), tint)


def gable(m, at, a, b, z0, eave, peak, axis, t, tint=STONE):
    """A gabled wall. `at` is its outer plane and `t` its signed thickness."""
    prof = [(a, z0), (b, z0), (b, eave), ((a+b)/2, peak), (a, eave)]
    if axis == "x":          # the wall crosses a ridge that runs along X
        solid(m, [(at, s, z) for s, z in prof], (t, 0, 0), tint, TRIM)
    else:
        solid(m, [(s, at, z) for s, z in prof], (0, t, 0), tint, TRIM)


def lit(k, i, j):
    """The same scattered rooms at both levels of detail."""
    return (k*7+i*5+j*11+i*j*3) % 17 < 4


def light(w, s, z, wd, h, on=False, parts=2, up=1, out=.05):
    """A square-headed window in a pale stone frame."""
    w.panel(s, z-.18, wd+.5, h+.4, SILL, out)
    w.panel(s, z, wd, h, LAMP if on else PANE, out+.05)
    if w.model.detail:
        for i in range(1, parts):
            w.panel(s-wd/2+wd*i/parts, z, .13, h, SILL, out+.09)
        for i in range(1, up+1):
            w.panel(s, z+h*i/(up+1), wd, .12, SILL, out+.1)


def pointed(m, w, s, z, wd, h, tint, out=.1, rise=.62, frame=.28, parts=0):
    """A pointed Gothic opening. h is the full height."""
    n = 5 if m.detail else 3

    def shape(wd, z, h, tint, out):
        r = wd*rise
        k = (r*r+wd*wd/4)/wd           # radius of each arc
        spring = z+h-r
        side = []
        for i in range(n+1):
            v = r*i/n
            side.append(((max(k*k-v*v, 0))**.5-(k-wd/2), spring+v))
        w.panel(s, z, wd, h-r, tint, out)
        for (u, a), (v, b) in zip(side, side[1:]):
            m.quad(w.pt(s-u, a, out), w.pt(s+u, a, out), w.pt(s+v, b, out), w.pt(s-v, b, out), tint)
    if frame:
        shape(wd+2*frame, z-frame*.6, h+frame*1.7, SILL, out-.05)
    shape(wd, z, h, tint, out)
    if m.detail and parts:
        for i in range(1, parts):
            t = abs(2*i/parts-1)
            w.panel(s-wd/2+wd*i/parts, z, .15, h-wd*rise*(.25+.75*t), SILL, out+.05)
        w.panel(s, z+(h-wd*rise)*.5, wd, .15, SILL, out+.06)
        w.panel(s, z+h-wd*rise, wd, .15, SILL, out+.06)


def stack(m, x, y, z, base, top):
    """Four tall buff flues in a row across the ridge."""
    block(m, x-.95, y-2.7, x+.95, y+2.7, z, base, STONE, TRIM)
    for i in range(4):
        v = y-1.95+1.3*i
        m.box(x, v, base, 1.0, .92, top-base, FLUE, top=IRON, bottom=False)
        if m.detail:
            m.box(x, v, top-.35, 1.2, 1.1, .22, TRIM)


def bay(m, x0, x1, y0, y1, z1, rows, k, wide=3):
    """A projecting south-facing bay with tall mullioned lights."""
    block(m, x0, y0, x1, y1, 0, z1, STONE, TRIM)
    w = m.wall((x0, y0), (x1, y0))
    for j, (z, h) in enumerate(rows):
        light(w, w.length/2, z, w.length-1.1, h, lit(k, 1, j), wide)
    if m.detail:
        for a, b in (((x0, y1), (x0, y0)), ((x1, y0), (x1, y1))):
            v = m.wall(a, b)
            for j, (z, h) in enumerate(rows):
                light(v, v.length/2, z, max(.4, v.length-.8), h, lit(k, 2, j), 1)
        for i in range(3):
            w.box((i+.5)*w.length/3, z1, w.length/5, .4, .55, TRIM, -.2)


def south(m):
    x0, x1, y0, y1, eave = -37.1, 17.1, -31.4, -14, 12.1
    block(m, x0, y0, x1, y1, 0, eave, top=FLAT)
    parapet(m, x0, y0, x1, y1, eave, .75, .5, "ns")
    pitched(m, x0+.6, y0+.5, x1-.6, y1-.5, eave+.1, 18, SLATE)
    for x, t in ((x0, .8), (x1, -.8)):
        gable(m, x, y0+.4, y1-.4, eave-.2, 13, 18.8, "x", t)
    for x in (x0+.95, x0+9.6, x1-9.4, x1-.95):
        stack(m, x, -22.7, 14, 19.8, 23.6)
    w = m.wall((x0, y0), (x1, y0))
    for i, x in enumerate((-26.7, -23, -12.9, -10.3, -7.7, 1.8, 5.6)):
        s = x-x0
        for j, (z, h) in enumerate(((.45, 1.0), (3.0, 2.7), (7.9, 2.6))):
            light(w, s, z, 1.5, h, lit(1, i, j))
    rows = ((2.7, 3.4), (7.5, 3.7))
    bay(m, -19.8, -15.3, -32.7, y0, 12.9, rows, 2)
    bay(m, -5.5, -1, -32.7, y0, 12.9, rows, 5)
    if m.detail:
        w.panel(w.length/2, 7.05, w.length, .18, SILL, .04)
        w.panel(w.length/2, 2.2, w.length, .18, SILL, .04)
    # West porch: a great pointed window above a broad arch.
    porch(m, -37.4, -29, -34.5, 14.2, 15.5)
    w = m.wall((-37.4, -34.5), (-29, -34.5))
    pointed(m, w, 4.2, 1.1, 3.1, 4.0, DOOR, parts=2, frame=.4)
    pointed(m, w, 4.2, 6.6, 3.0, 5.6, LAMP, parts=4)
    steps(m, -36, -30.4, -34.5)
    # East porch: an oriel over the door.
    porch(m, 8.3, 17.1, -35.3, 14.2, 15.5)
    w = m.wall((8.3, -35.3), (17.1, -35.3))
    pointed(m, w, 4.4, .55, 2.3, 3.5, DOOR, parts=2, frame=.4)
    w.box(4.4, 6.1, 3.3, 1.0, 5.3, TRIM, .4)
    v = m.wall((8.3, -36.2), (17.1, -36.2))
    light(v, 4.4, 7.1, 2.7, 3.1, True, 3)
    side = m.wall((17.1, -35.3), (17.1, -31.4))
    light(side, 2, 9.1, .8, 1.9, False, 1)
    m.light(-33.2, -35.6, 3.2, 6.5, "ffcd8c")
    m.light(12.7, -36.2, 3.2, 6.5, "ffcd8c")


def porch(m, x0, x1, y, eave, peak):
    block(m, x0, y, x1, -30.9, 0, eave, top=FLAT)
    gable(m, y, x0, x1, eave-.6, eave, peak, "y", .7)
    for x in (x0+.35, x1-.35):
        m.box(x, y+.2, 0, 1.0, 1.0, eave+.35, TRIM, bottom=False)
    if m.detail:
        w = m.wall((x0, y), (x1, y))
        w.panel(w.length/2, eave-1.5, w.length, .22, SILL, .05)


def steps(m, x0, x1, y):
    n = 4 if m.detail else 1
    for i in range(n):
        block(m, x0, y-.42*(n-i) if m.detail else y-1.5, x1, y, 0, 1.0*(i+1)/n if m.detail else .6, TRIM, SILL)


def court(m):
    """Quadrangle, with lawns, crossed walks and the inner facades."""
    m.quad((-37.1, -14, .05), (22.5, -14, .05), (22.5, 8.9, .05), (-37.1, 8.9, .05), PAVE)
    for a, b in ((-24, -8.1), (-5.5, 10.8)):
        for c, d in ((-12.2, -4.2), (-2, 5.7)):
            m.quad((a, c, .13), (b, c, .13), (b, d, .13), (a, d, .13), LAWN)
    # South range, inner face: three rows and small gables.
    w = m.wall((17.1, -14), (-37.1, -14))
    for i in range(13):
        s = 4.6+i*3.75
        for j, (z, h) in enumerate(((1.0, 2.9), (5.7, 2.4), (9.2, 1.8))):
            light(w, s, z, 1.55, h, lit(3, i, j), 2, 1 if j < 2 else 0)
    for x in (-27.5, -10, 7.5):
        gable(m, -13.95, x-3.6, x+3.6, 12, 12.4, 16.4, "y", -.7)
        dormer(m, x, 3.3, -14.6, -21.6, 12.5, 16.1)
        light(w, 17.1-x, 13, 1.1, 1.5, False, 2, 0, -.0)
    # Glazed stair in the south-west corner.
    m.column(-34.6, -13.6, 0, 2.3, 10.4, TRIM, 8, phase=.3927)
    if m.detail:
        for a, b in (((-32.5, -12.7), (-33.65, -11.5)), ((-33.7, -11.45), (-35.5, -11.45))):
            v = m.wall(a, b)
            light(v, v.length/2, 1.1, v.length-.5, 7.7, False, 2, 3, .06)
    # West range, inner face: two gables, each with an oriel.
    w = m.wall((-37.1, -11.5), (-37.1, 7.6))
    for i, s in enumerate((1.9, 4.7, 7.9, 10.8, 13.7, 16.8)):
        for j, (z, h) in enumerate(((1.0, 2.7), (5.7, 2.7))):
            light(w, s, z, 1.7, h, lit(8, i, j))
    for i, s in enumerate((4.7, 13.7)):
        y = s-11.5
        gable(m, -37.05, y-3.4, y+3.4, 9.6, 9.8, 13.6, "x", -.6)
        dormer_x(m, y, 3.1, -37.6, -43.5, 9.8, 13.3)
        light(w, s, 10.4, 1.2, 1.6, lit(9, i, 1), 2, 1, .06)
        w.box(s, 5, 2.7, .9, 4.4, TRIM, .4)
        v = m.wall((-36.25, -11.5), (-36.25, 7.6))
        light(v, s, 5.7, 2.2, 2.7, lit(9, i, 3), 3)
    # Gymnasium range, inner face.
    w = m.wall((-32.7, 8.85), (16.8, 8.85))
    for i in range(11):
        s = 2.6+i*4.43
        if abs(-32.7+s+10.5) < 3:
            continue
        light(w, s, 1.2, 2.0, 3.4, lit(4, i, 0), 3)
        light(w, s, 7.6, 2.8, 1.9, lit(4, i, 1), 4, 0)
        if m.detail:
            w.box(s+2.2, 0, .7, .8, 9.3, STONE, .3, TRIM)
    block(m, -13.2, 6.9, -7.9, 9.2, 0, 12.2, STONE, TRIM)
    w = m.wall((-13.2, 6.9), (-7.9, 6.9))
    pointed(m, w, 2.65, .3, 2.1, 3.4, DOOR, parts=2)
    light(w, 2.65, 5.6, 3.1, 4.2, True, 3)
    m.light(-10.5, 5.8, 3, 5.5, "ffcd8c")
    # East side of the quadrangle, the low range before the Great Hall.
    w = m.wall((22.5, 7.5), (22.5, -13))
    for i in range(5):
        light(w, 2.2+i*4, 1.3, 1.9, 3.1, lit(6, i, 0), 2)


def dormer(m, x, half, ya, yb, z, top):
    """Slate roof behind a gable, running back into the main slope (Y)."""
    m.quad((x+half, ya, z), (x, ya, top), (x, yb, top), (x+half, ya-.3, z), SLATE)
    m.quad((x, ya, top), (x-half, ya, z), (x-half, ya-.3, z), (x, yb, top), SLATE)


def dormer_x(m, y, half, xa, xb, z, top):
    s = 1 if xb > xa else -1
    a = [(xa, y-half, z), (xa, y, top), (xb, y, top), (xa+.3*s, y-half, z)]
    b = [(xa, y, top), (xa, y+half, z), (xa+.3*s, y+half, z), (xb, y, top)]
    for q in (a, b):
        m.quad(*(q[::-1] if s < 0 else q), SLATE)


def west(m):
    x0, x1, y0, y1, eave = -53.8, -37.1, -18.3, 27.7, 9.8
    block(m, x0, y0, x1, y1, 0, eave)
    pitched(m, x0+.1, y0-3.5, x1-.1, y1-.5, eave, 14.4, SLATE, "y")
    gable(m, y1, x0, x1, eave-.2, 10.2, 15, "y", -.7)
    w = m.wall((x0, y1), (x0, y0))
    for i, y in enumerate((24.8, 20.7, 16.6, 12.4, 8.2, 3.2, -8.5, -12, -15.8)):
        s = y1-y
        for j, (z, h) in enumerate(((1.0, 2.2), (4.2, 2.2), (7.1, 1.8))):
            light(w, s, z, 1.7, h, lit(11, i, j), 3, 1 if j < 2 else 0)
    for y in (20.7, 8.2):
        gable(m, x0-.05, y-3.2, y+3.2, 9.6, 9.9, 13.6, "x", .6)
        dormer_x(m, y, 2.9, x0+.6, x0+6.2, 9.9, 13.2)
        light(w, y1-y, 10.5, 1.2, 1.5, False, 2, 0, .1)
    # Gatehouse: an arch through to the quadrangle, under a stone oriel.
    block(m, -56, -5.6, x0+.2, -.1, 0, 10.6)
    gable(m, -56, -5.6, -.1, 10.5, 11, 13.6, "x", .7)
    dormer_x(m, -2.85, 2.6, -55.3, -47.3, 10.9, 13.3)
    v = m.wall((-56, -.1), (-56, -5.6))
    pointed(m, v, 2.75, .1, 2.9, 3.6, "2e2b28", frame=.4)
    m.box(-56.15, -2.85, 5.0, .9, 2.8, 4.6, TRIM)
    light(m.wall((-56.6, -.1), (-56.6, -5.6)), 2.75, 5.8, 2.3, 2.9, True, 3)
    for y in (-5.3, -.4):
        m.box(-55.95, y, 0, .8, .8, 8.8, TRIM, bottom=False)
    m.light(-56.9, -2.85, 2.8, 5, "ffcd8c")
    if m.detail:
        w.panel(w.length/2, 9.3, w.length, .2, SILL, .04)
        for y in (15, 5, -9.8):
            m.box(-41.5, y, 11.6, 1.5, 2, .75, COPPER, bottom=False)
    # North stub with its flat roof.
    block(m, -49, 27, -43, 34, 0, 11.8)
    parapet(m, -49, 27, -43, 34, 11.8, .7)


def southwest(m):
    """The reading-room wing, with two box bays to the south."""
    x0, x1, y0, y1, eave = -56.8, -37.1, -26.9, -18.3, 9.3
    block(m, x0, y0+.35, x1, y1, 0, eave)
    parapet(m, x0+.8, y0+.35, x1, y1, eave, .6, .4, "s")
    pitched(m, x0+.6, y0+.7, x1, y1-.1, eave+.1, 14.2, SLATE)
    gable(m, x0, y0+.4, y1, eave-.2, 10, 14.9, "x", .8)
    block(m, x0+.05, -23.7, x0+1.7, -21.3, 9, 16.8, STONE, TRIM)
    block(m, x0-.0, -23.9, x0+1.9, -21.1, 16.8, 17.4, TRIM, IRON)
    rows = ((1.1, 2.8), (5.5, 2.9))
    bay(m, -54.5, -50.4, -29, -26, 10, rows, 13, 4)
    bay(m, -47.2, -43, -28.7, -26, 10, rows, 16, 4)
    w = m.wall((x0, y0+.35), (x1, y0+.35))
    for i, s in enumerate((8, 15.7, 18)):
        for j, (z, h) in enumerate(rows):
            light(w, s, z, 1.1, h, lit(12, i, j))
    w = m.wall((x0, y1), (x0, y0+.35))
    for i, s in enumerate((2.1, 6.3)):
        light(w, s, 5.5, 1.3, 2.6, lit(14, i, 0))


def gymnasium(m):
    x0, x1, y0, y1, eave = -37.1, 28.4, 8.85, 28.2, 11.4
    block(m, x0, y0, x1, y1, 0, eave)
    block(m, 16.8, 7.4, 28.4, 9, 0, 12.4, STONE, TRIM)
    block(m, x0, 7.4, -32.7, 9, 0, 12.2, STONE, TRIM)
    parapet(m, x0, y0, x1, y1, eave, .7, .5, "nsw")
    pitched(m, x0+.5, y0+.5, x1-.4, 25, eave+.1, 15.8, GYM)
    gable(m, x0, y0+.3, 25.3, eave-.2, 11.9, 16.4, "x", .7)
    gable(m, x1, y0+.3, 25.3, eave-.2, 11.9, 16.4, "x", -.7)
    # Copper lantern, ventilators and the long fan unit behind the north parapet.
    m.box(-10.5, 21, 13, 2.5, 2.5, 3.4, COPPER, bottom=False)
    m.prism(rectangle(-10.5, 21, 3, 3), 16.4, 17.9, COPPER, roof=rectangle(-10.5, 21, .2, .2), cap=False)
    m.box(-10.5, 26.6, eave, 8.4, 1.9, 1.7, metal("aeb3b2"), bottom=False)
    if m.detail:
        for i in range(5):
            m.column(-13.8+1.65*i, 26.6, eave+1.7, .62, .25, IRON, 8)
        for x, y in ((-24, 14.2), (-24, 19), (9, 19)):
            m.column(x, y, 13.6, .5, 1.9, COPPER, 8)
    w = m.wall((22.8, y1), (-43, y1))
    for i in range(12):
        s = 4+i*4.9
        light(w, s, 6.5, 2.6, 3.1, lit(17, i, 0), 3)
        light(w, s, 1.2, 1.6, 2.3, lit(17, i, 1), 2)
        if m.detail:
            w.box(s+2.45, 0, .8, .9, 9.4, STONE, .3, TRIM)
    # North-east stair block.
    block(m, 22.8, 26, 28.4, 34, 0, 13.4)
    parapet(m, 22.8, 26, 28.4, 34, 13.4, .8)
    for x in (23.2, 28):
        for y in (26.4, 33.6):
            m.box(x, y, 13.4, .9, .9, 1.7, TRIM, bottom=False)


def pool(m):
    """The swimming-pool range, under a long roof light."""
    x0, x1, y0, y1, eave = 28.4, 53.6, 7.6, 27.6, 9.4
    block(m, x0, y0, x1, y1, 0, eave)
    block(m, x1-.2, 11.3, 55.5, 25.3, 0, 8.6, STONE, FLAT)
    block(m, 55.3, 12.7, 57.2, 23.8, 0, 7.6, STONE, TRIM)
    parapet(m, x0, y0, x1, y1, eave, .8, .5, "nse")
    pitched(m, x0+.3, 10.8, x1-1.6, 25, eave+.1, 12.2, LEAD)
    gable(m, x1-1.6, 10.8, 25, eave, eave+.15, 12.4, "x", .4)
    # Glass sits on both slopes.
    def slope(y):
        return eave+.1+(1-abs(y-17.9)/7.1)*(12.1-eave)
    for a, b in ((12.6, 17.3), (18.5, 23.2)):
        m.quad(*[(x, y, slope(y)+.14) for x, y in ((30.8, a), (49.6, a), (49.6, b), (30.8, b))], SKY)
        if m.detail:
            for i in range(9):
                x = 30.8+18.8*i/8
                m.quad(*[(u, y, slope(y)+.2) for u, y in ((x-.1, a), (x+.1, a), (x+.1, b), (x-.1, b))], SILL)
    w = m.wall((57.2, 12.7), (57.2, 23.8))
    for i in range(3):
        pointed(m, w, 2.2+i*3.35, 2, 1.7, 4.2, LAMP if i == 1 else PANE, parts=2)
    w = m.wall((x1, y1), (x0, y1))
    for i in range(5):
        light(w, 2.8+i*4.9, 3.6, 2.2, 3.4, lit(19, i, 2), 3)


def hall(m):
    """The Great Hall and the flat-roofed ranges on each side."""
    x0, x1, y0, y1, eave = 28.4, 42.9, -28.8, 7.7, 13.2
    block(m, x0, y0, x1, y1, 0, eave)
    parapet(m, x0, y0, x1, y1, eave, .8, .5, "ew")
    pitched(m, x0+.5, y0+.5, x1-.5, y1-.3, eave+.1, 17.6, LEAD, "y")
    m.box(35.65, -10.6, 17.45, .5, 35.4, .28, COPPER, bottom=False)
    gable(m, y0, x0, x1, eave-.2, 14.4, 18.1, "y", .8)
    gable(m, y1, x0, x1, eave-.2, 13.6, 18, "y", -.7)
    w = m.wall((x0, y0), (x1, y0))
    pointed(m, w, 7.25, 4.5, 5, 9.6, LAMP, parts=5, frame=.45)
    for x in (30.4, 40.9):
        block(m, x-2, -29.9, x+2, y0+.1, 0, 4.4, STONE, TRIM)
        m.column(x, -28.9, 0, 1.45, 14.6, STONE, 8, phase=.3927, cap=TRIM)
        m.column(x, -28.9, 14.6, 1.0, 3.9, STONE, 8, phase=.3927, cap=False)
        m.column(x, -28.9, 18.5, 1.12, 1.1, TRIM, 8, phase=.3927, upper=.55)
        if m.detail:
            m.column(x, -28.9, 14.4, 1.6, .3, TRIM, 8, phase=.3927)
            for q in range(8):
                a = (q+.5)*pi/4
                m.beam((x+cos(a), -28.9+sin(a), 14.7), (x+cos(a), -28.9+sin(a), 18.6), .13, TRIM, 4)
    for side, w in enumerate((m.wall((x1, y0), (x1, y1)), m.wall((x0, y1), (x0, y0)))):
        for i in range(6):
            s = 4.6+i*5.5
            if side and s > 20:
                continue
            pointed(m, w, s, 8.6, 2.3, 4.1, LAMP if lit(20+side, i, 1) else PANE, parts=3)
            w.box(s+2.75, 7, .8, .9, 6.5, STONE, .3, TRIM)
        if m.detail:
            for i in range(18):
                w.box(1.3+2*i, eave+.8, 1.05, .45, .5, TRIM, -.22)
    # Entrance block between the south range and the hall.
    block(m, 17.1, -26.5, x0, -13, 0, 11.6)
    parapet(m, 17.1, -26.5, x0, -13, 11.6, .8, .5, "ns")
    w = m.wall((17.1, -26.5), (x0, -26.5))
    for s in (3.8, 7.1):
        pointed(m, w, s, .9, 2.1, 4, DOOR, parts=2)
        pointed(m, w, s, 6.4, 1.3, 4, LAMP if s < 5 else PANE, parts=2)
    steps(m, 19, 26.3, -26.5)
    m.light(22.5, -27.8, 3, 6, "ffcd8c")
    block(m, 22.5, -13, x0, 7.5, 0, 6.7)
    parapet(m, 22.5, -13, x0, 7.5, 6.7, .7, .4, "w")
    # Low eastern service range, with embattled walls and roof plant.
    top = 6.8
    block(m, x1, -26.6, 53.3, 7.7, 0, top)
    block(m, 53.1, -17.6, 56, -13.1, 0, top+.7, STONE, TRIM)
    block(m, 53.1, -13.1, 54.2, -.2, 0, top, STONE, TRIM)
    parapet(m, x1, -26.6, 53.3, 7.7, top, .75, .45, "nse")
    for x, y, a, b, h in ((48.6, -3.2, 5.4, 3.6, 2), (48.2, -9.6, 4.4, 4.2, 1.6), (50.2, 3.4, 3.2, 3, 1.4)):
        m.box(x, y, top, a, b, h, metal("8c8f8d"), bottom=False)
        if m.detail:
            m.box(x, y, top+h, a*.6, b*.6, .3, IRON, bottom=False)
    w = m.wall((53.3, -26.6), (53.3, 7.7))
    for i, s in enumerate((2.2, 5.2, 28.6, 31.6)):
        light(w, s, 2.2, 1.6, 2.7, lit(23, i, 1))
    w = m.wall((54.2, -13.1), (54.2, -.2))
    for i in range(4):
        light(w, 1.8+3.1*i, 2.2, 1.6, 2.7, lit(24, i, 1))
    w = m.wall((x1, -26.6), (53.3, -26.6))
    for i in range(3):
        light(w, 2.2+3.1*i, 2, 1.6, 2.9, lit(25, i, 2))
    if m.detail:
        w = m.wall((53.3, -26.6), (53.3, 7.7))
        for i in range(17):
            w.box(1.1+2*i, top+.75, 1.05, .45, .45, TRIM, -.22)


def build(m):
    south(m)
    southwest(m)
    west(m)
    gymnasium(m)
    pool(m)
    hall(m)
    court(m)
