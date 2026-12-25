"""Scholz Garten · Austin, Texas.

Heights follow 2017 lidar with the garden close to zero. San Jacinto runs along
the west side, about 0.6 m up at the north end and 1.05 m at the hall.
"""
from art import along, brick, lit, metal, setts, shingle, standing_seam, warm, window
from details import hip, shrub
from architecture import mechanical

PLACE = {'name': 'Scholz Garten',
 'at': [-97.73622983, 30.27773584],
 'angle': -17.66,
 'group': 'attraction',
 'order': 37,
 'view': [-8, -7.5, 2.6, 19.3, 44, 144],
 'detail': 67,
 'replace': [[-1.89, 14.07, 2, 2], [9.06, 16.12, 2, 2]],
 'buildingCut': [[6.35, -6.8, 56.7, 54.3]],
 'clear': [[8.1, -7.4, 53, 53], [-20.2, -24.2, 4, 19.4]],
 'anchor': [-14, -9, 7.4]}

FRONT = -18.2          # face of the San Jacinto range
BAR = -8.95            # centre of the tan bar
TAN = "dcc698"
RED = "a34a38"
BROWN = "a78d77"
ORANGE = "c5764c"
WOOD = "5a3428"
COPING = "bcc7cd"
WHITE_ROOF = "cbcac3"
GREEN = "35594a"
DECK = 16.75           # a low parapet over the 16.3 m survey block


def extrude(m, profile, a, b, wall, tops, front=None, along_y=False):
    """Push a convex (horizontal, z) outline from a to b. `tops` maps an edge to its roof."""
    n = len(profile)
    def p(q, t):
        return (q[0], t, q[1]) if along_y else (t, q[0], q[1])
    def face(*v):
        v = v[::-1] if along_y else v
        for i in range(1, len(v)-1):
            m.tri(v[0], v[i], v[i+1], tint)
    for i, q in enumerate(profile):
        r = profile[(i+1) % n]
        if i == 0:
            continue                       # the buried underside
        tint = tops.get(i, wall)
        face(p(q, a), p(r, a), p(r, b), p(q, b))
    tint = wall
    face(*[p(q, b) for q in profile])
    tint = front or wall
    face(*[p(q, a) for q in profile[::-1]])


def festoon(m, a, b, sag=.47, n=12, tint="ffe0a3"):
    """A slight catenary with individual bulbs on the near mesh."""
    def point(i):
        x, y, z = along(a, b, i/n)
        return x, y, z-sag*4*(i/n)*(1-i/n)
    if m.detail:
        for i in range(n):
            x, y, z = point(i)
            m.wire((x, y, z), point(i+1), .025, "584337")
            m.box(x, y, z-.164, .118, .118, .15, lit(tint))
            if i % 5 == 2:
                m.light(x, y, z-.15, 3.1, tint, True)


def opening(w, s, z, width, h, pane, trim, body, out=0, door=False):
    """Segmental brick arch over a timber sash or door. The arch is part of h."""
    m = w.model
    rise = width*.17
    def head(k, r, d):
        """Point k of 9 along the shallow arch, r metres outside the opening."""
        t = k/4.5-1
        return w.pt(s+t*(width/2+r), z+h-rise*t*t+r*(1-.35*t*t), out+d)
    def filled(inset, d, tint):
        a, b = s-width/2+inset, s+width/2-inset
        m.quad(w.pt(a, z+inset, out+d), w.pt(b, z+inset, out+d),
               w.pt(b, z+h-rise-inset, out+d), w.pt(a, z+h-rise-inset, out+d), tint)
        if m.detail:
            c = w.pt(s, z+h-rise-inset, out+d)
            for k in range(9):
                m.tri(c, head(k+1, -inset, d), head(k, -inset, d), tint)
    filled(0, .05, WOOD)
    filled(.11, .08, pane)
    if not m.detail:
        w.panel(s, z+h-rise, width+.3, .34, trim, out+.045)
        return
    for k in range(9):
        m.quad(head(k, 0, .07), head(k+1, 0, .07), head(k+1, .27, .07), head(k, .27, .07),
               trim if k % 2 == 0 else body)
    w.panel(s, z+.1, .07, h-.2, WOOD, out+.105)
    w.panel(s, z+h*.5, width-.16, .085, WOOD, out+.11)
    if door:
        for u in (-1, 1):
            w.panel(s+u*width*.3, z, .1, h*.8, WOOD, out+.115)
        w.box(s, z+h*.76, width, .1, .12, WOOD, out+.1)
        w.box(s, z-.2, width+.3, .5, .2, "aaa294", out+.25)
    else:
        w.box(s, z-.12, width+.2, .2, .12, "cbbfa9", out+.08)


def corbels(w, a, b, z, trim, body, out=0):
    """Rows of projecting bricks below the coping."""
    n = round((b-a)/.62)
    if w.model.detail:
        for i in range(n):
            s = a+(b-a)*(i+.5)/n
            w.box(s, z, .27, .16, .13, trim, out+.05)
            w.box(s, z+.13, .27, .16, .1, body, out+.05)
            w.box(s, z+.23, .27, .16, .13, trim, out+.05)
    else:
        w.panel((a+b)/2, z+.1, b-a, .15, trim, out+.04)


def build(m):
    tan, brown = brick(TAN), brick(BROWN)
    post = metal("3a3f3f")
    dark = "332f2c"
    blind = "d9ceb6"

    # Low flat roofs behind the street wall, falling towards the garden.
    m.box(-12.35, 7.15, -2, 11.7, 22.3, 6.72, brown, top=WHITE_ROOF, bottom=False)
    m.box(-12.35, -9.45, -2, 11.7, 10.9, 7.1, brown, top=WHITE_ROOF, bottom=False)
    m.box(-12.35, -15.95, -2, 11.7, 2.1, 7.1, brown, top=WHITE_ROOF, bottom=False)
    m.box(-5.4, 14.65, -2, 2.2, 6.5, 6.3, brown, top=WHITE_ROOF, bottom=False)
    m.box(-5.1, 7.85, -2, 2.8, 7.1, 5.7, "cfc3aa", top=WHITE_ROOF, bottom=False)
    m.box(-1.55, 7.3, -2, 4.3, 6, 7.05, "cfc3aa", top=WHITE_ROOF, bottom=False)
    # Garden range: a sloping roof, closed as far as x = 0 and then an open veranda.
    extrude(m, [(-6.5, -2), (.2, -2), (.2, 3.72), (-6.5, 4.78)], -14.7, 4.3,
            "ddd2b6", {2: WHITE_ROOF}, along_y=True)
    a, b, z0, z1 = -13.3, 4.3, 3.72, 3.24
    m.quad((.2, a, z0), (3.7, a, z1), (3.7, b, z1), (.2, b, z0), WHITE_ROOF)
    m.quad((.2, b, z0-.13), (3.7, b, z1-.13), (3.7, a, z1-.13), (.2, a, z0-.13), "b99c70")
    m.box(3.72, (a+b)/2, z1-.27, .16, b-a, .3, GREEN)
    for y in (a, b):
        m.beam((.2, y, z0-.1), (3.7, y, z1-.1), .1, GREEN, 4)
    for j in range(6):
        m.box(3.45, a+.3+j*(b-a-.6)/5, .2, .2, .2, 2.85, "a8784b")
    g = m.wall((.2, a), (.2, b))
    g.panel(g.length/2, .3, g.length, 1.15, GREEN, .04)
    for j in range(5):
        g.panel(2.1+j*3.35, 1.55, 1.7, 1.25, warm("4a4033") if j in (1, 3) else dark, .06)
    for y in (-10.4, -4.5, 1.4):
        m.light(1.9, y, 1.35, 1.95, "ffc67c")
    # Plank screen in front of the roof plant.
    m.box(-4.5, .9, 4, .12, 8, 1.55, GREEN)

    # San Jacinto front. Walk south, with the street on the right.
    w = m.wall((FRONT, 18.3), (FRONT, -33.7))
    at = lambda y: 18.3-y
    # North wing in brown brick with orange dressings.
    w.box(at(7.2), 4.6, 22.2, .4, 1, brown, -.2)
    w.box(at(7.2), 5.6, 22.3, .5, .1, COPING, -.17)
    w.box(at(7.2), 5.45, 22.2, .1, .13, ORANGE, .03)
    corbels(w, .1, at(-3.75), 4.86, ORANGE, BROWN)
    for z in (1.55, 3.35):
        w.panel(at(7.2), z, 22.2, .15, ORANGE, .03)
    for j, y in enumerate((15.6, 11.3, 7, 2.7, -1.6)):
        for k in (-1, 1):
            occupied = (j, k) in ((1, 1), (3, -1), (4, 1))
            opening(w, at(y)+.76*k, 1.72, .92, 2.05, window(blind) if occupied else blind,
                    ORANGE, BROWN)
        if m.detail:
            shrub(m, FRONT-.85, y+.9, .62, .62, "54813f", 7)
            shrub(m, FRONT-.8, y-.8, .62, .5, "6a914b", 7)
    n = m.wall((-6.5, 18.3), (FRONT, 18.3))
    n.box(n.length/2, 4.6, n.length, .4, .25, COPING, -.2)
    for z in (1.55, 3.35):
        n.panel(n.length/2, z, n.length, .15, ORANGE, .03)

    # The tan bar, standing slightly forward with its own gable.
    w.box(at(BAR), -1, 10.2, .5, 6.6, tan, -.1)
    out = .15
    peak = [(-5.1, 5.6), (-2.35, 5.6), (0, 7.1), (2.35, 5.6), (5.1, 5.6)]
    a, b, c = (w.pt(at(BAR)+u, z, out) for u, z in peak[1:4])
    m.tri(a, b, c, tan)
    d, e, f = (w.pt(at(BAR)+u, z, -.3) for u, z in peak[1:4])
    m.tri(d, f, e, tan)
    for (u, p), (v, q) in zip(peak, peak[1:]):
        m.quad(w.pt(at(BAR)+u, p, .23), w.pt(at(BAR)+v, q, .23),
               w.pt(at(BAR)+v, q+.12, .23), w.pt(at(BAR)+u, p+.12, .23), COPING)
        m.quad(w.pt(at(BAR)+u, p+.12, .23), w.pt(at(BAR)+v, q+.12, .23),
               w.pt(at(BAR)+v, q+.12, -.36), w.pt(at(BAR)+u, p+.12, -.36), COPING)
        m.quad(w.pt(at(BAR)+v, q, -.36), w.pt(at(BAR)+u, p, -.36),
               w.pt(at(BAR)+u, p+.12, -.36), w.pt(at(BAR)+v, q+.12, -.36), COPING)
    corbels(w, at(BAR)-4.9, at(BAR)-1.75, 4.95, RED, TAN, out)
    corbels(w, at(BAR)+1.75, at(BAR)+4.9, 4.95, RED, TAN, out)
    # Red bricks step up either side of the gable to meet at the top.
    for u, z in ((1.45, 5.42), (.98, 5.78), (.52, 6.13)):
        for k in (-1, 1):
            w.box(at(BAR)+k*u, z, .34, .14, .2, RED, out+.04)
    w.box(at(BAR), 6.44, .42, .14, .2, RED, out+.04)
    for z in (1.62, 3.42):
        for k in (-1, 1):
            w.panel(at(BAR)+k*2.95, z, 4.2, .15, RED, out+.03)
    for j, u in enumerate((-3.85, -2.35, 2.35, 3.85)):
        opening(w, at(BAR)+u, 1.75, .92, 2.05, warm("463a30") if j != 2 else dark, RED, TAN, out)
    opening(w, at(BAR), .95, 1.85, 3.0, warm("4a3a2c"), RED, TAN, out, door=True)

    # Its short flat awning on four pipe columns.
    w.box(at(BAR), 4.3, 10.3, 3.25, .3, "4b2329", 1.77, top="85868a")
    for u in (-4.95, -1.75, 1.75, 4.95):
        m.column(*w.xy(at(BAR)+u, 3), .6, .06, 3.75, post, 6)
    for u in (-3.2, 0, 3.2):
        m.light(*w.pt(at(BAR)+u, 2.2, 1.6), 2.05, "ffcf82")

    # Gate between the bar and the hall.
    w.box(at(-15.5), 5.0, 3, .4, .42, brown, -.2)
    w.box(at(-15.5), 5.42, 3, .5, .1, COPING, -.17)
    corbels(w, at(-14.1), at(-16.9), 4.75, ORANGE, BROWN)
    opening(w, at(-15.4), .95, 1.25, 2.75, dark, ORANGE, BROWN)

    # Saengerrunde Hall: a dark, clipped gable over a brown brick front.
    hall = [(-33.7, -2), (-17, -2), (-17, 5.4), (-22.3, 7.25), (-30, 7.25), (-33.7, 4.95)]
    roof = shingle("807873")
    extrude(m, hall, FRONT, -9.8, brown, {2: roof, 3: WHITE_ROOF, 4: roof}, "383d42")
    w.box(at(-25.35), -1, 16.7, .3, 5.85, brown, .0)
    gold = "b8923f"
    path = [(-16.95, 5.36), (-22.3, 7.2), (-30, 7.2), (-33.75, 4.9)]
    for (y, z), (v, q) in zip(path, path[1:]):
        m.beam((FRONT-.1, y, z), (FRONT-.1, v, q), .21, gold, 4)
        if m.detail:
            for i in range(1, 12):
                yy, zz = along((y, z), (v, q), i/12)
                m.box(FRONT-.22, yy, zz-.36, .16, .2, .13, gold)
    w.box(at(-25.35), 4.75, 16.7, .3, .14, ORANGE, .08)
    for z in (1.75, 3.5):
        w.panel(at(-25.35), z, 16.7, .15, ORANGE, .18)
    for j, y in enumerate((-20, -25.35, -30.7)):
        for k in (-1, 1):
            opening(w, at(y)+.95*k, 1.9, .95, 2.05,
                    window("c9d0cf") if (j, k) in ((0, 1), (2, -1)) else "b9c4c6",
                    ORANGE, BROWN, .15)
    for y in (-18, -21.4, -24.7, -28.1, -31.6):
        m.tree(FRONT-2.2, y, .95, 3.9+.3*(round(-y) % 3), "crape myrtle")
    m.column(FRONT+.7, -26.1, 7.2, .07, 6, metal("c9cdcd"), 6, .035)
    # Long gabled hall, then the two flat halls behind it.
    extrude(m, [(-33.7, -2), (-17.8, -2), (-17.8, 3.35), (-26.1, 6.85), (-33.7, 3.4)],
            -9.8, 8.2, brown, {2: roof, 3: roof})
    m.box(13.2, -25.9, -2, 10, 15.6, 7.36, "c9bda6", top="cbbd9b", bottom=False)
    m.box(26.3, -26, -2.5, 16.2, 15.6, 11.9, "cfc6b6", top=WHITE_ROOF, bottom=False)
    m.edge([(18.3, -33.7), (34.3, -33.7), (34.3, -18.3), (18.3, -18.3)], 9.42, .13, COPING, 4)

    # The survey mass next door is opened by the cut. Close it as a parking deck.
    for a, b in (((-16.35, -33.97), (34.72, -33.97)), ((34.72, -33.97), (34.72, 19.7))):
        d = m.wall(b, a)
        d.box(d.length/2, -2.5, d.length, .12, DECK+2.5, "a98e80", .06)
        for j in range(4):
            d.panel(d.length/2, 1.6+j*3.75, d.length-1, 1.5, "57504d", .16)
        if m.detail:
            for j in range(1, round(d.length/8.5)):
                d.box(j*d.length/round(d.length/8.5), -2, .6, .16, DECK+1.9, "a98e80", .16)

    # Bowling alley along the east side of the garden, with a low cross gable.
    pale = standing_seam("cdcfca")
    extrude(m, [(20.2, -2.5), (34.2, -2.5), (34.2, 2.55), (29.4, 4.75), (20.2, 2.6)],
            -18.2, 12.6, "c8b79c", {2: pale, 3: pale}, along_y=True)
    extrude(m, [(12.6, -2.5), (18.3, -2.5), (18.3, 2.65), (15.7, 3.38), (12.6, 2.6)],
            21, 33.6, "c8b79c", {2: pale, 3: pale})

    # The open-air garden stretches from the veranda to the bowling alley.
    m.box(11.35, -2.35, -1.77, 17.6, 30.6, 2.28, "b09873", top=setts("bba68a"), bottom=False)
    # Two detached shelters beside 17th Street.
    for x, y, wid, depth, h in [(-1.9, 14.07, 4.61, 2.39, 3.3), (9.06, 16.12, 7.3, 4.31, 2.75)]:
        m.box(x, y, -1.64, wid, depth, 2.74, "885433")
        for s in (-1, 1):
            for q in (-1, 1):
                m.column(x+s*wid*.46, y+q*depth*.46, 1, .093, h-1.05, post, 6)
        m.box(x, y, h-.2, wid+.29, depth+.31, .2, GREEN)
        hip(m, x, y, h, wid+.45, depth+.45, .6, standing_seam("9a9c97"))
    for x, y, h in ((13.2, 9.6, 11.2), (17.2, 3.6, 10.6), (12.7, -3.6, 9.8), (16.4, -11.5, 8.8)):
        m.tree(x, y, .51, h, "oak")
    shades = {(0, 1): "a8c46a", (0, 3): "cf4f55", (0, 4): "eee6d2", (1, 4): "b9cf83", (1, 1): "d9a35d"}
    for j in range(4):
        x = 6.1+j*3.65
        for k in range(6):
            y = -14.5+4.4*k
            if any(abs(x-u) < 1.6 and abs(y-v) < 1.9 for u, v in
                   ((13.2, 9.6), (17.2, 3.6), (12.7, -3.6), (16.4, -11.5))):
                continue
            m.box(x, y, 1.23, 1.03, 2.6, .12, "8f6644")
            if (j, k) in shades:
                m.column(x, y, 1.35, .05, 1.6, "8d8375", 5, cap=False)
                m.column(x, y, 2.75, 1.7, .62, shades[j, k], 8, .06)
            if m.detail:
                for s in (-1, 1):
                    m.box(x+.96*s, y, .91, .42, 2.6, .1, "9d7450")
                    m.box(x, y+s*.9, .49, 2.1, .14, .76, "3f4442")
    for y in (-13.1, -7.6, -2, 3.56, 9.66):
        m.column(19.6, y, .23, .083, 4.6, post, 6)
        festoon(m, (3.8 if y < 4.3 else .6, y, 3.4 if y < 4.3 else 4.5), (19.6, y, 4.77), .5, 15)
        m.light(10.5, y, 3.2, 7.23, "ffbd69")
    # Roof plant where the 2017 survey found raised boxes.
    mechanical(m, -9.4, 3.5, 4.7, 2.7, 2.4, 1.55, "a9aca6")
    mechanical(m, -8.8, -1.9, 4.7, 3, 2.5, 1.95, "b4b6b0")
    if m.detail:
        m.box(-8.4, -8.8, 5.08, .75, 7.6, .62, "b9bbb6")
        for y in (-7.9, -11.6):
            m.box(-10.8, y, 5.08, 4, .55, .55, "b9bbb6")
        mechanical(m, 27.5, -24.2, 9.4, 3.2, 2.2, 1.2, "b4b6b0")
