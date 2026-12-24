"""Heurich House: brownstone front, brick side street, copper roofs and conservatory."""
from math import cos, sin, pi, radians
from art import (Wall, ashlar, brick, clay, circle, glass, metal, rectangle,
                 standing_seam, warm)
from details import archway

PLACE = dict(
    name="Heurich House Museum",
    at=[-77.0445509, 38.9080502],
    angle=0,
    group="museum",
    detail=62,
    replace=[[-2, -0.5, 14, 9]],
    view=[-3.5, -0.8, 8.2, 19.35, 52, 72],
)

STONE = ashlar("80645a")
TRIM = "9a7d70"
DEEP = "6d544c"
BRICK = brick("b8513a")
REAR = brick("9c5a45")
TERRA = "9c4a3a"
COPPER = standing_seam("86c5ab")
PATINA = "6fae96"
BRONZE = metal("4d7263")
DARK = "2d2826"
GLASS = glass("3e4a50")
SHADE = warm("b9935a")

# Front street frame, from the surveyed line of the New Hampshire Avenue wall.
P0, T, N = (-11.79, -.87), (.590, .807), (-.807, .590)
FACE = .35            # wall face, metres outside P0
END = 12.9            # north end of the front
CORNER = (-14.4, -5.4)  # tower centre
R = 2.95
SOUTH = -7.0
CORNICE, ROOF = 14.2, 17.03


def front(s, out=0.):
    return (P0[0]+s*T[0]+(out+FACE)*N[0], P0[1]+s*T[1]+(out+FACE)*N[1])


def pane(on):
    return SHADE if on else GLASS


def win(w, s, z, width, h, on, trim=TRIM, arched=False, transom=True, out=0.):
    """Stone surround, sash and transom. The lit pane is the same at each scale."""
    shape = (lambda *a: w.arch(*a, n=8 if w.model.detail else 4)) if arched else w.panel
    if w.model.detail:
        shape(s, z-.12, width+.36, h+.3, trim, out+.06)
        w.box(s, z-.22, width+.5, .3, .16, trim, out+.06)
    shape(s, z, width, h, pane(on), out+.12)
    if w.model.detail:
        bar = z+h*(.7 if transom else .5)
        w.panel(s, bar, width, .12, trim if transom else DARK, out+.17)


def gable(w, s, z, width, rise, depth, stone, trim, out=.3):
    """Steep stone gable, its copper roof running back into the mansard."""
    m = w.model
    a, b, c = (w.pt(s-width/2, z, out), w.pt(s+width/2, z, out), w.pt(s, z+rise, out))
    a2, b2, c2 = (w.pt(s-width/2, z, -depth), w.pt(s+width/2, z, -depth), w.pt(s, z+rise, -depth))
    m.tri(a, b, c, stone)
    m.quad(b, b2, c2, c, COPPER)
    m.quad(a, c, c2, a2, COPPER)
    if m.detail:
        m.rail([a, c, b], .13, trim, 4)
        m.box(*w.xy(s, out), z+rise-.05, .3, .3, .5, trim, w.angle)


def posts(w, spots, z, top, r, stone, trim, out):
    """Engaged round shafts ending above the eave in carved caps."""
    n = 8 if w.model.detail else 4
    for s in spots:
        x, y = w.xy(s, out)
        w.model.column(x, y, z, r, top-z, stone, n)
        w.model.column(x, y, top, r*1.35, .42, trim, n, r*1.1)


def modillions(w, s0, s1, z, trim, out=0., gap=.62):
    w.box((s0+s1)/2, z, s1-s0, .5, .28, trim, out+.1)
    if w.model.detail:
        n = max(1, round((s1-s0)/gap))
        for i in range(n):
            w.box(s0+(i+.5)*(s1-s0)/n, z-.27, .2, .34, .27, trim, out+.14)


def arcade_wall(w, centres, r, spring, top, thick, stone, trim, half):
    """An open wall over round arches, with faces, soffits and voussoirs."""
    m = w.model
    n = 12 if m.detail else 6
    for s in centres:
        for out in (0, -thick):
            for i in range(n):
                p, q = pi*i/n, pi*(i+1)/n
                m.quad(w.pt(s+r*cos(p), spring+r*sin(p), out), w.pt(s+r*cos(p), top, out),
                       w.pt(s+r*cos(q), top, out), w.pt(s+r*cos(q), spring+r*sin(q), out), stone)
            for sign in (-1, 1):
                w.panel(s+sign*(r+half)/2, spring, half-r, top-spring, stone, out)
        for i in range(n):
            p, q = pi*i/n, pi*(i+1)/n
            m.quad(w.pt(s+r*cos(p), spring+r*sin(p), 0), w.pt(s+r*cos(q), spring+r*sin(q), 0),
                   w.pt(s+r*cos(q), spring+r*sin(q), -thick), w.pt(s+r*cos(p), spring+r*sin(p), -thick), DEEP)
        if m.detail:
            archway(w, s, spring, r, .32, .1, trim, TRIM, .09, n)


def balustrade(w, s0, s1, z, trim, out=0.):
    w.box((s0+s1)/2, z, s1-s0, .3, .16, trim, out)
    w.box((s0+s1)/2, z+.86, s1-s0, .34, .17, trim, out)
    if w.model.detail:
        n = max(2, round((s1-s0)/.42))
        for i in range(n):
            w.box(s0+(i+.5)*(s1-s0)/n, z+.16, .17, .17, .7, trim, out, top=False)
    else:
        w.panel((s0+s1)/2, z+.16, s1-s0, .7, DEEP, out)


def main_block(m):
    corner = (SOUTH-P0[1]-FACE*N[1])/T[1]
    plan = [front(corner), (8.2, SOUTH), (8.2, 3.1), (4.9, 3.1), (.2, 6.7), (-2.9, 8.75), front(END)]
    walls = m.walls(plan)
    skins = [BRICK, REAR, REAR, REAR, REAR, REAR, STONE]
    # The copper slope leans in on the two street sides only.
    run = 1.15
    ridge = (SOUTH+run-P0[1]-(FACE-run)*N[1])/T[1]
    top = [front(ridge, -run), (8.2, SOUTH+run), (8.2, 3.1), (4.9, 3.1),
           (.2, 6.7), (-2.9, 8.75), front(END, -run)]
    for i, (w, skin) in enumerate(zip(walls, skins)):
        j = (i+1) % len(plan)
        m.quad((*w.a, -.8), (*w.b, -.8), (*w.b, CORNICE), (*w.a, CORNICE), skin)
        m.quad((*w.a, CORNICE), (*w.b, CORNICE), (*top[j], ROOF), (*top[i], ROOF),
               COPPER if i in (0, 6) else skin)
    m.cap(top, ROOF, "a08d7d")
    # Copper ridge and brick parapets.
    for i in (0, 6):
        w = m.wall(top[i], top[(i+1) % len(top)])
        inset = 1.8
        s = (w.length+(inset if i == 0 else -inset))/2
        w.box(s, ROOF-.1, w.length-inset, .28, .24, PATINA)
    for i in (1, 2, 3, 4, 5):
        w = m.wall(top[i], top[(i+1) % len(top)])
        w.box(w.length/2, ROOF, w.length, .34, .3, TERRA, -.17)
    return walls


def avenue(m, w):
    """Main front. Street-frame positions run south to north."""
    def at(s):
        return END-s
    modillions(w, at(7.2), at(-1.9), 13.75, TRIM)
    for z in (1.5, 9.85):
        w.box(at(2.65), z, 9.1, .22, .2, TRIM)
    for s, lights in ((.35, (1, 0, 0)), (6.25, (0, 1, 0))):
        for z, h, on in zip((2.35, 6.75, 10.95), (2.6, 2.4, 1.95), lights):
            win(w, at(s), z, .98, h, on, transom=z < 10)
    # Middle bay: paired sashes under a lunette gable.
    mid = 3.35
    w.box(at(mid), 5.8, 3.4, .4, 8.5, STONE, .1)
    for d in (-.72, .72):
        win(w, at(mid+d), 6.75, .85, 2.15, d > 0, arched=True, out=.3)
        win(w, at(mid+d), 10.95, 1.0, 1.95, 0, transom=False, out=.3)
    modillions(w, at(mid+1.7), at(mid-1.7), 13.75, TRIM, .3)
    gable(w, at(mid), CORNICE, 3.5, 2.65, 1.2, STONE, TRIM)
    w.arch(at(mid), 14.32, 1.95, 1.03, TRIM, .36, 10 if m.detail else 5)
    w.arch(at(mid), 14.36, 1.5, .8, GLASS, .42, 10 if m.detail else 5)
    posts(w, (at(mid-1.8), at(mid+1.8)), 9.7, 15.35, .24, STONE, TRIM, .3)

    # North bay with its round-headed loggia.
    c, half, depth = 9.63, 2.33, 1.95
    ring = [front(c+half, -.2), front(c+half, depth), front(c-half, depth), front(c-half, -.2)]
    m.prism(ring, -.8, CORNICE+.1, STONE)
    n, f, s = m.walls(ring)[:3]
    x = half
    for z in (1.5, 5.65, 9.85):
        f.box(x, z, 2*half, .22, .2, TRIM)
    f.arch(x, 1.95, 3.35, 3.5, TRIM, .06, 14 if m.detail else 7)
    f.arch(x, 2.15, 2.65, 2.95, SHADE, .12, 14 if m.detail else 7)
    if m.detail:
        for d in (-.46, .46):
            f.box(x+d, 2.15, .17, .1, 2.6, TRIM, .17)
        f.box(x, 4.0, 2.65, .1, .16, TRIM, .17)
    for i, d in enumerate((-1.02, 0, 1.02)):
        win(f, x+d, 6.75, .8, 2.4, i == 1)
    f.arch(x, 10.2, 3.5, 3.1, TRIM, .06, 14 if m.detail else 7)
    f.arch(x, 10.2, 2.65, 2.68, DARK, .12, 14 if m.detail else 7)
    balustrade(f, x-1.35, x+1.35, 10.15, TRIM, .24)
    modillions(f, 0, 2*half, 13.75, TRIM)
    gable(f, x, CORNICE, 2*half, 2.85, 3.1, STONE, TRIM, .12)
    for i in range(4):
        f.arch(x+(i-1.5)*.68, 14.5, .4, .92, GLASS, .2, 6 if m.detail else 3)
    posts(f, (0, 2*half), 9.7, 15.3, .25, STONE, TRIM, .02)
    for side in (s,):
        side.panel(side.length/2, 10.5, .8, 2.2, DARK, .07)
        win(side, side.length/2, 6.75, .75, 2.4, 0)


def porch(m, w):
    """Porte-cochere: one arch to the avenue and two on each flank."""
    lo, hi, reach = .3, 5.0, 6.7
    a, b = w.xy(END-hi, 0), w.xy(END-hi, reach)
    c, d = w.xy(END-lo, reach), w.xy(END-lo, 0)
    ring = [a, b, c, d]
    sides = m.walls(ring)[:3]
    spring, deck = 3.55, 5.55
    north, face, south = sides
    arcade_wall(face, [face.length/2], 1.62, spring, deck, .5, STONE, TRIM, face.length/2)
    for flank in (north, south):
        arcade_wall(flank, [reach*.25, reach*.75], 1.18, spring, deck, .5, STONE, TRIM, reach/4)
    m.prism(ring, deck, deck+.3, TRIM, cap="8f7a6d", bottom=True)
    for wall, start, stop in ((north, .1, reach), (face, 0, face.length), (south, 0, reach-.1)):
        wall.box(wall.length/2, deck-.12, wall.length+.3, .4, .22, TRIM, .12)
        balustrade(wall, start, stop, deck+.3, TRIM, -.15)
    for wall, s in ((face, .2), (face, face.length-.2)):
        x, y = wall.xy(s, -.2)
        m.box(x, y, deck+.3, .52, .52, 1.25, TRIM, wall.angle)
        m.column(x, y, deck+1.55, .3, .4, TRIM, 8, .12)
        # Plain projecting stones stand in for the carved spouts.
        side = -1 if s < 1 else 1
        m.beam(wall.pt(s, deck, 0), wall.pt(s+side*.7, deck+.12, .7), .17, TRIM, 5, .11)
    # Plinths and clustered shafts.
    shafts = 8 if m.detail else 5
    spots = [(face.xy(.35, -.3), 1), (face.xy(face.length-.35, -.3), 1)]
    for flank in (north, south):
        spots += [(flank.xy(reach/2, -.25), 0), (flank.xy(.3 if flank is south else reach-.3, -.25), 0),
                  (flank.xy(reach-.25 if flank is south else .25, -.25), 0)]
    for (x, y), big in spots:
        size = 1.15 if big else .8
        m.box(x, y, -.6, size, size, 2.0, STONE, face.angle, top=TRIM)
        m.box(x, y, spring-.35, size*.94, size*.8, .35, TRIM, face.angle)
        offsets = ((-.25, -.25), (.25, -.25), (.25, .25), (-.25, .25)) if big and m.detail else ((0, 0),)
        for u, v in offsets:
            q = (x+u*face.cs-v*face.sn, y+u*face.sn+v*face.cs)
            m.column(*q, 1.4, .2 if len(offsets) > 1 else .3, spring-1.75, TRIM, shafts, cap=False)
    # Raised landing, stair to the south drive and the low wall toward the street.
    floor = 1.35
    land = [w.xy(END-hi+.3, .02), w.xy(END-hi+.3, reach-.6),
            w.xy(END-2.1, reach-.6), w.xy(END-2.1, .02)]
    m.prism(land, -.6, floor, DEEP, cap="98857a")
    count = 7 if m.detail else 3
    for i in range(count):
        q = END-2.1+1.7*(i+.5)/count
        w.box(q, -.6, 1.7/count, 2.6, .6+floor*(count-i)/(count+1), "8b766b", 1.75)
    face.box(face.length/2, -.6, face.length-1.6, .4, 1.75, STONE, -.45, top=TRIM)
    w.arch(END-3.35, floor, 2.5, 3.6, TRIM, .06, 10 if m.detail else 5)
    w.arch(END-3.35, floor, 1.9, 3.2, warm("7d5334"), .12, 10 if m.detail else 5)
    x, y = w.xy(END-2.65, 3.3)
    m.box(x, y, 4.45, .3, .3, .5, warm("ffd694"))
    m.box(x, y, 4.95, .05, .05, .6, DARK)
    m.light(x, y, 4.5, 6.5, "ffc27a")


def tower(m):
    x, y = CORNER
    n = 32 if m.detail else 16
    m.column(x, y, -.8, R+.14, 2.3, STONE, n, cap=TRIM)
    m.column(x, y, 1.5, R, 11.7, STONE, n, cap=False)
    # Carved bands are only plain mouldings here.
    m.lathe(x, y, [(R, 13.2), (R+.28, 13.55), (R+.28, 13.8), (R+.1, 13.95),
                   (R+.1, 14.65), (R-.12, 14.8)], TRIM, n)
    m.column(x, y, 14.8, R-.12, 1.75, DEEP, n, cap=False)
    m.lathe(x, y, [(R-.12, 16.55), (R+.05, 16.62), (R+.05, 17.35), (R+.17, 17.5),
                   (R+.17, 17.95), (R+.36, 18.3)], TRIM, n)
    m.lathe(x, y, [(R+.36, 18.3), (R+.5, 18.38), (R+.5, 18.62), (R+.28, 18.75), (R-.3, 18.98)], PATINA, n)
    m.lathe(x, y, [(R-.3, 18.98), (.3, 22.45)], COPPER, n)
    m.lathe(x, y, [(.3, 22.45), (.13, 22.85), (.3, 23.1), (.1, 23.3), (.24, 23.6), (.04, 24.6)],
            PATINA, 8 if m.detail else 5)
    if m.detail:
        for z in (5.7, 9.75):
            m.lathe(x, y, [(R, z), (R+.14, z+.05), (R+.14, z+.22), (R, z+.3)], TRIM, n)
        for i in range(36):
            q = 2*pi*i/36
            m.box(x+(R+.2)*cos(q), y+(R+.2)*sin(q), 17.95, .32, .2, .33, TRIM, q)
    r = 2.95
    for i, bearing in enumerate((146, 192, 214, 262)):
        q = radians(bearing)

        def tangent(radius):
            cx, cy = x+radius*cos(q), y+radius*sin(q)
            return Wall(m, (cx+sin(q), cy-cos(q)), (cx-sin(q), cy+cos(q)))
        w = tangent(r)
        for f, (z, h) in enumerate(((2.4, 2.6), (6.8, 2.4), (10.95, 1.95))):
            win(w, 1, z, .98, h, (i, f) in ((1, 0), (2, 0), (3, 1)), transom=f < 2)
        win(tangent(r-.12), 1, 14.95, .9, 1.45, i == 0, transom=False)
        tangent(r+.14).panel(1, -.05, .95, 1.1, DARK, .04)
    if m.detail:
        # Little engaged shafts between the attic windows.
        for bearing in (100, 108, 116, 124, 161, 169, 177, 229, 236, 243, 250, 277, 285, 293, 301):
            q = radians(bearing)
            m.column(x+(R-.08)*cos(q), y+(R-.08)*sin(q), 14.8, .15, 1.75, TRIM, 6, cap=False)


def side_street(m, w):
    """Sunderland Place: red brick, two canted bows and matching gables."""
    left = w.a[0]

    def at(x):
        return x-left
    w.box(at(-1.6), -.8, 19.6, .3, 2.2, STONE, .1, top=TRIM)
    modillions(w, at(-11.5), at(8.2), 13.75, TERRA)
    # Blind openings beside the tower.
    for x in (-10.0, -8.5):
        for z, h in ((2.4, 2.4), (6.75, 2.35), (10.95, 1.95)):
            (w.arch if z == 6.75 else w.panel)(at(x), z, .95, h, TERRA, .06)
            if m.detail:
                w.box(at(x), z-.15, 1.2, .22, .15, TRIM, .06)
    # Paired sashes between the bows.
    for i, x in enumerate((-.65, .85)):
        win(w, at(x), 2.4, .98, 2.5, i == 1)
        win(w, at(x), 6.75, .98, 2.3, 0, arched=True)
        win(w, at(x), 10.95, 1.0, 1.95, i == 0, transom=False)
    for k, (x0, x1, rise) in enumerate(((-7.0, -1.65, 2.55), (1.85, 8.1, 3.35))):
        mid = (x0+x1)/2
        ring = [(x0, SOUTH+.1), (x0, SOUTH-.1), (x0+1.05, SOUTH-.95), (x1-1.05, SOUTH-.95),
                (x1, SOUTH-.1), (x1, SOUTH+.1)]
        m.prism(ring, 1.4, 10.2, BRICK, cap=TRIM)
        m.prism(ring, -.8, 1.4, STONE, cap=TRIM)
        faces = m.walls(ring)
        for j in (1, 2, 3):
            f = faces[j]
            for z in (5.7, 9.85):
                f.box(f.length/2, z, f.length+.05, .24, .22, TRIM)
            spots = (f.length/2,) if j != 2 else (f.length/2-.72, f.length/2+.72)
            for q, s in enumerate(spots):
                win(f, s, 2.4, .95, 2.55, (k, j, q) in ((0, 2, 0), (0, 2, 1), (1, 3, 0)))
                win(f, s, 6.75, .95, 2.5, (k, j, q) in ((1, 2, 0), (1, 2, 1)))
                if m.detail:
                    f.panel(s, .1, .8, .85, DARK, .05)
        # Round-arched attic arcade and gable.
        half = (x1-x0)/2
        w.box(at(mid), 10.2, 2*half, .5, 4.0, BRICK, .05)
        for i in (-1, 0, 1):
            win(w, at(mid+i*1.35), 10.95, .95, 2.0, k == 1 and i == 0, TERRA, arched=True,
                transom=False, out=.3)
        modillions(w, at(x0), at(x1), 13.75, TERRA, .3)
        gable(w, at(mid), CORNICE, 2*half, rise, 1.35, BRICK, TERRA)
        for d in (-.55, .55):
            win(w, at(mid+d), 14.4, .7, 1.0, 0, TRIM, transom=False, out=.3)
        if k:
            w.arch(at(mid), 15.6, 1.35, .72, TERRA, .36, 8 if m.detail else 4)
            w.arch(at(mid), 15.65, .9, .48, GLASS, .42, 8 if m.detail else 4)
        posts(w, (at(x0+.1), at(x1-.1)), 10.2, 15.3, .24, BRICK, TERRA, .3)
    # Low copper dormer.
    w.box(at(.1), 14.75, 2.1, 1.1, 1.0, COPPER, -.5, top=PATINA)
    w.panel(at(.1), 14.95, 1.5, .6, GLASS, .1)


def conservatory(m):
    """Copper and glass front, brick garden walls and a tiled skirt roof."""
    x0, x1, y0, y1 = 8.2, 17.85, -7.55, 1.45
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    walls = m.walls(ring)
    south, east, north = walls[:3]
    base, eave, top = 1.75, 7.0, 9.25
    m.sides(ring, -.8, ring, base, STONE)
    for i, w in enumerate(walls[:3]):
        m.quad((*w.a, base), (*w.b, base), (*w.b, eave), (*w.a, eave), BRONZE if i == 0 else BRICK)
    lip = [(x0, y0-.3), (x1+.3, y0-.3), (x1+.3, y1+.3), (x0, y1+.3)]
    roof = [(x0, y0+1.1), (x1-1.1, y0+1.1), (x1-1.1, y1-1.1), (x0, y1-1.1)]
    m.prism(lip, eave, eave+.35, PATINA, bottom=True)
    m.prism(lip, eave+.35, top, clay("6f5d5b"), cap=False, roof=roof)
    m.cap(roof, top, "a94f47")
    south.box(south.length/2, base-.1, south.length, .28, .22, PATINA)
    bay = south.length/6
    for i in range(6):
        s = (i+.5)*bay
        south.arch(s, 2.7, 1.3, 3.65, "7a3a32", .06, 10 if m.detail else 5)
        south.arch(s, 2.78, 1.14, 3.48, pane(i in (1, 4)), .11, 10 if m.detail else 5)
        if m.detail:
            south.box(s, 4.95, 1.2, .08, .1, "7a3a32", .13)
            south.box(s, 2.02, 1.0, .1, .38, PATINA, .05)
    for i in range(7):
        s = min(max(i*bay, .14), south.length-.14)
        south.box(s, base, .27, .3, 4.65, PATINA, .08)
        if m.detail:
            south.box(s, 6.0, .42, .42, .42, PATINA, .1)
    if m.detail:
        n = 26
        for i in range(n):
            south.box((i+.5)*south.length/n, eave-.2, .16, .3, .2, PATINA, .14)
    for s in (2.5, 6.4):
        win(east, s, 2.6, 1.35, 3.2, s > 5, TERRA, arched=True)
    win(north, 2.4, 2.6, 1.2, 3.0, 0, TERRA, arched=True)
    # Rooftop condenser.
    m.box(10.7, -3.7, top, 1.7, 1.25, .75, "c9cbc6")


def garden_side(m, walls):
    """Lower rounded wing, brick stair tower and rear windows."""
    arc = [(10.2+2.25*cos(radians(q)), 5.95+2.35*sin(radians(q)))
           for q in ((0, 18, 36, 54, 72, 90) if m.detail else (0, 45, 90))]
    ring = [(2.0, 2.5), (11.2, 1.6), (12.45, 3.7)] + arc + [(2.3, 8.1), (.7, 6.2)]
    m.prism(ring, -.8, 9.75, REAR, cap="c0b096")
    faces = m.walls(ring)
    m.sides(ring, 9.5, ring, 9.75, TERRA)
    for i, f in enumerate(faces):
        if m.detail and 1 <= i < len(faces)-2:
            f.box(f.length/2, 9.7, f.length+.05, .26, .28, TERRA)
    long = faces[-3]
    for i, s in enumerate((1.4, 3.6, 5.8)):
        win(long, s, 2.4, 1.05, 2.6, i == 1, TERRA, arched=True)
        win(long, s, 6.7, 1.05, 2.1, i == 2, TERRA, arched=True)
    # Stair and service tower at the north end of the front.
    shaft = [(-3.05, 8.74), (-.4, 6.8), (1.1, 8.86), (-1.55, 10.8)]
    m.prism(shaft, -.8, 17.7, REAR, cap="a8604e")
    if m.detail:
        for f in m.walls(shaft):
            f.box(f.length/2, 17.55, f.length+.2, .3, .28, TERRA)
        f = m.walls(shaft)[2]
        f.panel(f.length/2, 6.5, 1.9, 8.8, TERRA, .06)
    east = walls[1]
    for s, on in ((6.3, 0), (8.9, 1)):
        for z in (10.95, 14.35):
            win(east, s, z, .85, 1.75, on and z < 12, TERRA, transom=False)


def roofscape(m):
    top = ROOF
    # Chimneys and the raised red hatch seen on the flat roof.
    for x, y, w, d, a, h, paint in ((-7, -2.1, 2.1, 1.1, -.25, 1.25, REAR),
                                    (-1.1, 3.3, 1.9, 1.05, .94, 1.35, REAR),
                                    (7.75, -3.1, .8, 2.2, 0, 1.6, REAR)):
        m.box(x, y, top, w, d, h, paint, a, top=TERRA)
    base = rectangle(2.5, 2.4, 2.9, 2.9, -.64)
    m.prism(base, top, top+1.0, TERRA, cap=False)
    m.prism(rectangle(2.5, 2.4, 3.2, 3.2, -.64), top+1.0, top+1.75, "ad4d49",
            roof=rectangle(2.5, 2.4, .8, .8, -.64), cap="d8d0c4")
    m.box(5.9, -1.1, top, 2.0, .85, .8, PATINA)
    for x in (-1.7, -.1, 1.45, 3.0):
        m.box(x, -2.6, top, 1.0, 1.0, .85, "bfc2bf")
        if m.detail:
            m.cap(circle(x, -2.6, .36, 10), top+.89, "555b5c")
    if m.detail:
        m.box(5.4, 1.2, top, .5, 2.6, .45, "b5b5ae")


def build(m):
    walls = main_block(m)
    avenue(m, walls[6])
    porch(m, walls[6])
    tower(m)
    side_street(m, walls[0])
    conservatory(m)
    garden_side(m, walls)
    roofscape(m)
