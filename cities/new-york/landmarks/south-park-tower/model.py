"""South Park Tower, with the 60th Street entrance at local south."""
from art import brick, edges, glass, metal, rectangle, window

PLACE = dict(name="South Park Tower", at=[-73.9858585, 40.77009654],
             angle=-28.95, group="building", replace=[[0, 2, 9, 10]],
             view=[0, 3, 84, 17.45, 58, -32], detail=110)

buff = brick("c7a687")
base = brick("a38169")
trim = "e4cdb2"
bronze = metal("574b45")
shade = glass("34444b")
sky = glass("657883")
room = window("829195")
deck = "92877c"


def outline(z):
    # Three south-facing terraces, with a projecting middle bay on each.
    y = -21.5 if z < 137 else -16.25 if z < 148 else -9.3
    ring = [(-7.3, y), (-1.1, y), (-1.1, y-1.55), (6, y-1.55), (6, y)]
    if z < 19:
        return ring + [(12.2, y), (12.2, -13.3), (18.6, -13.3),
                       (18.6, 29.1), (-17, 29.1), (-17, 8.5), (-7.3, 8.5)]
    ring += [(12.2, y), (12.2, .5), (13.7, .5), (13.7, 5),
             (14.3, 5), (14.3, 11.6), (13.6, 11.6), (13.6, 16)]
    if z < 41:
        return ring + [(13.6, 19.5), (18.6, 19.5), (18.6, 29.1),
                       (-17, 29.1), (-17, 8.5), (-7.3, 8.5)]
    return ring + [(12.2, 16), (12.2, 25.2), (5.7, 25.2),
                   (5.7, 26.35), (-1.2, 26.35), (-1.2, 25.2), (-7.3, 25.2)]


def facade(m, w, z, top, rows, seed, office=False):
    if w.length < 2.2:
        return
    n = max(1, round(w.length / (4.6 if office else 3.15)))
    pitch = (w.length-.52)/n
    step = (top-z)/rows
    h = step * (.44 if office else .65)
    for j in range(rows):
        sill = z + j*step + (step-h)*.62
        if not m.detail:
            w.panel(w.length/2, sill, w.length-.56, h, sky)
        for i in range(n):
            k = (seed*71 + j*137 + i*47 + i*j*23) % 997
            occupied = (k*k + 17*k) % 101 < 19
            if not m.detail and not occupied:
                continue
            s = .26 + pitch*(i+.5)
            width = pitch*(.93 if office else .82)
            w.panel(s, sill, width, h, room if occupied else (sky if k%4 else shade), .09)
            if m.detail:
                w.panel(s+.16*width, sill, .085, h, bronze, .14)
        if m.detail:
            w.panel(w.length/2, sill-.14, w.length-.18, .14, trim, .07)


def balconies(m, a, b, start, end, count):
    w = m.wall(a, b)
    length = w.length
    rim = [w.xy(0), w.xy(.55, 1.22), w.xy(1.55, 1.68),
           w.xy(length-1.55, 1.68), w.xy(length-.55, 1.22), w.xy(length)]
    w.panel(length/2, start, length, end-start, shade, .18)
    for i in range(count):
        z = start + i*(end-start)/count
        if not m.detail:
            w.panel(length/2, z, length, .26, trim, .3)
            continue
        m.prism(rim, z, z+.21, trim, bottom=True)
        for p, q in zip(rim, rim[1:]):
            rail = m.wall(p, q)
            rail.panel(rail.length/2, z+.21, rail.length, .85, shade, 0)
            rail.panel(rail.length/2, z+1.06, rail.length, .09, bronze, 0)


def build(m):
    tiers = [(0, 19.7, 5), (19.7, 41.6, 7), (41.6, 137.5, 31),
             (137.5, 148.8, 4), (148.8, 160.1, 4)]
    for level, (z, top, rows) in enumerate(tiers):
        ring = outline(z)
        m.prism(ring, z, top, base if level == 0 else buff, cap=deck)
        for index, (a, b) in enumerate(edges(ring)):
            w = m.wall(a, b)
            office = level == 0 or (level == 1 and index >= 12)
            if not (level in (1, 2) and index == 9) and not (level >= 2 and index == 15):
                facade(m, w, z, top, rows, level*31+index, office)
            if m.detail and w.length > 2:
                w.panel(w.length/2, top-.32, w.length, .28, trim, .05)

    balconies(m, (14.3, 5), (14.3, 11.6), 19.7, 137.5, 38)
    balconies(m, (5.7, 26.35), (-1.2, 26.35), 41.6, 160.1, 39)
    # Low west wing and lobby canopy.
    m.prism([(-17, -31.6), (-1.5, -31.6), (-1.5, -21.5),
             (-7.3, -21.5), (-7.3, 8.5), (-17, 8.5)], 0, 7.2, base, cap=deck)
    lobby = m.wall((-17, -31.6), (-1.5, -31.6))
    facade(m, lobby, 0, 7.2, 1, 97)
    facade(m, m.wall((-17, 8.5), (-17, -31.6)), 0, 7.2, 2, 98, True)
    m.box(-5, -32.5, 4.2, 6, 3, .38, bronze)
    if m.detail:
        for x in (-7.7, -2.3):
            m.box(x, -33.7, 0, .17, .17, 4.2, bronze)
        lobby.panel(12, .12, 4.8, 4, shade, .19)
        lobby.panel(12, 3.3, 4.8, .65, room, .24)
        m.light(-5, -32.5, 3.9, 6, "ffcc88", False)

    # Narrow penthouse spine and taller central mechanical enclosure.
    m.box(2.5, 11, 160.1, 9.6, 20.6, 6.2, buff, top=deck, bottom=False)
    m.box(2.5, 8.25, 166.3, 9.6, 6.9, 7.3, base, top=deck, bottom=False)
    if m.detail:
        for a, b in edges(rectangle(2.5, 8.25, 9.6, 6.9)):
            w = m.wall(a, b)
            for j in range(9):
                w.panel(w.length/2, 168+j*.31, w.length*.62, .18, bronze)
        for a, b in edges(rectangle(2.5, 11, 9.6, 20.6)):
            w = m.wall(a, b)
            w.panel(w.length/2, 165.8, w.length, .28, trim)
