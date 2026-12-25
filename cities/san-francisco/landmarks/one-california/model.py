"""One California. Local measurements in metres. See source.json."""
from math import hypot
from art import edges, glass, metal, window

# DataSF outline. A 42.5 m square with cut corners.
PLAN = [[-21.28, -18.21], [-18.27, -21.25], [18.24, -21.27], [21.25, -18.24], [21.33, 18.23],
        [18.32, 21.27], [-18.28, 21.27], [-21.33, 18.22]]
PLACE = {'name': 'One California',
 'at': [-122.39718971, 37.7932291],
 'angle': 99.113,
 'group': 'building',
 'order': 78,
 'view': [0, 0, 70, 17.57, 50, 300],
 'detail': 54,
 'replace': [PLAN]}

TOP, DECK = 137, 132.2      # parapet and roof deck, lidar
SOFFIT, SILL = 6.9, 7.7     # arcade beam, lidar for its upper ledge
HEAD, FLUTE, CROWN = 125.5, 129, 132
FLOORS, LOUVRE = 31, 12
STOREY = (HEAD - SILL) / FLOORS
RECESS = 1.15               # glass behind the pier faces, lidar
BAYS = 8

# Roof plant. x, y, width, depth, top.
PLANT = [(-3, -16.6, 3, 3, 134), (7.5, -16.6, 4, 3, 134), (16.5, -13, 1.6, 6, 133.6),
         (13.5, -7.6, 2, 5, 133.9), (-10.6, -11.6, 3.6, 3, 136.4), (16.5, 13.4, 4, 5, 134),
         (8.4, 16.4, 4, 3, 134), (2.4, -3.6, 4, 3, 134.5), (-16.6, -.6, 1.4, 8, 133.7),
         (8.4, -.1, 2, 2, 133.8)]


def inset(ring, d):
    """Move every edge of a convex counterclockwise ring inward."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u - x, v - y)
        a, b = (y - v) / n, (u - x) / n
        lines.append((a, b, a * x + b * y + d))
    out = []
    for (a, b, c), (d, e, f) in zip(lines[-1:] + lines[:-1], lines):
        k = a * e - b * d
        out.append(((c * e - b * f) / k, (a * f - c * d) / k))
    return out


def occupied(face, half, floor):
    """A repeatable scatter of rooms. Some floors work later than others."""
    n = (face * 7919 + half // 2 * 104729 + floor * 1299709) ^ (floor * 31 + half * 17)
    n = (n * 2654435761 ^ n >> 7) % 1000003 % 100
    return n < (40 if floor * 7 % 10 in (1, 4) else 15)


def build(m):
    stone, crown, pale = 'dedbd1', 'e4e1d8', 'd2cfc5'
    dark = glass('28323b' if m.detail else '3b4852')
    spandrel = glass('62727f')
    louvre = metal('3f3a36')
    room = window('38424a')
    bronze = metal('51483f')
    roof, plant, steel = 'c9c5ba', metal('b9bab5'), metal('7d868a')

    glazing = inset(PLAN, RECESS)
    beam = inset(PLAN, .6)
    lobby = inset(PLAN, 5.4)
    rim = inset(PLAN, 1.35)

    def ring(a, z, b, top, tint):
        m.sides(a, z, b, top, tint)

    # Arcade, its beam and the set-back lobby.
    ring(lobby, -.4, lobby, SOFFIT, glass('3d3a36'))
    for (a, b), (c, d) in zip(edges(beam), edges(lobby)):
        m.quad((*a, SOFFIT), (*c, SOFFIT), (*d, SOFFIT), (*b, SOFFIT), 'b9b5aa')
    ring(beam, SOFFIT, beam, SILL, pale)
    ring(beam, SILL, glazing, SILL, pale)

    # Curtain wall, then the fluted head that slopes out to the plain crown.
    ring(glazing, SILL, glazing, HEAD, dark)
    ring(glazing, HEAD, glazing, FLUTE, stone)
    ring(glazing, FLUTE, PLAN, CROWN, stone)
    ring(PLAN, CROWN, PLAN, TOP, crown)
    m.cap(PLAN, TOP, crown, [rim])
    ring(rim[::-1], DECK, rim[::-1], TOP, pale)

    for face, (a, b) in enumerate(edges(PLAN)):
        wall = m.wall(a, b)
        n = BAYS if wall.length > 10 else 1
        pitch = wall.length / n

        def strip(s, t, z, h, tint, out):
            m.quad(wall.pt(s, z, out), wall.pt(t, z, out), wall.pt(t, z + h, out),
                   wall.pt(s, z + h, out), tint)

        def shaft(profile):
            for (s, p), (t, q) in zip(profile, profile[1:]):
                m.quad(wall.pt(s, -.5, -p), wall.pt(t, -.5, -q), wall.pt(t, CROWN, -q),
                       wall.pt(s, CROWN, -p), stone)
            s, t = profile[0][0], profile[-1][0]
            m.quad(wall.pt(t, -.5, -RECESS), wall.pt(s, -.5, -RECESS),
                   wall.pt(s, SOFFIT, -RECESS), wall.pt(t, SOFFIT, -RECESS), pale)

        for i in range(1, n):
            s = i * pitch
            if m.detail:
                shaft([(s - .86, RECESS), (s - .86, .42), (s - .52, 0), (s + .52, 0),
                       (s + .86, .42), (s + .86, RECESS)])
            else:
                shaft([(s - .86, RECESS), (s - .7, 0), (s + .7, 0), (s + .86, RECESS)])
        # Each corner pier is shared by two faces and bends with the plan.
        shaft([(0, 0), (.86, 0), (.86, RECESS)])
        shaft([(wall.length - .86, RECESS), (wall.length - .86, 0), (wall.length, 0)])

        lo, hi = .5, wall.length - .5
        strip(lo, hi, SILL + LOUVRE * STOREY, STOREY, louvre, .1 - RECESS)
        if m.detail:
            for f in range(FLOORS):
                if f != LOUVRE:
                    strip(lo, hi, SILL + f * STOREY, 1.65, spandrel, .06 - RECESS)
        for i in range(n):
            mid = (i + .5) * pitch
            half = pitch / 2 - .86
            if m.detail:
                strip(mid - .07, mid + .07, SILL, HEAD - SILL, bronze, .15 - RECESS)
            for side in (0, 1):
                for f in range(FLOORS):
                    if f != LOUVRE and occupied(face, i * 2 + side, f):
                        s = mid - half + side * half
                        strip(s + .1, s + half - .1, SILL + f * STOREY + 1.75, STOREY - 1.85,
                              room, .08 - RECESS)

    # Lobby glass: a few lit shopfront bays between dark ones.
    for face, (a, b) in enumerate(edges(lobby)):
        wall = m.wall(a, b)
        n = 7 if wall.length > 10 else 1
        pitch = wall.length / n
        for i in range(n):
            if n > 1 and (i + face) % 3 == 0:
                wall.panel((i + .5) * pitch, .5, pitch - .7, 3.2, window('8a7458'), .08)
            if m.detail:
                wall.panel(i * pitch + .1, -.3, .2, SOFFIT + .3, bronze, .12)
        if m.detail:
            wall.panel(wall.length / 2, 4.1, wall.length, .3, bronze, .15)

    # Sunken roof, its penthouse and the cooling-tower well on the west side.
    well = [(-17.4, 10), (-1.4, 10), (-1.4, 17), (-17.4, 17)]
    m.cap(rim, DECK, roof, [well])
    ring(well[::-1], 126.8, well[::-1], DECK, pale)
    m.cap(well, 126.8, '8d8b85')
    m.box(-5, -.1, DECK, 9, 18, 4.4, 'd8d4ca', bottom=False)
    m.box(-8.6, 13.9, 126.8, 11.6, 3.2, 6.4, steel, bottom=False)
    for x, y, w, d, top in PLANT if m.detail else PLANT[4:8]:
        m.box(x, y, DECK, w, d, top - DECK, plant, bottom=False)
    if m.detail:
        for i in range(6):
            m.column(-13.4 + i * 1.92, 13.9, 133.2, .78, .3, metal('545c60'), 10)
