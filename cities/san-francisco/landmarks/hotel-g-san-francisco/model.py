"""Hotel G, 386 Geary Street, with the two-storey shop at 366 Geary that
shares its survey footprint. Metres, x along Geary, y up Mason.
See source.json for what is measured and what is estimated."""
from art import brick, glass, lit, metal, window

# Survey outline of the pair, slightly simplified. One footprint holds both.
MASK = [[-20.3, -9.2], [22.47, -9.56], [22.4, 7.28], [1.5, 7.08], [-1.1, 8.69],
        [-4.1, 8.9], [-6.2, 7.14], [-6.2, 11.91], [-19.4, 11.8], [-20.3, 10.88]]
PLACE = dict(name='Hotel G', at=[-122.409569, 37.7873786], angle=9.2,
             group='building', order=140, view=[-1, -1, 23, 18.35, 55, 38],
             detail=46, replace=[MASK])

W, E, S, N = -20.4, 7.7, -9.75, 11.5      # hotel faces
WELL, STEP = 6.65, -6.0                   # rear light well
ROOF, TOP = 46.8, 48.3                    # main roof, street parapet
BELT = 8.7                                # string course over the two-floor base
ROWS, RISE = 11, 3.42
WHITE = 'e8e6df'
TRIM = '8b969e'
SLATE = '66747f'
BLACK = '282a2d'
SIDE = 'd8d4ca'
LIGHT_ROOF = 'd9dad7'
DECK = '7b8994'

BODY = [(W, S), (E, S), (E, WELL), (-.6, WELL), (-.6, 8.35), (-4.9, 8.35),
        (-4.9, WELL), (STEP, WELL), (STEP, N), (W, N)]
PENT = [(-12.4, S+.35), (.3, S+.35), (.3, -4.9), (3.6, -4.9), (3.6, 3.2), (2, 3.2),
        (2, 6.35), (-6.8, 6.35), (-6.8, 3.2), (-12.4, 3.2)]


def occupied(face, row, col):
    """A fixed scatter of rooms with the lights on, shared by both levels."""
    return (face*37 + row*row*13 + col*29 + row*col*7) % 11 < 3


def opening(m, wall, s, z, w, h, on, conditioner=True):
    pane = window('77756a') if on else glass('4b5458')
    if not m.detail:
        wall.panel(s, z, w, h, pane, .1)
        return
    wall.panel(s, z-.04, w+.16, h+.12, '514a43', .05)
    for side in (-1, 1):
        wall.panel(s+side*w*.25, z, w*.5-.07, h, pane, .1)
    if not on:                             # half-drawn shades
        wall.panel(s, z+h*.56, w-.08, h*.4, 'b0a58d', .13)
    if conditioner:
        wall.box(s, z+.02, w*.78, .3, .5, '9a968e', out=.15)
    wall.box(s, z-.2, w+.4, .3, .16, TRIM, out=.14)


def street_front(m, a, b, bays, face, doors):
    wall = m.wall(a, b)
    pitch = wall.length/bays
    # Black ground floor with shop glass.
    wall.panel(wall.length/2, -1, wall.length+.16, 5.35, BLACK, .08)
    for i in range(bays):
        s = pitch*(i+.5)
        if i in doors:
            wall.panel(s, .15, 2.1, 2.9, glass('39454a'), .14)
            wall.panel(s, 3.12, 2.1, .45, window('5b564c'), .14)
        else:
            wall.panel(s, .95, pitch*.74, 2.5,
                       window('5b564c') if (i+face) % 3 == 0 else glass('3a464c'), .14)
    # Mezzanine: paired panes, slanting bars and flat piers, 1939 style.
    for i in range(bays):
        s = pitch*(i+.5)
        half = pitch*.5-.56
        on = (i*2+face) % 5 == 0
        wall.panel(s, 4.75, half*2, 2.75, window('6e5f58') if on else glass('46545b'), .07)
        wall.panel(s, 4.75, .52, 3.6, TRIM, .2)
        if m.detail:
            for side in (-1, 1):
                def p(u, z, out=.13):
                    return wall.pt(s+side*u, z, out)
                bar = [p(half, 6.35), p(half, 5.95), p(.26, 4.75), p(.26, 5.15)]
                chamfer = [p(half, 7.5), p(half, 6.95), p(half-.5, 7.5)]
                if side > 0:
                    bar.reverse()
                    m.tri(chamfer[0], chamfer[2], chamfer[1], TRIM)
                else:
                    m.tri(*chamfer, TRIM)
                m.quad(*bar, TRIM)
            for k in (-1, 0, 1):
                wall.panel(s+k*.15, 4.75, .06, 3.3, 'bcc3c6', .23)
            for k in range(8):
                wall.panel(s+(k-3.5)*half*.25, 8.12, half*.19, .2, TRIM, .1)
    for i in range(bays+1):
        w = 1.1 if 0 < i < bays else .56
        s = min(max(i*pitch, .28), wall.length-.28)
        wall.box(s, 4.4, w, .3, BELT-4.4, WHITE, out=.1)
    wall.box(wall.length/2, BELT, wall.length+.5, .5, .42, SLATE, out=.18)
    if m.detail:
        for i in range(1, bays):
            wall.box(i*pitch, BELT+.42, .2, .2, .5, SLATE, out=.3)
    # Eleven identical guest-room floors.
    for row in range(ROWS):
        z = BELT+.95+row*RISE
        for col in range(bays):
            opening(m, wall, pitch*(col+.5), z, 1.5, 1.95, occupied(face, row, col))


def hotel(m):
    m.sides(BODY, -3, BODY, ROOF, WHITE)
    m.cap(BODY, ROOF, LIGHT_ROOF)
    street_front(m, (W, S), (E, S), 7, 1, (4,))
    street_front(m, (W, N), (W, S), 5, 2, ())
    # Plainer side walls. Their window grid is an estimate.
    east = m.wall((E, S), (E, WELL))
    well = m.wall((E, WELL), (-.6, WELL))
    wing = m.wall((STEP, WELL), (STEP, N))
    for row in range(ROWS):
        z = BELT+1.95+row*RISE
        if z+1.5 > ROOF:
            continue
        for col, s in enumerate((3.4, 8.2, 13)):
            opening(m, east, s, z, 1.15, 1.6, occupied(3, row, col), False)
        for col, s in enumerate((2, 5.6)):
            opening(m, well, s, z, 1.1, 1.6, occupied(4, row, col), False)
        opening(m, wing, 2.5, z, 1.1, 1.6, occupied(5, row, 0), False)
    # Parapets, solid on the streets and low on the east.
    t = .26
    for x, y, w, d, top in (((W+E)/2, S+t/2, E-W, t, TOP), (W+t/2, (S+N)/2, t, N-S-2*t, TOP),
                            ((W+STEP)/2, N-t/2, STEP-W, t, 48.1),
                            (E-t/2, (S+WELL)/2, t, WELL-S-2*t, 47.35)):
        m.box(x, y, ROOF, w, d, top-ROOF, WHITE, top='c9ccca', bottom=False)
    # Blue-grey terraces and their dividing wall.
    m.box(-16.27, -6.2, ROOF, 7.7, 6.4, .12, DECK, bottom=False)
    m.box(-16.27, -2.85, ROOF, 7.7, .4, 1.4, WHITE, bottom=False)
    m.box(3.85, -7.2, ROOF, 7.1, 4.5, .12, DECK, bottom=False)
    m.box(5.52, 2.7, ROOF, 3.8, 7.1, .12, DECK, bottom=False)
    # Set-back top floor and the rooftop plant.
    m.sides(PENT, ROOF, PENT, 50.8, WHITE)
    m.cap(PENT, 50.8, LIGHT_ROOF)
    m.box(-6.05, S+.47, 50.8, 12.7, .24, .85, WHITE, bottom=False)
    m.box(5.52, -1.95, ROOF, 3.8, 2.1, 2.9, SIDE, top=LIGHT_ROOF, bottom=False)
    m.box(-2.75, 7.35, ROOF, 4.2, 1.96, 5.9, SIDE, top='c4c6c3', bottom=False)
    m.box(-1.25, 4.75, 50.8, 1.6, 3, 1.6, metal('b4b9b9'), bottom=False)
    m.box(-10.45, 2, 50.8, 3.9, 2.35, 1.25, SIDE, top='c4c6c3', bottom=False)
    m.box(-11, 4, ROOF, 2.8, 1.55, 3.4, SIDE, top='c4c6c3', bottom=False)
    m.box(-5.9, 1.3, 50.8, 2, 2.1, 1.8, metal('a5acae'), bottom=False)
    m.box(-13.6, 9.45, ROOF, 1.7, 2.7, 1.95, metal('a9afb0'), bottom=False)
    m.column(.05, -6, 50.8, .32, 2.7, metal('8f979a'), 8)
    front = m.wall((-12.4, S+.35), (.3, S+.35))
    for i in range(4):
        front.panel(1.9+i*2.97, 48.55, 1.7, 1.65,
                    window('77756a') if i == 2 else glass('4b5458'), .08)
    side = m.wall((-12.4, 3.2), (-12.4, S+.35))
    for i in range(3):
        side.panel(5+i*2.8, 47.1, 1.7, 2.6,
                   window('77756a') if i == 1 else glass('4b5458'), .08)
    if m.detail:
        for x, y in ((-7.4, -1), (-3, -3.2), (-3.2, 1.2), (-9.7, -4.8)):
            m.box(x, y, 50.8, 1, .8, .6, metal('aab0b1'), bottom=False)
        for x, y in ((-16.5, 5), (-17.5, 1.5), (-9, 9)):
            m.column(x, y, ROOF, .16, .8, metal('979d9e'), 6)
    # Black entrance canopy on Geary.
    m.box(-2, S-1.4, 3.45, 10, 2.7, .95, BLACK, top='3c4043')
    m.box(-2, S-1.4, 3.41, 8.8, 1.7, .03, lit('ffd49a'), top=False)
    m.light(-2, S-2, 2.9, 5, 'ffc27e')


def shop(m):
    x0, x1, y0, y1 = E+.02, 22.35, -9.85, 7.25
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    tile = brick('e4e2da')
    m.sides(ring, -3, ring, 8.75, tile)
    m.cap(ring, 8.75, '8d9292')
    mid, width = (x0+x1)/2, x1-x0
    m.box(mid, y0+.15, 8.75, width, .3, .9, tile, top='c9ccca', bottom=False)
    m.box((x0+x1)/2+1.6, 2.7, 8.75, 6, 3, 1.1, '9aa1a3', bottom=False)   # skylight curb
    wall = m.wall((x0, y0), (x1, y0))
    wall.box(width/2, 8.15, width-.3, .5, .42, BLACK, out=.16)
    wall.panel(width/2, 5.25, width-2.2, 2.45, glass('475a68'), .1)
    wall.panel(width/2, 3.95, width-.8, .95, 'eeece4', .1)
    for i, w in enumerate((3.7, 2.6, 3.7)):
        s = width/2+(i-1)*4.35
        wall.panel(s, .35, w, 3.1, window('66614f') if i != 1 else glass('37434a'), .1)
        if i != 1:                                        # sloping awnings
            a, b = wall.pt(s-w/2-.1, 2.75, 1.05), wall.pt(s+w/2+.1, 2.75, 1.05)
            c, d = wall.pt(s+w/2+.1, 3.7, .12), wall.pt(s-w/2-.1, 3.7, .12)
            m.quad(a, b, c, d, BLACK)
            m.tri(a, d, wall.pt(s-w/2-.1, 2.75, .12), BLACK)
            m.tri(b, wall.pt(s+w/2+.1, 2.75, .12), c, BLACK)
    if m.detail:
        for i in range(1, 4):
            wall.panel(1.1+(width-2.2)*i/4, 5.25, .12, 2.45, 'dcdad2', .14)
        for x, y in ((11, -5), (12.5, 1), (18.5, -5.5)):
            m.box(x, y, 8.75, 1.3, 1.1, .8, metal('a4aaab'), bottom=False)
    # Low rear rooms behind both buildings, measured by lidar.
    m.box(14.5, 9.3, -2, 13.5, 4.05, 6.8, SIDE, top='85898a', bottom=False)
    m.box(.85, 9.05, -2, 13.65, 4.6, 9.4, SIDE, top='777c7d', bottom=False)


def build(m):
    hotel(m)
    shop(m)
