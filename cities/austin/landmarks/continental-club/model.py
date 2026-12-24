"""Continental Club · Austin, Texas."""
from math import cos, pi, sin

from art import brick, glass, lit, metal, shingle, warm, washed, window
from architecture import mechanical

PLACE = {'name': 'Continental Club',
 'at': [-97.74900957, 30.25054068],
 'angle': -16.64,
 'group': 'attraction',
 'order': 30,
 'view': [-7.2, -0.6, 3.5, 20.75, 62, 146],
 'detail': 67,
 'replace': [[-0.64, -0.5, 3, 3]],
 'anchor': [-12, -4, 7.3],
 'clear': [[-13, -2, 4.6, 17]]}

# Local metres. The street front is x = -11 and the party wall is y = 0.2.
FRONT, UPPER, PARTY, STEP = -11.0, -10.6, .2, 4.1
RIDGE, EAVE = (.35, 8.12), (8.8, 6.36)      # y, height of the gallery roof

WHITE = "d9d6cc"
CHARCOAL = "3b393e"
CANVAS = "5b272b"


def pitch(y):
    """Height of the single roof plane falling away from the club."""
    (a, h), (b, k) = RIDGE, EAVE
    return h+(k-h)*(y-a)/(b-a)


def picture(wall, s, z, w, h, pane, trim, out=.05):
    """One framed opening. The frame stays in the distant model."""
    wall.panel(s, z-.1, w+.24, h+.2, trim, out)
    wall.panel(s, z, w, h, pane, out+.04)


def scallops(m, a, b, z, drop, paint, piping):
    """A wavy valance between two points in plan."""
    length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
    n = max(2, round(length/.4))
    def at(t, h):
        return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, h)
    if not m.detail:
        m.quad(at(0, z-drop), at(1, z-drop), at(1, z), at(0, z), paint)
        return
    for i in range(n):
        t, u, v = i/n, (i+.5)/n, (i+1)/n
        low, high = z-drop, z-drop*.62
        m.quad(at(t, high), at(u, low), at(u, z), at(t, z), paint)
        m.quad(at(u, low), at(v, high), at(v, z), at(u, z), paint)
        m.wire(at(t, high), at(u, low), .014, piping)
        m.wire(at(u, low), at(v, high), .014, piping)


def plate(m, outline, y, depth, face, edge):
    """An upright cabinet in the x-z plane, with faces up and down the street.

    The outline is convex and runs counterclockwise seen from the south.
    """
    a, b = y-depth/2, y+depth/2
    x0, z0 = outline[0]
    for (x1, z1), (x2, z2) in zip(outline[1:], outline[2:]):
        m.tri((x0, a, z0), (x1, a, z1), (x2, a, z2), face)
        m.tri((x0, b, z0), (x2, b, z2), (x1, b, z1), face)
    for (x1, z1), (x2, z2) in zip(outline, outline[1:]+outline[:1]):
        m.quad((x1, b, z1), (x2, b, z2), (x2, a, z2), (x1, a, z1), edge)


def neon(m, path, y, side, width, tint):
    """Flat luminous tube facing north (side 1) or south (side -1)."""
    for (x1, z1), (x2, z2) in zip(path, path[1:]):
        dx, dz = x2-x1, z2-z1
        k = width/2/(dx*dx+dz*dz)**.5
        u, v = -dz*k, dx*k
        ring = [(x1-u, y, z1-v), (x2-u, y, z2-v), (x2+u, y, z2+v), (x1+u, y, z1+v)]
        m.quad(*(ring if side < 0 else ring[::-1]), tint)


def gallery(m):
    """Two-storey corner building with an upstairs row of picture windows."""
    black, ochre = brick("403d40"), "d98b43"
    dark = glass("39454f")
    # Masonry ground floor, a front parapet and the recessed upper room.
    low = [(FRONT, PARTY), (STEP, PARTY), (STEP, 8.3), (FRONT, 8.3)]
    m.prism(low, -2.5, 3.85, black, "57534f")
    m.box(FRONT+.14, 4.25, 3.85, .28, 8.1, .62, CHARCOAL)
    y0, y1 = RIDGE[0], 8.22
    a, b = (UPPER, y0), (UPPER, y1)
    m.quad((*b, 3.8), (*a, 3.8), (*a, pitch(y0)-.05), (*b, pitch(y1)-.05), ochre)
    m.quad((STEP, y1, 3.8), (*b, 3.8), (*b, pitch(y1)-.05), (STEP, y1, pitch(y1)-.05), WHITE)

    m.quad((STEP, 7.2, 3.8), (STEP, y1, 3.8), (STEP, y1, pitch(y1)-.05), (STEP, 7.2, pitch(7.2)-.05), WHITE)

    # One shallow roof plane, with a pale fascia and an open eave.
    x0, x1 = UPPER-.38, STEP
    (r, h), (e, k) = RIDGE, EAVE
    m.quad((x0, r, h), (x1, r, h), (x1, e, k), (x0, e, k), shingle("86705c"))
    m.quad((x1, e, k-.24), (x0, e, k-.24), (x0, e, k), (x1, e, k), "eeeae0")
    m.quad((x0, e, k-.24), (x0, r, h-.24), (x0, r, h), (x0, e, k), "eeeae0")
    m.quad((x0, r, h-.24), (x0, e, k-.24), (x1, e, k-.24), (x1, r, h-.24), WHITE)

    # Upstairs, broad panes alternate with narrow side lights.
    north = m.wall((STEP, 8.22), (UPPER, 8.22))
    north.panel(north.length/2, 3.86, north.length, .16, "eeeae0", .06)
    unit = (north.length-.5)/5
    for i in range(5):
        s = .25+unit*(i+.5)
        pane = window("4a3440") if i in (1, 3) else dark
        north.panel(s-.29, 4.2, unit-.86, 1.62, pane, .05)
        north.panel(s+unit/2-.34, 4.2, .4, 1.62, dark, .05)
        if m.detail:
            for t, w in ((s-unit/2, .16), (s+unit/2-.64, .13)):
                north.panel(t, 4.1, w, 1.82, "eeeae0", .09)
    if m.detail:
        north.panel(north.length/2, 4.08, north.length, .12, "eeeae0", .09)
        north.panel(north.length/2, 5.82, north.length, .12, "eeeae0", .09)
        for t in (.12, north.length-.12):
            north.box(t, 0, .1, .1, 6.2, WHITE, .09)

    # The shop window at the corner, and a small one farther back.
    side = m.wall((STEP, 8.3), (FRONT, 8.3))
    picture(side, side.length-2.4, .85, 2.9, 1.85, warm("40414b"), "c9ccd0")
    if m.detail:
        side.panel(side.length-2.4, .08, 3.3, .6, brick("302e31"), .06)
        side.panel(side.length/2, 3.0, side.length, .1, "57525a", .06)
        side.box(4.1, -.4, 1.05, .1, 2.6, metal("353338"), .05)

    street = m.wall((UPPER, 8.22), (UPPER, y0))
    picture(street, 1.75, 4.62, 1.7, 1.3, dark, "eeeae0")
    shop = m.wall((FRONT, 8.3), (FRONT, PARTY))
    picture(shop, 1.25, .12, 1.05, 2.3, warm("454a50"), "b9bcc0")
    picture(shop, 2.95, .8, 1.5, 1.55, window("37456b"), "4d4a50")
    shop.panel(5.15, .1, 2.2, 2.35, "bf9b91", .05)
    picture(shop, 7.15, .12, .95, 2.25, dark, "59545a")

    # The bullnosed canopy follows the full shopfront.
    prof = [(0, 3.55), (.62, 3.49), (1.12, 3.32), (1.45, 3.04), (1.6, 2.68)]
    if not m.detail:
        prof = [prof[0], prof[2], prof[4]]
    s0, s1 = .8, 7.7
    for (d, z), (f, w) in zip(prof, prof[1:]):
        m.quad(shop.pt(s0, w, f), shop.pt(s1, w, f), shop.pt(s1, z, d), shop.pt(s0, z, d), CANVAS)
        for s in (s0, s1):
            p, q, c = shop.pt(s, z, d), shop.pt(s, w, f), shop.pt(s, 2.68)
            m.tri(*((c, q, p) if s == s0 else (p, q, c)), CANVAS)
    m.quad(shop.pt(s1, 2.68), shop.pt(s1, 2.68, 1.6), shop.pt(s0, 2.68, 1.6), shop.pt(s0, 2.68), "41282e")
    m.light(*shop.pt(3.2, 2.2, .9), 2.6, "8d7dff")

    # A higher flat-roofed addition behind the main room.
    rear = [(STEP, PARTY), (10.7, PARTY), (10.5, .9), (8.1, 7.3), (STEP, 7.3)]
    m.prism(rear, -2.5, 8.1, "77716c", "a9a7a0")
    if m.detail:
        m.edge(rear, 8.1, .07, WHITE, 4)
        picture(m.wall(rear[2], rear[3]), 3.3, 4.6, 1.5, 1.2, dark, WHITE)
        for x in (-8.3, -4.6, -1.1):
            m.column(x, .95, 7.7, .13, .78, "4a4643", 7)


def club(m):
    """Low hall with a nearly blank stucco front above its awnings."""
    stucco, red = "554b56", "a5302e"
    plan = [(FRONT, -8.95), (14.1, -8.95), (10.7, PARTY), (FRONT, PARTY)]
    m.prism(plan, -2.5, 5.0, stucco, "b9bab6")
    m.box(FRONT+.15, -4.38, 5.0, .3, 9.14, .42, stucco, top="d5d3cc")
    # Party wall, ending in a tall pier on the street.
    m.box(-3.4, PARTY, 4.9, 14.6, .3, 3.3, "8e8983", top="d5d3cc")
    m.box(FRONT+.25, PARTY, -.5, .56, .5, 9.15, "77716f")

    face = m.wall((FRONT, PARTY), (FRONT, -8.95))
    face.panel(face.length/2, -.5, face.length-.1, 3.4, "342a31", .03)
    # North window, entrance under the canopy, red doors and a poster case.
    picture(face, 1.35, .75, 1.5, 1.65, glass("3a3f4a"), red)
    for s in (3.95, 4.95):
        picture(face, s, .15, .82, 2.2, warm("4b2f2b") if s < 4 else red, "2a2528")
    picture(face, 6.35, .2, 1.15, 2.2, red, "2a2528")
    picture(face, 8.05, .95, 1.5, 1.3, lit("f3dc9d"), red)

    # Sloped awnings on either side of the entry canopy.
    for s0, s1 in ((.45, 3.42), (6.0, 9.05)):
        m.quad(face.pt(s0, 2.72, 1.05), face.pt(s1, 2.72, 1.05), face.pt(s1, 3.2, .03), face.pt(s0, 3.2, .03), CANVAS)
        for s in (s0, s1):
            c, p, q = face.pt(s, 2.72), face.pt(s, 2.72, 1.05), face.pt(s, 3.2)
            m.tri(*((c, p, q) if s == s0 else (q, p, c)), CANVAS)
        scallops(m, face.xy(s0, 1.05), face.xy(s1, 1.05), 2.72, .26, CANVAS, "d9c3a0")

    # The entry canopy reaches out toward the kerb.
    y, reach = -4.5, 3.1
    prof = [(-1.2, 2.62), (-1.05, 2.93), (-.6, 3.12), (.6, 3.12), (1.05, 2.93), (1.2, 2.62)]
    end = FRONT-reach
    for (a, z), (b, w) in zip(prof, prof[1:]):
        m.quad((FRONT, y+a, z), (FRONT, y+b, w), (end, y+b, w), (end, y+a, z), CANVAS)
    for (a, z), (b, w) in zip(prof[1:], prof[2:]):
        m.tri((end, y-1.2, 2.62), (end, y+a, z), (end, y+b, w), CANVAS)
    m.quad((FRONT, y+1.2, 2.62), (FRONT, y-1.2, 2.62), (end, y-1.2, 2.62), (end, y+1.2, 2.62), "392126")
    scallops(m, (end, y+1.2), (end, y-1.2), 2.62, .26, CANVAS, "d9c3a0")
    scallops(m, (end, y-1.2), (FRONT, y-1.2), 2.62, .26, CANVAS, "d9c3a0")
    scallops(m, (FRONT, y+1.2), (end, y+1.2), 2.62, .26, CANVAS, "d9c3a0")
    # Tie rods carry the outer end, leaving the sidewalk clear.
    for t in (-1.0, 1.0):
        m.wire((end+.3, y+t, 2.96), (FRONT+.05, y+t*2.3, 5.1), .03, metal("46424a"))
    if m.detail:
        # A loose string of bulbs along both long edges.
        for side in (-1, 1):
            for i in range(8):
                m.box(FRONT-.3-i*.37, y+side*1.24, 2.3-.07*sin(pi*(i % 4)/3), .07, .07, .07, lit("ffc36a"))
    m.light(FRONT-1.2, y, 2.1, 3.4, "ffad5e")

    # Rooftop units sit where the survey records raised returns.
    mechanical(m, .2, -2.0, 5.0, 1.9, 1.25, .62, "a9aaa7", vents=2)
    mechanical(m, .5, -5.1, 5.0, 1.7, 1.5, .6, "a9aaa7", vents=1)
    if m.detail:
        for x, w in ((-8.2, 1.1), (-4.1, 1.3)):
            m.box(x, -.75, 5.0, w, .55, .34, "d3d3ce")


def sign(m):
    """White crossbar through a tapered teal cabinet. Strokes are abstract."""
    y = -4.5
    white, teal = washed("e4e6e6"), washed("3f9da2")
    plate(m, [(-14.25, 3.98), (-11.3, 3.98), (-11.3, 4.98), (-14.25, 4.98)], y, .3, white, metal("8d9093"))
    plate(m, [(-13.6, 3.46), (-12.0, 3.46), (-12.27, 5.42), (-13.2, 5.42)], y, .5, teal, "28575d")
    ruby, pale = lit("ff5138"), lit("fff3e2")
    for side in (-1, 1):
        d = y+side*.27
        # Red outline, two short red bars and one long white flourish.
        neon(m, [(-13.42, 3.6), (-12.17, 3.6), (-12.4, 5.29), (-13.08, 5.29), (-13.42, 3.6)], d, side, .085, ruby)
        neon(m, [(-13.0, 5.1), (-12.5, 5.1)], d, side, .17, ruby)
        neon(m, [(-13.18, 3.84), (-12.4, 3.84)], d, side, .2, ruby)
        n = 30 if m.detail else 8
        wave = [(-14.05+2.55*i/n, 4.5+.17*cos(2*pi*2.5*i/n)) for i in range(n+1)]
        if not m.detail:
            wave = [(-14.05, 4.5), (-11.5, 4.5)]
        neon(m, wave, d+side*.02, side, .13, pale)
        m.light(-12.8, y+side*.6, 4.4, 3.2, "ff4a38")
        m.light(-12.8, y+side*.45, 3.7, 1.5, "ff3a2c")
    # Brackets and guys back to the building.
    for z in (4.12, 4.85):
        m.beam((-11.35, y, z), (FRONT+.05, y, z), .05, metal("3a383c"), 5)
    m.beam((FRONT-.12, -.62, 3.0), (FRONT-.12, -.62, 6.1), .085, "7a4f35", 6)
    if m.detail:
        cable = metal("38363a")
        for t in (-3.4, 3.4):
            m.wire((-13.95, y, 4.98), (FRONT+.1, y+t, 5.42), .016, cable)
            m.wire((-13.9, y, 3.98), (FRONT, y+t*.8, 3.4), .016, cable)


def build(m):
    gallery(m)
    club(m)
    sign(m)
