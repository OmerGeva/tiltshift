"""251 Fifth Avenue, George B. Post's 1872 flats at East 28th Street, as altered."""
from math import cos, pi, sin
from art import glass, metal, warm, window

# Local x runs along East 28th Street, -x faces Fifth Avenue, -y faces 28th.
W, D = 19.16, 3.575
TOP = 28.32
PLACE = dict(name="251 Fifth Avenue", at=[-73.9868699, 40.7446435], angle=-29.46,
             group="building", view=[-9, 0, 13.5, 19.5, 50, 82], detail=80,
             replace=[[(-W+.3, -D+.3), (W-.3, -D+.3), (W-.3, D-.3), (-W+.3, D-.3)]])

CREAM = "eee6d8"
PINK = "c99c98"
SHADE = "a97775"
GRANITE = "7a3f36"
JOINT = "5f302a"
PANES = [glass(c) for c in ("46525a", "3b464e", "525b5e")]
ROOMS = [window(c) for c in ("b9a283", "a9a08c", "b0966f")]
OCCUPIED = {2, 42, 47, 63, 102, 112, 115, 120, 131, 133, 150, 146, 213, 216}
SHOP = warm("c9a77c")
FRAME = metal("3d3c3d")
ROOF = "77767a"

BASE = 12.0
CORNER = 6.4                                     # width of the old tower bay on 28th
PITCH = (2*W-CORNER)/8
FLOORS = [(12.75, 2.45), (16.65, 2.45), (20.55, 2.35)]


def skirt(out, side=.02):
    """A street-side projection. The party walls stay flush."""
    return [(-W-out, -D-out), (W-side, -D-out), (W-side, D-side), (-W-out, D-side)]


def pane(key):
    # A fixed list of occupied rooms, shared by both levels.
    return ROOMS[key % 3] if key in OCCUPIED else PANES[key*7 % 3]


def opening(m, wall, s, z, w, h, key, bars=1):
    """A framed window. Only fine trim disappears in the overview."""
    wall.panel(s, z-.14, w+.44, h+.36, PINK, .04)
    wall.panel(s, z, w, h, pane(key), .075)
    if m.detail:
        wall.box(s, z+h+.2, w+.7, .42, .16, SHADE, .1)
        for i in range(bars):
            wall.panel(s-w/2+w*(i+1)/(bars+1), z, .09, h, FRAME, .1)


def oculus(m, wall, s, z, key):
    """Square sash inside the carved round panel of the former tower storey."""
    n = 16 if m.detail else 10
    for r, paint, out in ((1.12, SHADE, .1), (.95, PINK, .13)):
        ring = [wall.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)]
        for i in range(1, n-1):
            m.tri(ring[0], ring[i], ring[i+1], paint)
    wall.panel(s, z-.58, .96, 1.16, pane(key), .17)
    if m.detail:
        wall.panel(s, z-.04, .96, .08, FRAME, .2)
        wall.box(s, z+1.02, .42, .3, .5, PINK, .1)


def cornice(m, z, out, h, spacing=.82):
    ring = skirt(out)
    m.sides(ring, z, ring, z+h, PINK)
    hole = [(-W+.3, -D+.3), (W-.3, -D+.3), (W-.3, D-.3), (-W+.3, D-.3)]
    m.cap(ring, z+h, SHADE, holes=[hole])
    lower = skirt(out*.42, .03)
    m.sides(lower, z-.42, lower, z, SHADE)
    if m.detail and spacing:
        for wall in streets(m):
            n = round(wall.length/spacing)
            for i in range(n):
                wall.box((i+.5)*wall.length/n, z-.26, .17, out*.8, .26, PINK, out*.4, top=False)


def streets(m):
    return m.wall((-W, D), (-W, -D)), m.wall((-W, -D), (W, -D))


def base(m, fifth, side):
    # Three storeys of red granite wrap the corner; the old piers continue east.
    wrap = 2.5
    ring = [(-W-.14, -D-.14), (-W+wrap, -D-.14), (-W+wrap, D-.05), (-W-.14, D-.05)]
    m.prism(ring, -.4, BASE+.12, GRANITE)
    mid = fifth.length/2
    for z, h, key in ((4.95, 2.1, 5), (8.55, 2.15, 2)):
        fifth.panel(mid, z-.12, 5.5, h+.24, CREAM, .17)
        fifth.panel(mid, z, 5.25, h, pane(key), .2)
        if m.detail:
            for i in (1, 2):
                fifth.panel(mid-2.625+1.75*i, z, .1, h, FRAME, .23)
    fifth.panel(mid+.55, .45, 4.3, 2.75, SHOP, .2)
    fifth.panel(mid-2.45, .1, 1.15, 3.1, PANES[1], .2)
    fifth.box(mid, 3.5, 5.7, .22, .85, "2d2b2c", .24)              # blank fascia
    m.quad(fifth.pt(mid-1.7, 3.45, .3), fifth.pt(mid+2.8, 3.45, .3),
           fifth.pt(mid+2.8, 2.85, 1.35), fifth.pt(mid-1.7, 2.85, 1.35), "3a383a")
    m.quad(fifth.pt(mid-1.7, 2.85, 1.35), fifth.pt(mid+2.8, 2.85, 1.35),
           fifth.pt(mid+2.8, 3.45, .3), fifth.pt(mid-1.7, 3.45, .3), "3a383a")
    if m.detail:
        for z in (4.5, 7.75, 11.3):
            fifth.panel(mid, z, fifth.length, .05, JOINT, .155)
            side.panel(wrap/2, z, wrap, .05, JOINT, .155)

    # East 28th Street: one shop bay under the tower and eight to the east.
    bays = [(wrap+(CORNER-wrap)/2, CORNER-wrap)]
    bays += [(CORNER+(i+.5)*PITCH, PITCH) for i in range(8)]
    for i, (s, width) in enumerate(bays):
        w = width-.85
        door = i == 5
        side.panel(s, .1 if door else .6, w, 3.1 if door else 2.65,
                   SHOP if i in (1, 4, 7) else PANES[i % 3], .06)
        side.panel(s, 3.45, w+.1, .5, "3a383a" if i % 3 else GRANITE, .1)
        for z, key in ((4.95, 40+i), (8.55, 60+i)):
            side.panel(s, z-.12, w+.24, 2.45, PINK, .04)
            side.panel(s, z, w, 2.2, pane(key), .075)
            if m.detail:
                for k in (1, 2):
                    side.panel(s-w/2+w*k/3, z, .09, 2.2, FRAME, .1)
                side.panel(s, z+1.6, w, .08, FRAME, .1)
        edge = s+width/2
        if i < 8:
            side.box(edge, 0, .62, .34, 4.2, "a98580", .1)
            if m.detail:
                for z in (.8, 1.6, 2.4, 3.2):
                    side.box(edge, z, .7, .44, .22, PINK, .1)
                side.box(edge, 4.2, .42, .24, 7.3, PINK, .06, top=False)
    span = side.length-wrap
    side.box(wrap+span/2, 4.1, span, .5, .3, PINK, .16)
    side.box(wrap+span/2, 7.75, span, .3, .24, SHADE, .1)
    side.box(wrap+span/2, 11.55, span, .5, .4, PINK, .16)


def roof(m):
    deck = 27.55
    inner = [(-W+.32, -D+.32), (W-.32, -D+.32), (W-.32, D-.32), (-W+.32, D-.32)]
    outer = [(-W, -D), (W, -D), (W, D), (-W, D)]
    m.sides(inner[::-1], deck, inner[::-1], TOP, "a8a19a")
    m.cap(inner, deck, ROOF)
    m.cap(outer, TOP, "bdb6ae", holes=[inner])
    # Equipment keeps the same outline at both levels.
    m.box(9.6, -.9, deck+.25, 1.65, 3.9, 1.35, metal("d3d5d3"))
    m.box(13.2, 2.05, deck, 2.6, 1.9, 1.5, "a39c94")
    m.box(3.3, 2.3, deck, 1.5, 1.1, .8, metal("a7abac"))
    # Dark steel dunnage and dishes behind the old tower corner.
    for y in (-1.5, .7):
        m.box(-13.6, y, deck+1.0, 3.2, .16, .18, FRAME)
        for x in (-15, -12.2):
            m.box(x, y, deck, .14, .14, 1.0, FRAME, top=False)
    m.box(-13.5, -.4, deck+1.18, 1.7, 1.5, .22, FRAME)
    for x, y, h in ((-18.2, 2.5, 1.7), (-16.6, 1.6, 2.0), (-12.2, 1.9, 2.5)):
        m.column(x, y, deck, .07, h, "b9bcbd", 5)
        m.column(x, y, deck+h, .1, .24, "d5d7d6", 10 if m.detail else 7, .48)
    if m.detail:
        for y in (-1.9, -.9, .1):
            m.box(9.6, y, deck+1.6, 1.0, .62, .07, metal("54585a"))
        for x in (-6.5, -1.2, 6.4, 16.8):
            m.column(x, 1.2, deck, .16, .55, "8d8f90", 7)


def build(m):
    outline = [(-W, -D), (W, -D), (W, D), (-W, D)]
    m.sides(outline, -.4, outline, TOP, CREAM)
    fifth, side = streets(m)
    base(m, fifth, side)

    for f, (z, h) in enumerate(FLOORS):
        opening(m, fifth, 1.55, z, .95, h, 101+f*17)
        opening(m, fifth, 4.75, z, 2.95, h, 102+f*17, 0)
        opening(m, side, CORNER/2+.1, z, 3.1, h, 103+f*17, 0)
        for i in range(8):
            opening(m, side, CORNER+(i+.5)*PITCH, z, 2.15, h, 110+f*17+i)

    # Attic: the pink former tower stage, then plain bays to the east.
    z = 24.35
    fifth.panel(fifth.length/2, 23.85, fifth.length, 3.55, PINK, .05)
    side.panel(CORNER/2, 23.85, CORNER, 3.55, PINK, .05)
    oculus(m, fifth, fifth.length-CORNER/2, 25.65, 203)
    oculus(m, side, CORNER/2, 25.65, 207)
    for wall, centre in ((fifth, fifth.length-CORNER/2), (side, CORNER/2)):
        for d in (-2.05, 2.05):
            wall.panel(centre+d, z, .5, 2.35, PANES[1], .09)
            if m.detail:
                for e in (-.5, .5):
                    wall.box(centre+d+e, 23.9, .3, .3, 3.2, PINK, .1, top=False)
    for i in range(8):
        opening(m, side, CORNER+(i+.5)*PITCH, z, 1.9, 2.15, 210+i)

    cornice(m, 15.95, .72, .36)
    cornice(m, 19.85, .72, .36)
    cornice(m, 23.55, .42, .26, 0)
    cornice(m, 27.6, .85, .38)
    # Bracketed pole over the upper-floor entrance on 28th. No flag is implied.
    m.beam(side.pt(20.5, 12.6, .1), side.pt(20.5, 14.9, 2.5), .055, "c9c9c5", 4)
    roof(m)
