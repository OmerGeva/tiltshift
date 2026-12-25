"""Hannig Building and its attached row, 200-222 East Sixth · Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, warm, window
from architecture import mechanical

PLACE = {'name': 'Hannig Building and Sixth Street Row',
 'at': [-97.740841, 30.2678135],
 'angle': -17.45,
 'group': 'building',
 'order': 72,
 'view': [-5, -13, 4.5, 19.5, 40, 31],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [-21.65, -18.5, 18.2]}

FRONT, REAR, BASE = -19.5, 19.7, -3.4
ROOF = "c9c8c1"
CANOPY = "a9adae"
DARK = glass("34434d")
BLACK = metal("2b2d2e")


def pane(k):
    """The same few rooms stay occupied at both detail levels."""
    return window("56564d") if k*7 % 11 in (2, 6) else DARK


def curve(w, s, z, a, b, out, n):
    """Points on a flattened arch from its right springing to the left."""
    return [w.pt(s+a*cos(pi*i/n), z+b*sin(pi*i/n), out) for i in range(n+1)]


def ring(w, s, z, a, b, thick, out, tint, n=8):
    """A raised arched band around an opening."""
    p, q = curve(w, s, z, a, b, out, n), curve(w, s, z, a+thick, b+thick, out, n)
    for i in range(n):
        w.model.quad(p[i], q[i], q[i+1], p[i+1], tint)


def crest(w, s, z, a, b, depth, out, fill, trim, band=.42):
    """A solid arched parapet with a proud rim."""
    n = 14 if w.model.detail else 8
    front, back = curve(w, s, z, a, b, out, n), curve(w, s, z, a, b, out-depth, n)
    c, d = w.pt(s, z, out), w.pt(s, z, out-depth)
    for i in range(n):
        w.model.tri(c, front[i], front[i+1], fill)
        w.model.tri(d, back[i+1], back[i], fill)
        w.model.quad(front[i], back[i], back[i+1], front[i+1], trim)
    ring(w, s, z, a-band, b-band, band, out+.09, trim, n)


def opening(w, s, z, width, h, paint, trim, *, arch=False, frame=None, hood=None):
    """Sash window with a sill, meeting rail and optional raised arch."""
    m = w.model
    if arch:
        r = width/2
        if m.detail:
            w.panel(s, z, width+.2, h-r, frame or trim, .05)
            ring(w, s, z+h-r, r-.05, r-.05, .15, .05, frame or trim)
        w.arch(s, z, width, h, paint, .09, 8 if m.detail else 4)
        if hood:
            ring(w, s, z+h-r, r+.12, r+.12, .24, .14, hood, 8 if m.detail else 4)
    else:
        if m.detail:
            w.panel(s, z-.05, width+.2, h+.15, frame or trim, .05)
        w.panel(s, z, width, h, paint, .09)
        if hood:
            w.box(s, z+h+.05, width+.42, .2, .26, hood, .08)
    if m.detail:
        w.panel(s, z+h*.5, width, .07, frame or trim, .12)
        w.box(s, z-.2, width+.36, .28, .17, trim, .1)


def cornice(w, z, h, depth, tint, brackets, *, drop=.75, inset=.35):
    """Stepped cornice carried on evenly spaced brackets."""
    c = w.length/2
    w.box(c, z, w.length, depth*.55, h*.5, tint, depth*.2)
    w.box(c, z+h*.5, w.length, depth, h*.5, tint, depth*.42)
    for i in range(brackets):
        s = inset+(w.length-2*inset)*i/(brackets-1)
        if w.model.detail or i in (0, brackets-1):
            w.box(s, z-drop, .26, depth*.6, drop, tint, depth*.24)


def finial(m, x, y, z, h, tint):
    n = 8 if m.detail else 5
    m.lathe(x, y, [(.2, z), (.12, z+h*.2), (.3, z+h*.5), (.1, z+h*.75), (0, z+h)], tint, n)


def shell(m, a, b, roof, wall, front=FRONT, rear=REAR, cap=ROOF):
    m.prism([(a, front), (b, front), (b, rear), (a, rear)], BASE, roof, wall, cap=cap)


def jacoby(m):
    """200-202, two rough limestone storeys on the Brazos corner."""
    stone, trim = ashlar("cbc3b3"), "ddd6c7"
    shell(m, -42.4, -36, 8, stone)
    shell(m, -36, -28.6, 8.4, stone)
    south, west = m.wall((-42.4, FRONT), (-28.6, FRONT)), m.wall((-42.4, REAR), (-42.4, FRONT))
    for w, top in ((south, 8.85), (west, 8.4)):
        w.box(w.length/2, 7.6, w.length, .5, top-7.6, stone, -.15)
        w.box(w.length/2, top-.3, w.length+.3, .65, .3, trim, .05)
    for i in range(6):
        s = 1.5+2.17*i
        south.panel(s, -.85, 1.7, 3.45, glass("282f33") if i % 3 else warm("4c4438"), .07)
        ring(south, s, 2.6, .85, .32, .2, .11, trim, 6)
        for k in range(6):
            p = curve(south, s, 2.6, .85, .32, .07, 6)
            m.tri(south.pt(s, 2.6, .07), p[k], p[k+1], BLACK)
        if m.detail:
            south.panel(s, -.85, .09, 3.4, BLACK, .12)
        opening(south, s, 4.5, 1.05, 2.15, pane(i), trim, hood=trim)
    # The Brazos openings are inferred from the street frontage.
    for i in range(10):
        s = 2.6+3.75*i
        opening(west, s, 4.5, 1.05, 2.1, pane(i+8), trim, hood=trim)
        if i > 4:
            west.panel(s, -.45, 1.55, 2.95, glass("2b3337") if i != 7 else warm("4c4438"), .07)
            west.box(s, 2.55, 1.9, .16, .28, trim, .05)
    for s in (2.3, 11.8):
        a, b, c = south.pt(s-1.25, 8.85, .05), south.pt(s+1.25, 8.85, .05), south.pt(s, 9.55, .05)
        d, e, f = [(x, y+.45, z) for x, y, z in (a, b, c)]
        m.tri(a, b, c, stone); m.tri(e, d, f, stone)
        m.quad(b, e, f, c, trim); m.quad(d, a, c, f, trim)
    # Grey canopy and green terrace added to the roof after the 2017 survey.
    m.box(-32.1, -1, 10.75, 6.7, 20, .16, CANOPY)
    for x in (-35.2, -29.1):
        for y in (-10.6, -4.2, 2.2, 8.6):
            m.box(x, y, 8, .13, .13, 2.75, BLACK, top=False, bottom=False)
    m.box(-32.1, -13, 8.41, 6.5, 6, .1, "6f8257")
    for x, y, w, d, h in ((-40.1, 12.4, 1.6, 2.5, 1), (-37.6, 15.6, 2.3, 1.7, 1.2),
                          (-33.6, 15.8, 2.6, 2.4, 1.5), (-40.3, 6.4, 1.1, 1.4, .8)):
        m.box(x, y, 7.95, w, d, h, "a8aaa6")


def hannig(m):
    """204-206, six bays of carved limestone beneath an arched parapet."""
    stone, trim, wood = ashlar("dbcfb6"), "eadfc8", "6f4630"
    shell(m, -28.6, -14.7, 13.9, stone)
    w = m.wall((-28.6, FRONT), (-14.7, FRONT))
    bay = (w.length-.5)/6
    for i in range(6):
        s = .25+bay*(i+.5)
        w.panel(s, -.85, bay-.62, 3.65, wood if i < 4 else "352b28", .06)
        w.panel(s, -.2, bay-1.05, 2, glass("2b3033"), .1)
        w.panel(s, 2.2, bay-.72, .5, glass("2b3033") if i != 2 else warm("5a4a35"), .1)
        if m.detail:
            w.panel(s, -.8, .07, 2.95, BLACK, .13)
        opening(w, s, 4.65, 1.12, 2.85, pane(i+3), trim, arch=True, frame="5c5145", hood=trim)
        opening(w, s, 9.15, 1.12, 2.8, pane(i+15), trim, arch=True, frame="5c5145", hood=trim)
        if m.detail:
            for z in (7.55, 12):
                w.box(s, z-.12, .24, .34, .42, trim, .14)
    for i in range(7):
        s = .25+bay*i
        w.box(s, -1.3, .5, .42, 4.35, stone, .16)
        w.box(s, 2.9, .64, .56, .22, trim, .18)
        for z, h in ((4.3, 3.6), (8.8, 3.55)):
            w.box(s, z, .36, .3, h, stone, .12)
            if m.detail:
                w.box(s, z+h-.24, .54, .44, .24, trim, .16)
                w.box(s, z+1.5, .44, .1, .3, trim, .3)
    for z, h, d in ((3.35, .5, .75), (3.98, .16, .5), (8.08, .42, .7), (8.6, .14, .45)):
        w.box(w.length/2, z, w.length, d, h, trim, d*.3)
    cornice(w, 13.05, 1.1, 1.25, trim, 13, drop=.7)
    w.box(w.length/2, 14.15, w.length, .45, .22, trim, 0)
    crest(w, 6.95, 14.3, 2.85, 1.85, 1, .3, stone, trim, .45)
    if m.detail:
        ring(w, 6.95, 14.3, 1.5, .8, .22, .37, "b3a68c", 12)
        for i in range(1, 8):
            a = pi*i/8
            m.beam(w.pt(6.95+1.5*cos(a), 14.3+.8*sin(a), .37),
                   w.pt(6.95+2.3*cos(a), 14.3+1.35*sin(a), .37), .05, "b3a68c", 4)
        for s in (3.6, 10.3):
            w.box(s, 14.37, 1.1, .2, .42, trim, .2)
    for s, z in ((.35, 14.35), (13.55, 14.35), (6.95, 16.1)):
        finial(m, *w.xy(s, .15), z, 1.3, trim)
    for x, y, a, d, h in ((-25, 16.2, 5.2, 2.3, 1.7), (-19.3, 16.4, 3.4, 2, 1), (-17.2, 11, .8, 7, .5)):
        m.box(x, y, 13.85, a, d, h, "a2a7a6")


def padgitt(m):
    """208, painted red brick with triple arches and a curved cornice."""
    red, trim, green, iron = brick("a64a3f"), "d9cfc0", "2d5440", "5b5f60"
    shell(m, -14.7, -3.4, 13.9, red)
    w = m.wall((-14.7, FRONT), (-3.4, FRONT))
    for i in range(4):
        s = 1.55+2.73*i
        w.panel(s, -.85, 2, 3.3, green, .06)
        p = curve(w, s, 2.45, 1, .45, .06, 6)
        for k in range(6):
            m.tri(w.pt(s, 2.45, .06), p[k], p[k+1], green)
        for k in (-1, 1):
            w.panel(s+k*.45, -.1, .7, 2.45, warm("5a4933") if i == 1 else glass("28332f"), .1)
        ring(w, s, 2.45, 1, .45, .24, .12, "8d3d35", 6)
    w.box(w.length/2, 3.55, w.length, .32, .3, "8d3d35", .12)
    for f, (z, h) in enumerate(((4.7, 2.75), (9.3, 2.8))):
        for i, s in enumerate((1.5, 4.25, 5.65, 7.05, 9.8)):
            opening(w, s, z, .92, h, pane(i+5*f+2), trim, arch=True, frame=green, hood="8d3d35")
        for s, width in ((1.5, 1.9), (5.65, 4.6), (9.8, 1.9)):
            w.box(s, z+h+.42, width, .22, .16, "8d3d35", .08)
            if m.detail:
                n = round(width/.32)
                for k in range(n):
                    w.panel(s+width*((k+.5)/n-.5), z+h+.24, .14, .18, "8d3d35", .16)
        if not f:
            w.box(w.length/2, 8.42, w.length, .16, .14, "8d3d35", .06)
    for s in (.3, 2.88, 8.42, 11):
        w.box(s, 3.85, .42, .24, 9.4, red, .06)
    for a, b in ((0, 3), (8.3, 11.3)):
        w.box((a+b)/2, 13.3, b-a, .75, .55, iron, .25)
        w.box((a+b)/2, 13.85, b-a, 1.05, .4, iron, .35)
    for s in (.3, 2.9, 8.4, 11):
        w.box(s, 12.85, .42, .9, 1.7, iron, .36)
    crest(w, 5.65, 14, 2.65, 2.5, .8, .35, red, iron, .6)
    w.panel(5.65, 12.9, 4.9, 1.15, red, .36)
    finial(m, *w.xy(5.65, .1), 16.4, .95, iron)
    if m.detail:
        for t in (1, -1):
            v = [w.pt(5.65+.5*sin(2*pi*k/3), 14.4+.5*t*cos(2*pi*k/3), .4+.02*t) for k in (0, 2, 1)]
            m.tri(*(v if t > 0 else v[::-1]), "e9e2d2")
    m.box(-7.1, 16.2, 13.85, 4.2, 3, 2.25, "9ea3a2")
    m.box(-12.2, 16.6, 13.85, 2.8, 2, 1, "a9adab")
    m.box(-9.6, 1.6, 13.85, 1.7, 1.2, .8, "a9adab")
    m.box(-14.7, .3, 13.85, .35, 38, .4, "bdb7ab")


def pink(m):
    """210-212, smooth pink stucco with a patterned belt and paired sashes."""
    wall, trim, frame = "d8c0c3", "d6d3cd", "d57d9d"
    shell(m, -3.4, 6.9, 8.15, wall)
    w = m.wall((-3.4, FRONT), (6.9, FRONT))
    w.panel(5.15, -1.3, 10.3, 4.55, "bfc0ae", .03)
    w.panel(5.15, -1, 8.9, 3.75, frame, .06)
    for i, (s, width) in enumerate(((2.1, 2.4), (5.15, 2.6), (8.2, 2.4))):
        w.panel(s, -.5, width, 2.35, warm("534138") if i == 1 else glass("2a2c31"), .1)
        w.panel(s, 2.05, width, .5, glass("4a4246"), .1)
        if m.detail:
            for k in range(1, 7):
                w.panel(s+width*(k/7-.5), 2.05, .05, .5, frame, .13)
    for i, s in enumerate((1.95, 5.15, 8.35)):
        w.panel(s, 4.45, 1.95, 2.35, "f0ece4", .06)
        for k in (-1, 1):
            w.panel(s+.47*k, 4.53, .8, 2.18, pane(2*i+(k > 0)+4), .1)
            if m.detail:
                for j in (1, 2, 3):
                    w.panel(s+.47*k, 4.53+j*.545, .8, .045, "f0ece4", .12)
                w.panel(s+.47*k, 4.53, .045, 2.18, "f0ece4", .125)
        w.box(s, 4.27, 2.2, .26, .17, "f0ece4", .1)
    w.panel(5.15, 3.68, 10.1, .24, "566069", .07)
    if m.detail:
        for i in range(20):
            w.panel(.35+i*.505, 3.74, .17, .12, wall, .1)
    for s in (.25, 3.5, 6.8, 10.05):
        w.box(s, 3.45, .24, .1, .72, "566069", .06)
    w.panel(5.15, 7.45, 10.1, .5, "777d80", .06)
    w.box(5.15, 7.9, 10.3, .4, 1.05, wall, -.2)
    cornice(w, 8.55, .75, .85, trim, 4, drop=1.3, inset=.3)
    # Long grey roof canopy, visible above the cornice in recent photos.
    m.box(-1.2, -1.6, 10.45, 3.9, 28.5, .15, CANOPY)
    for x in (-3, .6):
        for y in (-15.3, -6, 3.3, 12.2):
            m.box(x, y, 8.1, .12, .12, 2.36, BLACK, top=False, bottom=False)
    for x, y, a, d in ((-1.4, 16, 2.8, 3), (2.1, 15.2, 1.5, 2.2), (4.9, 16.4, 1.2, 1.3)):
        m.box(x, y, 8.1, a, d, 1.05, "a6aaa8")


def webb(m):
    """214, buff brick with a hung canopy and a broad arched parapet."""
    buff, trim, iron = brick("c9b183"), "e0d7c3", "57594f"
    shell(m, 6.9, 20.6, 9, buff)
    w = m.wall((6.9, FRONT), (20.6, FRONT))
    w.panel(6.85, -1.35, 12.5, 4.35, BLACK, .05)
    for i in range(5):
        s = 1.85+2.5*i
        w.panel(s, 1.95, 2.2, .85, glass("40525a"), .1)
        w.panel(s, -.95, 2.15, 2.4, warm("51432f") if i in (1, 4) else glass("252a2d"), .1)
    w.box(6.85, 3, 13.1, .2, .18, trim, .08)
    for i, s in enumerate((2.6, 5.45, 8.35, 11.2)):
        opening(w, s, 4.85, 1.12, 2.4, pane(i+9), trim, frame="3d4745", hood="b89f72")
    w.box(6.85, 8.8, 13.7, .4, .8, buff, -.2)
    cornice(w, 8.75, .75, 1, iron, 6, drop=.7)
    crest(w, 6.85, 9.45, 2.95, 1.6, .7, .3, "d9d2bb", iron, .35)
    if m.detail:
        for i in range(1, 12):
            a = pi*i/12
            w.panel(6.85+2.35*cos(a), 9.4+1.1*sin(a), .13, .2, iron, .36)
    w.box(6.85, 1.62, 13.2, 2.65, .16, BLACK, 1.33)
    for i in range(5):
        s = 1.2+2.82*i
        m.wire(w.pt(s, 3.7, .06), w.pt(s, 1.8, 2.45), .035, BLACK)
    # Blank projecting sign. No lettering is reproduced.
    w.box(.5, 4.1, .32, 1.15, 3.6, "3c5fae", .8)
    for x, y, a, d in ((13, -14.5, 2, 1.7), (13.6, -8.4, 2.7, 3), (13.3, -3, 1.9, 1.7),
                       (13.8, 1.6, 2.3, 1.8), (13.2, 5.4, 2.1, 1.7), (11.6, 9.6, 2.2, 2.4),
                       (15.2, 11.2, 3.2, 1.8), (13.5, 15.4, 3.5, 2.2)):
        m.box(x, y, 8.95, a, d, 1.15, "a6aea7")
        if m.detail:
            m.column(x, y, 10.1, .5, .12, "59645f", 8)


def stucco(m):
    """218, warm stucco with three tall arches and green metalwork."""
    wall, orange, green = "d9bd9f", "ca743f", "6d8478"
    shell(m, 20.6, 30, 8.85, wall)
    w = m.wall((20.6, FRONT), (30, FRONT))
    for i, s in enumerate((1.7, 4.7, 7.7)):
        w.arch(s, -1.35, 2.3, 4.15, "b8b9b5" if i != 1 else glass("35393a"), .07, 10 if m.detail else 5)
        ring(w, s, 1.65, 1.15, 1.15, .3, .12, orange, 10 if m.detail else 5)
        for k in (-1, 1):
            w.panel(s+1.3*k, -1.35, .3, 3, orange, .12)
        opening(w, s, 4.6, 1.15, 2.15, pane(i+13), green, frame="3f4b48", hood=green)
        if m.detail:
            for k in (-1, 1):
                w.box(s+.66*k, 6.35, .2, .18, .5, green, .08)
    w.box(4.7, 3.62, 9.4, .16, .12, "bfa283", .05)
    w.box(4.7, 8.7, 9.4, .4, .6, wall, -.2)
    cornice(w, 8.6, .75, .95, green, 4, drop=.8, inset=.25)
    for s in (.25, 3.2, 6.2, 9.15):
        finial(m, *w.xy(s, .3), 9.3, .85, green)
    for x, y, a, d in ((27.3, -14.8, 1.6, 1.5), (26.8, -8.3, 1.4, 1.4), (27.5, -2.4, 1.9, 1.8),
                       (26.2, 6.2, 1.7, 1.6), (23.8, 11.7, 2, 1.5)):
        m.box(x, y, 8.8, a, d, .95, "a5aba8")
    m.box(24.2, -1.4, 8.8, 1.1, 2.3, .35, "535a5c")


def corner(m):
    """222, dark red brick stepping up at San Jacinto."""
    red, salmon = brick("7d3b37"), "b95b50"
    shell(m, 30, 35.1, 6.5, red, rear=-9, cap="b8b7b1")
    shell(m, 30, 35.1, 8.6, red, front=-9)
    shell(m, 35.1, 42.2, 9.65, red)
    low, w = m.wall((30, FRONT), (35.1, FRONT)), m.wall((35.1, FRONT), (42.2, FRONT))
    side = m.wall((42.2, FRONT), (42.2, REAR))
    low.box(2.55, 6.3, 5.1, .4, .5, red, -.2)
    low.box(2.55, 6.05, 5.1, .28, .2, salmon, .08)
    low.panel(1.05, -1.4, 1.1, 2.6, "4a4849", .07)
    low.panel(3.45, -1.4, 2.8, 2.9, BLACK, .06)
    low.panel(3.45, -.9, 2.4, 1.9, warm("503c31"), .1)
    for i, s in enumerate((.95, 2.55, 4.15)):
        opening(low, s, 2.7, .95, 2, pane(i+4), "8d817a", arch=True, frame="3a3533", hood=salmon)
    for i, s in enumerate((1.4, 3.55, 5.7)):
        w.arch(s, -1.4, 1.35, 2.95, warm("503c31") if i == 1 else glass("282b2e"), .08, 8 if m.detail else 4)
        ring(w, s, .875, .68, .68, .26, .13, salmon, 8 if m.detail else 4)
        opening(w, s, 2.7, 1, 2, pane(i+7), "8d817a", arch=True, frame="3a3533", hood=salmon)
        opening(w, s, 6.05, 1, 2, pane(i+16), "8d817a", arch=True, frame="3a3533", hood=salmon)
    # Regular San Jacinto windows are an estimate based on the front.
    for i in range(9):
        s = 2.2+4.3*i
        for f, z in enumerate((2.9, 6.15)):
            opening(side, s, z, .95, 1.75, pane(i*2+f*3+1), "8d817a", arch=True, frame="3a3533",
                    hood=salmon if m.detail else None)
    for s in (2.2, 15.1, 28):
        side.panel(s, -1.2, 1.3, 2.4, glass("2c2d2f"), .07)
    for v in (w, side):
        v.box(v.length/2, 5.35, v.length, .16, .14, salmon, .06)
        v.box(v.length/2, 9.5, v.length, .4, .75, red, -.2)
        v.box(v.length/2, 9.1, v.length, .4, .3, salmon, .12)
        v.box(v.length/2, 10, v.length, .7, .3, salmon, .15)
    for s in (.3, 6.8):
        w.box(s, 8.65, .55, .62, 2.05, salmon, .22)
    if m.detail:
        for i in range(12):
            w.box(.95+i*.47, 8.86, .2, .26, .24, salmon, .1)
    for y in (-5.7, .3, 6.4):
        mechanical(m, 32.6, y, 8.55, 2.7, 4.2, 1.65, "87928a", "a7aea6", vents=2)
    m.box(36.6, 1, 9.6, .3, 28, .55, "6e7f76")
    m.box(39, 14.5, 9.6, 3.2, 4, 1.05, "a1a7a3")
    m.box(38.3, -10.5, 9.6, 1.1, 1.2, 1, "a1a7a3")


def build(m):
    for part in (jacoby, hannig, padgitt, pink, webb, stucco, corner):
        part(m)
    # Plain service doors and upper windows along the alley are estimates.
    back = m.wall((42.2, REAR), (-42.4, REAR))
    for i in range(14):
        s = 3.2+5.98*i
        back.panel(s, .2, 1.35, 2.5, "54575a", .06)
        back.panel(s+2.2, 4.9, 1.05, 1.6, pane(i+6), .06)
    for x, z in ((-36, 1.7), (-21.6, 2.3), (-9, 2.1), (1.7, 2), (14, 1.35), (25.3, 2), (38.6, 1.1)):
        m.light(x, FRONT-1.5, z, 4.2, "ffc583")
