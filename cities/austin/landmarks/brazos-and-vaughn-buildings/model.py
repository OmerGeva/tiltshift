"""815 Brazos and the Vaughn Building · Austin, Texas.

Two party-wall office towers on one survey outline. Local +Y follows Brazos
Street toward 9th, so the west walls (-X) face Brazos.
"""
from art import ashlar, brick, glass, metal, warm
from architecture import mechanical

PLACE = dict(name="Brazos and Vaughn Buildings", at=[-97.7402591, 30.270133], angle=-17.1,
             group="building", order=50, view=[-2, 1, 17, 19.0, 50, 136], detail=62,
             replace=[[0, 0, 12, 12]], anchor=[-9, 2.7, 40])

W, E, S, PARTY, N = -16.0, 12.0, -18.3, 5.5, 21.2
BASE = -3.2
ROOF815, ROOF807 = 34.8, 34.6
WHITE, CREAM = "e6dfd1", "d8cdb9"
BUFF, SHADE = brick("bd9f82"), "f2ede1"
STONE = ashlar("e6dfd0")
PEBBLE, FIN = "918c84", metal("5d5a57")
FRAME = metal("a9b0b1")
DARK, ROOM = glass("3f5563"), warm("52626b")
CORE = (W-.12, -1.5, 0.0, PARTY)


def occupied(face, floor, bay):
    """A fixed scatter of working rooms, the same at both scales."""
    return (face*41+floor*floor*29+floor*17+bay*bay*13+bay*37) % 101 < 19


def block(m, x0, x1, y0, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def rim(m, x0, x1, y0, y1, z, top, tint, t=.38, sides="nesw"):
    """Parapet walls standing inside a roof edge."""
    if "s" in sides: block(m, x0, x1, y0, y0+t, z, top, tint)
    if "n" in sides: block(m, x0, x1, y1-t, y1, z, top, tint)
    if "w" in sides: block(m, x0, x0+t, y0+t, y1-t, z, top, tint)
    if "e" in sides: block(m, x1-t, x1, y0+t, y1-t, z, top, tint)


def ribbon(m, wall, face, floor, s0, s1, z, h, bays, post, tint, out=.05, sashes=3):
    """One storey of glazing with individually lit bays between solid posts."""
    wall.panel((s0+s1)/2, z, s1-s0, h, DARK, out)
    step = (s1-s0)/bays
    for j in range(bays):
        s = s0+(j+.5)*step
        if occupied(face, floor, j):
            wall.panel(s, z+.05, step-post-.06, h-.1, ROOM, out+.03)
        if m.detail and sashes:
            for k in range(1, sashes):
                wall.panel(s+(step-post)*(k/sashes-.5), z, .07, h, FRAME, out+.06)
            wall.panel(s, z+h*.36, step-post, .06, FRAME, out+.06)
    if post:
        for j in range(bays+1):
            wall.panel(min(max(s0+j*step, s0+post/2), s1-post/2), z, post, h, tint, out+.09)


def tower815(m):
    """1951 corner tower. Window ribbons turn the corner beneath thin slabs."""
    inset, turn, pier = .46, 15.7, 10.35
    block(m, W+inset, E, PARTY, N-inset, BASE, ROOF815, BUFF, "d8d3c6")
    # Plain white end walls frame the ribbons. The Brazos wall stands above the roof.
    block(m, W, W+.7, PARTY, turn, BASE, 37.7, WHITE)
    block(m, W+.7, -13.1, turn-.4, turn, ROOF815, 37.7, WHITE)
    block(m, pier, E, N-inset-.2, N, BASE, 35.25, WHITE)
    block(m, W, pier, N-inset-.1, N, 34.1, 35.25, WHITE)
    block(m, W, W+inset+.1, turn, N-inset-.1, 34.1, 35.25, WHITE)
    m.wall((E, PARTY), (E, N)).panel((N-PARTY)/2, BASE, N-PARTY, 35.25-BASE, WHITE, .05)
    rim(m, W+inset, E, PARTY, N-inset, ROOF815, 35.25, WHITE, sides="es")

    north = m.wall((pier, N-inset), (W+inset, N-inset))
    west = m.wall((W+inset, N-inset), (W+inset, turn))
    rise = 3.17
    for i in range(10):
        z = 2.75+i*rise
        ribbon(m, north, 1, i, .1, north.length-.05, z+1.02, 1.82, 6, .5, WHITE)
        ribbon(m, west, 2, i, .05, west.length-.05, z+1.02, 1.82, 2, .2, WHITE, sashes=2)
        # Sun slabs stay within the municipal outline.
        block(m, W, pier, N-inset, N, z+2.9, z+3.02, SHADE)
        block(m, W, W+inset, turn, N-inset, z+2.9, z+3.02, SHADE)
        if m.detail:
            north.panel(north.length/2, z+.92, north.length, .12, SHADE, .1)
            west.panel(west.length/2, z+.92, west.length, .12, SHADE, .1)
    # Shopfront around the corner.
    ribbon(m, north, 3, 0, .1, north.length-.05, .15, 2.35, 6, .42, STONE, sashes=4)
    ribbon(m, west, 4, 1, .1, west.length-.1, -.95, 3.4, 2, .3, STONE, sashes=2)
    block(m, W, pier, N-inset, N, 2.55, 2.83, WHITE)
    block(m, W, W+inset, turn, N-inset, 2.55, 2.83, WHITE)
    if m.detail:
        m.light(-9, N+.9, 2.2, 3.6, "ffcf96")
        m.light(W-1, 18.6, 1.7, 3.2, "ffcf96")

    # Penthouse, flue, cooling tower and pipe frames in their surveyed positions.
    z = ROOF815
    block(m, -14, -6, PARTY, 11.2, z, 40, CREAM, "e4dfd3")
    block(m, -10.4, -7.2, 7, 9, 40, 40.75, "aaa79f")
    block(m, -6.35, -4.4, PARTY, 7.6, z, 41.3, "aea799", "38393a")
    mechanical(m, 0, 10.2, z, 4, 3, 3.45, "a8aeac", vents=1)
    block(m, 5.3, 8.4, 12.4, 13.6, z+.4, 36.6, metal("73a9a5"))
    block(m, -4.4, -2, 14.7, 17.2, z, 36.1, "b9b6ad")
    pipe = metal("4d70a3")
    m.box(-9.4, 14.95, 35.95, 9.4, .42, .4, pipe)
    for x in (-12.3, -9.6):
        m.box(x, 17.85, 35.95, .42, 5.4, .4, pipe)
        if m.detail:
            for y in (15.3, 20.2):
                m.box(x, y, z, .2, .2, 1.15, pipe)
    if m.detail:
        for x, y, w, d, h in [(10.1, 13.2, .8, 1, .7), (-1.2, 13.6, 1.1, .7, .8), (3.8, 9, .25, 6.4, .5)]:
            m.box(x, y, z, w, d, h, "a9aaa5")


def vaughn(m):
    """Finned 1958 front, raised to ten floors by 1965, beside a glazed core."""
    block(m, W+.12, E, S, PARTY, BASE, ROOF807, PEBBLE, "706d66")
    rim(m, W+.12, E, S, PARTY, ROOF807, 35.05, CREAM, sides="wes")
    x0, x1, y0, y1 = CORE
    block(m, x0, x1, y0, y1, ROOF807, 39.2, WHITE, "77736b")
    block(m, x0, W+.3, y0, y1, BASE, ROOF807, WHITE)
    rim(m, x0, x1, y0, y1, 39.2, 39.5, CREAM, t=.3)
    if m.detail:
        for x in (-10.4, -5.2):
            m.box(x, 4, 39.2, .3, 2.5, .28, CREAM)

    rise = (ROOF807-3)/9
    front = m.wall((W+.12, y0), (W+.12, S))
    step = front.length/15
    for i in range(9):
        z = 3+i*rise
        ribbon(m, front, 5, i, 0, front.length, z+1.55, 1.65, 15, 0, FIN, out=.04, sashes=0)
        front.box(front.length/2, z+3.2, front.length, .34, .12, "d9d3c7", .16)
        if m.detail:
            front.panel(front.length/2, z+1.45, front.length, .1, "d9d3c7", .1)
            front.panel(front.length/2, z+2.36, front.length, .05, FRAME, .1)
    for j in range(16):
        s = min(max(j*step, .08), front.length-.08)
        if m.detail:
            front.box(s, 2.55, .13, .42, 32.85, FIN, .22)
        else:
            front.panel(s, 2.55, .16, 32.85, FIN, .3)
    # White stone street wall and its three broad openings.
    front.panel(front.length/2, BASE, front.length, 2.75-BASE, STONE, .07)
    for k, (s, w) in enumerate([(3.4, 5.2), (9.2, 4.6), (14.7, 3.6)]):
        front.panel(s, -.85, w, 3.2, DARK, .11)
        if k == 1:
            front.panel(s-.9, -.8, 1.9, 3.1, ROOM, .14)
        if m.detail:
            for q in range(4):
                front.panel(s+w*(q/3-.5), -.85, .1, 3.2, FRAME, .17)
            front.panel(s, 1.45, w, .09, FRAME, .17)

    # Tall stair window in a pale surround above the entrance.
    core = m.wall((x0, y1), (x0, y0))
    core.panel(2.75, 3.3, 4.3, 30.7, DARK, .05)
    half = 30.7/18
    for i in range(18):
        for j in range(4):
            if (i*7+j*5) % 23 in (0, 9):
                core.panel(.6+(j+.5)*1.075, 3.36+i*half, .93, half-.1, ROOM, .08)
    for j in range(5):
        core.panel(.6+j*1.075, 3.3, .11, 30.7, FRAME, .12)
    if m.detail:
        for i in range(19):
            core.panel(2.75, 3.25+i*half, 4.3, .1, FRAME, .12)
        m.light(W-1.1, 2.7, 1.7, 3.4, "ffd3a0")
    core.panel(2.75, -1.1, 4.3, 3.5, DARK, .05)
    core.panel(2.75, -1.05, 1.9, 2.5, ROOM, .09)
    core.box(2.75, 2.5, 5.3, .5, .28, FIN, .2)

    # The east wall is white with regular openings. The alley side is plainer.
    east = m.wall((E, -11.8), (E, PARTY))
    east.panel(east.length/2, BASE, east.length, 35.05-BASE, WHITE, .05)
    south = m.wall((W+.12, S), (11, S))
    south.panel(south.length/2, BASE, south.length, 35.05-BASE, brick("9a8878"), .05)
    for k, (wall, n, w) in enumerate([(east, 7, 1.45), (south, 8, 1.35)]):
        gap = wall.length/n
        for i in range(9):
            z = 3+i*rise+1.25
            for j in range(n):
                wall.panel((j+.5)*gap, z, w, 1.6, ROOM if occupied(7+k, i, j) else DARK, .09)
                if m.detail:
                    wall.panel((j+.5)*gap, z-.14, w+.24, .14, STONE, .14)
                    wall.panel((j+.5)*gap, z, .07, 1.6, FRAME, .14)

    # Rear stair, service wing and plant.
    block(m, 11, 14.5, S-.5, -11.8, BASE, 37.1, WHITE, "bdb8ac")
    block(m, 12, 13.6, -14.4, -13.1, 37.1, 37.6, "9ba1a1")
    block(m, 14.5, 24.2, S-.5, -9.2, BASE, 6.6, CREAM, "69665f")
    block(m, E, 14.5, -11.8, -9.2, BASE, 6.6, CREAM, "8b877e")
    rim(m, 14.5, 24.2, S-.5, -9.2, 6.6, 7.3, WHITE, t=.3, sides="nes")
    mechanical(m, 21.1, -15.3, 6.6, 2.7, 2.8, 4.2, "a9b2b0", vents=1)
    for x, y in [(16.2, -10.9), (19, -10.9), (22.2, -10.9), (16.2, -14.4), (16.2, -17)]:
        block(m, x-.85, x+.85, y-.6, y+.6, 6.6, 7.8, "c5c2b6")
        if m.detail:
            for dx in (-.4, .4):
                m.column(x+dx, y, 7.8, .31, .08, "8d6f50", 8)
    if m.detail:
        for x in (18.2, 23.4):
            m.beam((x, -18, 7.7), (x, -12.4, 7.7), .1, "97604d", 4)
        m.beam((18.2, -12.4, 7.7), (23.4, -12.4, 7.7), .1, "97604d", 4)
    z = ROOF807
    block(m, 1, 4.7, 2.3, 4.9, z, 36.3, "a7a296")
    block(m, 4.8, 8, .8, 4.9, z, 36.4, "aeb2b0")
    m.prism([(4.7, .7), (8.1, .7), (8.1, 5), (4.7, 5)], 36.4, 36.9, metal("c0c5c4"),
            roof=[(6.1, 2.2), (6.7, 2.2), (6.7, 3.5), (6.1, 3.5)])
    block(m, -14, -12.2, -1.3, 0, z, 37.9, "c5c4bb")
    block(m, 6.3, 7.8, -16.3, -14.4, z, 36, "bfc0b8")
    block(m, 9, 10.9, -17.4, -16.3, z, 36.9, "b6b8b2")
    # Aerial at the core's southwest corner, the highest surveyed point.
    m.beam((W+.15, .2, 39.4), (W+.15, .2, 43.5), .07, metal("a5a9aa"), 4)


def build(m):
    tower815(m)
    vaughn(m)
