"""Haji Ali Dargah, the marble shrine, mosque and minaret on an islet off Worli."""
from math import cos, pi, sin, tau
from art import (ashlar, circle, glass, lit_stone, metal, pavers, rectangle, scale,
                 warm, washed)

# Local axes follow the sanatorium, 4.4 degrees clockwise of north.
SANATORIUM = [(-12.8, -16.1), (-1.07, -16.1), (-1.07, 28.1), (-12.8, 28.1)]
WEST_WING = [(-15.8, -30.55), (2.85, -30.55), (2.85, -21.4), (-7.1, -21.4), (-7.1, -16.1), (-15.8, -16.1)]
EAST_RANGE = [(6.35, -33.0), (31.1, -34.9), (33.0, -9.1), (24.9, -8.5), (23.6, -25.0), (17.3, -24.5),
              (17.7, -21.0), (12.3, -20.6), (12.1, -24.1), (6.9, -23.7)]
NORTH_EAST = [(23.6, -8.45), (31.4, -8.45), (31.4, .4), (23.6, .4)]
TOMB = rectangle(12.4, 8.2, 17.2, 16.8)
MOSQUE = rectangle(11.7, 26.8, 18.0, 18.2)
STORE = rectangle(-13.3, 33.4, 7.0, 7.2)

PLACE = dict(name="Haji Ali Dargah", at=[72.8089, 18.9827], angle=-4.4, group="attraction",
             view=[8, 0, 6, 19.15, 56, -28], anchor=[12.4, 8.2, 18], detail=60,
             replace=[SANATORIUM, WEST_WING, EAST_RANGE, NORTH_EAST, TOMB, MOSQUE, STORE],
             lot=dict(ground=[(-24, -19), (-18, -33), (4, -38), (32.5, -38), (35, 1),
                              (26, 24), (23.5, 39), (-19, 41), (-24, 33)], surface="plaza"))

MARBLE = ashlar("fbf6ea")
GLOW = lit_stone("f3eee0")   # soft architectural floodlighting on the tall marble pieces
WHITE = "f8f5ec"
DOME = washed("f4efe2")   # smooth, softly lit after dark
TRIM = "fffbf0"
SHADE = "dcd7ca"
JALI = ashlar("aaa698")
ROOF = "cbc7ba"
FLOOR = pavers("d5cdbc")
DARK = glass("343d42")
DOOR = "4a4238"
FLAG = "1c7a4a"
BASE = .1
H = 5.9    # parapet of the single-storey ranges


def bulb(m, x, y, z, r, h, tint=TRIM):
    """Ribbed bud, neck and spike that finish every pier here."""
    n = 10 if m.detail else 4
    m.lathe(x, y, [(r*.55, z), (r, z+h*.28), (r*.78, z+h*.48), (r*.16, z+h*.64),
                   (r*.3, z+h*.76), (0, z+h)] if m.detail else
            [(r, z), (r*.9, z+h*.4), (0, z+h)], tint, n)


def pier(m, x, y, z, w, h, cap):
    m.box(x, y, z, w, w, h, MARBLE, top=TRIM, bottom=False)
    if m.detail:
        m.box(x, y, z+h, w*1.35, w*1.35, .16, TRIM)
    bulb(m, x, y, z+h+.1, w*.56, cap)


def kiosk(m, x, y, z, r, h, tint=DOME, n=8):
    """Open domed chhatri. h is its height without the spike."""
    legs = h*.46
    if not m.detail:
        for i in range(4):
            a = tau*(i+.5)/4
            m.beam((x+r*.8*cos(a), y+r*.8*sin(a), z), (x+r*.8*cos(a), y+r*.8*sin(a), z+legs), r*.15, MARBLE, 3)
        m.lathe(x, y, [(r*1.3, z+legs), (r*.88, z+h*.57), (r*.8, z+h*.75), (0, z+h*1.3)], tint, 6)
        return
    m.column(x, y, z, r, h*.07, TRIM, n)
    for i in range(n if m.detail else 4):
        a = tau*(i+.5)/(n if m.detail else 4)
        m.beam((x+r*.82*cos(a), y+r*.82*sin(a), z+h*.07),
               (x+r*.82*cos(a), y+r*.82*sin(a), z+legs), r*.11, MARBLE, 5 if m.detail else 3)
    m.column(x, y, z+legs, r*1.0, h*.05, MARBLE, n, cap=False)
    m.lathe(x, y, [(r*1.0, z+legs-.02), (r*1.32, z+legs+h*.04), (r*.88, z+legs+h*.11)], TRIM, n)
    sides, steps = (16, 5) if m.detail else (8, 3)
    top = z+legs+h*.11
    m.lathe(x, y, [(r*.8, top), (r*.9, top+h*.1), (r*.72, top+h*.26), (r*.3, top+h*.39),
                   (r*.12, top+h*.45)][:steps] + ([] if steps == 5 else [(r*.12, top+h*.45)]), tint, sides)
    bulb(m, x, y, top+h*.42, r*.24, h*.34)


def lattice(m, wall, s, z, w, h, door=False):
    """Pointed marble surround with a pierced screen or a dark opening."""
    if m.detail:
        wall.panel(s, z-.12, w+.5, h+.5, TRIM, .05)
    wall.arch(s, z, w, h, DOOR if door else JALI, .1, 10 if m.detail else 4)
    if m.detail and not door:
        for i in range(1, 5):
            t = -w/2+w*i/5
            top = h-w/2+(max(0, (w/2)**2-t*t))**.5
            wall.panel(s+t, z, .1, top, TRIM, .14)
        for j in range(1, int(h/.55)):
            v = j*.55
            half = w/2 if v < h-w/2 else (max(0, (w/2)**2-(v-h+w/2)**2))**.5
            if half > .15:
                wall.panel(s, z+v, half*2, .09, TRIM, .16)


def parapet(m, ring, z, h, t=.28, teeth=.95):
    """Coping wall. teeth is the crenel spacing, or 0 for a plain edge."""
    for wall in m.walls(ring):
        if not m.detail:
            for out, a, b in ((0, 0, wall.length), (-t, wall.length, 0)):
                m.quad(wall.pt(a, z, out), wall.pt(b, z, out), wall.pt(b, z+h, out), wall.pt(a, z+h, out), MARBLE)
            m.quad(wall.pt(0, z+h, 0), wall.pt(wall.length, z+h, 0), wall.pt(wall.length, z+h, -t), wall.pt(0, z+h, -t), TRIM)
            continue
        wall.box(wall.length/2, z, wall.length, t, h, MARBLE, -t/2, TRIM)
        if m.detail:
            wall.box(wall.length/2, z-.22, wall.length+.3, .5, .2, TRIM, .02)
            n = int(wall.length/teeth) if teeth else 0
            for i in range(n):
                s = wall.length*(i+.5)/n
                a, b, c = (wall.pt(s-teeth*.36, z+h, -t/2), wall.pt(s+teeth*.36, z+h, -t/2),
                           wall.pt(s, z+h+.42, -t/2))
                m.tri(a, b, c, TRIM)
                m.tri(b, a, c, TRIM)


def tomb(m):
    x, y = 12.4, 8.2
    m.prism(TOMB, BASE, 6.1, MARBLE, ROOF)
    parapet(m, TOMB, 6.1, .65)
    if m.detail:
        m.prism(scale(TOMB, 1.03, x, y), BASE, .65, TRIM)
    # South and west porches carry the two public doors.
    for j, wall in enumerate(m.walls(TOMB)):
        if j == 2:      # the north side adjoins the mosque
            continue
        for i in range(5):
            s = wall.length*(i+.5)/5
            lattice(m, wall, s, 1.0 if i != 2 else .7, 2.05, 3.6 if i != 2 else 3.9, i == 2)
            if m.detail and i:
                wall.box(wall.length*i/5, .65, .34, .3, 5.2, TRIM, .1)
        for i in range(1, 5):
            if i in (1, 4) or m.detail:
                pier(m, *wall.xy(wall.length*i/5, -.35), 6.4, .62, .75, 1.35)
        m.light(*wall.xy(wall.length/2, 1.4), 2.6, 7, "ffd9a0")
    for px, py in TOMB:
        px, py = x+(px-x)*.955, y+(py-y)*.955
        m.box(px, py, 6.1, 1.25, 1.25, 1.35, MARBLE, top=TRIM, bottom=False)
        kiosk(m, px, py, 7.45, .56, 2.3)
    # Raised central hall, beaded drum and the fluted onion dome.
    hall = rectangle(x, y, 10.7, 10.7)
    m.prism(hall, 6.1, 7.7, MARBLE, ROOF)
    parapet(m, hall, 7.7, .4)
    for px, py in hall:
        pier(m, x+(px-x)*.94, y+(py-y)*.94, 7.7, .55, .7, 1.1)
    n = 32 if m.detail else 20
    m.column(x, y, 7.7, 4.15, .95, MARBLE, n)
    m.column(x, y, 8.45, 4.4, .28, TRIM, n)
    profile = [(4.02, 8.7), (4.32, 9.5), (4.4, 10.5), (4.18, 11.6), (3.62, 12.6), (2.7, 13.4), (1.5, 13.95), (.75, 14.15)]
    if m.detail:
        def rib(i, r, z):
            q = r*(1.0 if i % 2 else .945)
            return (x+q*cos(tau*i/56), y+q*sin(tau*i/56), z)
        for (r, z), (q, w) in zip(profile, profile[1:]):
            for i in range(56):
                m.quad(rib(i, r, z), rib(i+1, r, z), rib(i+1, q, w), rib(i, q, w), DOME)
    else:
        m.lathe(x, y, [profile[i] for i in (0, 2, 3, 5, 7)], DOME, 20)
    m.lathe(x, y, [(1.15, 14.05), (1.2, 14.25), (.42, 15.0), (.16, 15.7)], TRIM, 12 if m.detail else 8)
    bulb(m, x, y, 15.6, .42, 1.3)
    bulb(m, x, y, 16.6, .26, 1.6)


def mosque(m):
    m.prism(MOSQUE, BASE, 6.6, MARBLE, ROOF)
    parapet(m, MOSQUE, 6.6, .85)
    for j, wall in enumerate(m.walls(MOSQUE)):
        if j == 0:
            continue
        for i in range(6):
            s = wall.length*(i+.5)/6
            if j == 1 and i == 3:
                continue    # the minaret stands against this bay
            lattice(m, wall, s, 1.0, 1.75, 3.7, j == 1 and i == 2)
            if m.detail:
                wall.panel(s, 5.35, 2.1, .72, JALI, .06)
        if m.detail:
            for i in range(1, 6):
                pier(m, *wall.xy(wall.length*i/6, -.3), 6.9, .5, .65, 1.1)
    for px, py in MOSQUE:
        px, py = 11.7+(px-11.7)*.955, 26.8+(py-26.8)*.955
        m.box(px, py, 6.6, 1.1, 1.1, 1.5, MARBLE, top=TRIM, bottom=False)
        kiosk(m, px, py, 8.1, .5, 1.9)


def balcony(m, x, y, z, r):
    m.lathe(x, y, [(r*.74, z-.95), (r, z), (r, z+1.05)], GLOW, 8)
    m.cap(circle(x, y, r, 8), z+.95, FLOOR)
    if m.detail:
        ring = circle(x, y, r, 8)
        m.edge(ring, z+1.08, .09, TRIM, 4)
        m.edge(ring, z, .09, TRIM, 4)
        for wall in m.walls(ring):
            wall.panel(wall.length/2, z+.2, wall.length*.72, .62, JALI, .03)


def minaret(m):
    """Octagonal, two balconies and a domed lantern. 85 ft above the courtyard."""
    x, y = 20.9, 28.6
    m.column(x, y, BASE, 2.45, 1.3, TRIM, 8)
    m.column(x, y, 1.4, 2.15, 5.5, GLOW, 8, 2.05, cap=False)
    m.column(x, y, 6.9, 2.05, 5.4, GLOW, 8, 1.8, cap=False)
    balcony(m, x, y, 12.6, 2.55)
    m.column(x, y, 13.5, 1.72, 4.6, GLOW, 8, 1.6, cap=False)
    balcony(m, x, y, 18.4, 2.25)
    if m.detail:
        for z, h, r, q in ((1.9, 4.4, 2.14, 2.06), (7.5, 4.0, 2.03, 1.84), (14.0, 3.1, 1.71, 1.63)):
            a, b = circle(x, y, r+.04, 8), circle(x, y, q+.04, 8)
            for i in range(8):
                k = (i+1) % 8
                def at(p, j, t, e):
                    return (p[i][0]+(p[k][0]-p[i][0])*t, p[i][1]+(p[k][1]-p[i][1])*t, e)
                m.quad(at(a, i, .24, z), at(a, i, .76, z), at(b, i, .76, z+h), at(b, i, .24, z+h), JALI)
        for z, r in ((6.8, 2.2), (1.35, 2.5)):
            m.edge(circle(x, y, r, 8), z, .13, TRIM, 4)
    # Lantern. The dark inner core stays small so the sky reads between columns.
    for i in range(8):
        a = tau*(i+.0)/8
        m.beam((x+1.4*cos(a), y+1.4*sin(a), 19.3), (x+1.4*cos(a), y+1.4*sin(a), 21.5), .15, MARBLE, 5 if m.detail else 3)
    m.column(x, y, 21.3, 1.55, .35, MARBLE, 8, cap=False)
    m.lathe(x, y, [(1.5, 21.45), (2.2, 21.35), (2.2, 21.47), (1.5, 21.95)], TRIM, 8)
    m.lathe(x, y, [(1.38, 21.9), (1.5, 22.5), (1.36, 23.2), (.92, 23.85), (.3, 24.3)], DOME, 20 if m.detail else 10)
    bulb(m, x, y, 24.2, .38, 1.8)
    m.wire((x+.9, y+.2, 22.6), (x+.9, y+.2, 25.8), .05, metal("8b8b84"))
    a, b, c, d = (x+.9, y+.2, 24.8), (x+2.6, y+.5, 24.65), (x+2.6, y+.5, 25.55), (x+.9, y+.2, 25.7)
    m.quad(a, b, c, d, FLAG)
    m.quad(d, c, b, a, FLAG)
    m.light(x, y, 20.4, 5, "ffdca6")
    m.light(x+1.8, y, 8, 8, "ffe3b8")


def sanatorium(m):
    """Three floors behind long sea balconies, with the raised stair block."""
    main = [(-11.2, -4.4), (-1.07, -4.4), (-1.07, 28.1), (-11.2, 28.1)]
    m.prism(main, BASE, 9.7, SHADE, ROOF)
    parapet(m, [(-12.8, -4.4), (-1.07, -4.4), (-1.07, 28.1), (-12.8, 28.1)], 9.7, .75, teeth=0)
    # West balconies are open slabs with solid fronts and end walls.
    for z in (3.35, 6.55, 9.45):
        m.box(-12.0, 11.85, z, 1.62, 32.5, .25, WHITE)
        if z < 9:
            m.box(-12.72, 11.85, z+.25, .16, 32.5, .85, WHITE, bottom=False)
    for i in range(10):
        y = -4.2+32.1*i/9
        if m.detail or i in (0, 3, 6, 9):
            m.box(-12.55, y, BASE, .36, .36, 9.4, WHITE, top=False, bottom=False)
    for y in (-4.25, 27.95):
        m.box(-12.0, y, BASE, 1.6, .28, 9.5, WHITE, bottom=False)
    faces = [(m.wall((-11.2, 28.1), (-11.2, -4.4)), 12), (m.wall((-1.07, -4.4), (-1.07, 28.1)), 12),
             (m.wall((-1.07, 28.1), (-11.2, 28.1)), 3)]
    for j, (wall, n) in enumerate(faces):
        for f in range(3):
            z = .9+3.2*f
            if not m.detail:
                wall.panel(wall.length/2, z+.3, wall.length-1.6, 1.35, DARK, .04)
            for i in range(n):
                s = wall.length*(i+.5)/n
                on = (i*7+f*5+j*3+i*f) % 11 < 2
                if m.detail or on:
                    wall.panel(s, z+.2, 1.35, 1.5, warm("8e8674") if on else DARK, .08)
        if m.detail and j:
            for f in range(3):
                wall.box(wall.length/2, 2.85+3.2*f, wall.length-.5, .7, .14, TRIM, .3)
    # Stair block at the south end, lower shoulder and roof loggia.
    m.box(-4.2, -8.4, BASE, 14.1, 8.0, 12.6, WHITE, top=ROOF, bottom=False)
    m.box(-4.2, -8.4, 12.7, 14.5, 8.4, .25, TRIM, top=ROOF)
    m.box(-4.97, -14.25, BASE, 15.64, 3.7, 8.1, WHITE, top=ROOF, bottom=False)
    south = m.wall((-12.79, -16.1), (2.85, -16.1))
    for i in range(6):
        south.arch(1.5+2.53*i, 6.35, 1.5, 1.35, DARK, .05, 6 if m.detail else 3)
    south.box(south.length/2, 8.2, south.length+.4, .5, .3, TRIM)
    tower = m.wall((-11.25, -4.4), (-11.25, -12.4))
    for f in range(4):
        tower.panel(4, 1.4+3.0*f, 3.2, 1.1, DARK, .05)
    # Landings and small rooms on the courtyard and south sides of the block.
    for wall, n, floors in ((m.wall((2.85, -12.4), (2.85, -4.4)), 2, (1.6, 4.6, 7.6, 10.3)),
                            (m.wall((-11.25, -12.4), (2.85, -12.4)), 4, (10.3,)),
                            (m.wall((2.85, -16.1), (2.85, -12.4)), 1, (1.6, 4.6)),
                            (m.wall((2.85, -4.4), (-1.0, -4.4)), 1, (4.6, 7.6, 10.3))):
        for f, z in enumerate(floors):
            for i in range(n):
                s = wall.length*(i+.5)/n
                wall.panel(s, z, 1.5, 1.3, warm("8e8674") if (f*3+i*2+n) % 7 == 1 else DARK, .05)
                if m.detail:
                    wall.box(s, z+1.42, 2.0, .55, .12, TRIM, .27)
    if m.detail:
        for x, y in ((-6, 3), (-5, 15), (-8, 22)):
            m.box(x, y, 9.7, 1.8, 1.5, 1.25, SHADE)
    # Low sea-side store and the plain covered link beside the mosque.
    m.prism(STORE, BASE, 4.3, WHITE, ROOF)
    parapet(m, STORE, 4.2, .25, teeth=0)
    m.box(-3.2, 32.6, 3.0, 11.4, 6.6, .22, ROOF)
    for x in (-8.3, -5, -1.6, 1.8):
        for y in (29.6, 35.6):
            m.box(x, y, BASE, .28, .28, 2.95, WHITE, top=False, bottom=False)


def wing(m, ring, first, skip=()):
    m.prism(ring, BASE, H-.75, WHITE, ROOF)
    parapet(m, ring, H-.8, .85, teeth=0)
    for j, wall in enumerate(m.walls(ring)):
        if j in skip or wall.length < 4:
            continue
        n = max(2, round(wall.length/2.9))
        for i in range(n):
            s = wall.length*(i+.5)/n
            on = (i*5+j*7+first) % 9 == 0
            wall.panel(s, 2.0, 1.55, 1.65, warm("91866f") if on else DARK, .05)
            if m.detail:
                wall.panel(s, H-.55, 2.1, .5, JALI, .03)
                wall.panel(s, 2.0, .09, 1.65, TRIM, .08)
        wall.box(wall.length/2, 3.95, wall.length, 1.0, .16, TRIM, .45)
        if j == 0:     # projecting bays below the main gate parapet
            for i in range(1, n, 3):
                s = wall.length*(i+.5)/n
                wall.box(s, 1.05, 3.0, .85, .9, WHITE, .42)
                if m.detail:
                    wall.panel(s, 1.2, 2.7, .55, JALI, .87)


def gate(m):
    x, y, w, d = 4.6, -31.9, 7.7, 3.4
    open_w, spring, crown = 3.5, 4.9, 6.9
    for side in (-1, 1):
        m.box(x+side*(open_w/2+w/2)/2, y, BASE, (w-open_w)/2, d, 11.3, GLOW, bottom=False, top=TRIM)
    m.box(x, y, crown+.4, open_w, d, 11.4-crown-.4, GLOW, top=TRIM)
    n = 12 if m.detail else 6
    arc = [(open_w/2*cos(pi*i/n), spring+(crown-spring)*sin(pi*i/n)) for i in range(n+1)]
    for sign in (-1, 1):
        fy = y+sign*d/2
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            q = [(x+a, fy, za), (x+a, fy, crown+.4), (x+b, fy, crown+.4), (x+b, fy, zb)]
            m.quad(*(q if sign < 0 else q[::-1]), GLOW)
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((x+a, y-d/2, za), (x+b, y-d/2, zb), (x+b, y+d/2, zb), (x+a, y+d/2, za), SHADE)
    for sign, wall in ((-1, m.wall((x-w/2, y-d/2), (x+w/2, y-d/2))), (1, m.wall((x+w/2, y+d/2), (x-w/2, y+d/2)))):
        # Blank inscription panel. Lettering is intentionally left out.
        wall.panel(w/2, 8.2, 4.1, 1.25, TRIM, .06)
        if m.detail:
            wall.panel(w/2, 8.35, 3.8, .95, JALI, .1)
            for z in (7.55, 9.75, 10.9):
                wall.box(w/2, z, w-1.2, .3, .16, TRIM, .08)
            for (a, za), (b, zb) in zip(arc, arc[1:]):
                m.beam((x+a, y+sign*(d/2+.05), za), (x+b, y+sign*(d/2+.05), zb), .12, TRIM, 4)
        wall.box(w/2, 11.2, w-1.2, .22, .7, TRIM, -.12)
    for side in (-1, 1):
        for sign in (-1, 1):
            px, py = x+side*(w/2-.1), y+sign*(d/2-.35)
            m.column(px, py, BASE, .82, 12.0, GLOW, 8)
            if m.detail:
                for z in (3.2, 6.0, 8.8, 11.6):
                    m.column(px, py, z, .93, .2, TRIM, 8)
        kiosk(m, x+side*(w/2-.1), y, 12.1, .78, 2.65)
    m.column(x, y, 11.4, 1.5, .9, MARBLE, 8)
    kiosk(m, x, y, 12.3, 1.22, 3.5)
    # Short marble stair on the causeway side.
    for i in range(5 if m.detail else 2):
        k = 5 if m.detail else 2
        m.box(x, y-d/2-.35-.32*i, BASE, 6.0, .7, .7*(k-i)/k, TRIM, bottom=False)
    m.light(x, y-d/2-1.3, 3.4, 10, "ffe0ad")
    m.light(x, y+d/2+1.3, 3.4, 8, "ffe0ad")


def courtyard(m):
    ground = [(-21.5, -17), (-16.5, -31.6), (3, -36.2), (31.8, -36.2), (33.6, 1), (24.5, 23), (22.8, 37.5), (-17.5, 38.5), (-21.5, 32)]
    m.cap(ground, BASE, FLOOR)
    beds = [(7.2, -9.5, 5.4, 2.1), (16.8, -8.6, 5.6, 2.0), (1.3, 4.5, 1.2, 8)]
    for x, y, w, d in beds:
        m.box(x, y, BASE, w, d, .5, "a65a41", top="4d7043", bottom=False)
    for x, y, h in ((2.1, -1.6, 10.5), (6.0, -9.5, 11), (8.6, -13.8, 9.5), (17.2, -8.6, 9), (24.6, 25.5, 8.5)):
        m.tree(x, y, BASE, h, "palm")
    for x, y in ((4.6, -18), (20.7, -6), (22.8, 14)):
        if m.detail:
            m.beam((x, y, BASE), (x, y, 4.1), .07, metal("c9c8bf"), 5)
        m.light(x, y, 4.3, 9, "ffd69a", True)


def build(m):
    courtyard(m)
    sanatorium(m)
    wing(m, WEST_WING, 2, skip=(1, 2, 3))
    wing(m, EAST_RANGE, 4, skip=(9,))
    m.prism(NORTH_EAST, BASE, 5.6, WHITE, ROOF)
    parapet(m, NORTH_EAST, 5.6, .5, teeth=0)
    for wall in m.walls(NORTH_EAST)[1:]:
        for i in range(3):
            wall.panel(wall.length*(i+.5)/3, 1.6, 1.5, 2.2, DARK, .05)
        wall.box(wall.length/2, 4.4, wall.length, 1.2, .16, TRIM, .5)
    for x, y in ((-8, -29.9), (13.5, -32.8), (30.5, -34.2), (32.2, -10), (-15.2, -29.9)):
        pier(m, x, y, H-.3, .95, 1.5, 1.9)
    gate(m)
    tomb(m)
    mosque(m)
    minaret(m)
