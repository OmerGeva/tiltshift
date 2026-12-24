"""Congregational Church of Austin · 408 West 23rd Street, Austin, Texas.

Local +Y follows the nave, away from 23rd Street. Zero is the sidewalk at the
porch. The courtyard and main floors sit one retaining wall higher.
"""
from math import hypot
from art import Model, ashlar, brick, ceramic, edges, glass, metal, warm, window
from details import shrub

PLACE = {'name': 'Congregational Church of Austin',
 'at': [-97.7424044, 30.2867016],
 'angle': -4.35,
 'group': 'attraction',
 'order': 64,
 'view': [-1.5, -5, 5, 19.75, 55, 24],
 'detail': 58,
 'replace': [[0, 0, 3, 3]],
 'clear': [[-13.5, -10.2, 20.2, 9.4]],
 'anchor': [8.45, -12.5, 11.2]}

BUFF = brick("c7ae89")
DEEP = "94805f"
STONE = "e3d6ba"
COPING = "cbbd9f"
LIME = ashlar("ded2b6")
TILE = ceramic("c4836a")
CREAM = "e4dccb"
RAIL = metal("594641")
FRAME = "e6e0d0"
SLAB = "d3cbbb"
# Protective glazing leaves the stained glass quiet outside by day.
STAINED = (glass("66777a"), glass("7d7a76"), glass("5f7570"))
GLOW = warm("b98d63")
PANE = glass("52666c")
ROOM = window("9c8c70")

NAVE = 8.45                    # ridge line, east of the origin
W, E = 3.36, 13.54
S, N = -12.6, 5.9
EAVE, RIDGE = 5.88, 9.76
PITCH = (RIDGE-EAVE)/(E+.36-NAVE)


def pointed(width, h, n=2, grow=0.):
    """Low pointed head on straight jambs, as an outline from bottom left."""
    r = width/2+grow
    rise = .40*width+grow*.55
    spring = h-.40*width
    right = [(r, 0), (r, spring)]
    if n > 1:
        right += [(r*.91, spring+rise*.36)]
    return right + [(0, spring+rise)] + [(-x, z) for x, z in right[::-1]]


def face(w, outline, tint, out=0., holes=(), flip=False):
    """Flat polygon in a wall plane, seen from outside unless flipped."""
    flat = Model()
    flat.cap(outline, 0, tint, holes)
    for a, b, c, _ in flat.faces:
        if ((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) > 0) == flip:
            b, c = c, b
        w.model.tri(*[w.pt(p[0], p[1], out) for p in (a, b, c)], tint)


def shifted(path, s, z):
    return [(x+s, y+z) for x, y in path]


def screen(w, outline, tint, depth, holes=(), back=True):
    """A masonry wall with real openings, extending inward from its face."""
    face(w, outline, tint, 0, holes)
    if back:
        face(w, outline, tint, -depth, holes, True)
    for path, turn in [(outline, False)]+[(h, True) for h in holes]:
        for a, b in edges(path):
            if turn:
                a, b = b, a
            w.model.quad(w.pt(*a), w.pt(*a, -depth), w.pt(*b, -depth), w.pt(*b), tint)


def surround(w, s, z, width, h, trim=STONE, band=.2, out=.1):
    """Raised stone moulding around the pointed head and jambs."""
    inner = shifted(pointed(width, h), s, z)
    outer = shifted(pointed(width, h, grow=band), s, z)
    for i in range(len(inner)-1):
        a, b, c, d = inner[i], inner[i+1], outer[i+1], outer[i]
        w.model.quad(w.pt(*a, out), w.pt(*d, out), w.pt(*c, out), w.pt(*b, out), trim)
        w.model.quad(w.pt(*d, out), w.pt(*d), w.pt(*c), w.pt(*c, out), trim)


def lancet(w, s, z, width, h, fill, pair=True):
    """Stained sash window. Nearby it has stone jambs, transom and a sill."""
    m = w.model
    if not m.detail:
        face(w, shifted(pointed(width+.34, h+.2, 1), s, z-.08), STONE, .05)
        face(w, shifted(pointed(width, h, 1), s, z), fill, .1)
        return
    face(w, shifted(pointed(width, h), s, z), fill, .035)
    surround(w, s, z, width, h)
    w.box(s, z-.17, width+.62, .3, .17, STONE, .06)
    spring = h-.40*width
    w.panel(s, z+spring-.06, width, .12, FRAME, .075)
    w.panel(s, z+spring*.48, width, .06, FRAME, .07)
    for d in ((-.5, 0, .5) if pair else (-.5, .5)):
        w.panel(s+d*(width-.1), z, .1 if d else .15, spring, FRAME, .08)


def coping(w, points, depth, tint=COPING, over=.09, high=.16):
    """Stone cap following the stepped top of a parapet."""
    for (a, p), (b, q) in zip(points, points[1:]):
        front, back = over, -depth-over
        if abs(a-b) < .01:
            continue
        u = [w.pt(a, p, front), w.pt(b, q, front), w.pt(b, q, back), w.pt(a, p, back)]
        t = [(x, y, z+high) for x, y, z in u]
        w.model.quad(*t, tint)
        w.model.quad(u[0], u[1], t[1], t[0], tint)
        w.model.quad(u[2], u[3], t[3], t[2], tint)
        w.model.quad(u[1], u[2], t[2], t[1], tint)
        w.model.quad(u[3], u[0], t[0], t[3], tint)


def buttress(w, s, low, top, step=2.42):
    """Two-stage brick pier with weathered stone shoulders."""
    m = w.model
    for z, h, d, width in ((low, step, .52, .66), (step, top, .32, .54)):
        a = [w.xy(s-width/2, 0), w.xy(s-width/2, d), w.xy(s+width/2, d), w.xy(s+width/2, 0)]
        m.prism(a, z, h, BUFF, cap=False)
        if m.detail:
            p, q = w.pt(s-width/2-.05, h-.05, d+.06), w.pt(s+width/2+.05, h-.05, d+.06)
            r, t = w.pt(s+width/2+.05, h+.32, 0), w.pt(s-width/2-.05, h+.32, 0)
            m.quad(p, q, r, t, STONE)
            m.tri(p, t, w.pt(s-width/2-.05, h-.05, 0), STONE)
            m.tri(q, w.pt(s+width/2+.05, h-.05, 0), r, STONE)
        else:
            m.quad(*[(*x, h) for x in a], STONE)


def railing(m, path, z, h=1.05, pitch=.42):
    if not m.detail:
        return
    for a, b in zip(path, path[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        for level, r in ((h, .035), (.14, .022)):
            m.beam((*a, z+level), (*b, z+level), r, RAIL, 4)
        n = max(1, round(length/pitch))
        for i in range(n+1):
            x, y = (p+(q-p)*i/n for p, q in zip(a, b))
            if i % 5 == 0 or i == n:
                m.beam((x, y, z), (x, y, z+h), .033, RAIL, 4)
            else:
                m.wire((x, y, z+.14), (x, y, z+h), .012, RAIL)


def nave(m):
    east, west = m.wall((E, S), (E, N)), m.wall((W, N), (W, S))
    for w in (east, west):
        w.panel(w.length/2, -1.5, w.length, EAVE+1.62, BUFF, 0)
    # Two tile pitches run between the front and rear parapets.
    for x in (W-.4, E+.36):
        a, b = (x, S+.3), (x, N-.3)
        if x < NAVE:
            a, b = b, a
        m.quad((*a, EAVE), (*b, EAVE), (NAVE, b[1], RIDGE), (NAVE, a[1], RIDGE), TILE)
        if m.detail:
            m.beam((*a, EAVE-.02), (*b, EAVE-.02), .09, metal("c9c0ab"), 5)
    if m.detail:
        m.beam((NAVE, S+.35, RIDGE), (NAVE, N-.35, RIDGE), .11, ceramic("ad6d55"), 5)
    # Stepped shoulders and a plain gable stand above both ends.
    for w, rear in ((m.wall((W-.12, S), (E+.12, S)), False), (m.wall((E+.12, N), (W-.12, N)), True)):
        mid = NAVE-W+.12 if not rear else E+.12-NAVE
        lift = -.32 if rear else 0
        top = [(0, 6.93+lift), (1.02, 6.93+lift), (mid, 10.16+lift),
               (w.length-1.02, 6.93+lift), (w.length, 6.93+lift)]
        screen(w, [(0, -1.5), (w.length, -1.5)]+top[::-1], BUFF, .36)
        coping(w, top, .36)
        if rear:
            for s in (2.4, w.length-2.4):
                lancet(w, s, 2.95, 1.25, 2.55, STAINED[1], False)
            continue
        for s in (1.62, w.length-1.62):
            lancet(w, s, 2.95, 1.3, 2.7, GLOW if s < 3 else STAINED[0], False)
        lancet(w, mid, 7.93, .92, 1.15, STAINED[2], False)
        w.box(1.35, 2.42, 2.7, .16, .2, STONE, .06)
        w.box(w.length-1.35, 2.42, 2.7, .16, .2, STONE, .06)
    # Five alley bays. The connecting hall covers the northwest two.
    bay = (N-S)/5
    for w, indices in ((east, range(5)), (west, range(2, 5))):
        for i in indices:
            s = (i+.5)*bay
            lit_bay = (w is east and i == 1) or (w is west and i == 3)
            lancet(w, s, 2.95, 2.03, 2.63, GLOW if lit_bay else STAINED[(i+(w is west))%3])
            if w is east:
                w.panel(s, .12, 1.62, 1.72, ROOM if i == 3 else PANE, .04)
                if m.detail:
                    w.box(s, 1.86, 2.02, .22, .2, STONE, .04)
                    for j in range(7):
                        w.panel(s-.75+j*.25, .1, .05, 1.76, FRAME, .11)
        for i in list(indices)+[indices[-1]+1]:
            s = min(w.length-.33, max(.33, i*bay))
            buttress(w, s, -1.5, 4.75)
        if m.detail:
            a, b = indices[0]*bay, w.length
            w.box((a+b)/2, 2.42, b-a, .14, .17, STONE, .05)
    if m.detail:
        for y in (S+.75, S+3.7*3+.5):
            m.beam((E+.13, y, -.35), (E+.13, y, EAVE-.1), .055, metal("cfc7b4"), 5)


def porch(m):
    """Open gabled entrance over glazed basement doors on 23rd Street."""
    a, b, front = NAVE-2.25, NAVE+2.25, -14.65
    floor, shoulder = 2.42, 6.3
    m.box(NAVE, (front+S)/2, -1.5, b-a, S-front, floor+1.5, BUFF, top="b5aa95", bottom=False)
    south = m.wall((a, front), (b, front))
    top = [(0, shoulder), (.62, shoulder), (2.25, 7.38), (3.88, shoulder), (4.5, shoulder)]
    arch = shifted(pointed(2.14, 2.72), 2.25, 3.12)
    screen(south, [(0, floor), (4.5, floor)]+top[::-1], BUFF, .34, [arch], m.detail)
    coping(south, top, .34)
    surround(south, 2.25, 3.12, 2.14, 2.72, band=.3)
    for w in (m.wall((b, front+.34), (b, S)), m.wall((a, S), (a, front+.34))):
        hole = shifted(pointed(.98, 2.35), w.length/2, 3.12)
        screen(w, [(0, floor), (w.length, floor), (w.length, 6.02), (0, 6.02)], BUFF, .3,
               [hole], m.detail)
        if m.detail:
            surround(w, w.length/2, 3.12, .98, 2.35, band=.18)
            w.box(w.length/2, 2.95, 1.4, .24, .17, STONE, .03)
    m.cap([(a, front+.3), (b, front+.3), (b, S), (a, S)], 6.02, "a7a095")
    # Oak doors and their stained fanlight fill the back of the porch.
    back = m.wall((W, S), (E, S))
    s = NAVE-W
    face(back, shifted(pointed(1.95, 3.05, m.detail+1), s, floor), "6b4530", .06)
    face(back, shifted(pointed(1.6, .85, 1), s, floor+2.05), GLOW, .1)
    # Continuous stone course and three glazed leaves at sidewalk level.
    south.box(2.25, floor, 4.7, .2, .2, STONE, .04)
    south.box(2.25, 2.95, 2.75, .34, .17, STONE, .06)
    south.panel(2.25, .12, 2.3, 1.98, FRAME, .04)
    for i in range(3):
        south.panel(1.51+i*.74, .22, .58, 1.76, ROOM if i == 1 else PANE, .08)
    if m.detail:
        for s in (.33, 4.17):
            south.box(s, -1.5, .62, .24, 6.2, BUFF, .1)
            south.box(s, 4.7, .7, .3, .16, STONE, .1)
        m.beam((a-.09, front+.12, .1), (a-.09, front+.12, 6.2), .055, metal("d8d1bf"), 5)
        # A gated brick wall guards the side steps beside the alley.
        m.box((b+E)/2, front+.12, -1.5, E-b, .26, 2.4, BUFF, top=COPING, bottom=False)
        railing(m, [(b+.05, front+.12), (E, front+.12), (E, S-.5)], .9, .95, .3)
        m.light(NAVE, front+.9, 5.35, 4.2, "ffbd78", True)


def hall(m):
    """Low tiled connection behind a flat roofed courtyard arcade."""
    a, ridge, top = -4.45, 2.6, 8.05
    low, high = -1.0, 6.12
    z1, z2 = 5.5, 5.62

    def meet(z):
        return NAVE-(RIDGE-z)/PITCH
    m.quad((a, low, z1), (meet(z1), low, z1), (meet(top), ridge, top), (a, ridge, top), TILE)
    m.quad((meet(z2), high, z2), (a, high, z2), (a, ridge, top), (meet(top), ridge, top), TILE)
    rear = m.wall((W, 5.82), (a, 5.82))
    rear.panel(rear.length/2, -1.5, rear.length, 7.2, BUFF, 0)
    for i in range(3):
        rear.panel(1.35+i*2.55, 3, 1.25, 1.55, ROOM if i == 2 else PANE, .06)
        if m.detail:
            rear.box(1.35+i*2.55, 2.84, 1.55, .2, .16, STONE, .04)
    # Arcade, inner wall and pale membrane roof.
    y = -3.95
    m.cap([(a, y+.28), (W, y+.28), (W, low), (a, low)], z1-.03, "e9e8e1")
    front = m.wall((a, y), (W, y))
    step = front.length/3
    holes = [shifted(pointed(1.82, 2.62), (i+.5)*step, 1.58) for i in range(3)]
    screen(front, [(0, 1.5), (front.length, 1.5), (front.length, 5.66), (0, 5.66)], BUFF, .3,
           holes, m.detail)
    coping(front, [(0, 5.66), (front.length, 5.66)], .3, over=.06, high=.12)
    for i in range(3):
        surround(front, (i+.5)*step, 1.58, 1.82, 2.62, band=.26)
    inner = m.wall((a, -1.7), (W, -1.7))
    inner.panel(inner.length/2, 1.5, inner.length, 4, DEEP, 0)
    inner.panel(1.3, 1.58, 1.1, 2.15, "5d4232", .05)
    inner.panel(3.9, 1.95, 1.7, 1.75, ROOM, .05)
    inner.panel(6.5, 1.95, 1.7, 1.75, PANE, .05)
    if m.detail:
        m.beam((-.6, .9, 6.7), (-.6, .9, 7.55), .07, metal("a35c45"), 6)
        m.box(1.9, -2.35, z1, .95, .85, .55, metal("c3c8c4"), top="a4aaa8")
        m.light(-.5, -2.8, 4.5, 4.6, "ffc386", True)


def education(m):
    """The 1969 wing: brick gables around three glazed courtyard floors."""
    a, b, s, n = -16.9, -4.45, -6.25, 5.12
    ridge, crown, eave = -.56, 14.85, 10.78
    levels = (1.55, 5.08, 8.22, 10.62)
    for near, far in ((s-.12, True), (n+.1, False)):
        quad = [(a+.3, near, eave), (b-.3, near, eave), (b-.3, ridge, crown), (a+.3, ridge, crown)]
        m.quad(*(quad if far else [quad[1], quad[0], quad[3], quad[2]]), TILE)
        if m.detail:
            m.beam((a+.3, near, eave-.05), (b-.3, near, eave-.05), .1, metal("d5ccb8"), 5)
    # End walls, with a tall stair window and coped raking parapets.
    for w, peak in ((m.wall((a, n), (a, s)), n-ridge), (m.wall((b, s), (b, n)), ridge-s)):
        top = [(0, 11.02), (peak, 15.14), (w.length, 11.02)]
        screen(w, [(0, -1), (w.length, -1)]+top[::-1], BUFF, .32)
        coping(w, top, .32, "e8e0cf", .06, .12)
        if w.cs < .5 and w.a[0] == a:
            for k, z in enumerate(levels[:3]):
                w.panel(w.length-2.1, z+.8, .85, 1.75, ROOM if k == 1 else PANE, .06)
                if m.detail:
                    w.box(w.length-2.1, z+.66, 1.05, .16, .14, CREAM, .04)
        else:
            w.panel(peak, 9.1, 1.15, 1.6, PANE, .06)
    north = m.wall((b, n), (a, n))
    north.panel(north.length/2, -1, north.length, eave+1.02, BUFF, 0)
    occupied = {(0, 3), (1, 1), (2, 4)}
    for k, z in enumerate(levels[:3]):
        for i in range(5):
            north.panel(1.35+i*2.44, z+1.02, 1.55, 1.32, ROOM if (k, i) in occupied else PANE, .06)
            if m.detail:
                north.box(1.35+i*2.44, z+.88, 1.8, .18, .14, CREAM, .04)
        if m.detail and k:
            north.box(north.length/2, z-.14, north.length, .16, .2, CREAM, .03)
    # Recessed south glazing between concrete floor plates and an open stair.
    stair = -7.55
    back = m.wall((a+.32, s+1.15), (stair, s+1.15))
    back.panel(back.length/2, 1.55, back.length, 9.2, CREAM, 0)
    lit_rooms = {(0, 0), (0, 4), (1, 2), (2, 1), (2, 3)}
    for k, (z, top) in enumerate(zip(levels, levels[1:])):
        clear = top-z-.42
        for i in range(5):
            w0 = back.length/5
            back.panel((i+.5)*w0, z+.14, w0-.14, clear, ROOM if (k, i) in lit_rooms else PANE, .05)
            if m.detail:
                back.panel((i+.5)*w0, z+.88, w0-.14, .07, FRAME, .09)
        if k:
            m.box((a+.32+b-.32)/2, s+.62, z-.28, b-a-.64, 1.24, .28, CREAM)
            for i in range(0 if not m.detail else 6):
                m.box(a+.42+i*(stair-a-.52)/5, s+.13, z, .06, .06, .95, RAIL, bottom=False)
            if m.detail:
                m.box((a+stair)/2+.16, s+.1, z+.93, stair-a-.32, .07, .07, RAIL)
                m.box((a+stair)/2+.16, s+.1, z+.42, stair-a-.32, .05, .05, RAIL)
                m.box((stair+b)/2-.1, s+.06, z, b-stair-.42, .09, 1.02, "cfc3ad")
    m.box(stair, s+.6, 1.55, .3, 1.15, 9.07, CREAM, top=False, bottom=False)
    rear = m.wall((stair, s+1.18), (b-.32, s+1.18))
    rear.panel(rear.length/2, 1.55, rear.length, 9.2, DEEP, 0)
    if m.detail:
        for z, top in zip(levels, levels[1:3]):
            for i in range(9):
                t = i/9
                m.box(stair+.42+t*2.15, s+.68, z+t*(top-z-.05), .3, .85, .09, CREAM)
            m.beam((stair+.3, s+.24, z+.95), (b-.5, s+.24, top+.7), .045, "cfc3ad", 4)


def courtyard(m):
    """Raised garden and its long pale limestone retaining wall."""
    z = 1.52
    # Outer edge follows the west walk, with a stair cut into 23rd Street.
    yard = [(-23.35, -14.68), (-8.4, -14.68), (-8.4, -12.1), (-4.5, -12.1), (-4.5, -14.68),
            (W+2.84, -14.68), (W+2.84, S), (W, S), (W, -3.95), (-4.45, -3.95), (-4.45, -6.25),
            (-16.9, -6.25), (-16.9, 5.1), (-19.9, 5.1), (-19.9, -5.6), (-23.35, -5.6)]
    m.prism(yard, -1.2, z, LIME, cap=SLAB)
    # Paving continues behind the arcade and below the recessed classrooms.
    for x1, x2, y1, y2 in ((-4.45, W, -3.95, -1.7), (-16.9, -4.45, -6.25, -5.07)):
        m.quad((x1, y1, z), (x2, y1, z), (x2, y2, z), (x1, y2, z), "c2b9a8")
    for i in range(6 if m.detail else 3):
        n = 6 if m.detail else 3
        m.box(-6.45, -14.6+(i+.5)*2.4/n, -.5, 3.9, 2.4/n, .5+.46+(z-.46)*(i+1)/n, "cfc6b3", bottom=False)
    # Beds give the tall courtyard trees a planted footing.
    beds = [(-16.2, -11.2, 9.6, 3.6), (-1.1, -9.3, 3.0, 6.2)]
    for x, y, w, d in beds:
        m.box(x, y, z, w, d, .22, "d8ccb1", top="72805a", bottom=False)
    if not m.detail:
        return
    for i, (x, y, r) in enumerate([(-20, -11.7, .62), (-18.2, -10.4, .5), (-13.4, -12, .58), (-12.2, -10.3, .47),
                                  (-1.7, -11.5, .55), (-.5, -9.6, .6), (-1.6, -7.4, .5), (2.4, -13.6, .45)]):
        shrub(m, x, y, z+.15, r, ("5f7d4c", "6f8a52", "547349")[i%3], 7)
    railing(m, [(-19.9, -5.7), (-23.2, -5.7), (-23.2, -14.53), (-8.5, -14.53), (-8.5, -12.1)], z)
    railing(m, [(-4.4, -12.1), (-4.4, -14.53), (W+2.7, -14.53)], z)


def trees(m):
    """Shade trees on the walk and in the garden, kept below their real height."""
    m.tree(-14.6, -16.9, .7, 11, "oak")
    m.tree(12.6, -17, -.2, 7.2, "oak")
    m.tree(-1.2, -8.9, 1.6, 4.4, "redbud")


def build(m):
    courtyard(m)
    trees(m)
    education(m)
    hall(m)
    nave(m)
    porch(m)
