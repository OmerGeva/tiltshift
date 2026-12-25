"""120 Hudson Street, a brick store-and-loft on the North Moore Street corner.

Local -x faces Hudson Street and +y faces North Moore Street. Facade
stations on the long side are metres from the Hudson Street corner.
"""
from art import (brick, ceramic, glass, lit, metal,
                 standing_seam, warm, window)

PLACE = dict(name="120 Hudson Street", at=[-74.00831412, 40.71981567], angle=-7.4,
             group="building", view=[-2, 0, 11, 19.45, 58, 137],
             detail=70, replace=[[0, 0, 8, 3]])

L, D = 23.1, 7.22                     # surveyed footprint
X, Y = L/2, D/2
DECK, TOP = 23.2, 24.22               # terrace, surveyed top of the cornice
BASE, BAND = 4.85, 15.55              # top of iron storefront, fourth-floor cornice
RING = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]

BRICK = brick("c8aa89")
GROOVE = "836856"
GRANITE = "aaa79f"
TERRA = ceramic("b39372")
TERRA_LIGHT = ceramic("c2a585")
TERRA_DARK = "8b6d54"
SASH = "693a2d"
IRON = metal("25272b")
IRON_LIGHT = metal("383b40")
ESCAPE = "2b2e31"
PANES = [glass(c) for c in ("4c5d68", "3d4c58", "586a73", "445560")]

# sill height and opening height, floors two to six
FLOORS = [(5.45, 2.5), (9.2, 2.1), (12.65, 1.95), (16.95, 1.95), (20.05, 1.8)]
HUDSON = (1.42, 3.64, 5.84)
MAIN = (4.6, 10.3, 15.6, 19.9)        # openings repeated on every floor
SECOND = (1.75, 7.45, 12.9, 17.9)     # additional second-floor openings
OCCUPIED = {("h", 0, 1), ("h", 2, 0), ("h", 3, 2), ("h", 4, 1),
            ("n", 0, 1), ("n", 0, 6), ("n", 1, 2), ("n", 2, 0), ("n", 4, 3)}


def opening(m, wall, s, z, h, key, w=1.12):
    side, floor, bay = key
    paint = window("8a7b62") if key in OCCUPIED else PANES[(floor*7+bay*3+len(side)) % 4]
    if not m.detail:
        wall.panel(s, z, w, h, paint, .13)
        wall.panel(s, z+h, w+.34, .32, GRANITE, .13)
        return
    wall.panel(s, z, w, h, SASH, .05)
    for part in (0, 1):               # upper and lower sash, two panes each
        for hand in (-1, 1):
            wall.panel(s+hand*w*.215, z+.09+part*h*.5, w*.37, h*.5-.14, paint, .11)
    wall.box(s, z+h, w+.36, .22, .32, GRANITE, .09)
    wall.box(s, z-.15, w+.22, .24, .15, GRANITE, .1)


def grooves(m, wall, s, z, h):
    """Paired vertical channels laid into the brick."""
    for hand in (-1, 1):
        wall.panel(s+hand*.13, z, .075, h, GROOVE, .045)


def pilaster(m, wall, s, w=.62):
    z, top = 16.45, 22.25
    wall.box(s, z, w, .22, top-z, BRICK, .1)
    wall.box(s, top-.5, w+.16, .36, .5, TERRA_LIGHT, .14)
    if m.detail:
        wall.box(s, z, w+.1, .3, .25, TERRA, .13)
        wall.box(s, top-.12, w+.3, .46, .12, TERRA, .19)
        for i in (-1, 0, 1):
            wall.panel(s+i*w*.27, z+.42, .07, top-z-1.1, GROOVE, .26)
            wall.panel(s+i*w*.29, top-.42, .1, .24, TERRA_DARK, .37)


def storey_band(m, wall, a, b):
    """Granite course, terracotta panels and a slim projecting cap."""
    s, w = (a+b)/2, b-a
    wall.box(s, BAND-.62, w, .16, .3, GRANITE, .06)
    wall.box(s, BAND-.32, w, .2, .72, TERRA, .08)
    wall.box(s, BAND+.4, w, .5, .16, TERRA_LIGHT, .2)
    if m.detail:
        n = round(w/1.45)
        for i in range(n):
            c = a+(i+.5)*w/n
            wall.panel(c, BAND-.2, w/n-.48, .45, TERRA_DARK, .23)
            wall.panel(c, BAND-.1, w/n-.8, .25, TERRA_LIGHT, .29)


def entablature(m, wall, a, b):
    s, w = (a+b)/2, b-a
    wall.box(s, 22.25, w, .3, .22, TERRA_LIGHT, .13)
    wall.box(s, 22.47, w, .18, .78, TERRA, .07)
    wall.box(s, 23.25, w, .5, .4, TERRA_LIGHT, .22)
    wall.box(s, 23.65, w, .72, TOP-23.65, TERRA, .3)
    if m.detail:
        n = round(w/.74)
        for i in range(n):            # abstract foliate rhythm, no copied motif
            c = a+(i+.5)*w/n
            wall.panel(c-.12, 22.62, .3, .16, TERRA_LIGHT, .2)
            wall.panel(c+.12, 22.88, .3, .16, TERRA_LIGHT, .2)
        for i in range(round(w/.42)):
            wall.box(a+(i+.5)*w/round(w/.42), 23.08, .2, .22, .17, TERRA_LIGHT, .25)


def shopfront(m, wall, s, w, on):
    """One bay of black iron, with a bulkhead, window and transom."""
    paint = warm("c9925c") if on else glass("445059")
    out = .07 if m.detail else .13
    wall.panel(s, .95, w-.3, 1.95, paint, out)
    wall.panel(s, 3.1, w-.3, .72, paint if on else glass("536069"), out)
    if m.detail:
        wall.panel(s, .2, w-.42, .58, IRON_LIGHT, .07)
        wall.panel(s, .95, .07, 2.87, IRON, .13)


def storefront_cornice(m, wall, a, b):
    s, w = (a+b)/2, b-a
    wall.box(s, 4.05, w, .24, .5, IRON, .1)
    wall.box(s, 4.55, w, .62, .3, IRON_LIGHT, .27)


def fire_escape(m, wall):
    at = lambda d: L-d
    levels = [z-.22 for z, _ in FLOORS]
    spans = [(7.9, 12.6)]*4+[(8.7, 11.9)]
    for i, (z, (a, b)) in enumerate(zip(levels, spans)):
        wall.box(at((a+b)/2), z, b-a, 1.1, .1, ESCAPE, .67)
        corners = [wall.pt(at(a), z, .14), wall.pt(at(a), z, 1.2),
                   wall.pt(at(b), z, 1.2), wall.pt(at(b), z, .14)]
        lift = lambda p, h: (p[0], p[1], p[2]+h)
        for p, q in zip(corners, corners[1:]):
            m.beam(lift(p, .98), lift(q, .98), .035, ESCAPE, 3)
            if m.detail:
                m.wire(lift(p, .52), lift(q, .52), .014, ESCAPE)
        if m.detail:
            for p in corners:
                m.beam(p, lift(p, .98), .03, ESCAPE, 3)
            for j in range(1, round((b-a)/.32)):
                p = wall.pt(at(a+j*.32), z, 1.2)
                m.wire(p, lift(p, .98), .011, ESCAPE)
            for d in (a+.35, b-.35):
                m.beam(wall.pt(at(d), z-.75, .05), wall.pt(at(d), z, 1.1), .04, ESCAPE, 3)
        if i < 4:
            foot, head = 8.95, 11.35   # flights all rise toward Varick Street
            for out in ((.55, 1.02) if m.detail else (.8,)):
                m.beam(wall.pt(at(foot), z+.1, out),
                       wall.pt(at(head), levels[i+1]+.05, out),
                       .045 if m.detail else .09, ESCAPE, 3)
            if m.detail:
                rise = levels[i+1]-z
                for j in range(1, 11):
                    d = foot+(head-foot)*j/11
                    wall.box(at(d), z+rise*j/11, .2, .47, .035, ESCAPE, .785)
    if m.detail:                       # retractable ladder beside the canopy
        for d in (12.0, 12.35):
            m.beam(wall.pt(at(d), 2.55, 1.02), wall.pt(at(d), levels[0]+1, 1.02), .026, ESCAPE, 3)
        for j in range(12):
            z = 2.7+j*.3
            m.wire(wall.pt(at(12.0), z, 1.02), wall.pt(at(12.35), z, 1.02), .014, ESCAPE)


def north_base(m, wall):
    at = lambda d: L-d
    # Seven restaurant bays, then the three historic loading bays.
    edges = [.35+i*1.98 for i in range(8)]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        shopfront(m, wall, at((a+b)/2), b-a, i in (0, 1, 3, 4, 6))
    posts = edges+[16.6, 18.95, 22.75]
    for d in posts:
        wall.box(at(d), 0, .34, .3, 4.05, IRON, .12)
        if m.detail:
            wall.box(at(d), 3.72, .46, .4, .28, IRON_LIGHT, .16)
    for i, (d, w) in enumerate(((15.42, 1.85), (17.78, 1.85))):
        wall.panel(at(d), 1.05, w, 2.1, glass("4b5960") if i else warm("bd8a59"), .1)
        if m.detail:
            wall.panel(at(d), 1.05, .5, 2.1, IRON, .16)
            wall.panel(at(d), 3.3, w, .62, IRON_LIGHT, .1)
            for j in range(9):
                wall.panel(at(d-w/2+(j+.5)*w/9), 3.3, .05, .62, IRON, .16)
    wall.panel(at(20.85), .1, 3.2, 3.7, IRON_LIGHT, .08)
    if m.detail:                       # paneled freight door
        for row in range(6):
            for col in range(4):
                wall.panel(at(19.72+col*.75), .28+row*.58, .56, .42, IRON, .14)
    # Loading platform with a short stair at each end.
    wall.box(at(16.75), -.5, 4.5, 1.7, 1.5, "393a3b", .95, top="77766f")
    if m.detail:
        for sign in (-1, 1):
            for j in range(3):
                wall.box(at(16.75+sign*(2.4+j*.28)), -.5, .28, 1.2, 1.24-j*.26, "4d4d4b", .95)
        for z in (1.5, 1.95):
            m.beam(wall.pt(at(14.6), z, 1.72), wall.pt(at(18.9), z, 1.72), .025, ESCAPE, 3)
        for d in (14.6, 16.03, 17.47, 18.9):
            m.beam(wall.pt(at(d), 1, 1.72), wall.pt(at(d), 1.95, 1.72), .025, ESCAPE, 3)
    storefront_cornice(m, wall, 0, L)

    # Suspended sidewalk canopy over the loading bays.
    a, b = 13.0, 23.05
    wall.box(at((a+b)/2), 3.98, b-a, 2.75, .16, IRON, 1.6, top="4a5055")
    wall.box(at((a+b)/2), 3.88, b-a, .12, .4, IRON_LIGHT, 2.98)
    for d in (14.4, 18, 21.7):
        m.beam(wall.pt(at(d), 4.14, 2.8), wall.pt(at(d), 7.75, .08), .03, ESCAPE, 3)
        if m.detail:
            m.box(*wall.xy(at(d), 1.7), 3.72, .34, .34, .16, IRON)
            m.box(*wall.xy(at(d), 1.7), 3.67, .2, .2, .05, lit("ffc07a"))
    for d in (15.7, 20.2):
        m.light(*wall.pt(at(d), 3.4, 1.7), 4.5, "ffb974")


def hudson_base(m, wall):
    for i, s in enumerate((1.3, 3.61, 5.92)):
        shopfront(m, wall, s, 2.2, i != 1)
    for s in (.17, 2.45, 4.77, D-.17):
        wall.box(s, 0, .34, .3, 4.05, IRON, .12)
        if m.detail:
            wall.box(s, 3.72, .46, .4, .28, IRON_LIGHT, .16)
    storefront_cornice(m, wall, 0, D)


def roof(m):
    # Low street parapets. The terrace stays open to its joined neighbor.
    m.cap(RING, DECK, "c6c1b5")
    cream = "d9d2c2"
    m.box(0, Y-.18, DECK, L, .36, TOP-DECK-.02, cream, bottom=False)
    m.box(-X+.18, -.18, DECK, .36, D-.36, TOP-DECK-.02, cream, bottom=False)
    m.box(X-.15, -.18, DECK, .3, D-.36, .75, "ae9983", top=cream, bottom=False)
    # One of the two rooflights falls on this half of the merged building.
    m.box(-X+3.7, Y-3.7, DECK, 2.5, 2.6, .22, metal("aeb4b2"), bottom=False)
    for i in (-1, 0, 1):
        m.box(-X+3.7, Y-3.7+i*.84, DECK+.22, 2.26, .7, .07, glass("6d9692"), bottom=False)
    m.box(-X+14.5, -Y+2.45, DECK, 3.4, 4.7, .07, "3f5a3a", bottom=False)
    # Low plant box and the sheet-metal stair enclosure in the back corner.
    m.box(X-4.2, Y-1.6, DECK, 1.6, 1.7, .95, "6b5649", bottom=False)
    m.box(X-1.75, Y-1.72, DECK, 2.8, 2.55, 2.55, standing_seam("858b8d"),
          top="a5aaaa", bottom=False)
    m.box(X-1.75, Y-4.5, DECK, 2.8, 2.9, 1.35, standing_seam("92989a"),
          top="c4c5c0", bottom=False)
    m.box(X-1.75, Y-4.5, DECK+1.35, 1.1, 1.9, .28, metal("5c666b"), bottom=False)
    if m.detail:
        for i in range(1, 15):         # wide terrace slab joints
            m.box(-X+.4+i*1.27, -.18, DECK+.005, .035, D-.38, .02, "aca799", bottom=False)
        for i in range(1, 6):
            m.box(-1.3, -Y+i*1.2, DECK+.005, L-3.6, .035, .02, "aca799", bottom=False)
        m.box(X-3.18, Y-1.72, DECK+.05, .07, 1, 2.1, "474d50", bottom=False)
        # Loose terrace furniture, generalized from the overhead view.
        for x, y in ((-X+7.6, Y-2.2), (-X+7.1, Y-5.8)):
            m.box(x, y, DECK+.68, 1.9, 1, .07, "6f675d")
            m.box(x, y, DECK, .55, .5, .68, "514c46", top=False, bottom=False)
            for sx in (-.5, .5):
                for sy in (-.88, .88):
                    m.box(x+sx, y+sy, DECK, .48, .45, .5, "857b6e", bottom=False)
        for i in range(4):             # small sconces inside the parapet
            m.box(-X+3+i*4, Y-.4, DECK+.52, .13, .07, .22, "3f4447")


def build(m):
    m.prism(RING, -.7, BASE, IRON, cap=False)
    m.prism(RING, BASE, DECK, BRICK, cap=False)
    south, east, north, west = m.walls(RING)
    at = lambda d: L-d

    # Parapet faces outside the applied cornices.
    for wall in (north, west):
        wall.panel(wall.length/2, DECK, wall.length, TOP-DECK-.02, BRICK, 0)

    hudson_base(m, west)
    north_base(m, north)

    for floor, (z, h) in enumerate(FLOORS):
        for bay, s in enumerate(HUDSON):
            opening(m, west, s, z, h, ("h", floor, bay))
        stations = MAIN+(SECOND if floor == 0 else ())
        for bay, d in enumerate(stations):
            opening(m, north, at(d), z, h, ("n", floor, bay), 1.05)
        # Blind shutters at the former elevator shaft.
        north.panel(at(21.85), z+.25, .8, h-.6, metal("65676a"), .06 if m.detail else .13)

    for wall, length in ((west, D), (north, L)):
        storey_band(m, wall, 0, length)
    for s in (.36, 2.53, 4.74, D-.36):
        pilaster(m, west, s)
    for d in (.36, 3.1, 6.0, 8.8):
        pilaster(m, north, at(d))
    entablature(m, west, 0, D)
    entablature(m, north, at(9.2), L)
    # Solid corner pieces join the projecting mouldings without a notch.
    for z, h, out, tint in ((BAND+.4, .16, .45, TERRA_LIGHT), (23.25, .4, .47, TERRA_LIGHT),
                            (23.65, TOP-23.65, .66, TERRA), (4.55, .3, .58, IRON_LIGHT)):
        m.box(-X-out/2, Y+out/2, z, out, out, h, tint)

    # Plainer corbelled brick cornice on the loading side.
    end = at(9.2)
    north.box(end/2, 22.55, end, .2, .2, BRICK, .08)
    north.box(end/2, 23.55, end, .52, .42, brick("b0967d"), .28)
    north.box(end/2, 23.97, end, .64, TOP-23.97, "9b8470", .29)
    n = 21 if m.detail else 11
    for i in range(n):
        s = (i+.5)*end/n
        north.box(s, 22.9, .3 if m.detail else .5, .42, .65, BRICK, .19)

    if m.detail:
        for floor, (z, h) in enumerate(FLOORS):
            # Channels stop at the pilastered corner on the upper two floors.
            spots = (.35, 3.15, 6.1, 8.75, 14.1, 17.05) if floor < 3 else (1.9, 14.1, 17.05)
            for d in spots:
                grooves(m, north, at(d), z+.05, h-.05)
    fire_escape(m, north)
    roof(m)
