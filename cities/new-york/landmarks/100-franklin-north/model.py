"""The taller north wedge of 100 Franklin Street, also 1 Avenue of the Americas.

Local axes follow east and north. Wall distances run north from the
courtyard corner along Sixth Avenue.
"""
from math import hypot
from art import brick, clear_glass, glass, metal, window

PLACE = dict(name="100 Franklin Street North", at=[-74.0054091, 40.7188328],
             angle=0, group="building", view=[0, 1, 13, 19.05, 60, 247],
             detail=60, anchor=[0, 0, 31], replace=[[0, 0, 5, 7]])

# Surveyed corners: courtyard east, avenue bend, White Street tip, rear.
# The last metre of the needle is squared off, clear of the neighbor's mesh.
SOUTH, BEND, TIP, REAR = (3.82, -13.95), (5.55, 12.87), (5.43, 17.85), (-9.62, -5.82)
END = (4.6, 17.85)
PLAN = [SOUTH, BEND, TIP, END, REAR]
BASE, FLOOR, PARAPET, EAVE, ROOF = 5.0, 3.33, 25.75, 28.15, 28.95
REVEAL = .42

BRICK = brick("ab6049")
LINTEL = brick("b87762")
LEDGE = brick("8b4a3a")
DARK = metal("34343a")
SOFFIT = metal("4a4643")
PANEL = "cdc9c3"
SHADE = "54302a"

# Opening center and width on each floor, from the second to the seventh.
COLUMNS = [
    [(1.7, 1.5), (3.75, .8), (5.95, 1.1), (8.75, 1.35), (14.2, 1.7),
     (21.15, 2.9), (23.6, .85)],
    [(1.45, .8), (3.55, .8), (5.95, 1.25), (8.75, 1.35), (14.2, 1.7),
     (21.15, 2.9), (23.6, .85), (25.85, .9)],
    [(1.45, .8), (3.55, 1.2), (5.95, 1.25), (8.75, 1.35), (14.4, 2.1),
     (21.15, 2.9), (23.6, .85), (25.85, .9)],
    [(1.45, .8), (3.55, 1.2), (5.95, 1.1), (8.75, 1.35), (13.8, .85),
     (15.3, .6), (21.15, 2.9), (23.6, .85), (25.85, .9)],
    [(1.7, 1.5), (3.95, .8), (5.95, 1.3), (8.75, 1.35), (13.8, .85),
     (15.6, 1.4), (21.15, 2.9), (23.6, .85), (25.85, .9)],
    [(1.7, 1.5), (3.95, .8), (5.95, 1.3), (9.3, 2.4), (13.8, .85),
     (15.35, .85), (20.6, .85)],
]
SHOPS = [(2.25, 1.7), (6.55, 3.7), (13.9, 4.1), (21.3, 4.1)]


def pane(floor, bay):
    if (floor*7 + bay*5 + floor*bay*3) % 11 < 3:
        return window("a39880")
    return glass(("41545f", "4b606b", "384a55")[(floor+bay) % 3])


def opening(m, w, s, width, z, h, tint, mullion=True):
    """A deep window. The distant version keeps the same pane on the face."""
    if not m.detail:
        w.panel(s, z, width, h, tint, .05)
        return
    a, b, back = s-width/2, s+width/2, -REVEAL+.04
    w.panel(s, z, width, h, tint, back)
    for x, y in ((a, a), (b, b)):
        near, far = (0, back) if x == a else (back, 0)
        m.quad(w.pt(x, z, near), w.pt(y, z, far), w.pt(y, z+h, far),
               w.pt(x, z+h, near), LEDGE)
    m.quad(w.pt(a, z, 0), w.pt(b, z, 0), w.pt(b, z, back), w.pt(a, z, back), LINTEL)
    m.quad(w.pt(a, z+h, back), w.pt(b, z+h, back), w.pt(b, z+h, 0),
           w.pt(a, z+h, 0), LEDGE)
    if mullion and width > 1:
        w.panel(s+width*.12, z, .11, h, DARK, back+.04)


def course(m, w, z, h, openings):
    """Brick piers between openings of one height."""
    left = 0
    for s, width in openings:
        right = s-width/2
        w.panel((left+right)/2, z, right-left, h, BRICK, 0)
        left = s+width/2
    w.panel((left+w.length)/2, z, w.length-left, h, BRICK, 0)


def voussoirs(m, w, s, width, z, h):
    """Flared soldier brick between stacked windows."""
    a, b = s-width/2-.12, s+width/2+.12
    m.quad(w.pt(a, z, .035), w.pt(b, z, .035), w.pt(b+.24, z+h, .035),
           w.pt(a-.24, z+h, .035), LINTEL)


def perforation(w, start, end, low, high, seed):
    """Headers left out of the screen, at an exaggerated size."""
    row = 0
    z = low
    while z < high:
        for k in range(int((end-start)/.46)):
            if (row*row*5 + k*7 + row*k*3 + seed) % 11 < 5:
                w.panel(start+.23+k*.46+(row % 2)*.16, z, .24, .15, SHADE, .035)
        z += .37
        row += 1


def avenue(m):
    w = m.wall(SOUTH, BEND)
    tip = m.wall(BEND, TIP)
    if m.detail:
        w.panel(w.length/2, -1, w.length, 1.25, BRICK, 0)
        course(m, w, .25, 3.75, SHOPS)
        w.panel(w.length/2, 4, w.length, BASE+.65-4, BRICK, 0)
    for i, (s, width) in enumerate(SHOPS):
        opening(m, w, s, width, .25, 3.75,
                window("8d8a78") if i == 2 else glass("3d5553"), i > 0)
    for j, openings in enumerate(COLUMNS):
        z = BASE+.65+j*FLOOR
        h = 2.18
        if m.detail:
            course(m, w, z, h, openings)
            top = PARAPET if j == 5 else z+FLOOR
            w.panel(w.length/2, z+h, w.length, top-z-h, BRICK, 0)
        for k, (s, width) in enumerate(openings):
            opening(m, w, s, width, z, h, pane(j, k))
        if m.detail:
            # Closely paired windows share a single broad band.
            groups = []
            for s, width in openings:
                a, b = s-width/2, s+width/2
                if groups and a-groups[-1][1] < .85:
                    groups[-1][1] = b
                else:
                    groups.append([a, b])
            for a, b in groups:
                voussoirs(m, w, (a+b)/2, b-a, z+h+.03, FLOOR-h-.06)
    if m.detail:
        tip.panel(tip.length/2, -1, tip.length, PARAPET+1, BRICK, 0)
        # Screens beside selected windows and the denser one at the tip.
        for j, s in ((0, 25.3), (1, 9.65), (2, 6.75), (3, 9.65), (4, 9.65)):
            z = BASE+.72+j*FLOOR
            perforation(w, s, s+.95, z, z+2, j)
        perforation(w, 22.6, 23.6, 22.4, 24.4, 3)
        perforation(tip, 1.9, 4.85, 5.8, 25, 2)
        # Blind window at the top of the northernmost bay.
        w.panel(25.85, 22.3, .95, 2.18, LEDGE, .035)
        w.panel(25.92, 22.3, .81, 2.1, BRICK, .06)
    # Broad arch near the White Street point.
    tip.arch(2.45, .2, 4.1, 3.9, glass("354b4a"), .05, 12 if m.detail else 6)
    if m.detail:
        for s in (1.55, 3.35):
            tip.panel(s, .2, .09, 3.2, DARK, .08)
    # Corbelled shelf over the ground floor.
    for face in (w, tip):
        a, b, d = 0, face.length, .42
        m.quad(face.pt(a, 4.35, .03), face.pt(b, 4.35, .03),
               face.pt(b, 4.95, d), face.pt(a, 4.95, d), LEDGE)
        m.quad(face.pt(a, 4.95, d), face.pt(b, 4.95, d),
               face.pt(b, 5.2, d), face.pt(a, 5.2, d), LEDGE)
        m.quad(face.pt(a, 5.2, d), face.pt(b, 5.2, d),
               face.pt(b, 5.2, 0), face.pt(a, 5.2, 0), BRICK)


def courtyard(m):
    w = m.wall(REAR, SOUTH)
    # Pale rear cladding, returning to brick at the avenue corner.
    w.panel((w.length-2.6)/2, 0, w.length-2.6, PARAPET, PANEL, .04)
    if m.detail:
        for j in range(1, 8):
            w.panel((w.length-2.6)/2, 1.7+j*FLOOR, w.length-2.6, .05, "aaa7a2", .075)
        for j in range(1, 5):
            w.panel(j*2.65, 0, .05, PARAPET, "aaa7a2", .075)
    # Brick ties reach the separate south building across the narrow court.
    # Each stops just short of its surveyed north wall.
    end = (3.24, -17.85)
    link = m.wall(end, SOUTH)
    for j in range(5):
        z = 4.4 if j == 0 else BASE+j*FLOOR-.45
        link.box(link.length/2, z, link.length, .55, .95, BRICK, -.3)


def penthouse(m):
    ring = [(3.42, -13.4), (5.02, 12.2), (2.2, 13.4), (-8.98, -5.5)]
    m.prism(ring, PARAPET-.5, EAVE, glass("506873"), cap=False)
    w = m.wall(ring[0], ring[1])
    edges = (.1, 2.35, 3.2, 4.95, 5.75, 11.35, 12.35, 18.3, 19.3, w.length-.1)
    for i in range(0, len(edges)-1, 2):
        a, b = edges[i:i+2]
        if i:
            m.box(*w.xy((edges[i-1]+a)/2, 0), PARAPET-.4, .5, a-edges[i-1],
                  EAVE-PARAPET+.4, BRICK)
        n = max(1, round((b-a)/2))
        for k in range(n):
            s, width = a+(k+.5)*(b-a)/n, (b-a)/n
            if (i*3+k*5) % 7 == 1:
                w.panel(s, PARAPET+.12, width-.14, EAVE-PARAPET-.16,
                        window("a99d86"), .05)
            if m.detail and k:
                w.panel(a+k*width, PARAPET, .11, EAVE-PARAPET, DARK, .08)
    rear = m.wall(ring[3], ring[0])
    rear.panel((rear.length-2.3)/2, PARAPET-.5, rear.length-2.3,
               EAVE-PARAPET+.5, PANEL, .05)
    # Tapered metal eave, wide on the avenue and court, flush to the neighbor.
    top = [(4.25, -15.05), (6.25, 11.6), (5.35, 14.15), (2.3, 13.75), (-9.35, -5.55), (-9.7, -6.55)]
    low = [(3.5, -13.55), (5.15, 11.6), (4.6, 12.7), (2.25, 13.5), (-9.2, -5.55), (-9.2, -5.8)]
    m.cap(low[::-1], EAVE, SOFFIT)
    m.prism(low, EAVE, ROOF-.22, SOFFIT, cap=False, roof=top)
    m.prism(top, ROOF-.22, ROOF, DARK, cap="b9b4aa")


def terrace(m):
    deck = [(3.35, -13.1), (5.2, 11.4), (4.45, 13), (2.35, 12.95), (-8.55, -5.65)]
    m.cap(deck, ROOF+.05, "d0c9ba")
    # Mechanical units run in a line beside the higher White Street loft.
    ax, ay, bx, by = -6.65, -4.55, 1.05, 8.0
    length = hypot(bx-ax, by-ay)
    row = m.wall((ax, ay), (bx, by))
    if not m.detail:
        row.box(length/2, ROOF+.05, length, 1.3, 1.15, "b6b7b3")
        return
    for side in (-.95, .95):
        row.box(length/2, ROOF+.05, length+.5, .1, 1.3, "8d9190", side)
    for i in range(9):
        s = (i+.5)*length/9
        row.box(s, ROOF+.05, 1.2, 1.1, 1.1, "d9dad5")
        m.column(*row.xy(s), ROOF+1.16, .36, .06, "555c5e", 8)
    m.box(2.45, 10.4, ROOF+.05, 1.2, 1.5, .8, "8b8d8b", -.53)
    # Clear guard set inside the metal edge.
    for a, b in zip(deck, deck[1:]+deck[:1]):
        side = m.wall(a, b)
        m.box(*side.xy(side.length/2), ROOF+.05, side.length, .045, 1.05,
              clear_glass("a9d3da"), side.angle, bottom=False)
    # A few low planters and seats. Their positions are illustrative.
    for x, y, a, b in ((2.2, -10.7, 1.9, .65), (3.65, -8.9, .65, 1.9),
                       (4.4, 3.5, .5, 1.6)):
        m.box(x, y, ROOF+.05, a, b, .48, "a49c8d", bottom=False)
    m.column(.3, -7.3, ROOF+.68, .72, .08, "e7e2d6", 10)
    m.column(.3, -7.3, ROOF+.05, .1, .63, "7d7d78", 6)


def build(m):
    if m.detail:
        # The core sits behind the reveals and closes the party walls.
        face = m.wall(SOUTH, BEND)
        core = [SOUTH, face.xy(0, -REVEAL), face.xy(face.length, -REVEAL),
                BEND, TIP, END, REAR]
        for i, w in enumerate(m.walls(core)):
            if i != 3:
                w.panel(w.length/2, -1, w.length, PARAPET+1, BRICK, 0)
    else:
        m.prism(PLAN, -1, PARAPET, BRICK, cap=False)
    m.cap(PLAN, PARAPET-.02, "a7a198")
    avenue(m)
    courtyard(m)
    # Coping, including the exposed parapet beyond the penthouse.
    for a, b in ((SOUTH, BEND), (BEND, TIP), (TIP, END), (REAR, SOUTH)):
        w = m.wall(a, b)
        w.box(w.length/2, PARAPET, w.length, .3, .16, LEDGE, -.12)
    penthouse(m)
    terrace(m)
