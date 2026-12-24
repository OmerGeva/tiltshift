"""Elisabet Ney Museum · Austin, Texas."""
from math import cos, sin, pi, tau
from art import ashlar, glass, leaf, metal, rectangle, standing_seam, warm
from details import doric, shrub

PLACE = {'name': 'Elisabet Ney Museum',
 'at': [-97.72627808, 30.30665579],
 'angle': -30.47,
 'group': 'attraction',
 'order': 59,
 'view': [0.4, -1, 5, 20.62, 57, 22],
 'detail': 67,
 'replace': [[0.64, 1.39, 3, 3]],
 'clear': [[0.3, 0.07, 25.87, 18.58], [-6, -12, 3.22, 3.21], [-1, -18, 11, 14],
           [15, -3, 5, 8]],
 'anchor': [4.3, -4.9, 14.4]}

STONE = ashlar("dcc9a2")
TRIM = "e6d8b8"
CAP = "c6b896"         # weathered copings
CREAM = "f3ead6"       # painted timber
BROWN = "593a33"
STUCCO = "d9a988"
ROOF = "d6d4ca"
DARK = glass("38464a")
LIT = warm("414d4e")


def masonry_block(m, x0, y0, x1, y1, roof, top, vents=()):
    """Rubble walls, a flat roof behind the parapet and two stone courses.
    Each entry of vents is (wall index, position along that wall)."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    t = .4
    ring = rectangle(x, y, w, d)
    m.sides(ring, -1.2, ring, top-.1, STONE)
    inner = rectangle(x, y, w-2*t, d-2*t)
    m.cap(inner, roof, ROOF)
    m.sides(inner[::-1], roof, inner[::-1], top-.1, STONE)
    for s in (-1, 1):
        m.box(x, y+s*(d/2-t/2+.05), top-.2, w+.2, t+.1, .2, CAP)
        m.box(x+s*(w/2-t/2+.05), y, top-.2, t+.1, d-2*t, .2, CAP)
    walls = m.walls(ring)
    for f in walls:
        f.box(f.length/2, top-.83, f.length+.16, .16, .15, CAP)
    if m.detail:
        for k, s in vents:
            walls[k].panel(s, top-.6, .32, .26, BROWN)
    return walls


def pier(m, x, y, z, top, w=.82):
    m.box(x, y, z, w, w, top-z-.2, STONE, bottom=False)
    m.box(x, y, top-.2, w+.16, w+.16, .2, CAP)


def opening(f, s, z, w, h, pane=DARK, cols=2, rows=2, lintel=True):
    """Dark timber sash in a plain stone surround."""
    if lintel:
        f.box(s, z+h, w+.62, .2, .3, CAP)
        f.box(s, z-.13, w+.4, .2, .13, TRIM)
    if not f.model.detail:
        f.panel(s, z, w, h, pane, .06)
        return
    f.panel(s, z, w+.3, h, TRIM, .035)
    f.panel(s, z, w, h, BROWN, .06)
    f.panel(s, z+.07, w-.14, h-.14, pane, .085)
    for i in range(1, cols):
        f.panel(s-w/2+w*i/cols, z+.07, .05, h-.14, BROWN, .11)
    for i in range(1, rows):
        f.panel(s, z+h*i/rows-.025, w-.14, .05, BROWN, .115)


def door(f, s, z, w, h, transom=DARK):
    """Paneled double doors below a glazed transom."""
    f.panel(s, z, w, h, BROWN, .05)
    f.panel(s, z+h*.79, w-.2, h*.17, transom, .08)
    f.box(s, z+h, w+.6, .2, .28, CAP)
    if f.model.detail:
        for i in (-1, 1):
            for a, b in ((.05, .3), (.41, .33)):
                f.panel(s+i*w*.235, z+a*h, w*.34, b*h, "704b41", .08)


def portico(m):
    """Timber temple front. Four columns carry a frieze and red metal gable."""
    x, front, back = -1.2, -9.1, -5.85
    y, d = (front+back)/2, back-front
    m.box(x, y-.1, -.7, 4.3, d+.4, 1.45, TRIM)
    m.box(x, front-.6, -.7, 2.9, .8, 1.27, TRIM)
    for u in (-1.72, 1.72):
        for v in (front+.33, back-.33):
            doric(m, x+u, v, .75, 3.25, .23, CREAM, CREAM)
    m.box(x, y, 4, 4.0, d, .45, CREAM)
    m.box(x, y, 4.45, 3.86, d-.1, .47, BROWN, top=False, bottom=False)
    for f, n in ((m.wall((x-1.93, front+.05), (x+1.93, front+.05)), 6),
                 (m.wall((x+1.93, front+.05), (x+1.93, back)), 5),
                 (m.wall((x-1.93, back), (x-1.93, front+.05)), 5)):
        for i in range(n):
            f.box(.13+(f.length-.26)*i/(n-1), 4.45, .26, .14, .47, CREAM)
    m.box(x, y-.05, 4.92, 4.36, d+.1, .17, CREAM)
    # Tympanum and the shallow roof have separate planes.
    m.tri((x-2.05, front-.04, 5.09), (x+2.05, front-.04, 5.09), (x, front-.04, 5.7), BROWN)
    red = metal("a8433c")
    yf, yb = front-.24, back
    for s in (-1, 1):
        a, b = (x+s*2.32, 5.13), (x, 5.84)
        m.quad((a[0], yf, a[1]), (a[0], yb, a[1]), (b[0], yb, b[1]), (b[0], yf, b[1]), red)
        m.quad((a[0], yf, a[1]-.15), (b[0], yf, b[1]-.17), (b[0], yf, b[1]), (a[0], yf, a[1]), CREAM)
        m.quad((a[0], yf, a[1]-.15), (a[0], yb, a[1]-.15), (a[0], yb, a[1]), (a[0], yf, a[1]), CREAM)
        if m.detail:
            for i in range(1, 7):
                v = yf+(yb-yf)*i/7
                m.beam((a[0], v, a[1]+.02), (b[0], v, b[1]+.02), .022, "8c3731", 3)
    m.light(x, y, 3.6, 5.2, "ffcf8b", True)


def balustrade(m, a, b):
    """A timber panel with a five-pointed star between stone posts."""
    f = m.wall(a, b)
    c = f.length/2
    for z in (4.62, 5.18):
        f.box(c, z, f.length, .09, .09, BROWN)
    if m.detail:
        star = [f.pt(c+.29*sin(tau*2*i/5), 4.93+.27*cos(tau*2*i/5)) for i in range(5)]
        m.rail(star, .034, BROWN, 3, True)
        for s in (-.36, .36):
            f.box(c+s, 4.71, .05, .06, .47, BROWN)


def balcony(m):
    """Raised porch in the angle between the tower and the later studio."""
    x0, x1, y0, y1 = 6.5, 9.75, -6.75, -3.4
    m.box((x0+x1)/2, (y0+y1)/2, 3.78, x1-x0, y1-y0, .72, STONE, top="b8a98d", bottom=False)
    m.quad((x0, y0, 3.78), (x0, y1, 3.78), (x1, y1, 3.78), (x1, y0, 3.78), BROWN)
    m.box(9.28, -6.28, -.9, .84, .84, 4.2, STONE)
    m.box(9.28, -6.28, 3.3, 1.08, 1.08, .48, CAP)
    m.box(9.28, -3.55, -.9, .8, .45, 4.68, STONE)
    posts = [(6.8, -6.52), (8.1, -6.52), (9.5, -6.52), (9.5, -5.05), (9.5, -3.65)]
    for x, y in posts:
        pier(m, x, y, 4.5, 5.45, .4)
    for a, b in zip(posts, posts[1:]):
        k = .2
        if a[1] == b[1]:
            balustrade(m, (a[0]+k, a[1]), (b[0]-k, b[1]))
        else:
            balustrade(m, (a[0], a[1]+k), (b[0], b[1]-k))
    # Metal canopy on two curved brackets.
    a, b = [(6.65, -5.15, 7), (8.75, -5.15, 7)], [(8.75, -3.4, 7.72), (6.65, -3.4, 7.72)]
    m.quad(*a, *b, standing_seam("8b7568"))
    m.quad(*[(x, y, z-.09) for x, y, z in (a+b)[::-1]], BROWN)
    m.beam(a[0], a[1], .06, BROWN, 4)
    if m.detail:
        for x in (6.8, 8.6):
            m.rail([(x, -3.4, 6.2), (x, -3.75, 6.75), (x, -4.7, 7.06)], .035, BROWN, 4)
    m.light(8, -5.1, 3.6, 3.2, "ffcf8b")


def texas_flag(m, x, y):
    top = 13.65
    m.column(x, y, 10.45, .055, top-10.45, "f4f1e6", 6, .035)
    n = 6 if m.detail else 2
    def at(u, v):
        return (x-.04-1.35*u, y+.1*sin(u*5), top-.1-.12*u-.82*v)
    for i in range(n):
        a, b = i/n, (i+1)/n
        if a < .33:
            strips = [(0, 1, "34508b")]
        else:
            strips = [(0, .5, "fbf7ec"), (.5, 1, "c8473f")]
        for v0, v1, tint in strips:
            m.quad(at(a, v0), at(a, v1), at(b, v1), at(b, v0), tint)
            m.quad(at(b, v0), at(b, v1), at(a, v1), at(a, v0), tint)


def rooftop(m):
    """Long ducts and packaged units, placed from the roof returns."""
    grey, pale = "b9beba", "e2e3dc"
    for x, y, z, w, d, top, tint in [
            (-2.15, .4, 5.87, .75, 5.7, 6.95, grey), (-.5, 1.25, 5.87, 1.3, .8, 6.9, grey),
            (0, .2, 5.87, 1.5, 1.05, 7.55, pale), (.75, -.8, 5.87, 1.95, .75, 7.18, grey),
            (4.95, 1.75, 8.2, .75, 4.2, 9.07, grey), (5.7, -.45, 8.2, 1.9, .65, 9.1, grey),
            (7.3, 0, 8.2, 1.1, 2.1, 9.65, pale), (8.75, -.15, 8.2, 1.35, 1.75, 9.5, pale)]:
        m.box(x, y, z, w, d, top-z, tint, bottom=False)
        if m.detail and tint == pale:
            m.box(x, y, top, w*.62, w*.62, .05, "7d8583", bottom=False)
            m.wall((x-w/2, y-d/2), (x+w/2, y-d/2)).panel(w/2, z+.25, w*.7, .7, "8d9693")


def build(m):
    # South, east, north and west faces follow the order of rectangle().
    west = masonry_block(m, -11.1, -1.35, -5.7, 3.55, 4.87, 5.27)
    hall = masonry_block(m, -5.9, -5.85, 2.15, 5.4, 5.87, 6.25)
    wing = masonry_block(m, 1.75, -3.4, 11.2, 5.2, 8.2, 8.55,
                         [(0, 7), (1, 1.7), (1, 5.05), (1, 7.7)])
    tower = masonry_block(m, 2.05, -7, 6.55, -2.75, 10.45, 11,
                          [(k, s) for k in (0, 1, 3) for s in (1.2, 3.2)])

    # Low reception wing. Stone pilasters divide stucco panels.
    f = west[0]
    for s, w in ((.42, .5), (1.6, 1.2), (4.45, 1.2)):
        f.panel(s, 2.1, w, 1.95, STUCCO)
    opening(f, 3.05, 2.1, 1.15, 1.95, LIT, 2, 2, False)
    for s in (.18, .82, 2.32, 3.78, 5.05):
        f.box(s, 2.1, .3, .24, 1.95, TRIM)
    f = west[3]
    for s in (.95, 3.95):
        f.panel(s, 2.1, 1.25, 1.95, STUCCO)
    opening(f, 2.45, 2.1, 1.2, 1.95, DARK, 2, 2, False)
    for s in (.17, 1.68, 3.22, 4.73):
        f.box(s, 2.1, .3, .24, 1.95, TRIM)
    for f in (west[0], west[3]):
        f.box(f.length/2, 1.95, f.length+.2, .3, .15, CAP)
        f.box(f.length/2, 4.05, f.length+.2, .3, .22, TRIM)
    for x in (-10.8, -9.3, -7.8, -6.4):
        m.box(x, -1.17, 5.27, .55, .4, .2, CAP, bottom=False)

    # Front of the 1892 studio, with a blind niche on each side of the door.
    f = hall[0]
    door(f, 4.6, .75, 1.75, 2.95, LIT)
    for s in (1.42, 7.28):
        f.arch(s, 1.65, .98, 2.2, TRIM, .04, 8 if m.detail else 4)
        f.arch(s, 1.7, .74, 2, "bd9e7d", .07, 8 if m.detail else 4)
        f.box(s, 1.53, 1.1, .2, .13, TRIM)

    # Single tall studio opening toward the creek.
    f = hall[2]
    s, z, w, h = 4.7, .35, 3.4, 4.75
    f.panel(s, z, w+.2, h+.1, BROWN, .04)
    for i in range(3):
        for j in range(4):
            pane = LIT if (i, j) in ((0, 1), (1, 1), (1, 2)) else DARK
            f.panel(s+(i-1)*w/3, z+.08+j*h/4, w/3-.1, h/4-.1, pane, .075)
    f.box(s, z+h+.1, w+.6, .2, .25, CAP)

    # Tower openings, one group on each level.
    f = tower[0]
    door(f, 2.3, .5, 1.05, 2.55, DARK)
    opening(f, 2.3, 5, 1.0, 1.1, LIT)
    for i in range(3):
        opening(f, 1.45+i*.8, 8.2, .46, 1.18, LIT if i == 1 else DARK, 1, 3, False)
    f = tower[3]
    for i in range(3):
        opening(f, 1.35+i*.8, 8.2, .46, 1.18, DARK, 1, 3, False)
    f = tower[1]
    door(f, 2.2, 4.5, .95, 2.05, DARK)
    for s in (1.7, 2.6):
        opening(f, s, 8.2, .48, 1.18, LIT if s > 2 else DARK, 1, 3, False)
    n = 14 if m.detail else 7
    for r, out, tint in ((.52, .04, TRIM), (.38, .07, DARK)):
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            m.tri(f.pt(1.9, 2.1, out), f.pt(1.9+r*cos(a), 2.1+r*sin(a), out),
                  f.pt(1.9+r*cos(b), 2.1+r*sin(b), out), tint)
    for f, c, w in ((tower[0], 2.25, 2.85), (tower[3], 2.15, 2.85), (tower[1], 2.15, 2.1)):
        f.box(c, 9.38, w, .24, .32, CAP)
        f.box(c, 8.03, w-.2, .22, .17, TRIM)
    for x in (2.46, 6.14):
        for y in (-6.59, -3.16):
            pier(m, x, y, 10.45, 11.8)
    for i in (-1, 0, 1):
        for y in (-6.78, -2.97):
            m.box(4.3+i*.88, y, 11, .4, .4, .2, CAP, bottom=False)
        for x in (2.27, 6.33):
            m.box(x, -4.875+i*.78, 11, .4, .36, .2, CAP, bottom=False)

    # Two-storey 1902 studio. The street wall is blank below its upper windows.
    f = wing[0]
    door(f, 5.6, .3, 1.15, 2.7, LIT)
    door(f, 5.75, 4.5, 1.3, 2.4, DARK)
    opening(f, 7.35, 5.05, .55, 1.65, DARK, 1, 4)
    opening(wing[1], 3.2, 5, .9, 1.95, LIT, 2, 4)
    opening(wing[1], 6.5, 5, .9, 1.95, DARK, 2, 4)
    f = wing[2]
    opening(f, 1.5, 4.7, 1, 2.05, DARK, 3, 4)
    opening(f, 4.75, 5.8, 1.1, 1.05, LIT, 4, 2)
    opening(f, 8.35, 5.8, .95, 1.1, DARK, 2, 2)
    # A broad workshop window below a filled segmental arch.
    s, w, spring, rise = 4.75, 3.5, 4.05, .85
    k = 10 if m.detail else 6
    def arc(i, grow=0):
        u = -1+2*i/k
        return s+u*(w/2+grow), spring+(rise+grow)*(1-u*u)
    for i in range(k):
        (a, b), (c, d) = arc(i), arc(i+1)
        m.quad(f.pt(a, spring, .05), f.pt(c, spring, .05), f.pt(c, d, .05), f.pt(a, b, .05), "cdb48a")
        (p, q), (r, t) = arc(i, .22), arc(i+1, .22)
        m.quad(f.pt(a, b, .08), f.pt(c, d, .08), f.pt(r, t, .08), f.pt(p, q, .08), CAP)
    f.box(s, spring-.18, w+.5, .2, .2, CAP)
    f.panel(s, 1, w, spring-1.18, BROWN, .05)
    for i in range(5):
        for j in range(3):
            pane = LIT if i in (1, 2) and j < 2 else DARK
            f.panel(s-w/2+.08+(w-.16)*(i+.5)/5, 1.08+j*.92, (w-.16)/5-.08, .84, pane, .085)
    f.box(s, .87, w+.3, .2, .13, TRIM)
    opening(wing[3], 3.1, 6.8, .6, .6, DARK, 1, 2, False)
    for x, y, top in ((10.75, -2.95, 9.25), (10.75, 4.75, 9.25), (2.2, -.2, 9.5)):
        pier(m, x, y, 8.2, top)
    if m.detail:
        m.beam((1.55, 5.6, -.5), (1.55, 5.6, 8.1), .07, "6d4a40", 5)

    portico(m)
    balcony(m)
    rooftop(m)
    texas_flag(m, 2.85, -5.8)

    # Low native planting at the approach, clear of walls and windows.
    with m.drape():
        # Three neighboring crowns, resized to the canopy returns.
        m.tree(2.4, -13, .1, 4.8, "elm")
        m.tree(-1.8, -20, .1, 4, "elm")
        m.tree(15, -3, .1, 8.5, "elm")
        for x, y, r in ((-6.9, -2.5, .75), (-4.9, -7, .5), (5.4, -8.3, .45), (8, -8, .55),
                        (10.8, -5.6, .6), (-9.6, -2.3, .5)):
            shrub(m, x, y, .1, r, leaf("6f8a4b"), 8 if m.detail else 5)
        for i in range(11 if m.detail else 6):
            a = i*2.39996
            c, s, r = cos(a), sin(a), .85+.25*(i % 3)
            p, q = (3.9-.13*s, -8.4+.13*c, .15), (3.9+.13*s, -8.4-.13*c, .15)
            tip = (3.9+r*c, -8.4+r*s, 1.35-.3*(i % 3))
            m.tri(p, q, tip, "7f9f8c")
            m.tri(q, p, tip, "6d8d7d")
