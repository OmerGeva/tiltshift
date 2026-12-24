"""122 Hudson Street, at North Moore Street. An arcaded 1897-98 brick loft."""
from math import cos, pi, sqrt
from zlib import crc32
from art import ashlar, brick, glass, metal, rectangle, warm, window

X, Y = 13.515, 4.975      # footprint half extents, Hudson front at -X
PLACE = dict(name="122 Hudson Street", at=[-74.00825268, 40.72006369], angle=-7.479,
             group="building", view=[0, 0, 10.5, 19.6, 49, 33],
             anchor=[0, 0, 25], detail=60,
             replace=[[[-X+.6, -Y+.6], [X-.6, -Y+.6], [X-.6, Y-.6], [-X+.6, Y-.6]]])

BRICK = brick("d0a883")
REDDISH = brick("9b6650")
PLAIN = brick("b08763")
TERRA = "a2755e"
IRON = "c9c6ba"
IRON_DARK = "a9a89f"
GREEN = "9db192"
GRANITE = ashlar("c3bcb0")
FRIEZE = "7f9d88"
CORNICE = metal("4d6c5b")
CORNICE_TOP = "73897b"
ESCAPE = "aca696"
STEEL = metal("8d9293")
DECK = "8b8a86"

RECESS = .3
BASE = 4.95               # top of the shop entablature
FLOOR = 3.52              # storeys two to five
FIFTH = BASE + 3*FLOOR
CROWN = 17.95             # top of the arched windows
BELT = 18.7
ROOF = 21.8
TOP = 23.4                # cornice, 2017 survey
PANES = ("3f5253", "4a5d5e", "354748")

# Bays as (centre, width) along each wall. Hudson runs north to south.
WEST = [(2.45, 3.0), (6.45, 3.0)]
SOUTH = [(4.1, 3.75), (9.25, 3.65), (14.4, 3.65), (19.5, 3.6), (24.3, 3.3)]


def pane(side, bay, floor, part):
    n = crc32(f"{side}/{bay}/{floor}/{part}".encode()) >> 7
    if n % 100 < 13:
        return warm("6b7770")
    if n % 100 < 16:
        return window("66777a")
    return glass(PANES[n % 3])


def curve(width, crown, u):
    r = width/2
    return crown - r + sqrt(max(0, r*r-u*u))


def strip(m, wall, c, u, v, low, high, out, paint):
    """A facade strip with separate lower and upper outlines at both ends."""
    m.quad(wall.pt(c+u, low(u), out), wall.pt(c+v, low(v), out),
           wall.pt(c+v, high(v), out), wall.pt(c+u, high(u), out), paint)


def spandrel(m, wall, c, width, left, right):
    """Brick around one arch, flush with the piers, and its shadowed soffit."""
    n = 14 if m.detail else 8
    r = width/2
    spring = CROWN - r
    us = [-r*cos(pi*i/n) for i in range(n+1)]
    for u, v in zip(us, us[1:]):
        strip(m, wall, c, u, v, lambda t: curve(width, CROWN, t),
              lambda t: BELT, 0, BRICK)
        a, b = curve(width, CROWN, u), curve(width, CROWN, v)
        m.quad(wall.pt(c+u, a, -RECESS), wall.pt(c+v, b, -RECESS),
               wall.pt(c+v, b, 0), wall.pt(c+u, a, 0), TERRA)
    for a, b in ((left, c-r), (c+r, right)):
        wall.panel((a+b)/2, spring, b-a, BELT-spring, BRICK, 0)
    ring(m, wall, c, r+.02, .3, spring, .07, n)


def ring(m, wall, c, r, band, spring, out, n):
    """A flat moulded hood around an arch."""
    pts = [(cos(pi*i/n), sqrt(max(0, 1-cos(pi*i/n)**2))) for i in range(n+1)]
    for (a, b), (d, e) in zip(pts, pts[1:]):
        m.quad(wall.pt(c+r*a, spring+r*b, out), wall.pt(c+(r+band)*a, spring+(r+band)*b, out),
               wall.pt(c+(r+band)*d, spring+(r+band)*e, out), wall.pt(c+r*d, spring+r*e, out), TERRA)
        if m.detail:
            m.quad(wall.pt(c+(r+band)*a, spring+(r+band)*b, 0),
                   wall.pt(c+(r+band)*d, spring+(r+band)*e, 0),
                   wall.pt(c+(r+band)*d, spring+(r+band)*e, out),
                   wall.pt(c+(r+band)*a, spring+(r+band)*b, out), TERRA)


def sash(m, wall, s, z, w, h, paint, out):
    if m.detail:
        wall.panel(s, z, w, h, GREEN, out)
        wall.panel(s, z+.08, w-.16, h-.14, paint, out+.02)
        wall.panel(s, z+h*.5, w-.12, .07, GREEN, out+.04)
    else:
        wall.panel(s, z, w-.08, h, paint, out+.02)


def group(m, wall, side, bay, c, w, floor):
    """Three sashes under an iron lintel. The end bay has a bricked centre."""
    z = BASE + (floor-2)*FLOOR
    sill, head = z+(.35 if floor == 2 else .72), z+2.95
    cell = w/3
    blind = side == 1 and bay == 4
    for j in (-1, 0, 1):
        if blind and j == 0:
            continue
        sash(m, wall, c+j*cell, sill, cell-.1, head-sill, pane(side, bay, floor, j+1), -RECESS+.03)
    for j in (-.5, .5):
        s = c+j*cell
        if m.detail:
            wall.box(s, sill, .19, .16, head-sill-.14, IRON, -RECESS+.1)
            wall.box(s, head-.16, .3, .22, .16, IRON, -RECESS+.12)
        else:
            wall.panel(s, sill, .2, head-sill, IRON, -RECESS+.11)
    if m.detail:
        wall.box(c, head, w, .2, .42, IRON, -RECESS+.1)
        wall.box(c, head+.36, w, .3, .09, IRON, -RECESS+.15)
        wall.box(c, sill-.17, w, .26, .17, IRON_DARK, -RECESS+.13)
    else:
        wall.panel(c, head, w, .44, IRON, -RECESS+.12)
        wall.panel(c, sill-.17, w, .17, IRON_DARK, -RECESS+.12)


def arched(m, wall, side, bay, c, w):
    """The fifth storey, one broad arch divided by two colonnettes."""
    z = FIFTH + .3
    cell = w/3
    n = 4 if m.detail else 3
    blind = side == 1 and bay == 4
    for j in (-1, 0, 1):
        if blind and j == 0:
            continue
        a, b = (j-.5)*cell, (j+.5)*cell
        paint = pane(side, bay, 5, j+1)
        us = [a+(b-a)*i/n for i in range(n+1)]
        for u, v in zip(us, us[1:]):
            strip(m, wall, c, u, v, lambda t: z, lambda t: curve(w, CROWN, t),
                  -RECESS+.05, paint)
        if m.detail:
            h = min(curve(w, CROWN, a), curve(w, CROWN, b))-z
            wall.panel(c+(a+b)/2, z+.95, cell-.1, .08, GREEN, -RECESS+.08)
            if h > .8:
                wall.panel(c+(a+b)/2, z, cell-.1, .09, GREEN, -RECESS+.08)
    for j in (-.5, .5):
        h = curve(w, CROWN, j*cell)-z
        if m.detail:
            wall.box(c+j*cell, z, .19, .16, h, IRON, -RECESS+.1)
        else:
            wall.panel(c+j*cell, z, .2, h, IRON, -RECESS+.11)
    if m.detail:
        wall.box(c, z-.18, w, .26, .18, IRON_DARK, -RECESS+.13)
    else:
        wall.panel(c, z-.18, w, .18, IRON_DARK, -RECESS+.12)


def attic(m, wall, side, bay, c, w):
    """Trebled small arches with linked terracotta hoods."""
    pitch = w/3 * .98
    z, spring, r = BELT+.62, BELT+1.88, .4
    for j in (-1, 0, 1):
        s = c+j*pitch
        paint = pane(side, bay, 6, j+1)
        if m.detail:
            wall.arch(s, z, 2*r, spring+r-z, GREEN, .02, 8)
            wall.arch(s, z+.07, 2*r-.14, spring+r-z-.14, paint, .035, 8)
            wall.panel(s, z+.75, 2*r-.1, .06, GREEN, .05)
        else:
            wall.arch(s, z, 2*r, spring+r-z, paint, .035, 4)
        ring(m, wall, s, r+.02, .17, spring, .09, 8 if m.detail else 4)
    if m.detail:
        wall.box(c, z-.13, w+.1, .15, .13, TERRA, .07)
        for j in (-1.5, -.5, .5, 1.5):
            wall.box(c+j*pitch, spring-.17, .32, .15, .17, TERRA, .07)


def shop(m, wall, side, bay, c, w):
    """Painted iron shopfront between the striped granite piers."""
    out = -.55
    wall.panel(c, 0, w, 4.0, IRON, out+.02)
    dock = side == 1 and bay == 4
    if dock:
        wall.panel(c, .25, w-.4, 3.1, metal("59615c"), out+.06)
        if m.detail:
            for i in range(6):
                wall.panel(c, .65+i*.45, w-.4, .05, metal("7b837d"), out+.08)
        return
    door = (side == 0 and bay == 0) or (side == 1 and bay == 3)
    for j in (-1, 1):
        s, cell = c+j*w/4, w/2-.26
        paint = warm("8f9384") if (bay+side+j) % 4 == 0 else glass("40514e")
        entry = door and j == -1
        low = .12 if entry else .78
        if m.detail:
            wall.panel(s, low, cell, 2.75-low, GREEN, out+.05)
            wall.panel(s, 2.9, cell, .92, GREEN, out+.05)
            if entry:
                wall.panel(s, .12, cell-.3, 2.5, "ddd8ca", out+.08)
                wall.panel(s, 1.05, cell-.75, 1.35, glass("43534f"), out+.1)
            wall.panel(s, 2.98, cell-.16, .76, glass("66736b"), out+.08)
            if not entry:
                wall.panel(s, .15, cell, .5, IRON_DARK, out+.05)
        if not entry:
            wall.panel(s, low+.08, cell-.16, 2.59-low, paint, out+.08)
        elif not m.detail:
            wall.panel(s, low, cell-.1, 2.55, glass("5b6963"), out+.08)
    if m.detail:
        x, y = wall.xy(c, out+.2)
        m.column(x, y, 0, .13, 3.75, IRON, 8, cap=False)
        m.box(x, y, 3.7, .4, .4, .3, IRON, wall.angle, bottom=False)


def escape(m, wall, c):
    """North Moore Street fire balconies, one per upper storey."""
    w, deep = 3.7, 1.0
    levels = [BASE+.25+i*FLOOR for i in range(4)] + [BELT+.45]
    for i, z in enumerate(levels):
        wall.box(c, z, w, deep, .07, ESCAPE, deep/2+.08)
        if not m.detail:
            wall.box(c, z+.82, w, .07, .1, ESCAPE, deep+.05)
            continue
        corners = [wall.xy(c-w/2, .1), wall.xy(c-w/2, deep+.05),
                   wall.xy(c+w/2, deep+.05), wall.xy(c+w/2, .1)]
        for h in (.12, .9):
            m.rail([(*p, z+h) for p in corners], .03, ESCAPE, 4)
        for j in range(13):
            s = c-w/2+j*w/12
            m.beam(wall.pt(s, z+.07, deep+.05), wall.pt(s, z+.9, deep+.05), .016, ESCAPE, 3)
        for j in range(6):       # scrolled panels reduced to paired diagonals
            s = c-w/2+(j+.5)*w/6
            k = w/12*(1 if j % 2 else -1)
            m.beam(wall.pt(s-k, z+.15, deep+.06), wall.pt(s+k, z+.87, deep+.06), .018, ESCAPE, 3)
        for s in (c-w*.42, c+w*.42):
            m.beam(wall.pt(s, z-.6, .02), wall.pt(s, z, deep), .03, ESCAPE, 4)
        if i:
            below = levels[i-1]
            for d in (.42, .8):
                m.beam(wall.pt(c-.9, below+.07, d), wall.pt(c+.7, z, d), .032, ESCAPE, 4)
            for j in range(1, 11):
                t = j/11
                q = below+.07+(z-below-.07)*t
                m.beam(wall.pt(c-.9+1.6*t, q, .42), wall.pt(c-.9+1.6*t, q, .8), .022, ESCAPE, 3)
    if m.detail:                 # drop ladder, stowed above the pavement
        for d in (-.18, .18):
            m.beam(wall.pt(c-1.3+d, 2.7, 1.13), wall.pt(c-1.3+d, BASE+1.3, 1.13), .025, ESCAPE, 4)
        for j in range(9):
            m.beam(wall.pt(c-1.48, 2.9+j*.36, 1.13), wall.pt(c-1.12, 2.9+j*.36, 1.13), .018, ESCAPE, 3)


def street_ring(out, back=.3):
    """An L along the two street fronts, ending at the party walls."""
    return [(-X-out, -Y-out), (X, -Y-out), (X, -Y+back),
            (-X+back, -Y+back), (-X+back, Y), (-X-out, Y)]


def full_ring(out):
    return [(-X-out, -Y-out), (X-.02, -Y-out), (X-.02, Y-.02), (-X-out, Y-.02)]


def roof(m):
    # Low masonry curbs on the two party walls.
    m.box(-.1, Y-.15, ROOF, 2*X-.7, .26, .35, PLAIN, bottom=False)
    m.box(X-.15, .15, ROOF, .26, 2*Y-.9, .4, PLAIN, bottom=False)
    # Steel dunnage and condensers over the eastern third.
    x0, x1, y0, y1 = 5.0, 9.3, -3.75, 3.0
    for y in (y0, -1.5, .75, y1):
        m.box((x0+x1)/2, y, ROOF+1.12, x1-x0, .14, .2, STEEL)
    for x in (x0, 7.15, x1):
        m.box(x, (y0+y1)/2, ROOF+1.0, .14, y1-y0, .14, STEEL)
        for y in (y0, y1):
            m.box(x, y, ROOF, .14, .14, 1.05, STEEL, bottom=False, top=False)
    for x, y in ((5.9, -2.7), (5.9, -1.0), (8.1, -2.4), (8.1, .1)):
        m.box(x, y, ROOF+.3, .95, .85, .95, "b9bbb6")
        if m.detail:
            m.column(x, y, ROOF+1.25, .33, .05, "4b5150", 10)
    m.box(9.35, 3.65, ROOF, 1.7, 1.25, 1.2, "aeb0ab", bottom=False)
    # Hipped enclosure behind the cornice at the east end.
    hut = rectangle(12.05, -3.75, 2.75, 1.85)
    m.prism(hut, ROOF, 24.0, "777a78", cap=False)
    m.prism(rectangle(12.05, -3.75, 2.75, 1.85), 24.0, 24.5, metal("596263"),
            roof=rectangle(12.05, -3.75, 1.1, .2))
    # Small antenna frame. Its top is the highest survey return.
    m.column(-2.7, -3.3, ROOF, .075, 25-ROOF, STEEL, 6)
    m.beam((-3.35, -3.3, 24.1), (-2.05, -3.3, 24.1), .055, STEEL, 5)
    for x in (-3.35, -2.05):
        m.box(x, -3.3, 23.5, .28, .16, 1.35, "e3e3dc")
    if m.detail:
        for a in (-1, 1):
            m.beam((-2.7+a*.9, -3.0, ROOF), (-2.7, -3.3, 23.4), .04, STEEL, 4)
        for i in range(5):       # lapped seams in the grey roof sheet
            m.box(-11.2+i*3.2, .3, ROOF, .07, 8.3, .035, "a09f9a", bottom=False)
        for x in (-11.4, -6.0):  # little railed roof hatches
            m.box(x, -3.4, ROOF, .9, .9, .28, "b0b0aa", bottom=False)
            m.edge(rectangle(x, -3.4, 1.1, 1.1), ROOF+.95, .025, STEEL, 4)
            for p in rectangle(x, -3.4, 1.1, 1.1):
                m.beam((*p, ROOF), (*p, ROOF+.95), .025, STEEL, 4)
        for x, y in ((-8.5, 1.5), (1.4, 2.4), (11.8, 1.1)):
            m.column(x, y, ROOF, .15, .65, STEEL, 8)


def build(m):
    # Glass sits in a recessed body. Piers and upper wall meet the survey line.
    body = [(-X+RECESS, -Y+RECESS), (X-.02, -Y+RECESS), (X-.02, Y-.02), (-X+RECESS, Y-.02)]
    m.prism(body, BASE, BELT, BRICK, cap=False)
    shopring = [(-X+.55, -Y+.55), (X-.02, -Y+.55), (X-.02, Y-.02), (-X+.55, Y-.02)]
    m.prism(shopring, 0, BASE, PLAIN, cap=False)
    m.prism(full_ring(0), BELT, ROOF, BRICK, cap=DECK)

    west = m.wall((-X, Y), (-X, -Y))
    south = m.wall((-X, -Y), (X, -Y))
    for side, (wall, bays) in enumerate(((west, WEST), (south, SOUTH))):
        stops = [0]
        for c, w in bays:
            stops += [c-w/2, c+w/2]
        stops.append(wall.length)
        piers = list(zip(stops[::2], stops[1::2]))
        for i, (a, b) in enumerate(piers):
            s, w = (a+b)/2, b-a
            corner = (side == 0 and i == len(piers)-1) or (side == 1 and i == 0)
            left = bays[i-1] if i else None
            right = bays[i] if i < len(bays) else None
            spring = CROWN - max(q[1]/2 for q in (left, right) if q)
            if not corner:
                wall.box(s, BASE, w, RECESS, spring-BASE, BRICK, -RECESS/2)
                wall.box(s, 0, w, .55, 4.0, GRANITE, -.275)
            # Reddish footings, carved capitals and striped granite bases.
            wall.panel(s, BASE, w, .75, REDDISH, .02)
            wall.panel(s, spring-1.0, w, .5, REDDISH, .02)
            for z in (.95, 2.0, 3.05):
                wall.panel(s, z, w, .5, brick("b98d6a") if not corner else "9c968c", .02)
            if m.detail:
                wall.box(s, 3.62, w+.1, .2, .38, GRANITE, .06)
                wall.box(s, 0, w+.06, .16, .62, GRANITE, .05)
                wall.box(s, spring-.5, w+.06, .16, .36, TERRA, .06)
                for j in (-1, 0, 1):
                    wall.box(s+j*w*.3, spring-.42, w*.19, .1, .24, "ad8064", .17)
            else:
                wall.panel(s, spring-.5, w, .36, TERRA, .03)
            wall.box(s, spring-.14, w+.14, .24, .14, TERRA, .08)
        for i, (c, w) in enumerate(bays):
            shop(m, wall, side, i, c, w)
            for floor in (2, 3, 4):
                group(m, wall, side, i, c, w, floor)
            arched(m, wall, side, i, c, w)
            left = 0 if i == 0 else (bays[i-1][0]+bays[i-1][1]/2 + c-w/2)/2
            right = wall.length if i == len(bays)-1 else (c+w/2 + bays[i+1][0]-bays[i+1][1]/2)/2
            spandrel(m, wall, c, w, left, right)
            attic(m, wall, side, i, c, w)
            if m.detail and i:   # terracotta cartouches between arches
                wall.box(left, CROWN-.75, .34, .16, .9, "ad8064", .07)
                wall.box(left, CROWN-.5, .52, .12, .4, "ad8064", .06)
        if m.detail:
            s = .75 if side else wall.length-.75
            wall.box(s, CROWN-.85, .5, .16, 1.1, "ad8064", .07)
            wall.box(s, CROWN-.55, .72, .12, .5, "ad8064", .06)
            for i in range(round(wall.length/.42)):  # dentils below the belt
                wall.box(.2+i*.42, BELT-.02, .2, .16, .13, TERRA, .1)
            for i in range(round(wall.length/1.7)):  # abstract swags
                s = .85+i*wall.length/round(wall.length/1.7)
                for j, drop in enumerate((0, .13, .17, .13, 0)):
                    wall.box(s-.5+j*.25, 22.2-drop, .24, .07, .17, "a4b8a3", .12)
            for i in range(round(wall.length/.68)):
                s = .3+i*(wall.length-.4)/(round(wall.length/.68)-1)
                wall.box(min(s, wall.length-.12), 22.82, .22, .75, .24, CORNICE, .72)

    # The corner is one solid pier, shared by the two fronts.
    cw, cs = SOUTH[0][0]-SOUTH[0][1]/2, 2*Y-WEST[1][0]-WEST[1][1]/2
    m.box(-X+cw/2, -Y+cs/2, BASE, cw, cs, BELT-BASE, BRICK, top=False, bottom=False)
    m.box(-X+cw/2, -Y+cs/2, 0, cw, cs, 4.0, GRANITE, top=False, bottom=False)

    # Blank shop entablature, belt course, frieze and overhanging cornice.
    m.prism(full_ring(.03), 4.0, 4.62, IRON, cap=False, bottom=True)
    m.prism(full_ring(.2), 4.62, 4.78, IRON_DARK, cap=IRON, bottom=True)
    m.prism(full_ring(.38), 4.78, BASE, IRON, cap=IRON_DARK, bottom=True)
    m.prism(street_ring(.17, 0.5), BELT+.1, BELT+.24, TERRA, bottom=True)
    m.prism(street_ring(.33, 0.5), BELT+.24, BELT+.42, TERRA, bottom=True)
    m.prism(street_ring(.08), 21.6, 22.55, FRIEZE, cap=False)
    m.prism(street_ring(.16), 21.58, 21.72, CORNICE, bottom=True)
    m.prism(street_ring(.36), 22.55, 23.06, CORNICE, cap=False, bottom=True)
    m.prism(street_ring(1.2), 23.06, TOP, CORNICE, cap=CORNICE_TOP, bottom=True)

    escape(m, south, SOUTH[2][0])

    # Flat iron canopy at the surviving loading bay.
    c = SOUTH[4][0]
    south.box(c, 3.72, 4.7, 2.9, .13, "5c6462", 1.5)
    for s in (c-1.95, c+1.95):
        m.beam(south.pt(s, 3.85, 2.7), south.pt(s, 6.9, .03), .045, ESCAPE, 4)

    # The rear is a plain shaft wall. Only its eastern part clears No. 124.
    north = m.wall((X-.02, Y-.02), (-X, Y-.02))
    for i, s in enumerate((2.2, 5.4, 8.6)):
        for floor in range(2, 7):
            z = BASE+(floor-2)*FLOOR+.85
            north.panel(s, z, 1.1, 1.9, pane(2, i, floor, 1), .04)
            if m.detail:
                north.panel(s, z+.93, 1.1, .07, IRON_DARK, .06)
                north.box(s, z-.13, 1.35, .14, .13, IRON_DARK, .06)
    roof(m)
