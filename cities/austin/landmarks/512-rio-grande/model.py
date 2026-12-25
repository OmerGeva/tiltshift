"""512 Rio Grande Street · Austin, Texas."""
from art import ashlar, glass, metal, rectangle, standing_seam, warm

PLACE = {'name': '512 Rio Grande',
 'at': [-97.7498984, 30.2696485],
 'angle': -18.36,
 'group': 'building',
 'view': [1.5, 0, 2.9, 20.15, 52, -47],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 0, 8.2]}

# Local X runs from the rear to Rio Grande. Zero height is the front sidewalk.
REAR, FRONT, SIDE = -12.4, 12.4, 7.5
RIM = 6.55
FOOT = -2.0
# Alternate rooms stay dark. The same bays are occupied at both levels.
SHOP = [(1.75, False), (4.45, True), (10.55, False), (13.25, True)]


def roof(m, membrane, coping, inner):
    """White membrane. It falls from a low east-west crown to each side wall."""
    t = .24
    w, e, s = REAR+t, FRONT-t, SIDE-t
    high, crown, low = 6.12, 6.07, 5.64
    m.quad((w, -s, high), (e, -s, low), (e, 0, crown), (w, 0, high), membrane)
    m.quad((w, 0, high), (e, 0, crown), (e, s, low), (w, s, high), membrane)
    outer = rectangle(0, 0, FRONT-REAR, 2*SIDE)
    well = [(w, -s), (e, -s), (e, s), (w, s)]
    m.cap(outer, RIM, coping, holes=[well])
    # Inside faces of the parapet, wound toward the roof.
    for a, b in zip(well[1:]+well[:1], well):
        m.quad((*a, low-.02), (*b, low-.02), (*b, RIM), (*a, RIM), inner)


def canopy(m, top, edge, soffit):
    """Shallow metal shed over the whole Rio Grande frontage."""
    a, b, y = FRONT, 14.35, SIDE
    hi, lo, deep = 4.95, 4.70, .34
    m.quad((a, -y, hi), (b, -y, lo), (b, y, lo), (a, y, hi), top)
    m.quad((b, -y, lo-deep), (b, y, lo-deep), (b, y, lo), (b, -y, lo), edge)
    m.quad((a, y, lo-deep), (b, y, lo-deep), (b, -y, lo-deep), (a, -y, lo-deep), soffit)
    m.quad((a, -y, lo-deep), (b, -y, lo-deep), (b, -y, lo), (a, -y, hi), edge)
    m.quad((b, y, lo-deep), (a, y, lo-deep), (a, y, hi), (b, y, lo), edge)


def shopfront(m, f, frame, pane, room):
    """Two glazed groups flank a wider entry. The bay plan is an estimate."""
    for s, occupied in SHOP:
        f.panel(s, .62, 2.42, 3.02, room if occupied else pane, .06)
        if m.detail:
            f.box(s, .50, 2.66, .20, .12, frame, .10)
            f.box(s, 3.64, 2.66, .16, .12, frame, .08)
            f.box(s, 2.86, 2.42, .10, .08, frame, .09)
            for u in (-1.27, 0, 1.27):
                f.box(s+u, .62, .10 if u else .07, .12, 3.02, frame, .09)
    f.panel(7.5, .06, 2.30, 3.58, pane, .06)
    if m.detail:
        for u in (-1.21, 1.21):
            f.box(7.5+u, .04, .12, .18, 3.72, frame, .10)
        f.box(7.5, 3.64, 2.54, .18, .12, frame, .10)
        f.box(7.5, 2.42, 2.30, .12, .10, frame, .09)
        f.box(7.5, .06, .11, .12, 2.36, frame, .09)
        for u in (-.19, .19):
            f.box(7.5+u, .98, .05, .07, .62, metal("c4c9c8"), .17)


def build(m):
    wall = ashlar("cfc6b4")
    trim = "e4dfd2"
    dark = metal("3f474b")
    pane = glass("40545e")
    room = warm("5b4c3a")
    steel = metal("8d979b")
    plan = rectangle(0, 0, FRONT-REAR, 2*SIDE)
    m.prism(plan, FOOT, RIM, wall, cap=False)
    roof(m, "d9d7cf", trim, "cbc7bc")
    canopy(m, standing_seam("949fa3"), metal("747f84"), "c9c6bc")
    south, front, north, rear = m.walls(plan)
    shopfront(m, front, dark, pane, room)

    # Small service openings along the lane, side court and rear.
    for f, places, occupied in ((south, (4.0, 9.2, 19.6), 1),
                                (north, (5.2, 12.4, 19.6), 2),
                                (rear, (3.7, 11.3), None)):
        for i, s in enumerate(places):
            f.panel(s, 2.35, 1.70, 1.15, room if i == occupied else pane, .05)
            if m.detail:
                f.box(s, 2.21, 1.94, .22, .13, trim, .08)
                f.box(s, 2.35, .07, .09, 1.15, dark, .08)
                f.box(s, 3.50, 1.94, .12, .10, trim, .05)
    south.panel(16.8, -.42, 1.15, 2.42, steel, .05)
    rear.panel(7.5, .35, 1.25, 2.45, steel, .05)

    # The plumbing vent and electrical mast interrupt an otherwise clear roof.
    m.column(-.9, 2.35, 5.95, .19, 1.10, steel, 8)
    m.column(-.9, 2.35, 7.05, .32, .20, metal("6d777a"), 8)
    m.box(2.25, -7.62, .9, .13, .13, 6.12, steel)

    if m.detail:
        m.box(-.55, 1.72, 5.98, .46, .38, .34, "b8bdbb")
        south.box(16.8, -.55, 1.55, .85, .13, "aaa89f", .42)
        rear.box(7.5, .20, 1.60, .85, .15, "aaa89f", .42)
        south.box(17.2, .55, .06, .08, .16, dark, .10)
        rear.box(7.92, 1.30, .06, .08, .16, dark, .10)
        # Meter cabinet at the foot of the mast.
        south.box(13.35, .70, .72, .24, 1.02, steel, .13)
        # Scuppers on the lower side eaves and their downpipes.
        for f, s in ((south, 22.6), (north, 2.2)):
            f.box(s, 5.42, .34, .24, .28, steel, .12)
            f.box(s, -.5, .11, .11, 5.92, steel, .08)
        for s in (3.1, 7.5, 11.9):
            front.box(s, 4.27, .34, .34, .08, dark, 1.05)
    for s in (3.1, 7.5, 11.9):
        x, y = front.xy(s, 1.05)
        m.light(x, y, 4.2, 3.6, "ffc98d")
    x, y = south.xy(16.8, .6)
    m.light(x, y, 2.7, 2.4, "ffd3a0")
