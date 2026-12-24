"""301–305 West Sixth · Austin, Texas. Low bar row at the Lavaca corner."""
from art import brick, glass, metal, pavers, standing_seam, warm

PLACE = {'name': '301–305 West Sixth',
 'at': [-97.7455428, 30.2685515],
 'angle': -18.6,
 'group': 'building',
 'order': 131,
 'view': [0.5, -1, 3, 19.95, 38, -116],
 'detail': 60,
 'replace': [[0, 0, 9, 9]],
 'anchor': [1, 6, 10.6]}

BASE = -2.6
DARK = glass("2f3a40")
ROOM = warm("6b5641")


def grade(y):
    """Lavaca falls toward the alley. Openings follow the pavement."""
    return .3+(y-16)*.035


def parapet(m, ring, z, h, tint, t=.26, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.box(w.length/2, z, w.length, t, h, tint, -t/2)


def shopfront(m, w, s, z, width, top, frame, *, lit=(), n=3, sill=.3):
    """Dark framed glazing. Only the listed panes have a lit room behind."""
    step = width/n
    for i in range(n):
        x = s-width/2+step*(i+.5)
        w.panel(x, z+sill, step, top-z-sill, ROOM if i in lit else DARK, .05)
    if m.detail:
        for i in range(n+1):
            w.box(s-width/2+step*i, z+sill, .1, .12, top-z-sill, frame, .1)
        w.box(s, top-.72, width, .1, .09, frame, .1)
    w.box(s, top, width+.2, .16, .14, frame, .08)
    w.box(s, z+sill-.12, width+.2, .2, .12, frame, .1)


def sash(m, w, s, z, width, h, trim, lit=False):
    w.panel(s, z, width, h, ROOM if lit else DARK, .05)
    if m.detail:
        w.box(s, z-.13, width+.24, .22, .13, trim, .1)
        w.box(s, z+h, width+.24, .14, .16, trim, .06)
        w.panel(s, z+h*.52, width, .08, trim, .09)
        w.panel(s, z, .07, h, trim, .1)


def awning(m, w, s, z, width, deep, tint, drop=.75):
    """Sloping canvas with closed ends and a short front valance."""
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, z-drop, deep), w.pt(b, z-drop, deep), w.pt(b, z, .06), w.pt(a, z, .06), tint)
    m.quad(w.pt(a, z-drop-.02, .06), w.pt(b, z-drop-.02, .06),
           w.pt(b, z-drop-.02, deep), w.pt(a, z-drop-.02, deep), tint)
    m.quad(w.pt(a, z-drop-.27, deep), w.pt(b, z-drop-.27, deep),
           w.pt(b, z-drop, deep), w.pt(a, z-drop, deep), tint)
    for x, flip in ((a, 1), (b, 0)):
        p = [w.pt(x, z-drop, .06), w.pt(x, z-drop, deep), w.pt(x, z, .06)]
        m.tri(*(p if not flip else p[::-1]), tint)
        m.tri(*(p[::-1] if not flip else p), tint)


def railing(m, a, b, z, tint, h=1.05):
    m.beam((*a, z+h), (*b, z+h), .045, tint, 4)
    if m.detail:
        m.beam((*a, z+.12), (*b, z+.12), .03, tint, 4)
        w = m.wall(a, b)
        n = round(w.length/.42)
        for i in range(n+1):
            w.panel(w.length*i/n, z+.12, .045, h-.12, tint, 0)
            w2 = m.wall(b, a)
            w2.panel(w.length*i/n, z+.12, .045, h-.12, tint, 0)


def unit(m, x, y, z, w, d, h, tint="b9bdb9"):
    """Packaged rooftop cooling with a recessed fan."""
    m.box(x, y, z, w, d, h, metal(tint), bottom=False)
    if m.detail:
        m.column(x, y, z+h, min(w, d)*.34, .1, "505a5e", 10)
        m.box(x, y, z+h*.3, w+.05, d+.05, .07, "878f8f", top=False, bottom=False)


def build(m):
    tan = "bca78b"
    cream = "e2d8c2"
    buff = brick("b39a7d")
    brown = "5b4438"
    pier = brick("8d7155")
    canvas = "4b3329"
    bronze = metal("453d36")
    white = metal("e9e8df")
    roofing = "8d8e89"

    # One-storey corner bar with a clipped entrance corner.
    corner = [(4, -5.2), (12, -5.2), (12, 15.4), (10.4, 17.1), (4, 17.1)]
    m.prism(corner, BASE, 5.45, tan, cap="d8d3c4")
    parapet(m, corner, 5.45, .42, cream, skip=(4,))
    east, clip, north = m.walls(corner)[1:4]
    for j in range(5):
        s = 2.2+j*4.05
        z = grade(-5.2+s)
        shopfront(m, east, s, z, 3.1, z+3.25, bronze, lit=(1,) if j in (1, 3) else (), sill=.55)
        if m.detail:
            east.box(s-2.02, BASE, .5, .22, 5.45-BASE, tan, .09)
    shopfront(m, clip, clip.length/2, .3, 1.75, 3.35, bronze, lit=(0,), n=2, sill=.08)
    shopfront(m, north, 3.2, .36, 5, 3.5, bronze, lit=(2,), n=4, sill=.45)
    for w in (east, clip, north):
        w.box(w.length/2, 4.1, w.length+.1, .22, .24, cream, .09)
    awning(m, clip, clip.length/2, 4.05, 2.25, .95, canvas)

    # Taller, narrow bay between the bar rooms.
    tower = [(-2, -2), (4, -2), (4, 17.2), (-2, 17.2)]
    m.prism(tower, BASE, 8.4, tan, cap=roofing)
    parapet(m, tower, 8.4, .28, cream)
    south, side, front, west = m.walls(tower)
    shopfront(m, front, 3, .38, 4.6, 3.5, bronze, lit=(0,), sill=.12)
    for j in range(3):
        sash(m, front, 1.2+j*1.8, 5.15, 1.15, 1.9, cream, j == 1)
    front.box(3, 4.15, 6.1, .24, .26, cream, .1)
    for j in range(4):
        sash(m, side, 3.4+j*4.1, 6.25, 1.3, 1.45, cream, j == 2)
    # Roof plant clusters over the rear, with service runs toward Sixth.
    unit(m, .1, 3.6, 8.4, 2.2, 2.6, 2.05)
    unit(m, 2.75, 4.7, 8.4, 1.6, 2.1, 1.95, "a9afac")
    unit(m, 2.9, 1.7, 8.4, 1.4, 1.5, 1.1)
    unit(m, .5, 14.9, 8.4, 2.2, 1.4, 1.25, "d8d8cf")
    unit(m, .8, 11.5, 8.4, 1.6, 1.3, .9, "a9afac")
    if m.detail:
        for x in (-1.2, 1.9, 3.3):
            m.beam((x, 6.2, 8.62), (x, 14, 8.62), .07, "a5a8a2", 4)
        for y in (7.4, 9.2, 13.1):
            m.beam((-1.5, y, 8.6), (3.5, y, 8.6), .055, "8a8e8a", 4)
    # Low link behind it.
    m.box(1, -3.6, BASE, 6, 3.2, 4.8-BASE, tan, top="77756f")

    # Two storeys on Lavaca, stepping down to the alley.
    rear = [(-2, -22), (12, -22), (12, -5.2), (-2, -5.2)]
    m.prism(rear, BASE, 6.45, buff, cap="6e6e69")
    parapet(m, rear, 6.45, .3, cream, skip=(1,))
    alley, lavaca, _, court = m.walls(rear)
    lavaca.box(8.4, 6.45, 16.8, .45, .66, cream, -.225)
    for j in range(5):
        s = 1.75+j*3.33
        z = grade(-22+s)
        if j == 3:
            shopfront(m, lavaca, s, z, 1.9, z+2.75, bronze, lit=(0,), n=2, sill=.08)
        else:
            shopfront(m, lavaca, s, z, 2.35, z+2.75, bronze, lit=(1,) if j == 1 else (), n=2, sill=.6)
        sash(m, lavaca, s, 3.65, 1.65, 1.75, cream, j in (0, 3))
        if j < 4:
            sash(m, alley, 1.7+j*3.5, 3.65, 1.25, 1.5, cream, j == 2)
    lavaca.box(8.4, 2.92, 16.8, .18, .24, cream, .08)
    alley.panel(3.1, -.95, 2.5, 2.7, metal("696d6a"), .05)
    for x, y, w, d, h in ((3.3, -13.6, 2.7, 2.1, 1.25), (7.8, -13.9, 2, 2.4, 1.7),
                          (.2, -7.6, 1.4, 1.4, .8), (5.2, -9.7, 1.1, 1.1, .8)):
        unit(m, x, y, 6.45, w, d, h)

    # 305: lounge below a full-width roof terrace.
    lounge = [(-13, -11.7), (-2, -11.7), (-2, 16.2), (-13, 16.2)]
    m.prism(lounge, BASE, 4.8, brown, cap=pavers("9a7a60"))
    _, _, street, patio = m.walls(lounge)
    street.box(5.5, 4.8, 11, .26, .42, brown, -.13)
    shopfront(m, street, 2.75, .36, 4.8, 3.1, bronze, lit=(1,), n=4, sill=.1)
    street.panel(6.15, .44, 1.65, 2.6, "272322", .07)
    if m.detail:
        street.panel(6.15, .44, .06, 2.6, "97805a", .1)
        for k in (-.16, .16):
            street.box(6.15+k, 1.3, .06, .1, .5, metal("c6a769"), .12)
    # Slim brick pier rising through the canopy, and planted display niche.
    street.box(7.35, BASE, .62, 1.05, 5.75-BASE, pier, .5)
    street.panel(9.25, 1.2, 2.55, 1.9, "36513c", .06)
    street.box(9.25, BASE, 2.9, .75, 1.15-BASE, pier, .36)
    street.box(10.8, BASE, .4, 1, 3.3-BASE, pier, .48)
    for k in range(4 if m.detail else 2):
        q = (k+.5)/(4 if m.detail else 2)
        x, y = street.xy(8.1+2.3*q, .34)
        m.column(x, y, 1.15, .3, .75, "5b8b47", 7, .1)
    awning(m, street, 3.5, 4.0, 7, 1.2, canvas)
    awning(m, street, 9.35, 4.0, 3.3, 1.2, canvas)

    # Patio doors: a dark run with two occupied rooms.
    shopfront(m, patio, 6.4, .25, 9.2, 3.05, white, lit=(2, 5), n=7, sill=.15)
    m.box(-14.35, 6, BASE, 2.7, 9, 3.6-BASE, brown, top="7d766e")
    bar = m.wall((-15.7, 10.5), (-15.7, 1.5))
    shopfront(m, bar, 4.5, .25, 6.6, 2.75, white, lit=(1,), n=5, sill=.9)

    # White terrace frame, planters and shade beside the tall bay.
    railing(m, (-12.8, 15.9), (-12.8, -11.5), 4.8, white)
    railing(m, (-12.8, -11.5), (-2.2, -11.5), 4.8, white)
    railing(m, (-2.2, 15.9), (-12.8, 15.9), 5.0, white)
    ys = (-4.6, 2.2, 9, 15.6)
    for y in ys:
        m.box(-12.6, y, 4.8, .15, .15, 3.15, white, bottom=False)
        m.box(-5, y, 4.8, .15, .15, 3.15, white, bottom=False)
        m.box(-8.8, y, 7.95, 7.75, .15, .16, white)
    m.box(-12.6, 5.5, 7.95, .15, 20.35, .16, white)
    m.box(-5, 5.5, 7.95, .15, 20.35, .16, white)
    m.box(-3.55, 4.1, 7.95, 2.75, 17.6, .16, "756b61")
    for x in (-10.8, -7.6, -4.4):
        m.box(x, 15.2, 4.8, 2, .6, .55, "37322e", bottom=False)
        m.box(x, 15.2, 5.35, 1.8, .45, .45, "64874c", bottom=False)
    if m.detail:
        # Strings of small bulbs follow the open frame.
        for x in (-12.6, -5):
            for j in range(9):
                m.light(x, -4+j*2.42, 7.86, .8, "ffc67d", True)
        for j in range(6):
            x, y = -10.7+3.1*(j % 2), -8+j*3.9
            m.column(x, y, 4.8, .06, .72, "37393a", 5)
            m.column(x, y, 5.5, .48, .06, "4c4b49", 9)
            for k in (-.75, .75):
                m.box(x+k, y, 4.8, .42, .42, .46, "37393a", bottom=False)

    # Raised courtyard, ivy wall with a gate, stair and rear stage.
    paving = pavers("a58f79")
    m.box(-15.45, 8, BASE, 4.9, 16, .6-BASE, "8b7864", top=paving)
    m.box(-15.45, -10.75, BASE, 4.9, 21.5, .25-BASE, "8b7864", top=paving)
    m.box(-7.5, -16.85, BASE, 11, 10.3, .25-BASE, "8b7864", top=paving)
    gate = m.wall((-13, 16), (-17.9, 16))
    for s, width in ((.95, 1.9), (4.2, 1.4)):
        gate.box(s, .25, width, .35, 3.1, brick("80694f"), -.17)
        gate.panel(s, .55, width*.82, 2.65, "566f43", .05)
    gate.box(2.7, 2.6, 1.6, .35, .75, brick("80694f"), -.17)
    steps = 14 if m.detail else 5
    for i in range(steps):
        h = 4.55*(i+1)/steps
        m.box(-13.65, -11.2+7.6*(i+.5)/steps, .25+h-.16, 1.1, 7.6/steps+.03, .16, white)
    for x in (-14.2, -13.12):
        m.beam((x, -11.2, .3), (x, -3.6, 4.7), .08, white, 4)
        m.beam((x, -11.2, 1.3), (x, -3.6, 5.75), .045, white, 4)
    m.box(-3.55, -18, .25, 2.9, 7.8, .7, "4b4b48")
    m.box(-2.2, -18, .95, .25, 7.8, 1.9, "4f5555")
    for y in (-21.7, -14.3):
        m.box(-4.85, y, .25, .16, .16, 2.6, bronze)
    m.box(-3.55, -18, 2.85, 3.1, 8.1, .16, standing_seam("a9aca5"))
