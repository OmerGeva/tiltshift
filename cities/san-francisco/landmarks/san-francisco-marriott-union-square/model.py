"""San Francisco Marriott Union Square, 480 Sutter Street. Local metres. See source.json.

+X follows Sutter Street eastward, +Y follows Powell Street uphill. Survey levels
are NAVD88 elevations less the ground level at the anchor.
"""
from art import glass, metal, rectangle, window

GROUND = 34.1
PLACE = {'name': 'San Francisco Marriott Union Square',
 'at': [-122.4083183, 37.789555],
 'angle': 9.45,
 'group': 'building',
 'order': 98,
 'view': [-3, -8, 45, 17.55, 57, 48],
 'detail': 54,
 'replace': [[[-20.6, -19.8], [20.4, -18.9], [20.4, 19.8], [-20.2, 19.8]]]}

# Tower corners, without the bays.
SW, SE, NE, NW = (-21.2, -21.22), (16.75, -21.42), (16.75, .73), (-21.2, .88)
LOT, BACK = 21.0, 20.4                       # east and north lot lines
STOREY, PITCH = 2.885, 4.16
ROOMS = 45.6-GROUND                          # underside of the lowest bays
ROWS, HIDDEN = 25, 2                         # the garage hides two rows on the north
CROWN = ROOMS+ROWS*STOREY
ROOF, DECK = 128.55-GROUND, 127.5-GROUND
TERRACE = 50.4-GROUND
HEAD, BAND = 39.0-GROUND, 43.7-GROUND        # pale panels above the lobby glass

WHITE = 'ebe7dd'
TRIM = metal('f1eee5')
PANEL = metal('d3cbbb')
PEBBLE = 'b39d7b'
BRONZE = glass('45423d')
DRAPES = glass('6d6455')
SMOKE = glass('3a4a57')
ROOM = window('6f5f49')
LOUVRE = metal('4b443c')
GARAGE = 'c8b18e'
GREY = metal('9b9b98')


def occupied(side, bay, floor):
    return (bay*37+floor*61+side*29+bay*floor*7) % 100 < 17


def bay(m, w, s, width, side, number, first=0):
    """One stack of shallow bay windows with angled ends."""
    out, cut = .7, .75
    spots = (s, s+cut, s+width-cut, s+width)
    plan = [w.xy(q, d) for q, d in zip(spots, (0, out, out, 0))]
    low, top = ROOMS+first*STOREY, CROWN-.4
    m.cap(plan[::-1], low, TRIM)
    faces = [m.wall(a, b) for a, b in zip(plan, plan[1:])]
    for f in faces:
        f.panel(f.length/2, low, f.length, top-low, TRIM if m.detail else BRONZE, 0)
    # Each stack closes with a sloping cap against the wall.
    m.quad((*plan[1], top), (*plan[2], top), w.pt(spots[2], CROWN), w.pt(spots[1], CROWN), 'b08d74')
    m.tri((*plan[0], top), (*plan[1], top), w.pt(spots[1], CROWN), 'b08d74')
    m.tri((*plan[2], top), (*plan[3], top), w.pt(spots[2], CROWN), 'b08d74')
    for k in range(first, ROWS):
        z = ROOMS+k*STOREY
        tall = min(STOREY, top-z)-1.3
        for i, f in enumerate(faces):
            half, span = f.length/2, f.length
            if not m.detail:
                f.panel(half, z, span, 1.25, 'cdbea2', .05)
                continue
            # White slab edge, pebbled panel, then glass up to the next slab.
            f.panel(half, z+.32, span, .93, PEBBLE, .03)
            shade = DRAPES if i != 1 or (number*5+k*3+side) % 7 < 2 else BRONZE
            f.panel(half, z+1.3, span-.08, tall, shade, .03)
        wide = faces[1]
        if occupied(side, number, k):
            wide.panel(wide.length*.27, z+1.3, wide.length*.44, tall, ROOM, .07)
        if m.detail:
            wide.panel(wide.length/2, z+1.3, .1, tall, PEBBLE, .09)


def tower(m):
    plan = [SW, SE, NE, NW]
    m.sides(plan, -5.5, plan, ROOF, WHITE)
    # Parapet around a roof one metre lower, with a sunken equipment well.
    t = .4
    inner = [(SW[0]+t, SW[1]+t), (SE[0]-t, SE[1]+t), (NE[0]-t, NE[1]-t), (NW[0]+t, NW[1]-t)]
    m.cap(plan, ROOF, TRIM, [inner])
    m.sides(inner[::-1], DECK, inner[::-1], ROOF, WHITE)
    well, floor = rectangle(11, -15.65, 8.4, 7.3), 121.5-GROUND
    m.cap(inner, DECK, GREY, [well])
    m.sides(well[::-1], floor, well[::-1], DECK, PANEL)
    m.cap(well, floor, metal('5f6263'))
    south, east, north, west = m.walls(plan)
    for i in range(9):
        bay(m, south, PITCH*i+.25, 3.65, 0, i)
        bay(m, north, PITCH*i+.57, 3.65, 1, i, HIDDEN)
    # Walking the west wall goes from the garage toward Sutter.
    for i, s in enumerate((.93, 16.93)):
        bay(m, west, s, 4.65, 2, i)
    for k in range(ROWS):
        z = ROOMS+k*STOREY+.9
        for j, s in enumerate((7.4, 11.25, 15)):
            on = (k*17+j*31) % 23 == 0
            west.panel(s, z, .85 if j == 1 else 1.2, 1.7, ROOM if on else BRONZE, .06)
    # Top-floor windows wrap the uphill corner. The crown is otherwise blank.
    for i in range(4, 9):
        north.panel(PITCH*i+2.4, CROWN+.8, 3.3, 2.7, ROOM if i == 6 else BRONZE, .06)
    for s in (3.25, 19.25):
        west.panel(s, CROWN+.8, 3.6, 2.7, BRONZE, .06)
    for s, z, h in ((8.2, 1.1, 1.3), (13.6, 1.1, 2.1), (11.25, 6, 2.3)):
        west.panel(s, CROWN+z, .8, h, BRONZE, .06)
    # Screened opening of the equipment well.
    east.panel(5, floor+.2, 5.2, 5, LOUVRE, .06)
    if m.detail:
        joint = metal('d8d3c7')
        for k in range(1, ROWS+3, 2):
            east.panel(east.length/2, ROOMS+k*STOREY, east.length, .07, joint, .05)
        for s in (7.3, 14.6):
            east.panel(s, ROOMS, .07, ROOF-ROOMS, joint, .045)
    roof(m, DECK, floor)
    podium(m, south, west)


def roof(m, z, floor):
    def block(x0, x1, y0, y1, top, tint, cap=None, base=z):
        m.box((x0+x1)/2, (y0+y1)/2, base, x1-x0, y1-y0, top-GROUND-base, tint, top=cap, bottom=False)
    pale = metal('d9d8d2')
    block(3.2, 12.8, -11.85, -5.2, 130.5, WHITE, pale)
    block(-17, -12, -11.3, -8, 130.1, pale)
    block(12.8, 15.2, -11.85, -9, 128.65, metal('aaa9a4'))
    for y0, y1 in ((-19.2, -17.4), (-16.3, -13.4)):
        block(9.9, 13.9, y0, y1, 126.2, pale, base=floor)
    if not m.detail:
        return
    block(.9, 7.8, -4.1, -3, 127.8, pale)
    block(-7.8, -6.3, -2.2, -.2, 130.4, pale)
    # Dark walkway around the western roof mat.
    dark = metal('686b6c')
    path = [(-19.2, -19.2), (-4.2, -19.2), (-4.2, -3), (-15.6, -3), (-19.2, -6.6)]
    for a, b in zip(path, path[1:]+path[:1]):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = (dx*dx+dy*dy)**.5
        ox, oy = -dy/n*.9, dx/n*.9
        m.quad((*a, z+.07), (*b, z+.07), (b[0]+ox, b[1]+oy, z+.07), (a[0]+ox, a[1]+oy, z+.07), dark)
    for y in (-18.3, -15.6, -14.2):
        for x in (10.9, 12.9):
            m.column(x, y, 126.2-GROUND, .5, .25, LOUVRE, 8)


def podium(m, south, west):
    # Pale panels wrap the lower floors, slightly proud of the tower wall.
    south.box(south.length/2, HEAD, south.length+.4, .3, BAND-HEAD, PANEL, .1)
    west.box(west.length/2, HEAD, west.length, .3, BAND-HEAD, PANEL, .1)
    for i in range(9):
        c = PITCH*i+2.07
        foot = -2.65-.125*i
        south.panel(c, BAND+.05, 3.5, ROOMS-BAND-.05, LOUVRE, .06)
        south.panel(c, foot, 3.45, HEAD-foot, SMOKE, .08)
        if i in (3, 4, 5):
            south.panel(c, foot, 3.45, 2.7, window('8d8264'), .11)
        if m.detail:
            for v in (.27, .5, .73):
                south.panel(c, foot+(HEAD-foot)*v, 3.45, .13, TRIM, .16)
            for u in (-.7, .7):
                south.panel(c+u, foot, .1, HEAD-foot, TRIM, .17)
    # Corner glazing on Powell, a solid wall, then the uphill hotel drive.
    c, foot = west.length-3.1, -1.2
    west.panel(c, foot, 4.9, HEAD-foot, SMOKE, .08)
    west.panel(11.25, HEAD+1, .85, 3.4, LOUVRE, .29)
    west.panel(4.4, .2, 5.6, 3.8, LOUVRE, .06)
    west.panel(4.4, 3.6, 4.6, .25, window('ffe0ad'), .1)
    # Blank canopies over the hotel drive and the Sutter Street entrance.
    west.box(5.95, 38.35-GROUND, 11.8, 3, .45, TRIM, 1.5)
    # Its underside stays over .1 m, since lower points are drawn down to the ground.
    south.box(19, 34.25-GROUND, 13.5, 2.8, .65, metal('8f979c'), 1.4)
    if m.detail:
        for v in (.25, .5, .75):
            west.panel(c, foot+(HEAD-foot)*v, 4.9, .13, TRIM, .13)
        west.panel(c, foot, .1, HEAD-foot, TRIM, .14)
        for z in (HEAD+1.57, HEAD+3.13):
            south.panel(south.length/2, z, south.length+.4, .07, 'aaa08f', .27)
            west.panel(west.length/2, z, west.length, .07, 'aaa08f', .27)
        for i in (3, 4, 5):
            m.light(*south.pt(PITCH*i+2.07, -.2, 1.5), 4.5, 'ffd6a0')
    # Low service strip between the tower and the medical building.
    top, x = 43.1-GROUND, SE[0]
    m.prism([(x, -20.2), (LOT, -19.7), (LOT, -7), (x, -7)], -5.5, top, PANEL, GREY)
    if m.detail:
        m.box(18, -13.7, top, 1.9, 3.4, 2.9, GREY, bottom=False)
        m.box(18.4, -17, top, 2.4, 1.8, 2.5, GREY, bottom=False)


def garage(m):
    x, y = NE[0]+.03, NW[1]+.05
    # The deck fills the lot behind the tower and turns down its east side.
    plan = [(-21.05, y), (x, y-.1), (x, -7), (LOT, -7), (LOT, BACK), (-20.72, BACK)]
    t, rim = .35, 51.4-GROUND
    m.sides(plan, -3.5, plan, rim, GARAGE)
    inner = [(-21.05+t, y), (x, y-.1), (x, -7+t), (LOT-t, -7+t), (LOT-t, BACK-t), (-20.72+t, BACK-t)]
    m.cap(plan, rim, GARAGE, [inner])
    m.sides(inner[::-1], TERRACE, inner[::-1], rim, GARAGE)
    m.cap(inner, TERRACE, 'a9917a')
    face = m.wall(plan[5], plan[0])
    # Open parking levels on Powell stop short of the hotel.
    for z in (7.4, 10.4, 13.4):
        face.panel(6.8, z, 11.6, 1.15, LOUVRE, .06)
    face.panel(4.6, 2.6, 6.4, 3.3, LOUVRE, .06)
    m.box(18.95, 10.6, TERRACE, 3, 6.6, 3.4, GARAGE, top=GREY, bottom=False)
    # Roof terrace with a square planted bed and a round centre.
    m.box(-8.8, 11.6, TERRACE, 5, 5, .25, '736c63', bottom=False)
    m.column(-8.8, 11.6, TERRACE+.25, 1.5, .5, 'b9aa95', 16 if m.detail else 8)
    if m.detail:
        for i in range(5):
            face.panel(12.7+i*1.3, 1.9-i*.2, .5, 1.5, LOUVRE, .06)
        for px, py in ((-19.9, 7), (-19.9, 11.3), (-19.9, 15.4), (-16.5, 18.7), (-8.8, 18.9),
                       (-.5, 18.5), (7.8, 18.4), (-.5, 14.6), (7.8, 12.6), (-8.8, 5)):
            m.box(px, py, TERRACE, 1.3, 1.3, .6, 'a5624a', bottom=False)
            m.box(px, py, TERRACE+.6, 1.1, 1.1, .7, '667b4c', bottom=False)
        for px, py, w, d in ((12.5, 16.8, 2.8, 4.6), (12.5, 3.8, 2.8, 3.6), (14.6, 10.8, 1.8, 4)):
            m.box(px, py, TERRACE, w, d, 1.2, GREY, bottom=False)


def build(m):
    tower(m)
    garage(m)
