"""PG&E Station J, 222 Leidesdorff Street. Local metres, see source.json.

Three joined volumes on one lot: a tall blind slab along Leidesdorff, a lower
hall with two long skylights and a small wing on Sacramento with one more.
U runs east from the Leidesdorff outline, V north from the Sacramento outline.
"""
from art import glass, lit, metal

U0, V0 = -8.36, -18.93


def at(u, v):
    return u + U0, v + V0


def ring(u0, v0, u1, v1):
    return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]


PLACE = dict(name='222 Leidesdorff Street', at=[-122.4020966, 37.7941409], angle=9.455,
             group='building', view=[0, 0, 9, 19.1, 38, 126], detail=52,
             # The two survey outlines on this lot, drawn in slightly from the party walls.
             replace=[ring(.15, .15, 16.8, 37.0), ring(17.1, 1.2, 26.1, 18.5)])

# Wall planes. The survey outline follows the cornices, so street walls sit inside it.
W, TE, HE, E = .75, 8.17, 16.95, 26.25
TS, TN = .75, 37.08
HS, HN = 1.12, 36.6
WN = 18.67
FOOT = -1.5
NORTH_DOOR, SOUTH_DOOR = 10.9, 12.55
SLAB, HALL, WING = 19.3, 11.0, 9.7

PLASTER = 'c5baa6'
SIDE = 'b9b0a0'
TRIM = 'd2c9b8'
DADO = '858075'
ROOF = 'cfcec8'
SHUTTER = metal('5c5a55')
PANE = glass('8b9088')


def sweep(m, path, profile, paint):
    """Run a profile of (out, z) steps along a square-cornered wall line."""
    normal = []
    for (a, b), (c, d) in zip(path, path[1:]):
        length = abs(c-a) + abs(d-b)
        normal.append(((d-b)/length, (a-c)/length))
    rows = []
    for i, (u, v) in enumerate(path):
        near = normal[max(0, i-1):i+1]
        nu, nv = (sum(n[k] for n in near) for k in (0, 1))
        if len(near) == 2 and near[0] == near[1]:
            nu, nv = near[0]
        rows.append([(*at(u+nu*o, v+nv*o), z) for o, z in profile])
    for a, b in zip(rows, rows[1:]):
        for j in range(len(profile)-1):
            m.quad(a[j], b[j], b[j+1], a[j+1], paint)
    # Close the two ends against the wall. The profile starts and ends on it.
    for row, flip in ((rows[0], True), (rows[-1], False)):
        for j in range(1, len(row)-1):
            tri = (row[0], row[j], row[j+1])
            m.tri(*(tri[::-1] if flip else tri), paint)


def parapet(m, u0, v0, u1, v1, z, top, paint):
    x, y = at((u0+u1)/2, (v0+v1)/2)
    m.box(x, y, z, u1-u0, v1-v0, top-z, paint, bottom=False)


def skylight(m, u0, v0, u1, v1, z, eave, ridge):
    """A long glazed monitor with hipped ends on a plastered curb."""
    m.sides(ring(u0, v0, u1, v1), z, ring(u0, v0, u1, v1), eave, metal('a9a79f'))
    mid, hip = (u0+u1)/2, 1.5
    a, b, c, d = [(*p, eave) for p in ring(u0, v0, u1, v1)]
    s, n = (*at(mid, v0+hip), ridge), (*at(mid, v1-hip), ridge)
    m.tri(a, b, s, PANE)
    m.quad(b, c, n, s, PANE)
    m.tri(c, d, n, PANE)
    m.quad(d, a, s, n, PANE)
    if m.detail:
        bar = 'aaa9a1'
        m.beam(s, n, .09, bar, 4)
        count = round((v1-v0-2*hip)/1.35)
        for i in range(count+1):
            v = v0+hip+(v1-v0-2*hip)*i/count
            for u in (u0, u1):
                m.beam((*at(u, v), eave+.03), (*at(mid, v), ridge+.03), .05, bar, 3)


def doorway(m, wall, s, width, height, trim, paint):
    """A shuttered portal in a raised surround, with a blank lintel."""
    jamb = .55
    for side in (-1, 1):
        wall.box(s+side*(width+jamb)/2, 0, jamb, .5, height, trim, .15)
    wall.box(s, height, width+2*jamb, .5, .95, trim, .15)
    wall.box(s, height+.95, width+2*jamb+.5, .9, .3, trim, .2)
    wall.panel(s, 0, width, height, paint, .06)
    if m.detail:
        for i in range(1, int(height/.42)):
            wall.box(s, i*.42, width, .06, .06, metal('6d6a64'), .09)


def lantern(m, wall, s, z=3.45):
    wall.box(s, z, .22, .24, .55, lit('ffd9a0'), .26)
    m.light(*wall.pt(s, z+.2, .5), 2.6, 'ffbf84')
    if m.detail:
        wall.box(s, z+.55, .32, .34, .1, metal('3d3c3a'), .26)
        wall.box(s, z-.1, .3, .32, .1, metal('3d3c3a'), .26)


def build(m):
    # Shells. Each party plane belongs to one volume.
    t = ring(W, TS, TE, TN)
    m.sides(t, FOOT, t, SLAB+.02, PLASTER)
    m.cap(t, SLAB, ROOF)
    for a, b, top in (((TE, HS), (HE, HS), HALL), ((HE, HN), (TE, HN), HALL),
                      ((HE, HS), (HE, HN), HALL),
                      ((HE, HS), (E, HS), WING), ((E, HS), (E, WN), WING),
                      ((E, WN), (HE, WN), WING)):
        p, q = at(*a), at(*b)
        m.quad((*p, FOOT), (*q, FOOT), (*q, top), (*p, top), PLASTER if a[1] == b[1] else SIDE)
    m.cap(ring(TE, HS, HE, HN), HALL, ROOF)
    m.cap(ring(HE, HS, E, WN), WING, ROOF)

    # Roof edges. The north end of the slab is a raised, full-width block.
    parapet(m, W, TS+1.35, W+.4, TN-3.9, SLAB, 20.5, TRIM)
    parapet(m, TE-.35, TS+1.35, TE, TN-3.9, SLAB, 20.5, SIDE)
    parapet(m, W, TS, TE, TS+1.35, SLAB, 20.9, TRIM)
    parapet(m, W, TN-3.9, TE, TN, SLAB, 20.9, TRIM)
    parapet(m, TE, HN-.45, HE, HN, HALL, 11.8, TRIM)
    parapet(m, TE, HS, HE, HS+.4, HALL, 11.2, TRIM)
    parapet(m, HE, HS, E, HS+.4, WING, 11.1, TRIM)
    parapet(m, HE, WN-.35, E, WN, WING, 10.4, SIDE)
    parapet(m, E-.3, HS+.4, E, WN-.35, WING, 10.2, SIDE)

    street = [(HE, HN), (TE, HN), (TE, TN), (W, TN), (W, TS), (TE, TS), (TE, HS), (E, HS)]
    slab = [(TE, TN), (W, TN), (W, TS), (TE, TS)]
    # The belt course of the slab is also the cornice of the low hall.
    sweep(m, street, [(0, 9.75), (.16, 9.75), (.22, 10.12), (.5, 10.3), (.55, 10.6), (0, 10.68)], TRIM)
    sweep(m, slab, [(0, 18.75), (.2, 18.8), (.24, 19.1), (.72, 19.22), (.75, 19.62), (0, 19.7)], TRIM)
    # Darker painted base with a projecting ledge, interrupted by the two portals.
    base = [[(HE, HN), (NORTH_DOOR+2.1, HN)],
            [(NORTH_DOOR-2.1, HN), *street[1:7], (SOUTH_DOOR-2.1, HS)],
            [(SOUTH_DOOR+2.1, HS), (E, HS)]]
    for path in base:
        sweep(m, path, [(.12, FOOT), (.12, 2.68), (.2, 2.7), (.2, 2.86), (0, 2.9)], DADO)

    north = m.wall(at(HE, HN), at(TE, HN))
    west = m.wall(at(W, TN), at(W, TS))
    south = m.wall(at(TE, HS), at(E, HS))
    # Portal immediately east of the step in the Commercial Street front.
    doorway(m, north, HE-NORTH_DOOR, 3.15, 4.6, TRIM, SHUTTER)
    # Sacramento Street openings are estimated.
    doorway(m, south, SOUTH_DOOR-TE, 3.15, 4.6, TRIM, SHUTTER)
    for s in (3.35, 8.4):
        lantern(m, north, s)
    for s in (3.2, 12.6, 22.0, 31.4):
        lantern(m, west, s)
    for s in (1.75, 7.05):
        lantern(m, south, s)

    skylight(m, 9.75, 4.9, 15.65, 14.6, HALL, 12.1, 13.15)
    skylight(m, 9.75, 23.3, 15.65, 32.9, HALL, 12.1, 13.15)
    skylight(m, 19.9, 4.9, 24.5, 14.6, WING, 10.7, 11.65)
    # A regular line of low roof hatches along the slab.
    for v in (7.4, 12.1, 16.7, 21.5, 26.2, 30.5):
        x, y = at(4.5, v)
        m.box(x, y, SLAB, 2.1, 2.7, .45, 'b3b2ab', bottom=False)

    if not m.detail:
        return
    # Fine steps: architrave below the blank frieze and the slab's necking band.
    sweep(m, street, [(0, 8.35), (.09, 8.37), (.13, 8.6), (0, 8.64)], TRIM)
    sweep(m, slab, [(0, 17.95), (.08, 17.97), (.12, 18.14), (0, 18.18)], TRIM)
    for path in base:
        sweep(m, path, [(.12, .4), (.19, .4), (.19, .52), (.12, .56)], DADO)
    # Modillions carry the main cornice on its three street sides.
    for a, b in zip(slab, slab[1:]):
        wall = m.wall(at(*a), at(*b))
        count = round(wall.length/.92)
        for i in range(count):
            wall.box((i+.5)*wall.length/count, 18.92, .3, .4, .24, TRIM, .42)
    # Service doors and louvres in the base of the long blind wall.
    for s in (4.9, 19.3, 33.0):
        west.panel(s, .05, 1.05, 2.15, metal('6a665d'), .23)
    for s in (9.4, 26.2):
        west.panel(s, 1.0, 1.3, .9, metal('55534e'), .15)
    south.panel(13.4, .05, 1.1, 2.15, metal('6a665d'), .23)
