"""McKesson Plaza, One Post Street. Local measurements in metres.

Pier positions follow the city footprint. Storey, louvre, roof and court
levels follow the USGS laser survey. See source.json for the estimates.
"""
from art import clear_glass, edges, glass, metal, pavers, scale, warm, window

# The open court beside the tower, down to the Montgomery Street concourse.
COURT = [(28.6, -1.6), (39.2, -1.6), (42.2, 1.4), (42.2, 11.3),
         (39.0, 14.4), (29.3, 14.4), (25.3, 10.8), (25.3, 1.4)]
STAIR = [(42.2, 6.0), (46.2, 6.0), (46.2, 9.3), (42.2, 9.3)]

PLACE = {'name': 'McKesson Plaza',
 'at': [-122.40266408, 37.78878296],
 'angle': 9.107,
 'group': 'building',
 'order': 64,
 'view': [4, 0, 66, 17.5, 57, -52],
 'detail': 54,
 'cut': [COURT, STAIR],
 'clear': [COURT, STAIR],
 # The tower, then a survey block standing in the open court.
 'replace': [[[13.69, 16.79], [-13.57, 16.84], [-17.7, 12.93], [-18.13, -12.15], [-14.35, -16.35],
              [13.54, -16.84], [17.8, -12.96], [18.22, 12.23]],
             [[24.5, 0.8], [29.3, 5.7], [24.6, 10.3], [19.9, 5.7]]]}

SHELL = [(14.4, -16.36), (17.8, -12.95), (17.8, 13.0), (14.4, 16.4),
         (-14.3, 16.4), (-17.71, 12.95), (-17.71, -12.95), (-14.3, -16.36)]
STOREY = 3.975
SPANDREL = .9
LOWER = [8.65 + STOREY*i for i in range(12)]    # sills up to the louvred floor
UPPER = [58.35 + STOREY*i for i in range(25)]   # sills up to the crown
ROOF, PARAPET = 161.7, 162.75

GRANITE = 'b5aea4'
BAND = '9a948c'
STONE = '8d8b87'
LOUVRE = '30363c'
DARK = glass('445564')
FAR = '82817f'
BLIND = glass('7d868a')
LOBBY = glass('4b6463')


def occupied(face, floor, bay):
    """A fixed scatter of rooms, with a few neighbouring pairs on one floor."""
    room = bay//2 if face % 2 else bay*3    # corners light one room at a time
    n = (face*73 + floor*151 + room*47 + floor*floor*19 + bay*bay*face*5) % 101
    return n < 17


def tower(m):
    # The far shell carries the average of stone and glass, without fine lines.
    m.sides(SHELL, -3, SHELL, ROOF, DARK if m.detail else FAR)
    rows = list(enumerate(LOWER[:-1] + UPPER[:-1]))
    for face, w in enumerate(m.walls(SHELL)):
        broad = w.length > 6
        mid = w.length/2
        # Long faces have ten piers, short faces nine, at one 2.9 m pitch.
        bays = (0 if not broad else 9 if w.length > 27 else 8)
        pitch = 2.9 if broad else w.length/2
        start = mid - pitch*(bays or 2)/2
        size = pitch - 1.15 if broad else pitch - .22

        for z, top in ((LOWER[-1], UPPER[0]-SPANDREL), (UPPER[-1], ROOF)):
            w.panel(mid, z, w.length+.083, top-z, LOUVRE, .1)
        for floor, sill in rows:
            for bay in range(bays or 2):
                s = start + pitch*(bay+.5)
                h = STOREY - SPANDREL
                if occupied(face, floor, bay):
                    # Softer rooms at a distance, where each is under a pixel wide.
                    paint = window if m.detail and (floor*3+bay+face) % 3 else warm
                    w.panel(s, sill, size, h, paint('46545f' if m.detail else FAR), .07)
                elif m.detail and (floor*37 + bay*61 + face*23 + floor*bay*7) % 13 < 2:
                    w.panel(s, sill, size, h, BLIND, .07)

        # Lobby glass, two office bays wide between the piers that reach grade.
        main = {8: [0, 2, 4, 6, 8], 9: [0, 2, 4, 5, 7, 9], 0: [0, 2]}[bays]
        for k, (a, b) in enumerate(zip(main, main[1:])):
            s, width = start + pitch*(a+b)/2, pitch*(b-a) - (1.15 if broad else .5)
            light = broad and (k+face) % 2
            w.panel(s, .5, width, 7.25, warm('56696a') if light else LOBBY, .07)
            if m.detail:
                w.panel(s, 3.35, width, .16, '3c4144', .12)
                if b-a > 1:
                    w.panel(s, .5, .14, 7.25, '3c4144', .13)
        w.panel(mid, LOWER[0]-SPANDREL, w.length+.166, SPANDREL, GRANITE, .2)
        w.panel(mid, -3, w.length+.166, 3.5, STONE, .2)

        if m.detail:
            for sill in LOWER[1:] + UPPER:
                w.panel(mid, sill-SPANDREL, w.length+.108, SPANDREL, BAND, .13)
            if not broad:
                # The cut corners are plain ribbons with a single joint.
                w.panel(mid, LOWER[0], .16, ROOF-LOWER[0], '555a5e', .16)
        if broad and m.detail:
            for i in range(bays+1):
                s, z = start + pitch*i, -3 if i in main else LOWER[0]-SPANDREL
                a, b = w.xy(s-.575, .46), w.xy(s+.575, .46)
                c, d = w.xy(s+.575, -.3), w.xy(s-.575, -.3)
                m.sides([a, b, c, d], z, [a, b, c, d], PARAPET, GRANITE)
                m.cap([a, b, c, d], PARAPET, 'cbc8c1')
        elif broad:
            for s in (start, start+pitch*bays):
                w.panel(s, -3, 1.15, PARAPET+3, GRANITE, .3)


def roof(m):
    inner = [(x*.87, y*.86) for x, y in SHELL]
    m.cap(SHELL, ROOF, 'd3d1cb', [inner])
    back = inner[::-1]
    m.sides(back, 161.45, back, ROOF, 'b9b8b4')
    m.cap(inner, 161.45, 'a9afb1')
    # Two lift and plant houses, with a taller screen on the western one.
    m.box(-5.85, 2.15, 161.45, 9.7, 6.9, 2.75, '9da3a4', top='bfc1be', bottom=False)
    m.box(5.8, 2.3, 161.45, 9.9, 6.6, 2.75, '969d9f', top='858e92', bottom=False)
    m.box(-3.75, 3.05, 164.2, 3.4, 5.2, 1.1, '7f888b', top='5b656a', bottom=False)
    # Cooling enclosure in the south-east quarter.
    pit = [(4.2, -13.6), (14.5, -13.6), (14.5, -6.7), (4.2, -6.7)]
    well = [(4.6, -13.2), (14.1, -13.2), (14.1, -7.1), (4.6, -7.1)]
    m.sides(pit, 161.45, pit, 162.8, 'a5a9a8')
    m.cap(pit, 162.8, 'c6c6c1', [well])
    m.sides(well[::-1], 161.5, well[::-1], 162.8, '6d7679')
    m.cap(well, 161.52, '4c565c')
    if m.detail:
        for x in (7.0, 11.7):
            for y in (-8.65, -11.65):
                m.column(x, y, 161.52, 1.22, .85, metal('77848a'), 12, cap='3d474d')
                m.column(x, y, 162.37, .34, .12, 'aab1b3', 8)
        m.box(9.35, -10.15, 161.52, .22, 6.1, 1.05, '8f979a', bottom=False)
        # Pale walkways divide the deck into quarters.
        m.box(0, -2.35, 161.45, 29.6, 1.0, .12, 'cdccc7', bottom=False)
        m.box(-.1, -8.4, 161.45, 1.1, 11.0, .12, 'cdccc7', bottom=False)
    # Window-washing rig and its stored cradle.
    m.box(-.7, 9.1, 161.45, 2.0, 5.2, 1.5, '8b9395', bottom=False)
    m.box(.65, 9.0, 163.9, .75, 5.8, 2.5, 'a7adad')
    m.box(-.4, 7.1, 162.95, .7, .7, 1.4, '6f787c')
    m.box(-.4, 11.0, 162.95, .7, .7, 1.4, '6f787c')
    if not m.detail:
        return
    m.box(-5.8, 9.9, 161.45, 1.9, 3.2, 2.6, '99a09f', bottom=False)
    m.box(-12.1, 2.5, 161.45, 1.7, 5.0, 1.4, 'a4a9a8', bottom=False)


def court(m):
    floor, stage = -4.35, -3.9
    brick = pavers('a06d5f')
    m.cap(COURT, floor, brick)
    # Raised brick stage, three granite steps above the concourse level.
    top = [(33.0, 2.4), (38.4, 2.4), (41.2, 4.9), (42.2, 4.9), (42.2, 10.6),
           (41.4, 10.6), (38.6, 13.2), (33.4, 13.2), (31.0, 10.9), (31.0, 4.4)]
    if m.detail:
        for i, k in enumerate((1.13, 1.065)):
            step = [(min(x, 42.2), y) for x, y in scale(top, k, 36.6, 7.8)]
            m.prism(step, floor, floor+.15*(i+1), '77787a', 'a3a29e')
    m.prism(top, floor, stage, '77787a', brick)

    outer = scale(COURT, 1.075, 33.75, 6.4)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(COURT), edges(outer))):
        w = m.wall(b, a)                    # faces the middle of the court
        length = w.length
        spans = [(0, length)]
        if i == 2:                          # the stair opens in the east wall
            spans = [(0, 2.0), (5.3, length)]
        for s0, s1 in spans:
            s, width = (s0+s1)/2, s1-s0
            w.panel(s, floor, width, .1-floor, STONE, 0)
            if width > 2.4:
                # Shopfronts sit below a deep granite band. The south-west
                # corner is the dark mouth of the station passage.
                shade = '26292c' if i == 7 else glass('38454c')
                w.panel(s, floor+.05, width-1.1, 2.95, shade, .05)
                if m.detail and i in (0, 4, 6):
                    w.panel(s, floor+.05, .16, 2.95, '34383a', .09)
                if i in (4, 7):
                    w.panel(s, floor+.5, 1.5, 1.7, warm('5a5147'), .1)
        # Coping. Its outside face runs into the sloping pavement.
        if i != 2:
            m.quad((*a, .1), (*c, .1), (*d, .1), (*b, .1), 'a8a6a1')
            m.quad((*c, -1.5), (*d, -1.5), (*d, .1), (*c, .1), STONE)
        else:
            for y0, y1 in ((a[1], 6.0), (9.3, b[1])):
                o0 = c[1] if y0 == a[1] else y0
                o1 = d[1] if y1 == b[1] else y1
                m.quad((a[0], y0, .1), (c[0], o0, .1), (c[0], o1, .1), (a[0], y1, .1), 'a8a6a1')
                m.quad((c[0], o0, -1.5), (c[0], o1, -1.5), (c[0], o1, .1), (c[0], o0, .1), STONE)
        if m.detail and i != 2:
            w.panel(length/2, .1, length-.1, 1.0, clear_glass('a9c7cb'), -.25)

    # Stair up to Market Street between two granite walls.
    count = 18 if m.detail else 1
    x0, x1, high = 40.4, 46.2, -1.05
    if m.detail:
        run, rise = (x1-x0)/count, (high-stage)/count
        for j in range(count):
            x, z = x0+run*j, stage+rise*j
            m.quad((x, 9.3, z), (x, 6.0, z), (x, 6.0, z+rise), (x, 9.3, z+rise), '6d6e70')
            m.quad((x, 9.3, z+rise), (x, 6.0, z+rise), (x+run, 6.0, z+rise),
                   (x+run, 9.3, z+rise), '9c9b98')
    else:
        m.quad((x0, 9.3, stage), (x0, 6.0, stage), (x1, 6.0, high), (x1, 9.3, high), '88888a')
    with m.drape():                         # the last riser meets the pavement
        m.quad((x1, 9.3, -1), (x1, 6.0, -1), (x1, 6.0, .02), (x1, 9.3, .02), '8b8b8a')
    m.quad((x1, 6.0, -2), (x1, 9.3, -2), (x1, 9.3, high), (x1, 6.0, high), '9c9b98')
    for y in (5.7, 9.6):
        m.box((x0+x1)/2, y, floor, x1-x0, .6, .1-floor, STONE, top='a8a6a1', bottom=False)
    if m.detail:
        for x, y, h in ((28.3, 1.9, 5.4), (28.2, 10.9, 5.8), (37.6, .8, 4.6)):
            m.column(x, y, floor, 1.1, .03, '5b6058', 10)
            m.tree(x, y, floor, h, "Platanus x hispanica :: Sycamore: London Plane")


def build(m):
    tower(m)
    roof(m)
    # Low granite landing at the plaza entrance.
    m.box(19.2, -1.6, -1.5, 2.8, 14.6, 2.0, STONE, top='b4b1ab', bottom=False)
    court(m)
