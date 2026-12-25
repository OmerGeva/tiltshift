"""Two terracotta-framed slabs share a planted court between 21st and 22nd Streets.

+Y faces 22nd Street. Outline from the city footprint, elevations from the 2017
laser survey. Facade members are original and simplified.
"""
from art import brick, ceramic, glass, metal, pavers, warm, window

FOOT = [(-17.83, -31.94), (14.67, -31.94), (14.54, -2.42), (22.3, -2.4), (22.23, 27.88),
        (-20.24, 27.88), (-20.22, 3.68), (-17.98, 3.68)]
INNER = [(-17, -31), (13.8, -31), (13.8, -1.6), (21.5, -1.6), (21.5, 27), (-19.4, 27),
         (-19.4, 4.4), (-17, 4.4)]
PLACE = dict(name="7 West 21st Street", at=[-73.9911297, 40.7409481], angle=-29.1,
             group="building", order=210, detail=60, view=[-1, -9, 38, 18.5, 53, -10],
             anchor=[-1, -20, 67], replace=[INNER], clear=[INNER])

WHITE, GRAY = ceramic("e9e4d9"), ceramic("bbb5aa")
ZINC, STEEL, ALU = metal("767e82"), metal("44494c"), metal("8d9293")
PANE, SHOP = glass("4b6470"), glass("40535c")
SIDE, REAR = brick("b9b9b4"), brick("c6c4be")
DECK, STONE, GREEN = pavers("cbc5b9"), "bdb9b0", "6f8054"
SECOND, THIRD, SETBACK = 4.8, 9.05, 47.3
# Eighteen storeys: shop, second floor, thirteen typical floors, three set back.
TYPICAL = (SETBACK-THIRD)/13


def floors(roof):
    return ([SECOND, THIRD]+[THIRD+TYPICAL*i for i in range(1, 14)] +
            [SETBACK+(roof-SETBACK)*i/3 for i in (1, 2, 3)])


def pier(w, s, z, top, face, root, depth, tint):
    """Canted sides run back from a narrow outer face to the window plane."""
    f, r = face/2, root/2
    w.panel(s, z, face, top-z, tint, depth)
    w.model.quad(w.pt(s-r, z), w.pt(s-f, z, depth), w.pt(s-f, top, depth), w.pt(s-r, top), tint)
    w.model.quad(w.pt(s+f, z, depth), w.pt(s+r, z), w.pt(s+r, top), w.pt(s+f, top, depth), tint)


def lintel(w, z, face, root, depth, tint, a=0, b=None):
    b = w.length if b is None else b
    f, r = face/2, root/2
    w.panel((a+b)/2, z-f, b-a, face, tint, depth)
    w.model.quad(w.pt(a, z-r), w.pt(b, z-r), w.pt(b, z-f, depth), w.pt(a, z-f, depth), tint)
    w.model.quad(w.pt(a, z+f, depth), w.pt(b, z+f, depth), w.pt(b, z+r), w.pt(a, z+r), tint)


def occupied(i, j, seed):
    return (i*37+j*61+i*j*13+seed) % 17 < 4


def street(m, w, zs, groups, base, dark_top, seed):
    """groups holds (bay count, bay width, panes). Major piers divide them."""
    bays, minor, major, s = [], [], [0.], 0.
    for n, step, panes in groups:
        for i in range(n):
            bays.append((s+step/2, step, panes))
            s += step
            if i < n-1:
                minor.append(s)
        major.append(s)
    top = zs[-1]
    w.panel(w.length/2, SECOND, w.length, top-SECOND, PANE, 0)
    # Leave the second floor to each street's own base composition.
    for k in range(1, len(zs)-1):
        z, high = zs[k], zs[k+1]
        for i, (x, step, panes) in enumerate(bays):
            if occupied(i, k, seed):
                w.panel(x, z+.28, step-.62, high-z-.56, window("6d8590"), .03)
    split = [(THIRD, zs[base], GRAY), (zs[base], SETBACK, WHITE)]
    split += ([(SETBACK, zs[-2], WHITE), (zs[-2], top, ZINC)] if dark_top
              else [(SETBACK, top, WHITE)])
    for a, b, tint in split:
        d = .5 if tint is GRAY else .37
        for x in minor:
            pier(w, x, a, b, .17, .68, d+.012, tint)
        for x in major[1:-1]:
            pier(w, x, a, b, .52, 1.12, d+.03, tint)
        for x in (.2, w.length-.2):
            w.box(x, a, .4, d+.03, b-a, tint, (d+.03)/2)
    for k, z in enumerate(zs[1:-1], 1):
        tint = GRAY if k <= base else WHITE
        if dark_top and k == len(zs)-2:
            tint = ZINC
        heavy = k in (1, base) or abs(z-SETBACK) < .01
        lintel(w, z, .46 if heavy else .17, 1.02 if heavy else .62,
               (.56 if heavy else .5) if tint is GRAY else (.45 if heavy else .37), tint)
    if m.detail:
        for x, step, panes in bays:
            for p in range(1, panes):
                w.panel(x+step*(p/panes-.5), THIRD, .09, top-THIRD, STEEL, .06)
        # A narrow dark reveal at the root of each pier.
        for x in minor+major[1:-1]:
            half = .34 if x in minor else .56
            for q in (-half-.045, half+.045):
                w.panel(x+q, THIRD, .09, top-THIRD, STEEL, .05)
    return major


def cornice(m, w, z, top, out, tint):
    """A plain sloping cap, without applied ornament."""
    n = w.length
    m.quad(w.pt(0, z), w.pt(n, z), w.pt(n, top-.34, out), w.pt(0, top-.34, out), tint)
    w.panel(n/2, top-.34, n, .34, tint, out)
    m.quad(w.pt(0, top, out), w.pt(n, top, out), w.pt(n, top, -.32), w.pt(0, top, -.32), tint)
    for x, flip in ((0, False), (n, True)):
        tri = [w.pt(x, z), w.pt(x, top-.34, out), w.pt(x, top, out), w.pt(x, top, -.02)]
        m.quad(*(tri[::-1] if flip else tri), tint)


def court_wall(m, w, z, top, count, bays, seed):
    w.panel(w.length/2, z, w.length, top-z, PANE, 0)
    step, h = w.length/bays, (top-z)/count
    for k in range(count):
        for i in range(bays):
            if occupied(i, k, seed):
                w.panel((i+.5)*step, z+k*h+.3, step-1.35, h-.5, window("71868c"), .03)
    for i in range(bays+1):
        x = min(max(i*step, .6), w.length-.6)
        w.panel(x, z, 1.2, top-z, REAR, .11)
        if m.detail and i < bays:
            for p in (-.17, .17):
                w.panel((i+.5+p)*step, z, .1, top-z, STEEL, .06)
    for k in range(count+1):
        y = min(max(z+k*h, z+.2), top-.2)
        if m.detail:
            w.box(w.length/2, y-.2, w.length, .2, .4, STEEL, .1)
        else:
            w.panel(w.length/2, y-.2, w.length, .4, STEEL, .2)


def railing(m, w, z, out=-.25):
    if not m.detail:
        return
    w.box(w.length/2, z+1.05, w.length, .06, .06, STEEL, out)
    n = max(2, round(w.length/2.4))
    for i in range(n+1):
        w.panel(.05+(w.length-.1)*i/n, z, .05, 1.05, STEEL, out)


def parapet(m, x0, x1, y0, y1, z, tint):
    x, y = (x0+x1)/2, (y0+y1)/2
    for v in (y0+.15, y1-.15):
        m.box(x, v, z, x1-x0, .3, .75, tint, bottom=False)
    for u in (x0+.15, x1-.15):
        m.box(u, y, z, .3, y1-y0-.6, .75, tint, bottom=False)


def block(m, x0, x1, y0, y1, z, top, side="96958f", cap="b9b7b0"):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, side, top=cap, bottom=False)


def shell(m, x0, x1, low, high, roof, north):
    """low is the full depth and high the upper three floors, as (rear, front)."""
    rear, front = low[0], low[1]
    a, b = sorted((rear, front))
    ring = [(x0, a), (x1, a), (x1, b), (x0, b)]
    for i, w in enumerate(m.walls(ring)):
        if i % 2:
            w.panel(w.length/2, -2, w.length, SETBACK+2, SIDE, 0)
    c, d = sorted((high, front))
    upper = [(x0, c), (x1, c), (x1, d), (x0, d)]
    for i, w in enumerate(m.walls(upper)):
        if i % 2:
            w.panel(w.length/2, SETBACK, w.length, roof-SETBACK, SIDE, 0)
    e, f = sorted((rear, high))
    m.cap([(x0, e), (x1, e), (x1, f), (x0, f)], SETBACK, DECK)
    m.cap(upper, roof, DECK)
    parapet(m, x0, x1, c, d, roof, "c4c4bf")
    for z, y in ((SETBACK, rear), (roof+.75, high)):
        railing(m, m.wall((x1, y), (x0, y)) if north is False else m.wall((x0, y), (x1, y)), z)


def build(m):
    north_wing(m)
    south_wing(m)
    courtyard(m)


def north_wing(m):
    x0, x1, front, roof = -20.23, 22.23, 27.5, 56.6
    shell(m, x0, x1, (6.2, front), 9.3, roof, True)
    w = m.wall((x1, front), (x0, front))
    wide, narrow = 3.15, (w.length-6*3.15)/12
    zs = floors(roof)
    street(m, w, zs, [(3, wide, 2), (12, narrow, 1), (3, wide, 2)], 2, True, 5)
    cornice(m, w, roof-.35, roof+1.05, .82, ZINC)
    # Two-storey base. The spacing below the third floor is estimated.
    w.panel(w.length/2, -2, w.length, THIRD+2, SHOP, 0)
    stops = [0, 3*wide, 3*wide+3*narrow, 3*wide+9*narrow, 3*wide+12*narrow, w.length]
    for i, s in enumerate(stops):
        x = min(max(s, .42), w.length-.42)
        pier(w, x, -2, THIRD, .55, 1.1, .56, GRAY)
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        mid, wd = (a+b)/2, b-a-1.12
        w.panel(mid, 3.6, wd, .85, ALU, .06)
        lintel(w, SECOND, .24, .6, .45, ALU, a+.5, b-.5)
        n = max(2, round(wd/1.75))
        for j in range(n):
            x = a+.56+wd*(j+.5)/n
            if i != 2 and (j*3+i) % 5 < 2:
                w.panel(x, .5, wd/n-.14, 2.95, warm("66777a"), .035)
            if i != 2 and (j*2+i) % 7 == 1:
                w.panel(x, 5.35, wd/n-.14, 3.1, window("6d8590"), .035)
            if m.detail and j:
                w.panel(a+.56+wd*j/n, 0, .1, THIRD-.4, STEEL, .07)
        if i == 2:
            # Shallow metal bay windows span the middle of the base.
            for q in (-.25, .25):
                c, bw = mid+q*wd, wd/2-.5
                w.box(c, SECOND+.3, bw, .5, 3.65, SHOP, .25, ALU)
                for z in (SECOND+.25, 8.55):
                    w.box(c, z, bw+.14, .6, .2, ALU, .3)
                if m.detail:
                    for p in (-.5, -.17, .17, .5):
                        w.panel(c+p*(bw-.1), SECOND+.45, .1, 3.5, ALU, .53)
            for q in (-.13, .13):
                w.panel(mid+q*wd, .1, 1.6, 3.2, warm("8f7d61"), .08)
            m.light(*w.xy(mid, 1.6), 3.1, 5, "ffd6a0")
    # Roof terrace, screened tower and stair heads.
    z = roof
    ring = [(-18.9, 9.7), (-6.9, 9.7), (-6.9, 18.9), (-18.9, 18.9)]
    well = [(-14.6, 10), (-7.2, 10), (-7.2, 17), (-14.6, 17)]
    m.sides(ring, z, ring, 64.9, "96958f")
    m.cap(ring, 64.9, "b9b7b0", [well[::-1]])
    m.sides(well[::-1], 60.5, well[::-1], 64.9, "85868a")
    m.cap(well, 60.5, "85868a")
    block(m, -13.8, -8.2, 10.7, 16.1, 60.5, 63.4, "a8adaf", "b8bcbc")
    fans(m, [(-11, 12.05), (-11, 14.75)], 63.4)
    block(m, -6.9, .9, 13.8, 19.1, z, 66.05)
    block(m, .9, 5.8, 13.6, 19, z, 63.95, "a09f99", "c1bfb8")
    block(m, -6.6, 1.6, 10.4, 12.9, z, 59.4, "9ca1a2", "b4b8b7")
    block(m, 18.2, 21.6, 12.9, 18.8, z, 59.46)
    beds = [(-17.3, 25.4, 1.3, .8), (-9.2, 24.2, 2.2, 1.1), (-4.5, 24.3, 1, .8),
            (.2, 23.4, 1.7, 2.1), (7.8, 19.2, 2.1, 1.5), (10.9, 17.3, 2.1, 1.7), (3.8, 11.6, 1.2, 1)]
    for i, (x, y, a, b) in enumerate(beds):
        bed(m, x, y, a, b, z, i)
    if m.detail:
        m.tree(8.2, 19, z+.4, 3.4)
        m.tree(10.8, 17.5, z+.4, 3.8)
        m.tree(.3, 23.3, z+.4, 2.8)
        for i in range(9):
            m.box(6.2+i*1.55, 25.3, z, .65, 1.75, .36, "e1ddd2", bottom=False)
        for i in range(5):
            m.box(9.6+i*1.65, 11.4, z, .65, 1.75, .36, "e1ddd2", bottom=False)


def south_wing(m):
    x0, x1, front, roof = -17.9, 14.6, -31.5, 57.1
    shell(m, x0, x1, (-9.9, front), -12.9, roof, False)
    w = m.wall((x0, front), (x1, front))
    end = 4.5
    narrow = (w.length-2*end)/15
    major = street(m, w, floors(roof), [(1, end, 3), (5, narrow, 1), (5, narrow, 1),
                                       (5, narrow, 1), (1, end, 3)], 3, False, 11)
    cornice(m, w, roof-.35, roof+.8, .56, WHITE)
    w.panel(w.length/2, -2, w.length, THIRD+2, SHOP, 0)
    for i, s in enumerate(major):
        x = min(max(s, .32), w.length-.32)
        pier(w, x, -2, THIRD, .52, 1.12, .56, GRAY)
        if m.detail:
            w.box(x, -2, .62, .62, 2.85, "8d8a85", .31)
    lintel(w, SECOND, .3, .75, .5, GRAY)
    for i, (a, b) in enumerate(zip(major, major[1:])):
        mid, wd = (a+b)/2, b-a-1.12
        w.panel(mid, 3.35, wd, 1.1, ALU, .06)
        n = 3 if i in (0, 4) else 5
        for j in range(n):
            x = a+.56+wd*(j+.5)/n
            if i == 2 or (i*3+j) % 5 == 1:
                w.panel(x, .3, wd/n-.12, 2.95, warm("6d736e"), .035)
            if (i*5+j*3) % 11 == 2:
                w.panel(x, 5.3, wd/n-.12, 3.2, window("6d8590"), .035)
            if m.detail and j:
                w.panel(a+.56+wd*j/n, 0, .1, THIRD-.4, STEEL, .07)
        if n == 5:
            # The second floor pairs broad windows around one narrow light.
            for q in (.4, .6):
                pier(w, a+(b-a)*q, SECOND, THIRD, .17, .6, .5, GRAY)
    mid = w.length/2
    w.box(mid, 4.42, major[3]-major[2]-.5, 1.3, .24, ALU, .65)
    m.light(*w.xy(mid, 1.8), 3.2, 5.5, "ffd6a0")
    # One column of small lot-line windows rises above the low neighbor.
    side = m.wall((x1, front), (x1, -9.9))
    zs = floors(roof)
    for k in range(5, 17):
        z = zs[k]+.85
        w2 = window("6d8590") if k % 5 == 2 else glass("33444d")
        if m.detail:
            side.panel(6.2, z-.1, 1.4, 1.5, STEEL, .02)
        side.panel(6.2, z, 1.2, 1.3, w2, .045)
    # Mechanical floor, terrace paving and planted border.
    z = roof
    block(m, -17.4, -3.4, -23.4, -18.6, z, 66.68)
    block(m, -17.4, -7.3, -18.6, -17.3, z, 66.68)
    tier = [(-17.4, -17.3), (-7.3, -17.3), (-7.3, -18.6), (-3.4, -18.6), (-3.4, -13.5), (-17.4, -13.5)]
    m.prism(tier, z, 61.86, "96958f", "b9b7b0")
    m.box(-12.4, -20.6, 66.68, 1.6, 1.3, .35, "8e8f8c", bottom=False)
    block(m, 11.2, 14.2, -23, -17.4, z, 60, "a09f99", "c1bfb8")
    block(m, 11.6, 14.2, -17.4, -13.9, z, 58.3, "9ca1a2", "b4b8b7")
    block(m, -15.2, -10.4, -29.4, -27, z, 59.5, "a8adaf", "b8bcbc")
    fans(m, [(-14, -28.2), (-11.6, -28.2)], 59.5, .85)
    for x in (-8.5, -6.6, -4.7):
        block(m, x-.65, x+.65, -28.8, -24.4, z, 59.25, "b9bcba", "d0d2cf")
    for a, b, c, d in ((-17.4, 14.1, -31.1, -29.9), (-2.9, 11, -14.7, -13.4), (12.7, 14.1, -29.9, -23.4)):
        block(m, a, b, c, d, z, z+.32, STONE, GREEN)
    if m.detail:
        for x, y in ((2, -17), (8.4, -18.6), (4.8, -21)):
            m.box(x, y, z, 1.4, .9, .55, "8e7659", bottom=False)
        for i in range(6):
            m.box(1+i*1.55, -26.6, z, .65, 1.75, .36, "e1ddd2", bottom=False)


def fans(m, places, z, r=1.12):
    for x, y in places:
        m.column(x, y, z, r, .3, "8d9496", 14 if m.detail else 8, cap="394044")
        if m.detail:
            for a in (0, 1.05, 2.1):
                m.box(x, y, z+.31, r*1.75, .2, .05, "aab1b1", a, bottom=False)


def bed(m, x, y, a, b, z, seed):
    """Loose faceted planters, invented within the observed planting areas."""
    shape = [(1, .2), (.45, .95), (-.5, .8), (-1, .1), (-.55, -.85), (.5, -.75)]
    if seed % 2:
        shape = [(-v, w) for v, w in shape[::-1]]
    ring = [(x+a*u, y+b*v) for u, v in shape]
    m.prism(ring, z, z+.42, STONE, cap=GREEN)
    if m.detail:
        for u, v in ((-.4, .1), (.35, -.05)):
            m.ellipsoid(x+u*a, y+v*b, z+.5, a*.36, b*.42, .42, "62774a", 7, 4)


def courtyard(m):
    z = SECOND
    outer = [(-17.95, -9.9), (14.58, -9.9), (14.54, -2.42), (22.23, -2.4), (22.23, 6.2),
             (-20.23, 6.2), (-20.22, 3.68), (-17.98, 3.68)]
    sunken = [(-11.2, -8.3), (-4.2, -8.3), (-4.2, 1.9), (-11.2, 1.9)]
    m.sides(outer, -2, outer, z, SIDE)
    m.cap(outer, z, DECK, [sunken[::-1]])
    m.sides(sunken[::-1], 1.1, sunken[::-1], z, "c2bfb7")
    m.cap(sunken, 1.1, STONE)
    court_wall(m, m.wall((-20.23, 6.2), (22.23, 6.2)), z, SETBACK, 14, 11, 3)
    court_wall(m, m.wall((-20.23, 9.3), (22.23, 9.3)), SETBACK, 56.6, 3, 11, 8)
    court_wall(m, m.wall((14.6, -9.9), (-17.9, -9.9)), z, SETBACK, 14, 8, 6)
    court_wall(m, m.wall((14.6, -12.9), (-17.9, -12.9)), SETBACK, 57.1, 3, 8, 1)
    # A two-level glazed lounge faces the sunken garden.
    block(m, -4.2, 3.4, -8.5, -2.2, z, 7.92, STEEL, "8f9291")
    west = m.wall((-4.2, 1.9), (-4.2, -8.3))
    west.panel(5.1, 1.3, 9.9, 3, SHOP, .04)
    west.panel(7.1, z+.25, 5.9, 2.3, SHOP, .04)
    west.panel(8, 1.4, 1.5, 2.8, warm("8b7b61"), .07)
    for w in m.walls([(-4.2, -8.5), (3.4, -8.5), (3.4, -2.2), (-4.2, -2.2)])[1:3]:
        w.panel(w.length/2, z+.2, w.length-.5, 2.35, SHOP, .04)
        if m.detail:
            for i in range(1, 4):
                w.panel(w.length*i/4, z+.2, .1, 2.35, STEEL, .07)
    if m.detail:
        for i in range(8):
            west.panel(.3+9.6*i/7, 1.2, .1, 6.3 if i > 2 else 3.3, STEEL, .09)
    # Sloped glazing continues the second-floor lounge along the south wing.
    s = m.wall((14.6, -9.9), (-17.9, -9.9))
    n = s.length
    s.panel(n/2, z, n, 2.6, SHOP, 1.35)
    m.quad(s.pt(0, 7.4, 1.35), s.pt(n, 7.4, 1.35), s.pt(n, 8.3, .2), s.pt(0, 8.3, .2), glass("5c747d"))
    if m.detail:
        for i in range(17):
            s.panel(.06+(n-.12)*i/16, z, .1, 2.6, STEEL, 1.38)
    # Private terraces, screens and planting.
    m.box(1, 2.7, z, 42, .08, 2.25, "777e7e", bottom=False)
    for i, (x, y, a, b) in enumerate([(5.5, .6, 4, 1.4), (12.2, .3, 3.2, 1.7), (17.8, .2, 2.7, 1.6),
                                      (-15.2, .2, 1.8, 2), (-15, -5.4, 1.6, 2)]):
        bed(m, x, y, a, b, z, i)
    for y in (-6.7, -3.2, .3):
        block(m, -10.5, -6.1, y-.9, y+.9, 1.1, 1.6, STONE, GREEN)
    for x, y, h in ((6.6, .7, 4.8), (12.8, .3, 5.4), (-15.2, .3, 4.6), (18, .2, 4.4)):
        m.tree(x, y, z+.4, h)
