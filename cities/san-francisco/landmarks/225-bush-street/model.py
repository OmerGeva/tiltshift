"""225 Bush Street, the former Standard Oil Building. Original stylized geometry.

Local metres. +X runs along Bush Street toward Sansome, +Y toward Bush.
USGS laser returns set the wall planes, bay rhythm, floors and roof heights.
"""
from math import cos, pi, sin
from art import ashlar, glass, metal, warm, window

W, E, N = -41.7, 42.1, 16.4                 # shaft wall planes
SE, SW = -25.5, -25.9                       # south ends of the two wings
CW, CE, CN = -20.8, 25.4, -1.5              # light court
FLOOR, SILL, FLOORS = 4.05, 19.4, 14        # typical storeys 5 to 18
DECK, EAVE, CREST = 80.2, 93.6, 98.1

PLACE = dict(name='225 Bush Street', at=[-122.4013042, 37.7908687], angle=9.1,
             group='building', view=[4, -2, 48, 17.6, 54, 215], detail=54,
             replace=[[(-43.2, -26.4), (43.8, -26.4), (43.8, 18.6), (-43.2, 18.6)]])

STONE = ashlar('d9d5ca')
BASE = ashlar('cfccc3')
TRIM = 'e5e0d3'
SHADE = 'a8a398'
DEEP = '77736b'
COURT = 'cbc5b8'
FRAME = 'b9b5a9'
TILE = 'a98474'
RIDGE = '947063'
FLAT = 'b5b1a8'
TERRACE = 'a98c74'
PLANT = 'c7c4bc'
PANE = glass('3a4850')
SHOP = glass('2c363c')
BRONZE = metal('4a4744')


def room(face, floor, bay):
    """A fixed scatter of occupied rooms, shared by both detail levels."""
    n = (face*83 + floor*47 + bay*29 + floor*bay*13 + floor*floor*7) % 37
    return warm('958064') if n in (3, 19) else window('7f8b90') if n in (8, 26, 31) else PANE


def street_face(m, a, b, bays, pitch, face, arches=True):
    """Arcaded base, two belts, plain shaft, bracketed gallery and loggia."""
    wall, d = m.wall(a, b), m.detail
    L, mid = wall.length, wall.length/2
    at = [mid+(i-(bays-1)/2)*pitch for i in range(bays)]

    def opening(s, z, w, h, tint, fine=True):
        wall.panel(s, z, w, h, tint, .05)
        if d and fine:
            wall.panel(s, z+h-.24, w, .24, DEEP, .07)       # shadow of the reveal
            wall.panel(s-w/2+.1, z, .2, h, SHADE, .075)
            wall.panel(s, z, .09, h-.24, FRAME, .08)
            wall.panel(s, z-.17, w+.3, .17, TRIM, .09)

    street = face in (0, 1)
    if arches:
        r, spring, steps = 1.85, 6.7, 10 if d else 5
        for i in range(0, bays, 2):
            s = (at[i]+at[i+1])/2
            entry = face == 0 and i == 12                   # middle Bush Street arch
            shop = warm('a68458') if entry else window('8d8f86') if i % 6 == 2 else SHOP
            wall.panel(s, .5 if not entry else .1, 2*r, 3.7, shop, .06)
            wall.panel(s, 4.2, 2*r, .75, BRONZE, .07)
            wall.panel(s, 4.95, 2*r, spring-4.95, PANE, .06)
            for k in range(steps):
                t, u = pi*k/steps, pi*(k+1)/steps
                p, q = (s+r*cos(t), spring+r*sin(t)), (s+r*cos(u), spring+r*sin(u))
                m.tri(wall.pt(s, spring, .06), wall.pt(*p, .06), wall.pt(*q, .06), PANE)
                if d:
                    o = 1.42
                    p2, q2 = (s+r*o*cos(t+.03), spring+r*o*sin(t+.03)), (s+r*o*cos(u-.03), spring+r*o*sin(u-.03))
                    m.quad(wall.pt(*p, .1), wall.pt(*p2, .1), wall.pt(*q2, .1), wall.pt(*q, .1), TRIM)
            if d:
                for t in (-.62, .62):
                    wall.panel(s+t, .5, .1, spring+.95, BRONZE, .1)
                wall.panel(s, spring-.05, 2*r, .12, BRONZE, .1)
            if entry and d:
                m.light(*wall.pt(s, 3.6, 1.1), 5, 'ffc27a')
        for i, s in enumerate(at):                          # paired third floor windows
            opening(s+(.28 if i % 2 == 0 else -.28), 10.7, 1.5, 2.35, room(face, 3, i))
    for i, s in enumerate(at):
        opening(s, 15.65, 1.5, 2.35, room(face, 4, i), arches)
        if d and arches and i:
            wall.panel(s-pitch/2, 15.9, .72, 1.75, SHADE, .06)   # blank panel
            wall.panel(s-pitch/2, 16.0, .5, 1.5, TRIM, .09)
        for f in range(FLOORS):
            opening(s, SILL+f*FLOOR, 1.45, 2.25, room(face, f+5, i), face != 2)

    # Moulded belts. Ends run past the corner so neighbouring faces meet.
    for z, h, out, tint in ((14.25, .45, .45, SHADE), (14.7, .5, .8, TRIM),
                            (18.35, .5, .45, TRIM), (71.55, .28, .22, TRIM)):
        if h > .45 or d:
            wall.box(mid, z, L+2*out, out+.2, h, tint, (out-.2)/2)

    # Brackets carry the gallery. The dark band behind reads as their shade.
    wall.panel(mid, 75.55, L, 3.2, SHADE, .06)
    n = bays*2
    if d:
        for i in range(n+1):
            s = mid+(i-n/2)*pitch/2
            if not .3 < s < L-.3:
                continue
            p = [wall.pt(s+j*.2, z, o) for j in (-1, 1) for z, o in ((75.7, .08), (77.7, .55), (78.75, 1.2), (78.75, .08))]
            m.quad(p[0], p[4], p[5], p[1], TRIM)
            m.quad(p[1], p[5], p[6], p[2], TRIM)
            m.quad(p[0], p[1], p[2], p[3], SHADE)
            m.quad(p[7], p[6], p[5], p[4], SHADE)

    # Loggia behind a free-standing row of columns.
    for i, s in enumerate(at):
        wall.panel(s, DECK+.9, 1.75, 6.9, room(face, 20, i), -2.2)
        if d:
            wall.panel(s, DECK+4.1, 1.75, .5, FRAME, -2.15)
    for i in range(bays-1):
        s = (at[i]+at[i+1])/2
        x, y = wall.xy(s, -.62)
        m.column(x, y, DECK, .5, 9.9, TRIM, 8 if d else 4, upper=.43, cap=False, phase=wall.angle+pi/4)
        if d:
            m.box(x, y, DECK, 1.2, 1.2, .5, TRIM, wall.angle, bottom=False)
            m.box(x, y, DECK+9.3, 1.15, 1.15, .6, TRIM, wall.angle, top=False)
    if d:                                                   # modillions under the eave
        for i in range(bays*2):
            s = mid+(i-bays+.5)*pitch/2
            wall.box(s, 92.75, .35, .5, .45, SHADE, .22)


def rim(m, out, inner, z, h, tint):
    """A U-shaped ledge around the three street-facing sides and wing ends."""
    a = shape(out)
    b = shape(-inner)
    m.sides(a, z, a, z+h, tint)
    for i in range(len(a)):
        j = (i+1) % len(a)
        if i in COURT_EDGES:
            continue
        m.quad((*a[i], z+h), (*a[j], z+h), (*b[j], z+h), (*b[i], z+h), tint)
        m.quad((*a[j], z), (*a[i], z), (*b[i], z), (*b[j], z), SHADE)


def shape(o):
    """Building outline. Only outer walls move by o, court walls stay put."""
    return [(W-o, SW-o), (CW, SW-o), (CW, CN), (CE, CN), (CE, SE-o),
            (E+o, SE-o), (E+o, N+o), (W-o, N+o)]


COURT_EDGES = (1, 2, 3)


def court_face(m, a, b, bays, face, low):
    wall = m.wall(a, b)
    for i in range(bays):
        s = wall.length*(i+.5)/bays
        for f in range(18):
            z = SILL+(f-1)*FLOOR
            if z > low+.5:
                tint = room(face, f+4, i)
                if m.detail or tint != PANE or f % 2 == 0:
                    wall.panel(s, z, 1.4, 2.1, tint, .05)


def roof(m):
    e, c = EAVE, CREST
    x0, x1, y1, s0, s1 = W-.6, E+.1, N+.2, SW-.4, SE
    nw, ne = (x0, y1, e), (x1, y1, e)
    sw, swc, se, sec = (x0, s0, e), (CW+.4, s0, e), (x1, s1, e), (CE, s1, e)
    pw, pe = (-34.1, 8.4, c), (34.0, 8.4, c)
    rs, rn = (-31, -15.6, 99.7), (-31, 8.4, 99.7)
    hip = (33.8, -17.4, c)
    m.quad(ne, nw, pw, pe, TILE)                            # Bush Street slope
    m.quad(se, ne, pe, hip, TILE)                           # Sansome Street slope
    m.tri(sec, se, hip, TILE)
    m.quad(sec, hip, (33.8, -12.3, c), (CE, -12.3, e), TILE)
    m.quad((CE, -12.3, 91), (CE, -12.3, e), (33.8, -12.3, c), (33.8, -12.3, 91), COURT)
    m.quad(nw, sw, rs, pw, TILE)                            # west wing
    m.tri(pw, rs, rn, TILE)
    m.tri(sw, swc, rs, TILE)
    m.quad(swc, (CW+.4, -3.8, e), (-31, -3.8, 99.7), rs, TILE)

    def block(a, b, y0, y2, z, top, side=PLANT, lid=FLAT):
        m.box((a+b)/2, (y0+y2)/2, z, b-a, y2-y0, top-z, side, top=lid, bottom=False)

    # Flat crest behind the tile, sloping back to the light court.
    m.quad((-23.3, 5.4, c), (31.3, 5.4, c), (31.3, 8.4, c), (-23.3, 8.4, c), FLAT)
    m.quad((31.3, -12.3, c), (34, -12.3, c), (34, 8.4, c), (31.3, 8.4, c), FLAT)
    for a, b in ((-20.4, -9.6), (-2, 5.2), (17.8, 24.6)):
        m.quad((a, CN, 94), (b, CN, 94), (b, 5.4, c), (a, 5.4, c), TILE)
        for x, flip in ((a, 0), (b, 1)):
            t = [(x, CN, 92), (x, 5.4, 92), (x, 5.4, c), (x, CN, 94)]
            m.quad(*(t if flip else t[::-1]), COURT)
    m.quad((-9.6, CN, 92), (-2, CN, 92), (-2, 5.4, 92), (-9.6, 5.4, 92), FLAT)
    m.quad((-9.6, 5.4, 92), (-2, 5.4, 92), (-2, 5.4, c), (-9.6, 5.4, c), COURT)
    # Sunken terrace beside the Sansome wing.
    m.quad((CE, -12.3, 91), (31.3, -12.3, 91), (31.3, 5.4, 91), (CE, 5.4, 91), TERRACE)
    m.quad((24.6, 5.4, 91), (31.3, 5.4, 91), (31.3, 5.4, c), (24.6, 5.4, c), COURT)
    m.quad((31.3, 5.4, 91), (31.3, -12.3, 91), (31.3, -12.3, c), (31.3, 5.4, c), COURT)
    block(CE, CE+.35, -12.3, CN, 91, 92.2, COURT, TRIM)
    # Lift and plant rooms.
    block(-32, -23.3, -3.8, 8.5, 93, 101.2)
    block(-23.3, CW+.4, -3.8, 5.4, 93, 97.6)
    block(5.2, 17.8, -3.2, 7.8, 93, 100.7)
    block(9.6, 12.7, -4.4, -1, 95, 101.6)
    if m.detail:
        block(-29.7, -26, -.6, 4.4, 101.2, 101.7, SHADE)
        for x in (7.4, 10.4, 13.4):
            m.column(x, 4.4, 100.7, .8, .5, SHADE, 8)
        for x, y in ((-6.9, 2.6), (-4.3, 2.6), (20.6, 7), (27.5, 7)):
            m.box(x, y, 92 if x < 0 else c, 1.6, 1.7, 1.1, SHADE)
        for a, b in ((nw, pw), (ne, pe), (se, hip), (sec, hip), (sw, rs), (swc, rs), (pe, hip), (pw, pe)):
            m.beam((a[0], a[1], a[2]+.05), (b[0], b[1], b[2]+.05), .14, RIDGE, 4)
    m.beam((33, 7.4, c), (33, 7.4, 108.3), .13, metal('d5d5cf'), 5 if m.detail else 3, r2=.07)


def build(m):
    outline = shape(0)
    m.sides(outline, -3, outline, 14.4, BASE)
    m.sides(outline, 14.4, outline, DECK, STONE)
    # Recessed loggia wall on the outer sides, court walls carry straight up.
    inner = shape(-2.25)
    m.sides(inner, DECK, inner, EAVE, COURT)
    for x, y, w in ((W, N, 1), (E, N, 1), (E, SE, 1), (W, SW, 1), (CE, SE, 0), (CW, SW, 0)):
        sx = (1 if x == W else -1) if w else (1 if x == CE else -1)
        sy = -1 if y == N else 1                            # solid corner piers
        m.box(x+sx*1.2, y+sy*1.2, DECK, 2.4, 2.4, 10.3, STONE, top=False, bottom=False)

    street_face(m, (E, N), (W, N), 26, 3.1, 0)
    street_face(m, (E, SE), (E, N), 12, 3.16, 1)
    street_face(m, (W, N), (W, SW), 12, 3.16, 2, False)
    street_face(m, (CE, SE), (E, SE), 5, 3.1, 3, False)
    street_face(m, (W, SW), (CW, SW), 6, 3.1, 4, False)
    court_face(m, (CW, SW), (CW, CN), 7, 5, 18.5)
    court_face(m, (CW, CN), (CE, CN), 13, 6, 12)
    court_face(m, (CE, CN), (CE, SE), 7, 7, 12)

    rim(m, 1.35, 2.3, 78.75, 1.0, TRIM)                     # gallery floor
    rim(m, 1.35, -1.1, 79.75, .95, TRIM)                    # gallery parapet
    rim(m, .05, 2.3, 90.1, 2.6, TRIM)                       # entablature
    rim(m, .7, 2.3, 93.2, .4, SHADE)                        # eave

    roof(m)

    # Stair tower in the court, low roofs that fill its floor, and rear shaft.
    m.box(11, -4.6, 8, 11, 6.2, 87, COURT, top=FLAT, bottom=False)
    m.box(11.2, -8.7, 8, 6.4, 2.2, 71, COURT, top=FLAT, bottom=False)
    for a, b, y0, y1, top in ((CW, CE, -24.7, CN, 11), (CW, 8, -17.5, -7, 16.2), (CW, 1.5, -25.8, -17.5, 18.2)):
        m.box((a+b)/2, (y0+y1)/2, -3, b-a, y1-y0, top+3, COURT, top=FLAT, bottom=False)
    m.box(-39.2, -27.1, -3, 5.4, 2.4, 75, COURT, top=FLAT, bottom=False)
    if m.detail:
        for x, y, w, q in ((-12, -12, 5, 2.5), (-3, -13, 3, 3), (4, -11, 2.5, 4)):
            m.box(x, y, 16.2, w, q, 1.5, PLANT, bottom=False)
        for x, y in ((18, -20), (12, -21), (20, -14)):
            m.box(x, y, 11, 3, 2.4, 1.6, PLANT, bottom=False)
