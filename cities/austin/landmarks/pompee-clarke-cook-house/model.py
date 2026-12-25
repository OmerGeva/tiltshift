"""Pompee-Clarke-Cook House · 506 West 22nd Street, Austin, Texas."""
from art import brick, glass, leaf, shingle, warm
from details import hip, sash, shrub

PLACE = {'name': 'Pompee-Clarke-Cook House',
 'at': [-97.7437184, 30.285326],
 'angle': -6,
 'group': 'attraction',
 'view': [0, -0.6, 4.2, 20.15, 52, 40],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 0, 10.9],
 'clear': [[0.3, -1.6, 15.6, 18.6]]}

SIDING = "f1eee2"
BOARD = "dcd9cc"
SAGE = "8ea497"
CREAM = "faf6e9"
FRAME = "8d4e43"
BLUE = "6b85a5"
STEP = "6d7c8c"
MASONRY = brick("a97c69")
SHINGLES = shingle("856759")
MEMBRANE = "dcd9d1"
DARK = glass("3d4f58")
LAMP = warm("51605f")


def slab(m, u0, u1, v0, v1, z0, z1, paint, top=None, bottom=True):
    m.box((u0+u1)/2, (v0+v1)/2, z0, u1-u0, v1-v0, z1-z0, paint, top=top, bottom=bottom)


def opening(w, s, z, width, h, occupied=False, hood=False):
    """Two-over-two sash. Painted casing, red frame and an optional hood."""
    pane = LAMP if occupied else DARK
    if w.model.detail:
        w.box(s, z-.1, width+.34, .09, h+.24, SAGE)
    sash(w, s, z, width, h, pane, FRAME, .09, arched=False)
    if hood:
        w.box(s, z+h+.14, width+.56, .3, .2, SAGE, .06)
        if w.model.detail:
            w.box(s, z+h+.34, width*.62, .22, .16, SAGE, .05)
            for t in (-1, 1):
                w.box(s+t*(width/2+.17), z+h-.16, .14, .24, .3, SAGE, .05)


def boards(w, z0, z1, s0=0, s1=None):
    """Sparse shadow lines stand in for the narrow clapboards."""
    if w.model.detail:
        s1 = w.length if s1 is None else s1
        for i in range(1, int((z1-z0)/.42)):
            w.panel((s0+s1)/2, z0+i*.42, s1-s0, .045, BOARD, .014)


def brackets(w, z, step=.62):
    """Evenly spaced blocks below the projecting Italianate eave."""
    w.box(w.length/2, z-.28, w.length, .07, .28, SAGE, .02)
    if w.model.detail:
        n = round(w.length/step)
        for i in range(n):
            w.box((i+.5)*w.length/n, z-.24, .13, .3, .24, CREAM, .18)


def build(m):
    # Masonry base, with the porch deck as its own front section.
    slab(m, -5.9, -.4, -7.8, 7.9, -1, 1, MASONRY, top=False)
    slab(m, -.4, 5.6, -7.8, -2.7, -1, .92, MASONRY, top=False)
    slab(m, -.4, 6.5, -2.7, 3.15, -1, 1, MASONRY, top=False)
    slab(m, -.4, 5.35, 3.15, 7.75, -1, 1, MASONRY, top=False)

    # Long west wing, taller cross wing, and flat-roofed infill at each corner.
    slab(m, -5.85, -.45, -7.75, 7.85, 1, 7.9, SIDING, top=False, bottom=False)
    slab(m, -.45, 6.45, -2.7, 3.1, 1, 7.95, SIDING, top=False, bottom=False)
    slab(m, -.45, 5.3, 3.1, 7.7, 1, 7.35, SIDING, top=False, bottom=False)
    slab(m, -.45, 5.55, -7.75, -2.7, 4.72, 7.9, SIDING, top=False)
    slab(m, -.45, 5.55, -5.35, -2.7, .98, 4.72, SIDING, top=False, bottom=False)

    slab(m, -6.3, 0, -8.2, 8.3, 7.84, 8.08, CREAM, top=False)
    slab(m, 0, 6.1, -8.2, -3.2, 7.86, 8.14, CREAM, top=MEMBRANE)
    slab(m, 0, 6.95, -3.2, 3.6, 7.92, 8.2, CREAM, top=False)
    slab(m, 0, 5.8, 3.6, 8.2, 7.3, 7.56, CREAM, top=MEMBRANE)
    hip(m, -3.15, .05, 8.08, 6.3, 16.5, 1.62, SHINGLES)
    hip(m, .925, .2, 8.2, 12.05, 6.8, 1.92, SHINGLES)
    # Two small roof projections beside the high ridge.
    for u in (-.9, 1.3):
        m.box(u, -.1, 9.7, .4, .4, .56, MEMBRANE, bottom=False)
        m.box(u, -.1, 10.26, .52, .52, .1, "aaa9a3")

    south = m.wall((-5.85, -7.75), (-.45, -7.75))
    west = m.wall((-5.85, 7.85), (-5.85, -7.75))
    upper = m.wall((-.45, -7.75), (5.55, -7.75))
    recess = m.wall((-.45, -5.35), (5.55, -5.35))
    inner = m.wall((-.45, -5.35), (-.45, -7.75))
    side = m.wall((5.55, -7.75), (5.55, -2.7))
    east = m.wall((6.45, -2.7), (6.45, 3.1))
    rear_e = m.wall((5.3, 3.1), (5.3, 7.7))
    rear = m.wall((5.3, 7.7), (-.45, 7.7))
    north = m.wall((-.45, 7.85), (-5.85, 7.85))

    for w, lo, hi in [(south, 1, 7.5), (west, 1, 7.5), (upper, 5.15, 7.5),
                      (side, 4.9, 7.5), (east, 1, 7.6), (north, 1, 7.5),
                      (rear, 1, 7.2), (rear_e, 1, 7.2)]:
        boards(w, lo, hi)
    for w in (south, west, upper, side, north):
        brackets(w, 7.84)
    for s in (.14, south.length-.14):
        south.box(s, 1, .28, .09, 6.56, SAGE, .025)

    # West 22nd Street frontage.
    for s in (1.55, 3.85):
        opening(south, s, 1.6, .98, 2.2, s < 2, hood=True)
        opening(south, s, 5.25, .98, 1.95, s > 2)
    for s, on in ((1.35, False), (4.45, True)):
        opening(upper, s, 5.4, .9, 1.7, on)
    for s in (.2, 2.95, 5.8):
        upper.box(s, 5.12, .4, .12, 2.44, SAGE, .04)

    # Deep entrance porch with three broad square piers.
    slab(m, -.45, 5.75, -8.05, -5.35, .92, 1.06, STEP)
    slab(m, -.75, 6.05, -8.75, -7.7, 4.62, 4.94, CREAM, top=MEMBRANE)
    slab(m, -.45, 5.75, -8.4, -8, 4.24, 4.62, CREAM, top=False)
    for u in (-.22, 2.6, 5.52):
        m.box(u, -7.98, 1.06, .42, .42, 3.24, SAGE, top=False, bottom=False)
        if m.detail:
            m.box(u, -7.98, 1.06, .54, .54, .22, CREAM)
            m.box(u, -7.98, 4.04, .54, .54, .2, CREAM)
    recess.box(1.4, 1.06, 1.35, .1, 2.8, SAGE)
    recess.panel(1.4, 1.1, .96, 2.2, "704b3e", .08)
    recess.panel(1.4, 3.36, .96, .36, LAMP, .08)
    for s in (3.2, 4.85):
        opening(recess, s, 1.5, .86, 2.2, s < 4)
    opening(inner, 1.2, 1.5, .8, 2.2)

    # Low-detail rails stay as a slim handrail and end posts.
    def railing(a, b, za=1.06, zb=1.06):
        n = max(2, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/.17)) if m.detail else 1
        for h in ((.12, .92) if m.detail else (.92,)):
            m.beam((*a, za+h), (*b, zb+h), .045, BLUE, 4)
        for i in range(n+1):
            t = i/n
            u, v = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            z = za+(zb-za)*t
            m.beam((u, v, z), (u, v, z+.92), .024 if 0 < i < n else .055, BLUE, 4)
    railing((2.85, -7.98), (5.3, -7.98))
    railing((5.6, -7.75), (5.6, -5.4))
    for i in range(6):
        slab(m, -.05, 2.3, -8.05-(i+1)*.32, -8.05-i*.32, -.5, .9-i*.155, STEP)
    for u in (-.1, 2.35):
        railing((u, -8.1), (u, -9.95), 1, .1)

    # Nueces Street side: four uneven upper bays above three tall windows.
    for s, on in ((1.3, False), (4.9, True), (11.3, False)):
        opening(west, s, 1.6, .98, 2.2, on)
    opening(west, 1.1, 5.25, .98, 1.95, True)
    opening(west, 4.8, 5.95, .8, 1.15)
    for s in (7.45, 8.45):
        opening(west, s, 5.25, .84, 1.95, s < 8)
    opening(west, 11.3, 5.95, .8, 1.15)

    # The courtyard faces use restrained, estimated openings.
    for s, on in ((1.55, False), (4.25, True)):
        opening(east, s, 1.6, .95, 2.1)
        opening(east, s, 5.25, .95, 1.8, on)
    opening(side, 2.45, 5.3, .9, 1.8)
    opening(rear_e, 2.3, 5.05, .9, 1.65)
    for s, on in ((1.5, True), (4.1, False)):
        opening(rear, s, 1.6, .9, 1.9)
        opening(rear, s, 5.05, .9, 1.65, on)
    opening(north, 3.7, 5.25, .9, 1.8)
    north.box(1.5, 1.04, 1.2, .1, 2.4, SAGE)
    north.panel(1.5, 1.08, .92, 2.15, "704b3e", .08)
    slab(m, -3, -.9, 7.9, 9.1, -.5, 1, MASONRY, top=STEP)
    for i in range(4):
        slab(m, -.9+i*.3, -.6+i*.3, 7.95, 9.05, -.5, .8-i*.2, STEP)

    m.light(1.3, -6.7, 3.95, 4.2, "ffcd8f", True)
    m.light(-2.1, 8.6, 3.5, 2.8, "ffcd8f", True)
    with m.drape():
        m.cap([(-7.7, -11.3), (8.9, -11.1), (8.6, 7.4), (6.1, 9.9),
               (-5, 9.7), (-5, 8.7), (-7.9, 8.6), (-8.1, 7.4)], .1, "8fad68")
        m.cap([(.15, -11.35), (1.65, -11.35), (1.65, -9.9), (.15, -9.9)], .16, "d3cbbd")
        m.tree(7.5, 7, .1, 8.4, "oak")
        if m.detail:
            for u in (-5.2, -4.1, -3, -1.9, -.9, 3.2, 4.2, 5.2):
                shrub(m, u, -8.65 if u < 0 else -8.95, .12, .42, leaf("6c8c50"), 7)
