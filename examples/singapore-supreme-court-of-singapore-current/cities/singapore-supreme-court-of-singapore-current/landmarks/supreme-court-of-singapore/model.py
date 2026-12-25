"""Supreme Court of Singapore. Local +X faces Supreme Court Lane, -Y Parliament Place."""
from math import cos, sin, tau
from art import circle, curtain, glass, metal, rectangle, silvered, standing_seam, warm

PLACE = dict(name="Supreme Court of Singapore", at=[103.850803, 1.290559], angle=-29.5,
             group="attraction", view=[0, -10, 22, 18.25, 60, -2], detail=95,
             replace=[[-39, -74, 39, 42]],
             lot=dict(ground=[-40.2, -75.4, 40.2, 43.2], surface="plaza"))

STONE = "ded9cc"
WHITE = "ebe7dc"
MARBLE = "cda873"
MARBLE2 = "d8b987"
JOINT = "8f7c5e"
FROST = "c3d0cd"
PAVING = "bdbab0"
ROOF = "98968e"
PLANT = "6f7b50"
STEEL = metal("a5a69f")
LOUVRE = metal("827c70")
DARK = metal("41454a")
GLASS = glass("33424d")
PANE = glass("45535a")
ATRIUM = curtain("40566a")
LAMP = warm("a9957a")
RIM = metal("bcc0c1")
SHELL = standing_seam("8d9092")
SEAM = metal("6c7073")

DECK = 22.6     # planted terraces
CROWN = 36.2    # roof of the inner court block
FLOOR = 4.35


def slab(m, x0, y0, x1, y1, z, h, tint, top=None, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=bottom)


def office(m, wall, seed):
    """Stone base, then four floors of marble, strip window and frosted glass."""
    n = max(1, round(wall.length/4.6))
    s = wall.length/2
    w = wall.length-1.1
    step = w/n
    wall.panel(s, .5, w, 3.6, MARBLE, .06)
    for f in range(4):
        z = 4.75+f*FLOOR
        wall.panel(s, z+.35, w, .95, MARBLE if f % 2 else MARBLE2, .06)
        wall.panel(s, z+1.3, w, 1.15, GLASS, .06)
        wall.panel(s, z+2.45, w, 1.05, FROST, .06)
        for i in range(n):
            if (seed*7+i*5+f*11+i*f*3) % 17 < 3:
                wall.panel(.55+(i+.5)*step, z+1.36, step-.35, 1.02, LAMP, .11)
        if m.detail:
            wall.box(s, z+3.62, wall.length, .55, .16, WHITE, .2)
    if m.detail:
        for i in range(n+1):
            wall.panel(.55+i*step, .5, .13, 21.2, STEEL, .13)
        for z in (1.7, 2.9):
            wall.panel(s, z, w, .07, JOINT, .1)


def marble(m, wall, s, w):
    """Large framed stone panel on the upper block."""
    wall.panel(s, DECK+1.1, w, CROWN-DECK-2.6, MARBLE2, .07)
    if m.detail:
        h = (CROWN-DECK-2.6)/6
        for i in range(6):
            if i % 3 == 1:
                wall.panel(s, DECK+1.1+i*h, w, h, MARBLE, .1)
            wall.panel(s, DECK+1.1+i*h, w, .09, JOINT, .14)
        for i in range(1, 3):
            wall.panel(s-w/2+w*i/3, DECK+1.1, .09, CROWN-DECK-2.6, JOINT, .14)


def glazing(m, wall, s, z, w, h, n):
    wall.panel(s, z, w, h, ATRIUM, .09)
    if m.detail:
        for i in range(n+1):
            wall.panel(s-w/2+w*i/n, z, .16, h, DARK, .15)
        for i in range(1, round(h/4.4)):
            wall.panel(s, z+i*4.4, w, .14, DARK, .16)


def sunshade(m, x0, y0, x1, y1, z):
    """Slatted canopy above a glazed slot."""
    slab(m, x0, y0, x1, y1, z, .22, LOUVRE)
    if m.detail:
        long_x = x1-x0 > y1-y0
        n = round(max(x1-x0, y1-y0)/1.8)
        for i in range(n+1):
            if long_x:
                x = x0+.1+(x1-x0-.2)*i/n
                slab(m, x-.09, y0, x+.09, y1, z+.22, .22, STEEL, bottom=False)
            else:
                y = y0+.1+(y1-y0-.2)*i/n
                slab(m, x0, y-.09, x1, y+.09, z+.22, .22, STEEL, bottom=False)


def pavilion(m, x0, y0, x1, y1, faces, seed, over):
    """An office range under its thin roof. over: west, south, east, north."""
    slab(m, x0, y0, x1, y1, 0, 22, STONE, top=False, bottom=False)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    walls = m.walls(ring)
    for j in faces:
        office(m, walls[j], seed+j)
    a, b, c, d = over
    slab(m, x0-a, y0-b, x1+c, y1+d, 22, DECK-22, WHITE, PAVING)


def podium(m):
    slab(m, -35.2, -66.5, 35.2, 40.4, 0, 21.6, DARK, ROOF, bottom=False)
    for side in (-1, 1):
        def span(a, b):
            return (a, b) if side > 0 else (-b, -a)
        outer = 1 if side > 0 else 3
        lane = (0, 0, 1.6, 0) if side > 0 else (1.6, 0, 0, 0)
        # Side ranges, interrupted by the transverse atrium.
        x0, x1 = span(26.6, 37.4)
        pavilion(m, x0, -68.6, x1, -4.6, (0, outer), 3+side, (lane[0], 1.6, lane[2], 0))
        pavilion(m, x0, 4.6, x1, 41.2, (outer, 2), 8+side, (lane[0], 0, lane[2], .8))
        # Projecting front range beside the main entrance.
        x0, x1 = span(7.1, 21.5)
        pavilion(m, x0, -72.4, x1, -43, (0, 1, 3), 12+side, (0, 1.6, 0, 0))
        pavilion(m, x0, 36, x1, 41.2, (2,), 17+side, (0, 0, 0, .8))
        # Recessed slots and the canopies over them.
        x0, x1 = span(21.5, 26.6)
        back = m.wall((x1, 40.4), (x0, 40.4))
        glazing(m, back, 2.55, 4.6, 5.1, 16.8, 3)
        x0, x1 = span(21.5, 26.6)
        front = m.wall((x0, -66.5), (x1, -66.5))
        glazing(m, front, 2.55, 4.6, 5.1, 17, 3)
        sunshade(m, x0-.7, -73.2, x1+.7, -65, 23.5)
        slab(m, x0, -71.6, x1, -66.5, 4.1, .35, DARK)
        slab(m, x0, -65, x1, -44, 21.6, .8, ROOF, PAVING, bottom=False)
        flank = m.wall((side*35.2, -4.6*side), (side*35.2, 4.6*side))
        glazing(m, flank, 4.6, 4.6, 9.2, 17, 6)
        a, b = span(31.8, 38.9)
        sunshade(m, a, -5.6, b, 5.6, 23.5)
        a, b = span(35.2, 38.2)
        slab(m, a, -4.6, b, 4.6, 4.1, .35, DARK)
        # Tall slender posts at the roof edge.
        posts = [(38.6, y) for y in (-69.8, -59, -48.2, -37.4, -26.6, -15.8, -5,
                                     5, 14.1, 23.2, 32.3, 41.4)]
        posts += [(7.5, -73.6), (21.1, -73.6), (27, -69.8)]
        for x, y in posts:
            m.column(side*x, y, 0, .27, 22, STEEL, 6 if m.detail else 3, cap=False)
    glazing(m, m.wall((7.1, 40.4), (-7.1, 40.4)), 7.1, 4.6, 14.2, 16.8, 8)
    # Main entrance and the light grid over the long atrium.
    front = m.wall((-7.1, -66.5), (7.1, -66.5))
    glazing(m, front, 7.1, 5.4, 14.2, 16.2, 8)
    slab(m, -7.1, -74, 7.1, -66.5, 4.7, .5, DARK, GLASS)
    sunshade(m, -8.4, -74, 8.4, -64, 23.7)
    slab(m, -7.1, -64, 7.1, -45, 21.6, 1, STEEL, PANE, bottom=False)
    if m.detail:
        for i in range(12):
            slab(m, -7.1, -63.8+i*1.65, 7.1, -63.5+i*1.65, 22.6, .12, STEEL, bottom=False)
        for x in (-4.7, -2.35, 0, 2.35, 4.7):
            slab(m, x-.1, -64, x+.1, -45, 22.6, .16, STEEL, bottom=False)


def court(m):
    """Marble-faced criminal courts around the cross-shaped atrium."""
    ring = rectangle(0, -3, 64, 84)
    m.prism(ring, 21.6, CROWN, WHITE, ROOF)
    south, east, north, west = m.walls(ring)
    height = CROWN-DECK
    for face in (south, north):
        for u in (-1, 1):
            face.panel(32+u*29.1, DECK, 5.1, height-.5, PANE, .08)
            marble(m, face, 32+u*17, 17)
            if m.detail:
                for v in (27.4, 29.1, 30.8):
                    face.panel(32+u*v, DECK, .13, height-.5, DARK, .13)
                for z in (4.4, 8.8):
                    face.panel(32+u*29.1, DECK+z, 5.1, .13, DARK, .14)
        glazing(m, face, 32, DECK, 13.4, height-.3, 8)
    for face, sign in ((east, 1), (west, -1)):
        middle = 42+3*sign
        glazing(m, face, middle, DECK, 9.2, height-.3, 6)
        for u in (-1, 1):
            for k in range(3):
                # The grey stair core occupies the north end.
                if u*sign > 0 and k == 2:
                    face.panel(middle+u*33.6, DECK, 9, height, metal("96999a"), .08)
                    if m.detail:
                        for z in range(1, 9):
                            face.panel(middle+u*33.6, DECK+z*1.5, 9, .11, DARK, .13)
                else:
                    marble(m, face, middle+u*(11+k*12.2), 11.3)
        if sign < 0:
            marble(m, face, middle+42.7, 3)
        else:
            marble(m, face, middle-42.7, 3)
    # Roof lights along both edges and over the long atrium.
    for x in (-29.2, 29.2):
        slab(m, x-2.3, -44.3, x+2.3, 28, CROWN, .3, STEEL, PANE, bottom=False)
        if m.detail:
            for i in range(1, 16):
                y = -44.3+72.3*i/16
                slab(m, x-2.3, y-.1, x+2.3, y+.1, CROWN+.3, .1, STEEL, bottom=False)
    slab(m, -7, -44.6, 7, -14, CROWN, .32, STEEL, metal("9da2a1"), bottom=False)
    if m.detail:
        for i in range(12):
            y = -44+i*2.4
            slab(m, -7, y, 7, y+.18, CROWN+.32, .12, DARK, bottom=False)
        for x in (-4.6, -2.3, 0, 2.3, 4.6):
            slab(m, x-.09, -44.6, x+.09, -18, CROWN+.32, .16, DARK, bottom=False)
    sunshade(m, -7.8, -47.6, 7.8, -43.4, CROWN+.65)
    for s in (-1, 1):
        a, b = sorted((s*30.8, s*34))
        sunshade(m, a, -5.2, b, 5.2, CROWN+.65)
    # Screened plant between the disc and the north parapet.
    for x in (-17, 17):
        slab(m, x-11, 33.8, x+11, 38, CROWN, 2.7, LOUVRE, ROOF, bottom=False)
        if m.detail:
            for y in (33.8, 38):
                for i in range(12):
                    slab(m, x-11+i*2, y-.13, x-10.8+i*2, y+.13, CROWN, 3, WHITE, bottom=False)


def disc(m):
    n = 60 if m.detail else 36
    m.column(0, 0, CROWN, 12, 2.4, GLASS, 24 if m.detail else 12, cap=False)
    # Mirrored belly, louvred collar, outward leaning windows and a rolled rim.
    m.lathe(0, 0, [(12, 38.6), (15, 38.6), (23.5, 41.4)], silvered("343b42"), n)
    m.lathe(0, 0, [(23.5, 41.4), (24, 41.7), (29.3, 42.8)], LOUVRE, n)
    m.lathe(0, 0, [(29.3, 42.8), (29.6, 43.1)], RIM, n)
    m.lathe(0, 0, [(29.6, 43.1), (32.7, 45.8)], glass("4a4640"), n)
    m.lathe(0, 0, [(32.7, 45.8), (33.5, 46.3), (33.35, 47.1), (32.3, 47.7)], RIM, n)
    rings = [(32.3, 47.7), (22, 49.05), (11, 49.95), (1.7, 50.3)]
    m.lathe(0, 0, rings, SHELL, n)
    m.column(0, 0, 50.3, 1.7, .2, RIM, 12, upper=1.2)

    def at(a, r, z):
        return (r*cos(a), r*sin(a), z)

    # A few occupied rooms, identical in both versions.
    for i in range(60):
        if (i*7+i*i) % 19 < 3:
            a, b = tau*(i+.1)/60, tau*(i+.9)/60
            k = 1.004
            m.quad(at(a, 29.95*k, 43.38), at(b, 29.95*k, 43.38),
                   at(b, 32.3*k, 45.42), at(a, 32.3*k, 45.42), LAMP)
    # Raking struts carry the overhang down to the roof.
    for i in range(16 if m.detail else 8):
        a = tau*(i+.5)/(16 if m.detail else 8)
        for t in ((-.09, .09) if m.detail else (0,)):
            m.beam(at(a, 17.5, CROWN), at(a+t, 24.2, 41.9), .3, DARK, 4 if m.detail else 3)
    # Radial seams and two walkways on the shell.
    for i in range(30 if m.detail else 10):
        a = tau*i/(30 if m.detail else 10)
        for (r, z), (s, h) in zip(rings, rings[1:]):
            m.wire(at(a, r, z+.06), at(a, s, h+.06), .08 if i % 3 else .13, RIM if not i % 15 else SEAM)
    for r, z in rings[1:3]:
        for i in range(n):
            m.wire(at(tau*i/n, r, z+.08), at(tau*(i+1)/n, r, z+.08), .12, SEAM)
    if m.detail:
        for i in range(60):
            a, b = tau*i/60, tau*(i+1)/60
            m.wire(at(a, 29.75, 43.1), at(a, 32.85, 45.8), .07, STEEL)
            m.wire(at(a, 33.45, 46.95), at(b, 33.45, 46.95), .04, SEAM)
            for r, z in ((25.5, 41.98), (27.4, 42.36)):
                m.wire(at(a, r, z), at(b, r, z), .09, DARK)
            # Safety line around the roof edge.
            m.wire(at(a, 31.4, 48.45), at(b, 31.4, 48.45), .04, STEEL)
            if i % 3 == 0:
                m.wire(at(a, 31.4, 47.8), at(a, 31.4, 48.45), .04, STEEL)


def gardens(m):
    """Planters and small trees at the foot of the upper block."""
    for s in (-1, 1):
        for y0, y1 in ((-44, -7), (7, 36)):
            slab(m, s*34.6-1.1, y0, s*34.6+1.1, y1, DECK, .5, STONE, PLANT, bottom=False)
            count = round((y1-y0)/4.8)
            for i in range(count):
                m.tree(s*34.6, y0+(i+.5)*(y1-y0)/count, DECK+.5, 4.3+(i*3 % 4)*.3)
        slab(m, s*14.3-6.3, -50.6, s*14.3+6.3, -47.4, DECK, .5, STONE, PLANT, bottom=False)
        for i in range(4):
            m.tree(s*14.3-4.8+i*3.2, -49, DECK+.5, 4.7+(i % 2)*.5)
        slab(m, s*32-4, -50.6, s*32+4, -47.4, DECK, .5, STONE, PLANT, bottom=False)
        for i in range(2):
            m.tree(s*32-2+i*4, -49, DECK+.5, 4.6)


def build(m):
    podium(m)
    court(m)
    disc(m)
    gardens(m)
    m.light(0, -73, 2.2, 6, "ffd49a")
    for s in (-1, 1):
        m.light(s*24, -71.5, 3.2, 5, "ffd49a")
        m.light(s*37.5, 0, 3.2, 6, "ffd49a")
