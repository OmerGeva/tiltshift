"""108-110 Franklin Street, a paired 1861 store and loft in Tribeca East.

Local X runs along Franklin Street from west to east, local Y into the block.
"""
from art import ashlar, brick, glass, metal, rectangle, warm

PLACE = dict(name="108 Franklin Street", at=[-74.00578475, 40.71871231], angle=-31.21,
             group="building", view=[0, -13, 9.5, 20.25, 39, 34],
             anchor=[0, -8, 23], detail=70, replace=[[-.6, .5, 9, 20]])

W, FRONT, REAR = 7.61, -15, 12.3       # Half width and street / yard walls
DEPTH = .26                            # Window reveal
STONE = ashlar("d8be95")
TRIM = "bda57e"
SHADE = "a58e6b"
IRON = metal("747d72")
IRON_DARK = metal("5a635a")
IRON_LIGHT = metal("889084")
SASH = metal("51403a")
ROOF = "b6b3aa"
CORNICE = "8a7659"
WALL = brick("a08470")

# Floor bottom, sill, opening height. The storeys shorten with height.
FLOORS = [(5.0, 5.2, 3.05), (9.05, 9.75, 2.5), (12.85, 13.5, 2.35), (16.5, 17.1, 2.1)]
WALL_TOP = 20.6
BAY = 2*W/6
WIDTH = 1.28
RISE = .24
LIT = {(0, 1), (0, 4), (1, 0), (2, 3), (2, 5), (3, 1)}


def roof_z(y):
    """Lidar plane, 20.95 m at the street falling to about 19.4 m at the yard."""
    return 20.95 - .0575*(y-FRONT)


def sloped(m, x, w, y0, y1, h, tint):
    """A low coping that follows the fall of the roof."""
    a, b = x-w/2, x+w/2
    p, q = roof_z(y0), roof_z(y1)
    m.quad((a, y0, p+h), (b, y0, p+h), (b, y1, q+h), (a, y1, q+h), tint)
    m.quad((b, y0, p), (b, y1, q), (b, y1, q+h), (b, y0, p+h), tint)
    m.quad((a, y1, q), (a, y0, p), (a, y0, p+h), (a, y1, q+h), tint)
    m.quad((b, y1, q), (a, y1, q), (a, y1, q+h), (b, y1, q+h), tint)


def shell(m):
    a, b = roof_z(FRONT), roof_z(REAR)
    m.quad((W, FRONT, 0), (W, REAR, 0), (W, REAR, b), (W, FRONT, a), WALL)
    m.quad((-W, REAR, 0), (-W, FRONT, 0), (-W, FRONT, a), (-W, REAR, b), WALL)
    m.quad((W, REAR, 0), (-W, REAR, 0), (-W, REAR, b), (W, REAR, b), WALL)
    m.quad((-W, FRONT, a), (W, FRONT, a), (W, REAR, b), (-W, REAR, b), ROOF)
    # The facade stone turns the corner where a neighbor sits slightly back.
    end, z = FRONT+.6, WALL_TOP
    m.quad((W+.012, FRONT, 5), (W+.012, end, 5), (W+.012, end, z), (W+.012, FRONT, z), STONE)
    m.quad((-W-.012, end, 5), (-W-.012, FRONT, 5), (-W-.012, FRONT, z), (-W-.012, end, z), STONE)
    for x in (-W+.17, W-.17):
        sloped(m, x, .32, FRONT+.5, REAR, .28, "b3a998")


def upper_window(m, wall, floor, bay, top):
    """One segmental opening cut through the stone, with its pane set back."""
    base, sill, height = FLOORS[floor]
    s = (bay+.5)*BAY
    l, r = s-WIDTH/2, s+WIDTH/2
    head = sill+height
    n = 6 if m.detail else 4
    arch = [(l+WIDTH*i/n, head-RISE*(2*i/n-1)**2) for i in range(n+1)]

    def face(points, tint, out=0):
        m.quad(*[wall.pt(u, z, out) for u, z in points], tint)

    face([(l, base), (r, base), (r, sill), (l, sill)], STONE)
    for (u, z), (v, q) in zip(arch, arch[1:]):
        face([(u, z), (v, q), (v, top), (u, top)], STONE)
        m.quad(wall.pt(u, z, -DEPTH), wall.pt(v, q, -DEPTH),
               wall.pt(v, q), wall.pt(u, z), SHADE)
    spring = head-RISE
    m.quad(wall.pt(l, sill), wall.pt(l, sill, -DEPTH), wall.pt(l, spring, -DEPTH),
           wall.pt(l, spring), SHADE)
    m.quad(wall.pt(r, sill, -DEPTH), wall.pt(r, sill), wall.pt(r, spring),
           wall.pt(r, spring, -DEPTH), SHADE)
    m.quad(wall.pt(l, sill), wall.pt(r, sill), wall.pt(r, sill, -DEPTH),
           wall.pt(l, sill, -DEPTH), TRIM)

    # The sash is a dark field. Two panes sit in front of it.
    wall.panel(s, sill, WIDTH, height, SASH, -DEPTH)
    mid = sill + height*.5
    seed = (floor*31+bay*17) % 3
    pane = warm("8f8a78") if (floor, bay) in LIT else glass(("4b5a63", "5d6c74", "404e58")[seed])
    wall.panel(s, sill+.09, WIDTH-.2, height*.5-.13, pane, -DEPTH+.03)
    wall.panel(s, mid+.05, WIDTH-.2, height*.5-RISE-.07, pane, -DEPTH+.05)
    wall.box(s, sill-.17, WIDTH+.36, .2, .17, TRIM, .1)
    if not m.detail:
        return
    # Some four-over-four sashes survive toward the west end.
    if (bay == 0 and floor) or (floor, bay) == (1, 5):
        wall.panel(s, sill+.09, .05, height-RISE-.1, SASH, -DEPTH+.08)
        for z in (sill+height*.26, sill+height*.7):
            wall.panel(s, z, WIDTH-.2, .045, SASH, -DEPTH+.08)
    for side in (-1, 1):
        wall.box(s+side*(WIDTH/2-.05), sill-.36, .17, .13, .19, TRIM, .065)

    # Raised hood moulding, short ears and a projecting keystone.
    lift, band, out = .2, .13, .1
    hood = [(l-.13+(WIDTH+.26)*i/n, z+lift) for i, (_, z) in enumerate(arch)]
    for (u, z), (v, q) in zip(hood, hood[1:]):
        face([(u, z), (v, q), (v, q+band), (u, z+band)], TRIM, out)
        m.quad(wall.pt(u, z+band, out), wall.pt(v, q+band, out),
               wall.pt(v, q+band), wall.pt(u, z+band), TRIM)
        m.quad(wall.pt(u, z), wall.pt(v, q), wall.pt(v, q, out), wall.pt(u, z, out), SHADE)
    for side in (-1, 1):
        wall.box(s+side*(WIDTH/2+.17), spring+.02, .16, .1, .3, TRIM, .05)
    wall.box(s, head+.02, .22, .2, .44, TRIM, .1)


def upper_front(m, wall):
    for i in range(7):
        a = 0 if i == 0 else (i-.5)*BAY+WIDTH/2
        b = wall.length if i == 6 else (i+.5)*BAY-WIDTH/2
        wall.panel((a+b)/2, 5, b-a, WALL_TOP-5, STONE, 0)
    tops = [f[0] for f in FLOORS[1:]]+[WALL_TOP]
    for floor, top in enumerate(tops):
        for bay in range(6):
            upper_window(m, wall, floor, bay, top)


def cornice(m, wall):
    c, L = wall.length/2, wall.length
    wall.box(c, 20.17, L, .16, .12, TRIM, .08)
    wall.box(c, 20.6, L, .7, .26, SHADE, .1)
    wall.box(c, 20.86, L, 1.02, .34, CORNICE, .2, top="a39b8b")
    # A bracket at each end and a pair over the old party wall.
    for s in (.3, c-.38, c+.38, L-.3):
        wall.box(s, 19.98, .28, .34, .62, TRIM, .17)
        if m.detail:
            wall.box(s, 20.3, .34, .54, .32, TRIM, .27)
            wall.box(s, 19.76, .18, .2, .22, TRIM, .1)
    if m.detail:
        for i in range(38):
            s = .75+(L-1.5)*i/37
            if abs(s-c) > .65:
                wall.box(s, 20.44, .17, .3, .16, TRIM, .15)


def storefront(m, wall):
    """Six cast-iron bays, with a doubled pier where the two stores meet."""
    L, c = wall.length, wall.length/2
    back = -.42
    wall.panel(c, 0, L, 5, IRON_DARK, back)
    for bay in range(6):
        s, w = (bay+.5)*BAY, BAY-.36
        if bay == 0:                    # Exterior freight lift
            wall.panel(s, .12, w, 1.98, IRON_LIGHT, back+.05)
            wall.panel(s, 2.2, w-.12, 1.82, glass("7f8b8e"), back+.05)
            if m.detail:
                for j in range(1, 6):
                    wall.box(s, .12+j*.33, w, .05, .05, IRON_DARK, back+.08)
                for j in range(5):
                    wall.panel(s+(j/4-.5)*(w-.16), 2.2, .055, 1.82, IRON, back+.09)
                    wall.panel(s, 2.2+j*.44, w-.12, .055, IRON, back+.09)
        elif bay in (1, 4):             # Paired doors behind a transom
            wall.panel(s, .32, 1.74, 2.4, IRON_LIGHT if bay == 1 else IRON, back+.05)
            wall.panel(s, 2.95, w-.14, 1.04,
                       IRON if bay == 1 else glass("44535a"), back+.05)
            for side in (-1, 1):
                wall.panel(s+side*.43, 1.12 if bay == 1 else .95, .5,
                           1.4 if bay == 1 else 1.6, glass("33424a"), back+.09)
                if m.detail:
                    wall.panel(s+side*.43, .5, .5, .38, IRON_DARK, back+.09)
            if m.detail:
                wall.panel(s, .32, .035, 2.4, IRON_DARK, back+.1)
        else:                           # Show window, bulkhead and transom
            wall.panel(s, .3, w, .85, IRON, back+.05)
            wall.panel(s, 1.25, w-.14, 1.88,
                       warm("99917d") if bay == 5 else glass(("66757a", "56666d")[bay-2]),
                       back+.05)
            wall.panel(s, 3.24, w-.14, .8, glass("3e4d54"), back+.05)
            wall.box(s, 1.13, w, .16, .1, IRON_LIGHT, back+.09)
            if m.detail:
                wall.panel(s, .47, w-.5, .5, IRON_DARK, back+.08)
                wall.panel(s, .53, w-.62, .38, IRON, back+.1)
    piers = [.19, BAY, 2*BAY, c-.23, c+.23, 4*BAY, 5*BAY, L-.19]
    for s in piers:
        wall.box(s, 0, .34, .46, 4.1, IRON, -.19, top=False)
        if m.detail:
            wall.box(s, 0, .42, .54, .5, IRON, -.19)
            wall.box(s, 3.56, .4, .52, .1, IRON_LIGHT, -.19)
            wall.box(s, 3.7, .46, .58, .2, IRON_LIGHT, -.19)
            wall.box(s, 3.9, .54, .66, .2, IRON_LIGHT, -.19)
            wall.panel(s, .62, .16, 2.8, IRON_LIGHT, .065)
            wall.panel(s, 2.02, .29, .17, IRON_DARK, .1)       # Blank address plate
            for z in (.72, 1.72, 2.26, 3.1):
                wall.panel(s, z, .11, .22, IRON, .09)
    wall.box(c, 4.1, L, .62, .62, IRON, -.21, top=False)
    wall.box(c, 4.66, L, .85, .14, IRON_LIGHT, -.05)
    wall.box(c, 4.8, L, 1.0, .2, IRON_DARK, .02)
    for s in (.2, L-.2):
        wall.box(s, 4.12, .3, .36, .9, IRON_LIGHT, .16)
    # Stepped sidewalk vault with its metal and glass-lens cover.
    for a, b in ((BAY+.05, 9.0), (10.35, L-.1)):
        wall.box((a+b)/2, 0, b-a, 1.25, .16, "706d67", .55)
        wall.box((a+b)/2, .16, b-a, .78, .14, metal("77736b"), .3)


def fire_escape(m, wall):
    """Four balconies across the middle bays, joined by parallel stairs."""
    paint = metal("878c7e")
    left, right, out = 5.08, 10.18, 1.12
    levels = [5.12, 9.45, 13.2, 16.82]

    def bar(a, b, r=.035):
        m.beam(wall.pt(*a), wall.pt(*b), r, paint, 4)

    for k, z in enumerate(levels):
        slats = 5 if m.detail else 2
        for i in range(slats):
            wall.box((left+right)/2, z, right-left, .13 if m.detail else .2, .05,
                     paint, .14+(out-.2)*i/(slats-1))
        wall.box((left+right)/2, z-.07, right-left, .06, .18, paint, out)
        for top in (.95,) if not m.detail else (.5, .95):
            bar((left, z+top, out), (right, z+top, out), .024)
            for s in (left, right):
                bar((s, z+top, 0), (s, z+top, out), .024)
        for s in (left, right):
            bar((s, z, out), (s, z+.95, out), .028)
            bar((s, z-.85, .02), (s, z-.02, out-.1), .04)
        if m.detail:
            bar(((left+right)/2, z-.85, .02), ((left+right)/2, z-.02, out-.1), .04)
            for i in range(1, 26):
                s = left+(right-left)*i/26
                m.wire(wall.pt(s, z+.05, out), wall.pt(s, z+.95, out), .011, paint)
        if k == 3:
            continue
        up = levels[k+1]
        a, b = (6.35, z+.05), (9.05, up)
        for depth in (.45, .95):
            bar((*a, depth), (*b, depth), .055)
            if m.detail:
                bar((a[0], a[1]+.85, depth), (b[0], b[1]+.85, depth), .02)
        if m.detail:
            for i in range(1, 13):
                t = i/13
                wall.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, .2, .5, .03, paint, .7)
    # The counterbalanced street stair rests just above the storefront.
    for depth in (1.25, 1.75):
        bar((3.75, 5.5, depth), (9.7, 4.25, depth), .07)
    if m.detail:
        for i in range(1, 20):
            t = i/20
            wall.box(3.75+5.95*t, 5.5-1.25*t, .18, .5, .03, paint, 1.5)
        wall.box(9.55, 4.12, .5, .66, .3, paint, 1.5)
        for s in (8.0, 9.6):
            bar((s, 5.05, 1.05), (8.8, 4.0, .3), .05)


def rear(m):
    wall = m.wall((W, REAR), (-W, REAR))
    for floor, (_, sill, height) in enumerate([(0, 1.1, 2.4)]+FLOORS):
        for bay in range(6):
            s = (bay+.5)*BAY
            h = min(height, 2.15)
            pane = (warm("8f8a78") if (floor*5+bay*3) % 11 == 4
                    else glass(("46545d", "53636c")[(floor+bay) % 2]))
            wall.panel(s, sill, 1.3, h, SASH, .03)
            wall.panel(s, sill+.09, 1.12, h-.18, pane, .07)
            if m.detail:
                wall.panel(s, sill+h*.5-.03, 1.12, .07, SASH, .1)
                wall.box(s, sill-.13, 1.55, .16, .13, "a79e90", .08)
                wall.panel(s, sill+h, 1.5, .24, "8b5f4d", .05)
    # Low paving and the yard wall fill the back of the survey footprint.
    m.box(0, 13.6, 0, 2*W, 2.55, .5, "8f8b84", bottom=False)
    m.box(-.9, 15.2, 0, 2*W-1.9, .6, 2.1, WALL, bottom=False)


def roof(m):
    # Hipped housing over the freight lift, at the street corner.
    y = -12.8
    z = roof_z(y)
    m.box(-6.0, y, z-.12, 2.5, 2.4, 2.1, "a69a86", top=False, bottom=False)
    m.prism(rectangle(-6.0, y, 2.66, 2.56), z+1.98, z+2.75, metal("82796c"),
            roof=rectangle(-6.3, y, .5, .3))
    # Tall flue beside the old party wall.
    m.box(-.55, -11.2, roof_z(-11.2)-.1, .9, 1.0, 3.2, brick("ad9c86"), bottom=False,
          top="6e6963")
    # Stair housing on the east wall, rising toward the yard.
    x0, x1, y0, y1, y2 = 5.3, 7.4, -1.8, 1.9, 3.3
    p, q, r = roof_z(y0), roof_z(y1), roof_z(y2)
    side = "9a9c98"
    h0, h1 = p+.9, q+2.65
    m.quad((x0, y0, p), (x1, y0, p), (x1, y0, h0), (x0, y0, h0), side)
    m.quad((x0, y0, h0), (x1, y0, h0), (x1, y1, h1), (x0, y1, h1), metal("8f9492"))
    m.quad((x0, y1, h1), (x1, y1, h1), (x1, y2, h1), (x0, y2, h1), metal("8f9492"))
    m.quad((x1, y2, r), (x0, y2, r), (x0, y2, h1), (x1, y2, h1), side)
    m.quad((x1, y0, p), (x1, y1, q), (x1, y1, h1), (x1, y0, h0), side)
    m.quad((x1, y1, q), (x1, y2, r), (x1, y2, h1), (x1, y1, h1), side)
    m.quad((x0, y1, q), (x0, y0, p), (x0, y0, h0), (x0, y1, h1), side)
    m.quad((x0, y2, r), (x0, y1, q), (x0, y1, h1), (x0, y2, h1), side)
    slope = (h1-h0)/(y1-y0)
    for a, b in ((y0+.25, y0+1.75), (y0+1.95, y1-.2)):
        m.quad(*[(x, v, h0+slope*(v-y0)+.05) for x, v in
                 ((x0+.25, a), (x1-.25, a), (x1-.25, b), (x0+.25, b))], glass("66757b"))
    # Five condensers in a row, then flat hatches and skylights by eye.
    for i in range(5):
        x, y = 1.15+i*1.2, -8.7
        z = roof_z(y)
        m.box(x, y, z+.12, .92, .42, .95, "d5d6d1", bottom=False)
        if m.detail:
            wall = m.wall((x-.46, y-.21), (x+.46, y-.21))
            wall.panel(.46, z+.24, .66, .68, metal("6b7071"), .02)
            for side in (-.36, .36):
                m.box(x+side, y, z-.05, .08, .6, .17, "77736b", bottom=False)
    z = roof_z(-4.6)
    m.box(2.0, -4.6, z-.05, 1.15, 1.15, .3, "a9a69e", top=glass("39474e"), bottom=False)
    if m.detail:
        for x, y, w, d, h in ((1.6, -6.5, 2.0, .9, .14), (-4.9, 1.5, 1.0, 1.4, .16),
                              (.3, -1.0, .9, .8, .22), (-.6, 1.0, .8, .8, .28)):
            m.box(x, y, roof_z(y)-.03, w, d, h+.03, "b2afa7", top="bbb8b0", bottom=False)
        for x, y, h in ((1.3, 2.5, .55), (1.75, .75, .4), (2.0, 3.1, .5)):
            m.column(x, y, roof_z(y)-.05, .16, h, "d8d7d1", 8)


def build(m):
    wall = m.wall((-W, FRONT), (W, FRONT))
    shell(m)
    storefront(m, wall)
    upper_front(m, wall)
    cornice(m, wall)
    fire_escape(m, wall)
    rear(m)
    roof(m)
