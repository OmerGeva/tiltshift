"""The Belasco Theater, 1926, at 1050 South Hill Street in Los Angeles.

The origin is the middle of the building envelope. Hill Street runs along the
negative Y side, the alley along positive Y, and the Mayan stands at negative X.
Wall lines, roof levels and the domed auditorium roof follow the federal lidar.
"""
from math import cos, pi, sin, tau

from art import glass, metal, warm

W, FRONT = 14.95, -21.9          # half width and outer face on Hill Street
PLANE = FRONT + .48             # recessed plane of the tall windows
PITCH = 4.08                    # six bays between seven tall piers
PIERS = [-13.57 + PITCH*i for i in range(7)]
DECK = 12.4

PLACE = dict(
    name="Belasco Theater",
    at=[-118.25924301, 34.04024086],
    angle=-127.5,
    group="attraction",
    view=[0, -2, 9.5, 19.6, 58, 90],
    detail=56,
    replace=[[[-14.95, -21.9], [14.95, -21.9], [14.95, -3.9], [13.05, -3.9], [13.05, 11.4],
              [12.4, 11.4], [12.4, 21.7], [-13, 21.7], [-13, -3.9], [-14.95, -3.9]]],
)

ORANGE = "bf8262"
SHADE = "a9623f"
RED = "96504a"
CAST = "86968a"        # weathered cast stone
CAST_LIGHT = "a0ada0"
CAST_DARK = "66766d"
WHITE = "e9e4d6"
TILE = "d5d0c1"
BUFF = "cdbb9f"
BUFF_TRIM = "b9a78c"
BASE = "5c5452"
ROOF = "a3a19b"
ROOF_LIGHT = "b7b5ae"
DOME = "aeaca5"
GREEN = metal("416553")
FRAME = metal("4d6557")
IRON = metal("3b3a37")
BRONZE = metal("8b7a5f")
RUST = metal("8a5f48")
UNIT = "a6aaa8"
PANE = glass("3d4148")
AMBER = warm("a9764a")
STORE = glass("3a4745")


def ledge(m, x0, x1, z0, z1, out, tint):
    """A band on the Hill Street front, from the window plane outwards."""
    m.box((x0+x1)/2, PLANE-out/2, z0, x1-x0, out, z1-z0, tint)


def disc(m, x, y, z, r, tint, n=10):
    """Round face looking at Hill Street."""
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri((x, y, z), (x+r*cos(a), y, z+r*sin(a)), (x+r*cos(b), y, z+r*sin(b)), tint)


def wave(t):
    """Undulating coping. One crest per bay, 16.85 m at the top."""
    return 16.48 + .2*cos(tau*t/PITCH)


def crest(m, w, start, end, phase, low):
    """Pale parapet with the scalloped coping. A solid slab along wall w."""
    steps = max(2, round((end-start)/PITCH*(10 if m.detail else 6)))
    pts = [start+(end-start)*i/steps for i in range(steps+1)]
    thick = .42
    for a, b in zip(pts, pts[1:]):
        za, zb = wave(a-phase), wave(b-phase)
        m.quad(w.pt(a, low), w.pt(b, low), w.pt(b, zb), w.pt(a, za), WHITE)
        m.quad(w.pt(b, DECK, -thick), w.pt(a, DECK, -thick),
               w.pt(a, za, -thick), w.pt(b, zb, -thick), WHITE)
        # Rolled stone edge.
        o, i, h = .16, -thick-.05, .17
        m.quad(w.pt(a, za-.14, o), w.pt(b, zb-.14, o), w.pt(b, zb+h, o), w.pt(a, za+h, o), CAST_LIGHT)
        m.quad(w.pt(a, za+h, o), w.pt(b, zb+h, o), w.pt(b, zb+h, i), w.pt(a, za+h, i), CAST_LIGHT)
        if m.detail:
            m.quad(w.pt(b, zb-.14, o), w.pt(a, za-.14, o), w.pt(a, za-.14, 0), w.pt(b, zb-.14, 0), CAST)
            m.quad(w.pt(b, zb-.05, i), w.pt(a, za-.05, i), w.pt(a, za+h, i), w.pt(b, zb+h, i), CAST_LIGHT)
    for s in (start, end):
        z = wave(s-phase)
        ring = [w.pt(s, DECK, -thick), w.pt(s, low, 0), w.pt(s, z+.1, 0), w.pt(s, z+.1, -thick)]
        m.quad(*(ring if s == start else ring[::-1]), WHITE)


def honeycomb(m, w, start, end, low, phase):
    """Shallow eight-sided tiles across the pale parapet."""
    size = .68
    n = int((end-start)/size)
    left = start+((end-start)-n*size)/2
    r = .3
    for i in range(n):
        s = left+size*(i+.5)
        row = 0
        while True:
            z = low+.36+row*size
            if z+r > wave(s-phase)-.2:
                break
            row += 1
            p = [w.pt(s+r*cos(tau*(k+.5)/8)*1.08, z+r*sin(tau*(k+.5)/8)*1.08, .035) for k in range(8)]
            for k in range(1, 7):
                m.tri(p[0], p[k], p[k+1], TILE)


def tall_window(m, x, z, top, width, seed):
    """Leaded lancet divided into rooms. A few panels glow at night."""
    f = m.wall((-W, PLANE), (W, PLANE))
    s = x+W
    if m.detail:
        f.arch(s, z-.12, width+.26, top-z+.25, FRAME, .03, 8)
    f.arch(s, z, width, top-z, PANE, .06, 8 if m.detail else 4)
    square = top-width/2-z
    for k in range(3):
        if (seed*7+k*5) % 11 in (1, 4):
            f.panel(s, z+square*(k/3+.03), width*.94, square*.27, AMBER, .085)
    if m.detail:
        for t in (-width/4, 0, width/4):
            f.panel(s+t, z, .045, square+width*.33, FRAME, .11)
        rows = round(square/.62)
        for k in range(1, rows+1):
            wide = k % 4 == 0
            f.panel(s, z+square*k/rows, width, .1 if wide else .04, FRAME, .115)


def window_head(m, x, top, width, low):
    """Cast stone spandrel around the arch with a long scrolled keystone."""
    f = m.wall((-W, PLANE), (W, PLANE))
    s, r = x+W, width/2
    n = 8 if m.detail else 4
    outer = r+.2
    for k in range(n):
        a, b = pi*k/n, pi*(k+1)/n
        zc = top-r
        m.quad(f.pt(s+r*cos(a), zc+r*sin(a), .2), f.pt(s+outer*cos(a), zc+outer*sin(a), .2),
               f.pt(s+outer*cos(b), zc+outer*sin(b), .2), f.pt(s+r*cos(b), zc+r*sin(b), .2), CAST_LIGHT)
    if m.detail:
        f.box(s, top-.1, .3, .4, low-top+.42, CAST_LIGHT, .2)
        for t in (-1, 1):
            m.box(*f.xy(s+t*(r+.08), .13), top-r-.22, .34, .26, .3, CAST_LIGHT, f.angle)


def finial(m, x, y, z, k):
    """Fan of five stone leaves on a shell capital."""
    leaves = [(0, 1.62, .23), (-.36, 1.1, .17), (.36, 1.1, .17)]
    if m.detail:
        leaves += [(-.72, .66, .14), (.72, .66, .14)]
    for dx, h, r in leaves:
        tip = (x+k*dx*1.24, y, z+k*h)
        mid = (x+k*dx*.8, y, z+k*h*.52)
        m.beam((x+k*dx*.22, y, z-.08), mid, .11*k, CAST_LIGHT, 4 if m.detail else 3, r*k)
        m.beam(mid, tip, r*k, CAST_LIGHT, 4 if m.detail else 3, .02)


def crown(m):
    """The grey-green cast stone storey above the orange piers."""
    left, right = PIERS[0]-.55, PIERS[-1]+.55
    ledge(m, -W, W, 11.2, 13.45, .22, CAST)
    ledge(m, -W, W, 11.08, 11.3, .4, CAST_LIGHT)
    ledge(m, -W, W, 13.34, 13.56, .42, CAST_LIGHT)
    f = m.wall((-W, PLANE), (W, PLANE))
    for i, x in enumerate(PIERS):
        s = x+W
        # A shell-headed niche with an abstract baluster, not a likeness.
        m.box(x, FRONT+.14, 11.12, 1.24, .72, .3, CAST_LIGHT)
        m.box(x, FRONT+.2, 11.42, .98, .52, 2.18, CAST_DARK)
        for t in (-.47, .47):
            m.box(x+t, FRONT+.1, 11.42, .15, .6, 2.05, CAST_LIGHT)
        m.box(x, FRONT+.1, 13.47, 1.26, .76, .34, CAST_LIGHT)
        finial(m, x, FRONT+.12, 13.8, 1)
        if m.detail:
            y = FRONT-.13
            m.lathe(x, y, [(.21, 11.42), (.16, 11.62), (.25, 11.95), (.13, 12.35),
                           (.22, 12.62), (.09, 12.84), (.13, 12.98), (0, 13.13)], CAST_LIGHT, 8)
            for k in range(5):
                a, b = pi*k/5, pi*(k+1)/5
                m.tri((x, FRONT-.2, 13.0), (x+.4*cos(a), FRONT-.24, 13.05+.4*sin(a)),
                      (x+.4*cos(b), FRONT-.24, 13.05+.4*sin(b)), CAST)
            m.box(x, FRONT-.04, 10.86, .7, .34, .26, CAST)
            for t in (-.52, .52):
                m.ellipsoid(x+t, FRONT-.14, 13.82, .2, .16, .22, CAST_LIGHT, 6, 4)
    for i, x in enumerate(PIERS[:-1]):
        c = x+PITCH/2
        # Slender middle pilaster with an urn.
        m.box(c, PLANE-.2, 11.2, .5, .4, 2.36, CAST_LIGHT)
        m.box(c, PLANE-.25, 13.5, .68, .5, .24, CAST_LIGHT)
        m.column(c, PLANE-.25, 13.74, .25, .62, CAST_LIGHT, 7 if m.detail else 4, .03)
        for t in (-.9, .9):
            u = c+t+W
            if m.detail:
                # Relief panel: frame, medallion and four leaves.
                f.panel(u, 11.5, 1.06, 1.68, CAST_DARK, .245)
                f.panel(u, 11.62, .86, 1.44, CAST, .265)
                m.ellipsoid(*f.xy(u, .27), 12.42, .24, .1, .33, CAST_LIGHT, 8, 4)
                for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                    m.beam(f.pt(u+a*.13, 12.4+b*.27, .3), f.pt(u+a*.36, 12.4+b*.58, .28), .1, CAST_LIGHT, 4, .03)
                for v in (-.28, 0, .28):
                    m.ellipsoid(*f.xy(u+v, .25), 13.66+(.12 if not v else 0), .17, .12, .2, CAST_LIGHT, 6, 3)
            else:
                f.panel(u, 11.55, .95, 1.55, CAST_DARK, .24)
    # Blank panel between the last pier and the corner.
    a = (right+W)/2+W
    f.panel(a, 11.55, W-right-.55, 1.5, CAST_LIGHT, .245)
    if m.detail:
        f.panel(a, 11.65, W-right-.75, 1.3, CAST, .265)


def shopfront(m, x0, x1, lit):
    """Green framed glazing below a blank canvas awning."""
    f = m.wall((-W, PLANE), (W, PLANE))
    a, b = x0+W, x1+W
    f.panel((a+b)/2, 0, b-a, 3.4, FRAME, .1)
    n = 6
    step = (b-a)/n
    for i in range(n):
        s = a+step*(i+.5)
        door = i == 2
        f.panel(s, .12 if door else .56, step-.16, 2.35 if door else 1.9, AMBER if i in lit else STORE, .13)
        f.panel(s, 2.6, step-.16, .68, STORE, .13)
    if m.detail:
        for i in range(n):
            if i != 2:
                f.panel(a+step*(i+.5), .06, step-.02, .42, SHADE, .15)
    top, low, reach = 3.78, 3.02, 1.42
    p = [f.pt(a+.1, low, reach), f.pt(b-.1, low, reach), f.pt(b-.1, top, .5), f.pt(a+.1, top, .5)]
    m.quad(*p, GREEN)
    m.quad(p[3], p[2], p[1], p[0], GREEN)
    v = [f.pt(a+.1, low-.26, reach), f.pt(b-.1, low-.26, reach)]
    m.quad(v[0], v[1], p[1], p[0], GREEN)
    m.quad(v[1], v[0], p[0], p[1], GREEN)
    for s, q, r in ((a+.1, p[0], p[3]), (b-.1, p[1], p[2])):
        c = f.pt(s, low, .5)
        m.tri(q, r, c, GREEN)
        m.tri(q, c, r, GREEN)


def entrance(m):
    """Shutter, readerboard and iron cresting. All sign faces stay blank."""
    f = m.wall((-W, PLANE), (W, PLANE))
    x0, x1 = PIERS[2]+.6, PIERS[4]-.6
    c, w = (x0+x1)/2+W, x1-x0
    f.panel(c, 0, w, 2.92, GREEN, .08)
    f.panel(c+w*.4, .05, 1.0, 2.2, FRAME, .12)
    if m.detail:
        for k in range(1, 12):
            f.panel(c-w*.09, .24*k, w*.8, .045, metal("325243"), .11)
    m.box(c-W, PLANE-.42, 2.9, w+.5, .84, .72, IRON)
    f.panel(c, 3.03, w-.7, .46, metal("24282a"), .87)
    for z in (2.84, 3.56):
        m.box(c-W, PLANE-.46, z, w+.66, .94, .12, BRONZE)
    for t in (-1, 1):
        m.box(c-W+t*(w/2+.12), PLANE-.5, 2.8, .56, .98, .98, BRONZE)
    # Three filigree humps along the top.
    for i in range(3):
        s = c+(i-1)*w*.36
        for k in range(8 if m.detail else 4):
            n = 8 if m.detail else 4
            a, b = pi*k/n, pi*(k+1)/n
            pts = [f.pt(s, 3.68, .7), f.pt(s+1.12*cos(a), 3.68+.86*sin(a)**1.6, .7),
                   f.pt(s+1.12*cos(b), 3.68+.86*sin(b)**1.6, .7)]
            m.tri(*pts, IRON)
            m.tri(*pts[::-1], IRON)
        if m.detail:
            m.ellipsoid(*f.xy(s, .72), 4.05, .3, .07, .36, BRONZE, 8, 4)
            for t in (-.62, .62):
                m.ellipsoid(*f.xy(s+t, .72), 3.86, .19, .06, .16, BRONZE, 7, 4)
    # The unlettered sign plaque on the plain wall above.
    m.box(c-W, PLANE-.48, 4.55, 3.3, .14, .72, SHADE)
    m.box(c-W, PLANE-.53, 4.63, 3.1, .12, .56, BRONZE)
    m.light(c-W, FRONT-1.0, 2.6, 4.6, "ffc27a")


def side_door(m):
    """Cast stone doorway to the upstairs ballroom."""
    f = m.wall((-W, PLANE), (W, PLANE))
    x = 13.15
    s = x+W
    f.panel(s, 0, 1.72, 3.12, IRON, .5)
    f.panel(s, 2.35, 1.5, .62, AMBER, .53)
    for t in (-1, 1):
        m.box(x+t*1.14, FRONT-.05, 0, .56, .24, 3.75, CAST_LIGHT)
    m.box(x, FRONT-.05, 3.12, 1.72, .24, .63, CAST_LIGHT)
    m.box(x, FRONT-.08, 3.75, 3.1, .34, .2, CAST)
    finial(m, x, FRONT-.06, 3.98, .62)
    if m.detail:
        for t in (-.43, 0, .43):
            f.panel(s+t, .05, .06, 3.02, BRONZE, .56)
        for z in (.85, 1.6, 2.32):
            f.panel(s, z, 1.72, .07, BRONZE, .57)
        for t in (-1.14, 1.14):
            for k in range(6):
                m.ellipsoid(x+t, FRONT-.18, .5+k*.52, .17, .07, .2, CAST, 6, 3)
            m.ellipsoid(x+t, FRONT-.08, 4.14, .26, .17, .2, CAST_LIGHT, 7, 4)
        for t in (-.55, 0, .55):
            m.ellipsoid(x+t, FRONT-.18, 3.43, .22, .06, .17, CAST, 6, 3)
    m.light(x, FRONT-.8, 2.6, 2.1, "ffbd72")


def hill_street(m):
    f = m.wall((-W, PLANE), (W, PLANE))
    # Window plane, storey-high piers and the plain south bay.
    m.quad(f.pt(0, 0), f.pt(2*W, 0), f.pt(2*W, 13.5), f.pt(0, 13.5), ORANGE)
    m.box((PIERS[-1]+.6+W)/2, PLANE-.21, 0, W-PIERS[-1]-.6, .42, 11.1, ORANGE)
    m.box((PIERS[0]-.6-W)/2, PLANE-.21, 0, PIERS[0]-.6+W, .42, 11.1, ORANGE)
    for i, x in enumerate(PIERS):
        base = 0 if i in (0, 2, 4, 6) else 3.6
        m.box(x, (PLANE+FRONT)/2, base, 1.2, .48, 11.12-base, ORANGE)
    marquee = (PIERS[2]+.6, PIERS[4]-.6)
    ledge(m, PIERS[0]+.6, marquee[0]-1.2, 3.4, 4.08, .44, ORANGE)
    ledge(m, marquee[1]+1.2, PIERS[-1]-.6, 3.4, 4.08, .44, ORANGE)
    ledge(m, marquee[0], marquee[1], 3.0, 5.5, .4, ORANGE)
    for i, x in enumerate(PIERS[:-1]):
        c = x+PITCH/2
        over = i in (2, 3)
        z = 5.68 if over else 4.22
        m.box(c, PLANE-.13, z-.15, .42, .26, 11.1-z+.15, ORANGE)
        for j, t in enumerate((-.83, .83)):
            tall_window(m, c+t, z, 10.42, 1.12, i*2+j)
            window_head(m, c+t, 10.42, 1.12, 11.12)
        if m.detail:
            for u in (x+.62, x+PITCH-.62):
                m.box(u, PLANE-.09, z, .09, .18, 11.1-z, FRAME)
        if i != 3:
            m.box(x, FRONT-.12, 4.75, .34, .3, .36, CAST_DARK)  # lantern brackets
    crown(m)
    top = m.wall((-W, PLANE-.16), (W, PLANE-.16))
    crest(m, top, 0, 2*W, PIERS[3]+W, 13.5)
    for x in (-W+.36, W-.36):
        z = wave(x-PIERS[3])
        m.beam((x, PLANE-.42, z), (x, PLANE+.25, z), .46, CAST_LIGHT, 10 if m.detail else 6)
        disc(m, x, PLANE-.42, z, .46, CAST_LIGHT, 10 if m.detail else 6)
        if m.detail:
            disc(m, x, PLANE-.45, z, .28, CAST_DARK, 10)
            disc(m, x, PLANE-.48, z, .15, CAST_LIGHT, 8)
    if m.detail:
        honeycomb(m, top, .5, 2*W-.9, 13.56, PIERS[3]+W)
        # Spindly lamps that wash the parapet.
        for i in range(6):
            x = PIERS[i]+PITCH/2
            z = wave(x-PIERS[3])
            m.wire((x, PLANE, z+.12), (x, FRONT-1.0, z-.12), .025, IRON)
            m.box(x, FRONT-1.0, z-.3, .24, .16, .17, IRON)
    shopfront(m, PIERS[0]+.6, PIERS[2]-.6, (3, 4))
    shopfront(m, PIERS[4]+.6, PIERS[6]-.6, (1, 2))
    entrance(m)
    side_door(m)
    for x in (PIERS[1], PIERS[5]):
        m.light(x, FRONT-.7, 2.5, 4.0, "ffd19a")


def south_front(m):
    """Return wall over the low corner building, with four pointed windows."""
    w = m.wall((W, FRONT), (W, -3.9))
    end = 12.65
    crest(m, w, .32, end, 1.53, 11.3)
    m.box(W-.05, FRONT+end/2, 11.06, .3, end, .26, CAST_LIGHT)
    if m.detail:
        honeycomb(m, w, .55, 3.4, 11.35, 1.53)
    # Painted-out sign field: a plain framed panel.
    w.panel(7.85, 12.3, 7.6, 2.9, TILE, .04)
    w.panel(7.85, 12.45, 7.3, 2.6, WHITE, .06)
    for i in range(4):
        s = 3.15+i*1.92
        z, top, width = 5.35, 10.35, .96
        if m.detail:
            w.panel(s, z-.12, width+.3, .16, CAST_LIGHT, .12)
        body = top-.95-z
        lancet = [(-width/2, z), (width/2, z), (width/2, z+body), (.26, top-.38), (0, top),
                  (-.26, top-.38), (-width/2, z+body)]
        if m.detail:
            grow = [w.pt(s+a*1.24, z+(b-z)*1.035, .03) for a, b in lancet]
            for k in range(1, 6):
                m.tri(grow[0], grow[k], grow[k+1], SHADE)
        p = [w.pt(s+a, b, .07) for a, b in lancet]
        for k in range(1, 6):
            m.tri(p[0], p[k], p[k+1], PANE)
        if i in (1, 3):
            w.panel(s, z+(1.9 if i == 1 else .25), width*.88, 1.35, AMBER, .09)
        if m.detail:
            w.panel(s, z, .05, body+.55, FRAME, .12)
            for k in range(1, 8):
                w.panel(s, z+body*k/7.3, width, .05, FRAME, .125)


def front_block(m):
    """Walls, bowed ballroom roof and stepped parapets behind the facade."""
    y0, y1 = PLANE, -3.9
    # South, rear and party walls. The front itself is drawn separately.
    # Their upper parts stop behind the cast stone band.
    m.quad((W, FRONT, 0), (W, y1, 0), (W, y1, 11.1), (W, FRONT, 11.1), RED)
    m.quad((W, y0, 11.1), (W, y1, 11.1), (W, y1, 13.45), (W, y0, 13.45), RED)
    m.quad((W, y1, 0), (-W, y1, 0), (-W, y1, 12.7), (W, y1, 12.7), RED)
    m.quad((-W, y1, 0), (-W, FRONT, 0), (-W, FRONT, 11.1), (-W, y1, 11.1), BUFF)
    m.quad((-W, y1, 11.1), (-W, y0, 11.1), (-W, y0, 13.45), (-W, y1, 13.45), BUFF)
    # Shallow bow over the ballroom, then the cross gutter and rear strip.
    ys = [y0, -19.6, -17.5, -15.5, -13.5, -11.4]
    zs = [12.3, 12.7, 12.98, 13.08, 12.92, 12.3]
    if not m.detail:
        ys, zs = ys[::5]+[-15.5], zs[::5]+[13.08]
        ys, zs = map(list, zip(*sorted(zip(ys, zs))))
    for a, b, p, q in zip(ys, ys[1:], zs, zs[1:]):
        m.quad((-W+.35, a, p), (W-.35, a, p), (W-.35, b, q), (-W+.35, b, q), ROOF_LIGHT)
    m.quad((-W+.35, -11.4, 12.3), (W-.35, -11.4, 12.3), (W-.35, y1, 12.6), (-W+.35, y1, 12.6), ROOF)
    m.box(W-.17, (-9.25+y1)/2, 12.3, .34, y1+9.25, 1.2, RED, top=CAST_LIGHT)
    m.box(-W+.17, (y0+y1)/2, 12.2, .34, y1-y0, 1.25, BUFF, top=BUFF_TRIM)
    m.box(0, -10.2, 12.3, 29.4, .4, 1.05, BUFF_TRIM)
    # Three groups of rooftop equipment seen in the lidar.
    for x, y, w, d, z in ((-6.6, -16.2, 3.9, 2.6, 14.4), (1.1, -16.3, 4.0, 2.6, 14.4), (9.4, -15.7, 3.5, 2.6, 14.4)):
        m.box(x, y, 12.75, w, d, z-12.75, UNIT)
        if m.detail:
            for t in (-.25, .25):
                m.column(x+t*w, y, z, .55, .1, IRON, 10)
            for k in range(3):
                m.box(x, y, 13.25+.32*k, w+.05, d+.05, .06, IRON, top=False, bottom=False)
    # The steel frame that braces the tall parapet from behind.
    r = .09
    for x in PIERS:
        if m.detail:
            m.beam((x, PLANE+.4, 16.0), (x, PLANE+3.0, 12.75), r, RUST, 4)
            m.beam((x, PLANE+.4, 14.4), (x, PLANE+1.7, 14.35), r*.8, RUST, 4)
    m.beam((-W+.6, PLANE+1.0, 15.2), (W-.6, PLANE+1.0, 15.2), .1, RUST, 4 if m.detail else 3)


def auditorium(m):
    """The round, shallow roof over the gilded dome and its corner rooms."""
    y0, y1, wall = -3.9, 11.4, 13.55
    # The south side steps in between the front block and the rear corner room.
    plan = [(-13.1, y0), (12.1, y0), (12.1, 3.9), (13.1, 3.9), (13.1, y1), (-13.1, y1)]
    m.prism(plan, 0, 12.6, BUFF, ROOF)
    m.box(11.93, 0, 12.6, .34, 7.8, wall-12.6, BUFF, top=BUFF_TRIM)
    m.box(-12.93, 0, 12.6, .34, 7.8, wall-12.6, BUFF, top=BUFF_TRIM)
    m.prism([(6.9, 5.6), (8.6, 3.9), (13.1, 3.9), (13.1, y1), (6.9, y1)], 12.6, 14.5, BUFF, ROOF_LIGHT)
    m.prism([(-13.1, 3.9), (-9.4, 3.9), (-7.8, 5.6), (-7.8, y1), (-13.1, y1)], 12.6, 14.9, BUFF, ROOF_LIGHT)
    for x, w in ((9.6, 3.0), (-8.6, 3.1)):
        m.box(x, -7.3, 12.4, w, 3.0, 1.75, BUFF, top=ROOF_LIGHT)
    # Low diagonal upstands complete the octagon at the front corners.
    for sign in (-1, 1):
        a, b = (sign*12.0, -2.2), (sign*7.6, -4.3)
        w = m.wall(*((a, b) if sign < 0 else (b, a)))
        w.box(w.length/2, 12.5, w.length, .4, 1.85, BUFF, 0, BUFF_TRIM)
    n = 32 if m.detail else 16
    c = 1.0
    profile = [(10.3, 12.62), (5.2, 15.0), (2.6, 16.2), (1.15, 16.82)]
    m.lathe(-.1, c, profile, DOME, n)
    m.column(-.1, c, 16.82, 1.15, .2, ROOF_LIGHT, 12 if m.detail else 6, .5)
    if m.detail:
        # Seams between the roofing wedges.
        for i in range(16):
            t = tau*i/16
            for (r1, z1), (r2, z2) in zip(profile, profile[1:]):
                p = [(-.1+r*cos(t+s*.055/r), c+r*sin(t+s*.055/r), z+.03)
                     for r, z, s in ((r1, z1, -1), (r1, z1, 1), (r2, z2, 1), (r2, z2, -1))]
                m.quad(*p, ROOF)
    # Pointed arches opened in the south passage wall, dark at night but one.
    for wall_line, places in (((12.1, y0, 12.1, 3.9), (1.6, 3.9, 6.2)), ((13.1, 3.9, 13.1, y1), (2.1, 5.2))):
        w = m.wall(wall_line[:2], wall_line[2:])
        for k, s in enumerate(places):
            if m.detail:
                w.arch(s, 5.9, 1.62, 3.3, BUFF_TRIM, .03, 6)
            w.arch(s, 6.0, 1.3, 3.05, IRON if len(places) == 2 or k != 1 else AMBER, .06, 6 if m.detail else 3)
        if m.detail:
            w.box(w.length/2, 11.5, w.length, .2, .2, BUFF_TRIM, .06)


def stagehouse(m):
    x0, x1, y0, y1, top = -13.0, 12.4, 11.3, 21.7, 25.15
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+.35, y0+.35), (x1-.35, y0+.35), (x1-.35, y1-.35), (x0+.35, y1-.35)]
    m.prism(ring, 0, top, BUFF, cap=False)
    m.cap(ring, top, BUFF_TRIM, [inner[::-1]])
    m.cap(inner, 23.9, ROOF_LIGHT)
    m.sides(inner[::-1], 23.9, inner[::-1], top, BUFF)
    south, back, north = m.wall(*ring[1:3]), m.wall(*ring[2:4]), m.wall(ring[3], ring[0])
    # Dark painted base on the alley, with the central loading door.
    back.panel(back.length/2, 0, back.length, 3.9, BASE, .03)
    back.panel(back.length/2-1.5, 0, 3.0, 3.6, IRON, .07)
    back.panel(3.6, .1, 1.1, 2.2, IRON, .07)
    # Blank green sign field and the empty steel blade at the corner.
    south.panel(6.3, 20.0, 5.2, 2.35, metal("4f6d5e"), .06)
    if m.detail:
        for z in (19.93, 22.3):
            south.panel(6.3, z, 5.34, .1, BUFF_TRIM, .09)
        for k in range(1, 9):                       # lift lines of the poured concrete
            for w in (south, back):
                w.panel(w.length/2, 2.7*k+.3, w.length, .045, BUFF_TRIM, .025)
        for k in range(12):                         # scuppers along the alley
            back.panel(3+k*1.8, 20.6-.05*k, .22, .3, IRON, .05)
        south.panel(3.1, 5.1, .9, 1.3, IRON, .05)
        back.panel(23.6, 5.0, .9, 1.3, IRON, .05)
        for x in (8.5, 17.5):
            back.box(x, 5.4, .4, .4, .3, UNIT, .2)
        # Service ladder up from the auditorium roof.
        for t in (-.24, .24):
            m.beam((4.2+t, y0-.16, 13.2), (4.2+t, y0-.16, 25.6), .035, IRON, 4)
        for k in range(24):
            m.wire((3.96, y0-.16, 13.6+.5*k), (4.44, y0-.16, 13.6+.5*k), .02, IRON)
        for k in range(6):
            x = -11+k*4.4
            m.wire((x, y1-.1, top), (x, y1+.8, top+.3), .02, IRON)
    m.box(x1+.35, y1-.45, 20.3, .7, .16, 4.7, RUST)
    for x in (-6.8, 6.6):
        m.column(x, 20.2, 23.9, .48, 1.62, RUST, 12 if m.detail else 6)
        m.column(x, 20.2, 25.52, .62, .38, IRON, 12 if m.detail else 6)
    for x in (-3.9, 5.3):
        m.light(x, y1+.7, 5.3, 4.0, "d8f0c8")


def build(m):
    front_block(m)
    hill_street(m)
    south_front(m)
    auditorium(m)
    stagehouse(m)
