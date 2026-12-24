"""Whittell Building, 166 Geary Street. Local metres. See source.json.

The surveyed footprint has a tall front volume on Geary Street and a low rear
wing on Maiden Lane. Facades follow photographs by eye, never by measurement.
"""
from math import cos, radians, sin

from art import along, ashlar, brick, glass, metal, standing_seam, warm, window

TURN = radians(9.3)


def turned(points):
    """East/north survey offsets to the street-aligned model frame."""
    c, s = cos(TURN), sin(TURN)
    return [(round(x*c+y*s, 2), round(y*c-x*s, 2)) for x, y in points]


SITE = turned([(-5.2, -19.2), (10.9, -16.6), (6.8, 4.1), (3.4, 20.4),
               (-5.3, 19.0), (-9.4, 18.3), (-7.6, 1.7)])
TOWER = [SITE[i] for i in (0, 1, 2, 6)]
REAR = [SITE[i] for i in (6, 2, 3, 5)]

PLACE = dict(name="Whittell Building", at=[-122.4061361, 37.7878815], angle=9.3,
             group="building", order=90, view=[0, -7, 36, 18.55, 60, 38],
             detail=60, replace=[SITE])

GROUND = 5.6
STOREY = 3.64
EAVE = GROUND + 15*STOREY          # 60.2
RIDGE = 65.0
WING = 9.8

BRICK = brick("c2a077")
JOINT = "a48660"
GREEN = metal("5d7568")
STONE = ashlar("d6cbb9")
FRAME = "d9d6c8"
DARK = glass("3a474e")
BLIND = "c9c6b8"
IRON = metal("d8d5c8")


def level(floor):
    """Floor line of a storey, counted from one at Geary Street."""
    return GROUND + (floor-2)*STOREY


def occupied(face, floor, bay):
    """The same few rooms stay lit at both scales."""
    return (face*37 + floor*floor*11 + floor*5 + bay*bay*17 + bay*29) % 13 < 2


def windows(m, w, face, bays, first):
    """Paired sashes, then two crowning storeys of closely set single sashes."""
    step = (w.length-2.6)/bays
    for floor in range(first, 17):
        z = level(floor)
        sill, high = ((.9, 2.15) if floor < 15 else (.72, 2.45) if floor == 15 else (.95, 1.5))
        gap = .82 if floor < 15 else 1.16       # half distance between sashes
        size = 1.36 if floor < 15 else 1.22
        for bay in range(bays):
            s = 1.3 + step*(bay+.5)
            on = occupied(face, floor, bay)
            side = 1 if (floor+bay+face) % 2 else -1
            if not m.detail:
                w.panel(s, z+sill, 2*gap+size, high, DARK, .06)
                if on:
                    w.panel(s+side*gap, z+sill, size, high, window("4c5558"), .16)
                continue
            if floor < 15:
                w.panel(s, z+sill-.09, 2*gap+size+.2, high+.18, GREEN, .05)
            for k in (-1, 1):
                c = s+k*gap
                w.panel(c, z+sill-.02, size+.05, high+.04, FRAME, .09)
                pane = window("4c5558") if on and k == side else DARK
                half = high/2-.1
                w.panel(c, z+sill+.06, size-.15, half, pane, .13)
                shade = ((floor*31+bay*17+face*7+k*3)**2 // 7) % 6 == 0 and not (on and k == side)
                w.panel(c, z+sill+high/2+.04, size-.15, half, BLIND if shade else pane, .13)
            w.box(s, z+sill-.25, 2*gap+size+.3, .2, .16, "cbb089", .1)


def corners(m, w, bottom):
    """Shallow brick courses at each corner, as on the long west wall."""
    z = bottom+.6
    while z < level(15)-.8:
        for s in (.62, w.length-.62):
            w.panel(s, z, 1.2, .09, JOINT, .045)
        z += .91


def belts(w):
    """Painted metal cornices below and above the fifteenth storey."""
    for z, h, out in ((level(15)-.55, .5, .3), (level(15)-.05, .38, .62), (level(16)-.12, .45, .34)):
        w.box(w.length/2, z, w.length+2*out, out, h, GREEN, out/2)


def roof(m):
    a, b, c, d = TOWER
    def out(p, q):
        return p[0]+q[0], p[1]+q[1]
    r = 1.75
    rim = [out(a, (-r, -r)), out(b, (r, -r)), out(c, (r, r)), out(d, (-r, r))]
    # The deep eave has a dark soffit and a pale gutter edge.
    m.cap(TOWER, EAVE, "39453f")
    for i in range(4):
        j = (i+1) % 4
        m.quad((*TOWER[i], EAVE), (*TOWER[j], EAVE), (*rim[j], EAVE), (*rim[i], EAVE), "39453f")
        # Reverse winding for the underside.
        m.quad((*rim[i], EAVE), (*rim[j], EAVE), (*TOWER[j], EAVE), (*TOWER[i], EAVE), "39453f")
    m.sides(rim, EAVE, rim, EAVE+.42, metal("4b5f55"))
    lip = [along(p, (sum(x for x, _ in rim)/4, sum(y for _, y in rim)/4), .045) for p in rim]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*rim[i], EAVE+.42), (*rim[j], EAVE+.42), (*lip[j], EAVE+.42),
               (*lip[i], EAVE+.42), metal("d7dad8"))
    south, north = along(rim[0], rim[1], .5), along(rim[3], rim[2], .5)
    p, q = (*along(south, north, .43), RIDGE), (*along(south, north, .57), RIDGE)
    seam = standing_seam("c3cad0")
    s = [(*v, EAVE+.42) for v in lip]
    m.tri(s[0], s[1], p, seam)
    m.quad(s[1], s[2], q, p, seam)
    m.tri(s[2], s[3], q, seam)
    m.quad(s[3], s[0], p, q, seam)
    # Two small ventilators sit either side of the short ridge.
    for k in (-1, 1):
        x, y = (p[0]+q[0])/2+k*1.55, (p[1]+q[1])/2
        m.column(x, y, RIDGE-1.0, .34, .85, metal("8b9396"), 8)
        if m.detail:
            m.dome(x, y, RIDGE-.15, .42, .3, metal("aeb5b7"), 8, 2)
    if not m.detail:
        return
    for w, n in zip(m.walls(TOWER), (7, 9, 7, 9)):
        for i in range(n):
            u = .35+(w.length-.7)*i/(n-1)
            w.box(u, EAVE-.42, .2, 1.45, .4, GREEN, .725)
            w.box(u, EAVE-1.25, .2, .32, .85, GREEN, .16)


def fire_escape(m, w):
    """White iron landings and one ladder line on the Geary Street front."""
    s = w.length*.5
    for floor in range(3, 17):
        z = level(floor)+.45
        w.box(s, z, 3.5, 1.0, .1, IRON, .72)
        if not m.detail:
            continue
        for h in (.5, .95):
            path = [w.pt(s-1.72, z+h, .2), w.pt(s-1.72, z+h, 1.2),
                    w.pt(s+1.72, z+h, 1.2), w.pt(s+1.72, z+h, .2)]
            m.rail(path, .028, IRON, 3)
        for i in range(8):
            u = s-1.72+3.44*i/7
            m.beam(w.pt(u, z+.1, 1.2), w.pt(u, z+.95, 1.2), .022, IRON, 3)
        if floor < 16:
            for u in (s+.95, s+1.4):
                m.beam(w.pt(u, z+.1, 1.0), w.pt(u, z+STOREY, 1.0), .03, IRON, 3)
            for i in range(1, 8):
                w.panel(s+1.175, z+.1+i*.44, .45, .045, IRON, 1.0)


def shopfront(m, w):
    """Stone street storey, dark display glass and the deep office entry."""
    n = w.length
    w.panel(n/2, -3, n, GROUND+2.75, STONE, .08)
    w.box(n/2, GROUND-.3, n+.2, .4, .34, STONE, .2)
    # Office entry at the west end. No lettering.
    w.panel(1.95, -1.2, 2.1, 4.9, "4b4843", .13)
    w.panel(1.95, -.9, 1.55, 3.1, warm("6b6458"), .17)
    w.box(1.95, 2.75, 2.2, .55, .38, metal("3f3d39"), .3)
    for s, width in ((6.25, 4.8), (12.35, 5.6)):
        w.panel(s, -.5, width+.3, 5.0, metal("8a7650"), .12)
        w.panel(s, -.2, width, 4.4, glass("48565a"), .16)
        if m.detail:
            w.panel(s, 3.0, width, .16, metal("8a7650"), .2)
            for k in (-1, 1):
                w.panel(s+k*width/6, -.2, .09, 3.2, metal("8a7650"), .2)
            w.panel(s+width*.17, .15, width/3-.4, 2.1, warm("5a6365"), .19)


def rear(m):
    """Low commercial wing. Its narrow north end faces Maiden Lane."""
    m.sides(REAR, -3, REAR, WING, ashlar("cdbfa8"))
    m.cap(REAR, WING-.45, "bdbab1")
    centre = (sum(x for x, _ in REAR)/4, sum(y for _, y in REAR)/4)
    inner = [along(p, centre, .035) for p in REAR]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*REAR[i], WING), (*REAR[j], WING), (*inner[j], WING), (*inner[i], WING), "ded8cc")
        m.quad((*inner[j], WING-.45), (*inner[i], WING-.45), (*inner[i], WING), (*inner[j], WING), "cdbfa8")
    w = m.walls(REAR)[2]
    n = w.length
    w.box(n/2, WING-.62, n, .32, .4, STONE, .16)
    w.panel(n/2, .3, n-1.2, 4.0, metal("4b4b47"), .07)
    for i in range(3):
        s = .6+(n-1.2)*(i+.5)/3
        width = (n-1.2)/3-.3
        w.panel(s, .5, width, 3.4, glass("48565a"), .12)
        w.panel(s, 5.5, width-.4, 2.5, DARK, .08)
        if i == 1:
            w.panel(s, .65, width-.8, 2.2, warm("5a6365"), .17)
        if m.detail:
            w.panel(s, 5.5, .12, 2.5, FRAME, .13)
            w.panel(s, 6.9, width-.4, .1, FRAME, .13)
    # Compact rooftop plant beside the tower wall, placed by eye.
    x, y = centre
    m.box(x+2.2, y+1.8, WING-.45, 3.4, 2.4, 1.7, metal("979c9b"), bottom=False)
    m.box(x-2.7, y+3.7, WING-.45, 2.2, 2.2, 1.25, metal("aaaead"), bottom=False)
    if m.detail:
        for dx in (-.8, .8):
            m.column(x+2.2+dx, y+1.8, WING+1.25, .55, .22, metal("565d5e"), 10)
        m.box(x-.6, y-1.2, WING-.45, .55, 5.5, .5, metal("b7bab7"), bottom=False)


def build(m):
    m.sides(TOWER, -3, TOWER, EAVE, BRICK)
    walls = m.walls(TOWER)
    # First open storeys clear the surveyed roofs of the adjoining buildings.
    for i, (bays, first) in enumerate(((3, 2), (4, 5), (3, 4), (4, 8))):
        windows(m, walls[i], i, bays, first)
        belts(walls[i])
        if m.detail:
            corners(m, walls[i], (GROUND, 14.6, WING, 25.6)[i])
    if m.detail:
        # A slender rail with small brackets crosses the west wall.
        w = walls[3]
        z = level(12)+.38
        w.panel(w.length/2, z, w.length, .12, "d2b083", .2)
        for i in range(9):
            w.panel(.8+(w.length-1.6)*i/8, z-1.0, .16, 1.0, "d2b083", .2)
    shopfront(m, walls[0])
    # The street storey turns the corner where Geary's next front sits back.
    walls[3].panel(walls[3].length-.58, -3, 1.32, GROUND+2.75, STONE, .08)
    walls[0].panel(-.04, -3, .08, GROUND+2.75, STONE, .08)
    fire_escape(m, walls[0])
    roof(m)
    rear(m)
