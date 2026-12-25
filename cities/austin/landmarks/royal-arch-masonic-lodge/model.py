"""Royal Arch Masonic Lodge · 311 West 7th Street, Austin, Texas.

Local +Y faces Seventh Street and +X faces Lavaca. Z starts about halfway
down the slope between the Seventh Street sidewalk and the south alley.
"""
from math import cos, pi, sin
from art import brick, circle, edges, glass, lit_stone, metal, rectangle, warm

PLACE = dict(name="Royal Arch Masonic Lodge", at=[-97.7452057, 30.2695641],
             angle=-17.54, group="building", view=[0, 1, 6.5, 19.75, 52, -128],
             detail=60, replace=[[0, 0, 3, 3]], anchor=[.4, 5, 17.8])

BUFF = brick("c8aa80")
SHADE = brick("b99b73")
STONE = lit_stone("e8dcc3")
BASE = lit_stone("d6c9b0")
TRIM = "eee6d4"
ROOF = "b9b7af"
PANE = glass("40525d")
ROOM = warm("8c7350")
FOOT = -2.6


def span(x0, y0, x1, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def block(m, plan, z, deck, top, inset, paint):
    """Walls, a sunken roof and a real coping. plan is x0, y0, x1, y1."""
    x0, y0, x1, y1 = plan
    outer = span(*plan)
    inner = span(x0+inset, y0+inset, x1-inset, y1-inset)
    m.sides(outer, z, outer, top, paint)
    m.sides(inner[::-1], deck, inner[::-1], top, SHADE)
    m.cap(outer, top, STONE, holes=[inner])
    m.cap(inner, deck, ROOF)


def sash(m, wall, s, z, w, h, on=False, rows=4, pair=True, out=.05):
    """A painted frame around one or two double-hung windows."""
    wall.panel(s, z-.09, w+.2, h+.18, TRIM, out)
    sides = (-1, 1) if pair else (0,)
    leaf = w/2-.09 if pair else w
    for side in sides:
        x = s+side*(leaf/2+.09)
        wall.panel(x, z, leaf, h, ROOM if on and side >= 0 else PANE, out+.035)
        if m.detail:
            wall.panel(x, z+h/2-.045, leaf, .09, TRIM, out+.07)
            for k in range(1, 3):
                wall.panel(x-leaf/2+leaf*k/3, z, .035, h, TRIM, out+.06)
            for k in range(1, rows):
                if k*2 != rows:
                    wall.panel(x, z+h*k/rows-.017, leaf, .035, TRIM, out+.06)
    if m.detail:
        wall.box(s, z-.24, w+.42, .24, .15, STONE, out+.08)


def shield(m, wall, s, z):
    """A plain cast-stone cartouche and pendant, with the emblem left blank."""
    wall.panel(s, z-1.18, .34, 1.1, STONE, .13)
    if m.detail:
        ring = [(s+.42*cos(2*pi*i/10), z+.1+.6*sin(2*pi*i/10)) for i in range(10)]
        for (a, b), (c, d) in edges(ring):
            m.tri(wall.pt(s, z+.1, .27), wall.pt(a, b, .17), wall.pt(c, d, .17), STONE)
    else:
        wall.panel(s, z-.45, .74, 1.05, STONE, .17)


def disc(m, wall, s, z, r, out, paint, n):
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        m.tri(wall.pt(s, z, out), wall.pt(s+r*cos(a), z+r*sin(a), out),
              wall.pt(s+r*cos(b), z+r*sin(b), out), paint)


def canopy(m):
    """Hung street awning. It rises in a shallow arch over each end bay."""
    x0, x1, back, front = -11.3, 12.05, 9.24, 12.35
    n = 8 if m.detail else 4
    low = 4.42
    path = [(x0, low)]
    for middle in (-8.5, 9.25):
        r = 2.45
        path += [(middle-r*cos(pi*i/n), low+.5*sin(pi*i/n)) for i in range(n+1)]
    path.append((x1, low))
    iron = "bdb29b"
    for (a, za), (b, zb) in zip(path, path[1:]):
        m.quad((a, front, za), (b, front, zb), (b, back, zb), (a, back, za), "8f8878")
        m.quad((a, front, za+.3), (b, front, zb+.3), (b, back, zb+.3), (a, back, za+.3), iron)
        m.quad((b, front, zb-.1), (a, front, za-.1), (a, front, za+.38), (b, front, zb+.38), iron)
        m.quad((a, front-.04, za-.1), (b, front-.04, zb-.1),
               (b, front-.04, zb+.38), (a, front-.04, za+.38), iron)
    m.quad((x0, front, low-.1), (x0, back, low-.1), (x0, back, low+.38), (x0, front, low+.38), iron)
    m.quad((x1, back, low-.1), (x1, front, low-.1), (x1, front, low+.38), (x1, back, low+.38), iron)
    for x in (-11.05, -5.9, -1.85, 2.65, 6.65, 11.8):
        if m.detail:
            m.box(x, front+.07, low-.2, .36, .2, .82, STONE)
            m.beam((x, front-.2, low+.36), (x, 9.26, 7.0), .035, metal("cfc6b3"), 4)
            m.box(x, 9.29, 6.88, .24, .1, .24, STONE)
    if m.detail:
        for i in range(47):  # small repeated cresting, not a lettered or copied motif
            x = x0+.25+i*.486
            z = low
            for middle in (-8.5, 9.25):
                if abs(x-middle) < 2.45:
                    z = low+.5*(1-((x-middle)/2.45)**2)**.5
            m.box(x, front-.02, z+.38, .16, .06, .14, iron, bottom=False)


def seventh(m):
    front = m.wall((12.1, 9.22), (-11.4, 9.22))
    at = lambda x: 12.1-x
    bays = [.4+4.45*i for i in range(-2, 3)]  # west to east
    front.box(11.75, FOOT, 23.5, .12, 1.55-FOOT, BASE, .05)
    for i, x in enumerate(bays):
        s = at(x)
        # Four shop doors, then the wider lodge entrance at the west end.
        w = 2.95 if i == 0 else 2.45
        front.panel(s, .98, w, 3.08, TRIM, .13)
        on = i in (0, 3)
        for k, (dx, dw) in enumerate(((-w*.36, w*.2), (0, w*.42), (w*.36, w*.2))):
            front.panel(s+dx, 1.08 if k == 1 else 1.62, dw, 2.02 if k == 1 else 1.48, PANE, .17)
            front.panel(s+dx, 3.24, dw, .66, ROOM if on else PANE, .17)
        if m.detail:
            front.panel(s, 1.08, .06, 2.02, TRIM, .2)
            front.box(s, .84, w+.1, .36, .14, BASE, .2)
        sash(m, front, s, 5.72, 2.05, 1.72, i in (1,), 6)
        sash(m, front, s, 8.95, 2.05, 1.72, i in (2, 4), 4)
        if i in (0, 4):
            front.panel(s, 7.62, 2.25, 1.0, STONE, .07)
            if m.detail:
                front.panel(s, 7.75, 1.98, .74, BUFF, .09)
                disc(m, front, s, 8.12, .3, .13, STONE, 8)
    for x in (-10.95, -6.25, 7.05, 11.6):
        shield(m, front, at(x), 11.1)
    front.box(11.75, 11.02, 23.6, .24, .3, STONE, .1)
    front.box(11.75, 5.05, 23.55, .18, .3, STONE, .06)
    front.panel(11.7, 11.9, 12.2, .72, STONE, .06)  # blank tablet
    for x in (-8.5, 9.3):
        disc(m, front, at(x), 12.2, .27, .07, STONE, 10 if m.detail else 6)
    # Projecting cornice returns around the raised centre.
    front.box(11.75, 13.02, 24.1, .55, .24, STONE, .2)
    front.box(11.75, 13.26, 24.5, .8, .28, STONE, .3)
    if m.detail:
        front.box(11.75, 12.84, 23.7, .3, .18, TRIM, .12)
    # Semicircular crest over the centre bay.
    n = 12 if m.detail else 8
    s, r, y = at(.4), 1.0, .06
    arc = [(s+r*cos(pi*i/n), 14.56+1.02*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        for depth, flip in ((y, False), (-.38, True)):
            p, q = front.pt(a, za, depth), front.pt(b, zb, depth)
            c = front.pt(s, 14.56, depth)
            m.tri(c, q, p, STONE) if flip else m.tri(c, p, q, STONE)
        m.quad(front.pt(a, za, y), front.pt(a, za, -.38), front.pt(b, zb, -.38),
               front.pt(b, zb, y), STONE)
    disc(m, front, s, 14.52, .87, .1, STONE, 16 if m.detail else 10)
    if m.detail:
        disc(m, front, s, 14.52, .68, .13, BUFF, 16)
        disc(m, front, s, 14.52, .4, .16, STONE, 12)
    # Single small window in the otherwise quiet eastern flank.
    flank = m.wall((15.05, 8.75), (12.1, 8.75))
    sash(m, flank, 1.5, 1.95, 1.05, 1.9, False, 4, False)


def lavaca(m):
    # Central three bays are one shallow brick slab with its own cornice.
    x, y0, y1 = 15.27, -7.75, 5.75
    m.box((x+14.9)/2, (y0+y1)/2, FOOT, x-14.9, y1-y0, 11.74-FOOT, BUFF, top=STONE)
    wall = m.wall((x, y0), (x, y1))
    mid = wall.length/2
    wall.box(mid, FOOT, wall.length+.05, .14, 1.95-FOOT, BASE, .05)
    for i, s in enumerate((mid-4.2, mid, mid+4.2)):
        sash(m, wall, s, 6.35, 2.15, 2.35, i == 2, 6)
        if i != 1:
            sash(m, wall, s, 2.42, 2.15, 2.25, i == 0, 6)
        disc(m, wall, s, 9.95, .26, .07, STONE, 10 if m.detail else 6)
    for s in (.85, wall.length-.85):
        shield(m, wall, s, 9.2)
    wall.box(mid, 9.15, wall.length+.1, .22, .3, STONE, .09)
    wall.box(mid, 10.32, wall.length+.35, .5, .2, STONE, .18)
    wall.box(mid, 10.52, wall.length+.65, .72, .24, STONE, .27)
    # Stone doorcase with segmental pediment and a short flight of steps.
    wall.box(mid, .72, 2.7, .3, 3.9, STONE, .12)
    wall.panel(mid, .8, 1.75, 2.3, TRIM, .3)
    for side in (-1, 1):
        wall.panel(mid+side*.42, .95, .7, 2.05, PANE, .33)
    wall.panel(mid, 3.22, 1.75, .85, ROOM, .33)
    n = 8 if m.detail else 4
    arch = [(mid-1.65*cos(pi*i/n), 4.62+.72*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(arch, arch[1:]):
        m.tri(wall.pt(mid, 4.62, .5), wall.pt(b, zb, .5), wall.pt(a, za, .5), STONE)
        m.quad(wall.pt(a, za, .5), wall.pt(b, zb, .5), wall.pt(b, zb, 0), wall.pt(a, za, 0), STONE)
    wall.box(mid, 4.5, 3.35, .52, .16, STONE, .26)
    for i in range(4 if m.detail else 2):
        rise = .2 if m.detail else .4
        run = .34 if m.detail else .68
        wall.box(mid, FOOT, 3.1, run*(i+1), .72-rise*i-FOOT, BASE, run*(i+1)/2)
    if m.detail:
        for side in (-1, 1):
            wall.box(mid+side*1.72, 3.0, .2, .22, .48, metal("35383a"), .15)
            wall.panel(mid+side*1.72, 3.08, .13, .3, warm("ffca83"), .28)
    # Small modern shelter by the alley door.
    m.box(13.55, -10.3, 1.12, 2.7, 2.1, .2, "e9e6dc")
    for px in (12.35, 14.75):
        m.box(px, -11.2, FOOT, .1, .1, 1.12-FOOT, "e9e6dc")


def quiet_sides(m):
    south = m.wall((-15.3, -9.15), (15.05, -9.15))
    for j in range(8):
        s = 2.3+j*3.68
        sash(m, south, s, 6.4, 1.45, 2.1, j in (2, 6), 4)
        sash(m, south, s, 2.5, 1.45, 2.0, j == 4, 4)
        if j not in (3, 7):
            south.panel(s, -.45, 1.55, 1.35, PANE, .05)
    west = m.wall((-15.3, 8.75), (-15.3, -9.15))
    for s in (3.1, 8.5, 13.6):
        sash(m, west, s, 7.55, 1.05, 1.75, s == 8.5, 4, False)
        sash(m, west, s, 3.7, 1.05, 1.75, False, 4, False)
    if m.detail:
        for wall, s in ((south, 27.1), (south, 11.6), (west, 1.15)):
            wall.box(s, FOOT, .14, .14, 10.5-FOOT, TRIM, .09)
            wall.box(s, 10.45, .4, .28, .34, TRIM, .13)


def roof(m):
    # Kept in the overview because each of these breaks the skyline or roof plane.
    m.box(-12.45, 6.3, 16.2, 1.35, 1.5, 1.6, SHADE, top=STONE)
    if m.detail:
        for x, y in ((-3, -5.5), (4.5, -3.2), (9.5, -6.3)):
            m.column(x, y, 10.65, .11, .5, metal("9a9d9b"), 6)


def build(m):
    block(m, (-15.3, -9.15, 15.05, 8.75), FOOT, 10.65, 11.54, .32, BUFF)
    block(m, (-11.4, 1.05, 12.1, 9.22), FOOT, 12.95, 13.5, .32, BUFF)
    # Street parapet stands a metre above the other sides of the hall.
    m.box(.35, 9.03, 13.5, 23.5, .38, 1.05, BUFF, top=STONE, bottom=False)
    for x in (-11.21, 11.91):
        m.box(x, 8.34, 13.5, .38, 1.0, 1.05, BUFF, top=STONE, bottom=False)
    block(m, (-15.24, .75, -5.7, 7.15), 10.65, 16.2, 16.82, .28, BUFF)
    # Continuous belt, base and end bands carry the street rhythm round corners.
    for a, b in (((15.05, 8.75), (12.1, 8.75)), ((-11.4, 8.75), (-15.3, 8.75)),
                 ((15.05, -9.15), (15.05, -7.75)), ((15.05, 5.75), (15.05, 8.75))):
        w = m.wall(a, b)
        s = w.length/2
        w.box(s, FOOT, w.length+.05, .12, 1.75-FOOT, BASE, .04)
        w.box(s, 9.15, w.length+.1, .2, .3, STONE, .07)
        w.box(s, 11.3, w.length+.14, .2, .26, STONE, .06)
    seventh(m)
    lavaca(m)
    quiet_sides(m)
    canopy(m)
    roof(m)
