"""801 Brickell, Miami. A white precast slab with a serrated avenue front.

Local -Y faces Brickell Avenue and -X faces SE 8th Street. The origin is on
the tower's axis. One 4.255 m module sets the bays, the notches and the
trellis. Extents and levels follow the 2024 federal lidar.
"""
from math import cos, sin, tau
from zlib import crc32

from art import clear_glass, glass, leaf, metal, warm

M = 4.255                    # planning module
FLOOR = 3.81
SILL = 14.5                  # sill of the first full office floor above the trellis
HEAD = 2.68                  # opening height above each sill
TRELLIS = 10.25
EAST = 24.0
FRONTS = [-24.1, -19.85, -15.6, -11.3, -7.05]        # avenue faces, middle outward
SIDES = [4.85, 9.1, 13.35, 17.62, 21.93]             # half widths of those tiers
ROOFS = [109.85, 106.0, 102.2, 98.42, 94.62]
PAVILION = (21.93, -11.5, 47.6, 22.5)
GARAGE = (-21.95, 24.0, 47.6, 59.75)

PLACE = dict(
    name="801 Brickell", at=[-80.1903238, 25.7657064], angle=-103.3,
    group="attraction", view=[3, 10, 45, 18.12, 60, 137], detail=70,
    # The trellis stands on this lot too, so the outline runs to its outer beams.
    replace=[[[-26.2, -32.9], [47.5, -32.9], [47.6, 59.75], [-21.95, 59.75],
              [-21.95, 24.0], [-30.4, 24.0], [-30.4, -28.6], [-26.2, -28.6]]],
    lot=dict(surface="plaza",
             ground=[[-27.2, -34.0], [48.6, -34.0], [48.6, 60.8], [-23.0, 60.8],
                     [-23.0, 25.0], [-31.6, 25.0], [-31.6, -29.6]]),
)

WHITE = "f5f2eb"
STONE = "ece8df"
SHADE = "d0ccc3"
SLOT = metal("6d7374")
GLASS = glass("3f5a5d")
GREEN = glass("5b8783")
LIT = warm("6c7a70")
LOBBY = warm("b2a88f")
DECK = "cfcdc7"
FOLD = "dedcd6"
STEEL = metal("a9aeae")
DARK = metal("3e4344")
VOID = metal("5b5e5d")
PLANT = leaf("54733d")


def occupied(face, bay, floor):
    """Same rooms at both detail levels. Under a fifth are lit."""
    def draw(b):
        return crc32(f"{face}/{b}/{floor}".encode()) % 100 < 19
    # No more than two lit rooms in a row.
    return draw(bay) and not (draw(bay-1) and draw(bay-2))


def bar(face, a, b, z, h, out, tint, back=None, top=False, bottom=False):
    """Front of a member, with only the returns a viewer can see."""
    p = face.pt
    m = face.model
    m.quad(p(a, z, out), p(b, z, out), p(b, z+h, out), p(a, z+h, out), tint)
    if back is not None:
        if top:
            m.quad(p(a, z+h, out), p(b, z+h, out), p(b, z+h, back), p(a, z+h, back), tint)
        if bottom:
            m.quad(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), tint)


def post(face, a, b, z, h, tint, back=-.62):
    """Full-height pier with both side returns."""
    p = face.pt
    m = face.model
    bar(face, a, b, z, h, 0, tint)
    m.quad(p(a, z, back), p(a, z, 0), p(a, z+h, 0), p(a, z+h, back), tint)
    m.quad(p(b, z, 0), p(b, z, back), p(b, z+h, back), p(b, z+h, 0), tint)


def grid(face, bays, first, last, top, key, start=0, base=None):
    """Deep-set glass behind piers, sills and a thin sunshade in each bay."""
    m = face.model
    z = SILL + first*FLOOR if base is None else base
    pitch = face.length/bays
    w = .62 if m.detail else .8
    # One dark sheet per face keeps the gaps between members closed.
    face.panel(face.length/2, z, face.length, top-z, GLASS, -.6)
    for i in range(bays+1):
        s = i*pitch
        a, b = max(0, s-w/2), min(face.length, s+w/2)
        if m.detail:
            post(face, a, b, z, top-z, WHITE)
        else:
            bar(face, a, b, z, top-z, 0, WHITE)
    for k in range(first, last+1):
        sill = SILL + k*FLOOR
        low = z if k == first else sill - (FLOOR-HEAD if m.detail else 1.5)
        if sill-low > .05:
            bar(face, 0, face.length, low, sill-low, -.05, STONE, -.6, m.detail, m.detail)
        if m.detail:
            bar(face, 0, face.length, sill+1.98, .2, -.16, WHITE, -.6, True, False)
        for i in range(bays):
            if occupied(key, i+start, k):
                face.panel((i+.5)*pitch, sill+.02, pitch-w, HEAD-.04, LIT, -.56)
            elif m.detail and (i*5+k*3+key) % 7 == 0:
                face.panel((i+.5)*pitch, sill+.02, pitch-w, 1.95, GREEN, -.56)
    head = SILL + last*FLOOR + HEAD
    bar(face, 0, face.length, head, top-head, -.02, WHITE, -.6, False, m.detail)


def blank(face, last, top, tip=False):
    """Solid avenue faces carry one long slot per floor. The nose adds a slit."""
    m = face.model
    s = face.length/2
    face.panel(s, TRELLIS, face.length, top-TRELLIS, STONE, 0)
    width = face.length-1.25
    for k in range(-1, last+1):
        z = SILL + k*FLOOR
        face.panel(s, z+2.04, width, .56, SLOT, .03)
        if tip:
            face.panel(s, z+.02, 1.15, 2.02, LIT if k % 6 == 1 else GLASS, .03)
        if m.detail:
            # The lip catches light below each slot, joints divide the panels.
            bar(face, s-width/2, s+width/2, z+1.9, .14, .12, WHITE, 0, True, True)
            face.panel(s, z-.62, face.length, .05, SHADE, .02)


def tower(m):
    for side in (-1, 1):
        for i in range(5):
            x1, y, top, last = SIDES[i], FRONTS[i], ROOFS[i], 24-i
            x0 = SIDES[i-1] if i else 0
            if i:
                a, b = (side*x0, y), (side*x1, y)
                blank(m.wall(*((a, b) if side > 0 else (b, a))), last, top)
            # The return beside each front looks along the avenue.
            end = FRONTS[i+1] if i < 4 else EAST
            a, b = (side*x1, y), (side*x1, end)
            face = m.wall(*((a, b) if side > 0 else (b, a)))
            key = 2+i*2+(side > 0)
            grid(face, 1 if i < 4 else 7, -1, last, top, key)
            if i < 4:
                # The top floor of an inner tier clears the next roof.
                a, b = (side*x1, end), (side*x1, EAST)
                riser = m.wall(*((a, b) if side > 0 else (b, a)))
                n = round(riser.length/M)
                grid(riser, n, last, last, top, key+17, 1, ROOFS[i+1])
            # Bay side. Each roof tier is one module wide.
            a, b = (side*x0, EAST), (side*x1, EAST)
            back = m.wall(*((b, a) if side > 0 else (a, b)))
            grid(back, 1, 3, last, top, 40+i*2+(side > 0), 0, 25.3)
            roof(m, side, x0, x1, y, top)
    blank(m.wall((-SIDES[0], FRONTS[0]), (SIDES[0], FRONTS[0])), 24, ROOFS[0], True)
    machinery(m)


def slab(m, x0, y0, x1, y1, z, tint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def roof(m, side, x0, x1, y, top):
    if side < 0:
        x0, x1 = -x1, -x0
    if x0 == 0 or x1 == 0:
        # Leave an open well for the cooling plant and a smaller one to the east.
        for a, b, c, d in ((x0, y, x1, -20.6), (x0, -4.6, x1, 16.4), (x0, 20.7, x1, EAST)):
            slab(m, a, b, c, d, top, DECK)
        for c, d in ((-20.6, -4.6), (16.4, 20.7)):
            if side < 0:
                slab(m, x0, c, -2.75, d, top, DECK)
            else:
                slab(m, 2.6, c, x1, d, top, DECK)
    else:
        slab(m, x0, y, x1, EAST, top, DECK)
    # Bright parapet lines trace the stepped roof.
    edge = x0 if side < 0 else x1-.42
    slab(m, edge, y, edge+.42, EAST, top+.04, WHITE)
    slab(m, x0, y, x1, y+.42, top+.04, WHITE)
    slab(m, x0, EAST-.42, x1, EAST, top+.04, WHITE)


def machinery(m):
    top = ROOFS[0]
    for y0, y1 in ((-20.6, -4.6), (16.4, 20.7)):
        well = [(-2.75, y0), (2.6, y0), (2.6, y1), (-2.75, y1)]
        slab(m, -2.75, y0, 2.6, y1, 102.25, DARK)
        for a, b in zip(well, well[1:]+well[:1]):
            m.quad((*b, 102.25), (*a, 102.25), (*a, top), (*b, top), SHADE)
    # Two cooling cells, each with a round fan stack.
    for y in (-16.95, -8.95):
        m.box(-.55, y, 102.25, 3.9, 6.6, 8.2, STEEL, bottom=False)
        m.column(-.55, y, 110.45, 1.65, .5, WHITE, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            for a in range(6):
                t = a*tau/6
                c, s = cos(t), sin(t)
                m.tri((-.55, y, 111.0), (-.55+1.5*c-.18*s, y+1.5*s+.18*c, 111.0),
                      (-.55+1.5*c+.18*s, y+1.5*s-.18*c, 111.0), STEEL)
            for x in (-2.3, 1.2):
                m.box(x, y, 110.45, .12, 6.2, .12, STEEL, bottom=False)
    m.box(-.1, 18.5, 102.25, 3.2, 3.1, 4.95, STEEL, bottom=False)
    # Louvres south of the wells.
    slab(m, 5.5, -19, 8.7, -6.2, ROOFS[1]+.05, STEEL)
    if m.detail:
        for i in range(8):
            m.box(5.7+i*.4, -12.6, ROOFS[1]+.05, .1, 12.4, .16, DARK, bottom=False)
        for side in (-1, 1):
            for i in range(1, 5):
                for j in range(4):
                    m.box(side*(SIDES[i]-1.15), -4+j*7, ROOFS[i], .55, .55, .35, STEEL, bottom=False)


def lobby(m):
    """Three-storey glazed base under the trellis, with a white pier per notch."""
    for side in (-1, 1):
        for i in range(5):
            x1, y = SIDES[i], FRONTS[i]
            x0 = SIDES[i-1] if i else 0
            if i:
                a, b = (side*x0, y), (side*x1, y)
                face = m.wall(*((a, b) if side > 0 else (b, a)))
                face.panel(face.length/2, -.4, face.length, TRELLIS+1.2, STONE, 0)
            end = FRONTS[i+1] if i < 4 else EAST
            a, b = (side*x1, y), (side*x1, end)
            face = m.wall(*((a, b) if side > 0 else (b, a)))
            bays = 1 if i < 4 else 7
            pitch = face.length/bays
            face.panel(face.length/2, -.4, face.length, TRELLIS+1.2, GREEN, -.5)
            for j in range(bays+1):
                s = j*pitch
                a, b = max(0, s-.45), min(face.length, s+.45)
                post(face, a, b, -.4, TRELLIS+1.2, WHITE, -.52)
            for j in range(bays):
                if (j+i) % 3 != 1:
                    face.panel((j+.5)*pitch, .25, pitch-1.1, 2.75, LOBBY, -.45)
            for z in ((3.1, 4.75, 6.4, 8.05, 9.7) if m.detail else (3.1, 6.4, 9.7)):
                bar(face, 0, face.length, z, .32, -.2, WHITE, -.5, m.detail, False)
    nose = m.wall((-SIDES[0], FRONTS[0]), (SIDES[0], FRONTS[0]))
    s, z = nose.length/2, 5.0
    nose.panel(s, -.4, nose.length, TRELLIS+1.2, STONE, 0)
    # Round lobby window with crossed bars.
    n = 32 if m.detail else 12

    def at(t, r, out):
        return nose.pt(s+r*cos(t), z+r*sin(t), out)
    for i in range(n):
        a, b = i*tau/n, (i+1)*tau/n
        m.tri(at(0, 0, .06), at(a, 3, .06), at(b, 3, .06), LOBBY)
        m.quad(at(a, 3, .16), at(a, 3.3, .16), at(b, 3.3, .16), at(b, 3, .16), WHITE)
    nose.panel(s, 2, .2, 6, WHITE, .12)
    nose.panel(s, 4.9, 6, .2, WHITE, .12)
    if m.detail:
        for t in (tau*.625, tau*.875):
            m.beam(at(t, .9, .14), at(t, 3, .14), .09, WHITE, 4)
        for side in (-1, 1):
            # Glass entrance canopies face the corner plazas.
            x = side*11.2
            slab(m, x-1.9, -22.4, x+1.9, -19.9, 3.45, clear_glass("a9d2cc"))
            for t in (-1.7, 0, 1.7):
                m.box(x+t, -21.1, 3.2, .1, 2.5, .18, STEEL)


def trellis(m):
    """Paired concrete beams on the building module, open to the sky."""
    z, h, gap, w = 9.42, .83, .47, .3

    def beam(x0, y0, x1, y1, drop=0):
        cross = y0 == y1
        for t in (-gap, gap):
            if not m.detail:
                # Top and long sides only. Beam ends vanish at this distance.
                p, q = ((x0, y0+t), (x1, y0+t)) if cross else ((x0+t, y0), (x0+t, y1))
                one, two = m.wall(p, q), m.wall(q, p)
                for f in (one, two):
                    f.panel(f.length/2, z+drop, f.length, h-drop, WHITE, w/2)
                m.quad(one.pt(0, z+h, w/2), one.pt(one.length, z+h, w/2),
                       one.pt(one.length, z+h, -w/2), one.pt(0, z+h, -w/2), WHITE)
            elif cross:
                m.box((x0+x1)/2, y0+t, z+drop, x1-x0, w, h-drop, WHITE)
            else:
                m.box(x0+t, (y0+y1)/2, z+drop, w, y1-y0, h-drop, WHITE)

    ys = [-32.25+j*M for j in range(14)]
    west, north, far = ys[0]-.62, -7*M-.62, 11*M+.62
    for j, y in enumerate(ys):
        a = -6*M-.62 if j == 0 else north
        block = [s for s, f in zip(SIDES, FRONTS) if f < y+.6]
        inner = max(block) if block else 0
        if not block:
            beam(a, y, far, y, .04)
            continue
        beam(a, y, -inner, y, .04)
        if y < PAVILION[1]:
            beam(inner, y, far, y, .04)
    for i in range(-7, 12):
        x = i*M
        start = ys[1]-.62 if i == -7 else west
        if i <= -6:
            end = EAST-.1
        elif i <= 5:
            end = next(f for s, f in zip(SIDES, FRONTS) if abs(x) < s+.1)
        else:
            end = PAVILION[1]
        beam(x, start, x, end)
    # Round columns every other module.
    spots = [(i*M, ys[0]) for i in range(-6, 12, 2)]
    spots += [(i*M, ys[2]) for i in (-6, -4, 4, 6, 8, 10)]
    spots += [(i*M, ys[4]) for i in (-6, 6, 8, 10)]
    spots += [(-6*M, ys[j]) for j in (6, 8, 10, 12)]
    for x, y in spots:
        m.column(x, y, -.5, .5, z+.5, WHITE, 12 if m.detail else 6, cap=False)


def pavilion(m):
    """Restaurant wing with a shallow folded roof and a zigzag service deck."""
    x0, y0, x1, y1 = PAVILION
    eave, ridge = 10.52, 11.05
    bays = 6
    front = m.wall((x0, y0), (x1, y0))
    south = m.wall((x1, y0), (x1, y1))
    for face, bays in ((front, 6), (south, 8)):
        pitch = face.length/bays
        face.panel(face.length/2, -.4, face.length, eave+.4, GREEN, -.35)
        for j in range(bays+1):
            s = j*pitch
            post(face, max(0, s-.4), min(face.length, s+.4), -.4, eave+.4, WHITE, -.37)
        for z in ((3.1, 4.75, 6.4, 8.05) if m.detail else (3.1, 6.4)):
            bar(face, 0, face.length, z, .3, -.12, WHITE, -.35, m.detail, False)
        bar(face, 0, face.length, 9.6, eave-9.6, .02, WHITE)
        for j in range(bays):
            if j % 3 != 1:
                face.panel((j+.5)*pitch, .25, pitch-1, 2.7, LOBBY, -.3)
    # Two slopes meet along a diagonal valley at the open corner.
    slab(m, x0, y0, x1, y1, 10.62, DECK)
    peak = (39.4, -4.2, ridge)
    a, b, c = (x0, y0, eave+.12), (x1, y0, eave+.12), (x1, y1, eave+.12)
    d, e = (x0, -4.2, ridge), (39.4, y1, ridge)
    m.quad(a, b, peak, d, "e6e4de")
    m.quad(b, c, e, peak, "d6d4ce")
    steps = [(26.4, -4.2), (26.4, -.2), (30.2, -.2), (30.2, 3.8), (33.4, 3.8),
             (33.4, 7.6), (36.4, 7.6), (36.4, 13.2), (39.4, 13.2)]
    wall = [(x0, -4.2)] + steps + [(39.4, y1)]
    for p, q in zip(wall, wall[1:]):
        m.quad((*q, 10.6), (*p, 10.6), (*p, ridge), (*q, ridge), WHITE)
    for p, q in zip(steps[1::2], steps[2::2]):
        slab(m, p[0], -4.2, q[0], p[1], ridge-.02, FOLD)
    slab(m, 36.4, -4.2, 39.4, 13.2, ridge-.02, FOLD)
    slab(m, 39.4-.01, 13.2, 39.4, y1, ridge-.02, WHITE)
    m.box(24.6, 10.4, 10.6, 2.7, 5, 2.8, STEEL, bottom=False)
    m.box(28.6, 15.7, 10.6, 4.4, 3.1, 2.75, STEEL, bottom=False)
    m.box(27.8, 19.3, 10.6, 5.6, 1.7, 2.0, STEEL, bottom=False)
    if m.detail:
        for x, y in ((24.6, 9.3), (24.6, 11.5), (28.6, 15.7)):
            m.column(x, y, 13.35, .75, .22, DARK, 10)


def garage(m):
    """Seven parking levels and an open top deck under slender sunshades."""
    x0, y0, x1, y1 = GARAGE
    top, deck, step = 26.1, 21.4, 2.87
    faces = [(m.wall((x0, y1), (x0, y0)), 8), (m.wall((x1, y1), (x0, y1)), 16),
             (m.wall((x1, 22.6), (x1, y1)), 8)]
    for q, (face, bays) in enumerate(faces):
        pitch = face.length/bays
        face.panel(face.length/2, -.8, face.length, top+.8, VOID, -.45)
        for j in range(bays+1):
            s = j*pitch
            a, b = max(0, s-.42), min(face.length, s+.42)
            if m.detail:
                post(face, a, b, -.8, top+.8, STONE, -.47)
            else:
                bar(face, a, b, -.8, top+.8, 0, STONE)
        for k in range(7):
            z = 4.55+k*step
            bar(face, 0, face.length, z-1.15, 1.15, -.03, WHITE, -.45, m.detail, m.detail)
            for j in range(bays):
                if k < 6 and (j*7+k*11+q*5+j*k) % 13 == 0:
                    face.panel((j+.5)*pitch, z+.05, pitch-1, 1.5, LIT, -.4)
        bar(face, 0, face.length, 25.0, top-25.0, 0, WHITE, -.45, False, m.detail)
    # The wall above the pavilion and the slim inner parapet beside the tower.
    inner = m.wall((SIDES[4], 22.55), (x1, 22.55))
    inner.panel(inner.length/2, 10.5, inner.length, 15.45, STONE, 0)
    slab(m, x0, y0, x1, y1, deck, SHADE)
    slab(m, SIDES[4], 22.55, x1, y0, 25.9, WHITE)
    slab(m, x0+.4, y0, -12.9, 32, 25.9, DECK)
    slab(m, 23, y0, x1-.4, 28.8, 25.9, DECK)
    ribs = 33
    pitch = (x1-x0)/ribs
    for i in range(1, ribs):
        x = x0+i*pitch
        start = 32 if x < -12.9 else 28.8 if x > 23 else y0
        if m.detail:
            m.box(x, (start+y1)/2, 25.35, .62, y1-start-.6, .3, WHITE, bottom=False)
        else:
            slab(m, x-.31, start, x+.31, y1-.3, 25.65, WHITE)
    for y in (32.5, 41.45, 50.35):
        m.box((x0+x1)/2, y, 25.3, x1-x0-.6, .9, .6, WHITE, bottom=False)
    for a, b, c, d in ((x0, y0, x0+.6, y1), (x1-.6, 22.6, x1, y1), (x0, y1-.7, x1, y1),
                       (SIDES[4]*-1, y0, SIDES[4], y0+.5)):
        slab(m, a, b, c, d, top, WHITE)
    # Inner parapet returns stop daylight showing through the top storey.
    for face in ((m.wall((x0+.6, y0), (x0+.6, y1))), m.wall((x0, y1-.7), (x1, y1-.7)),
                 m.wall((x1-.6, y1), (x1-.6, y0))):
        face.panel(face.length/2, deck, face.length, top-deck, SHADE, 0)


def plaza(m):
    beds = ((17.1, -28.1, 3.2, 6.2), (30, -30.0, 16.5, 1.7), (33, -13.4, 21, 1.7),
            (0, -28.0, 15.5, 2.4), (-23.4, -28.0, 5.6, 5.8), (-28.2, 6, 1.4, 17))
    for x, y, w, d in beds:
        m.box(x, y, 0, w, d, .5, STONE, top=PLANT, bottom=False)
    for x, y, h in ((17.1, -28.1, 7.6), (25.6, -21.5, 7.2), (36.1, -21.5, 7.8),
                    (-14.8, -25.8, 7.1), (42.6, -17.6, 6.7)):
        m.tree(x, y, .1, h, "oak")
    if m.detail:
        for x, y in ((23, -25.8), (28, -17.5), (32, -24.2), (39, -25.2), (40, -17.2)):
            m.column(x, y, .72, .55, .06, WHITE, 10)
            m.column(x, y, 0, .07, .72, DARK, 5, cap=False)
            for t in range(3):
                m.box(x+.95*cos(t*tau/3), y+.95*sin(t*tau/3), 0, .42, .42, .46, PLANT, bottom=False)
    for x, y in ((-10.6, -27.8), (10.6, -27.8), (30, -20), (-26.5, -2)):
        m.light(x, y, 4, 8.5, "ffd09a")


def build(m):
    tower(m)
    lobby(m)
    trellis(m)
    pavilion(m)
    garage(m)
    plaza(m)
