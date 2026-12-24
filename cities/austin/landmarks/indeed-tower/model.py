"""Indeed Tower · Austin, Texas.

Two glass slabs slide past each other. The lower western slab is upright on
Sixth Street and leans back at its north end. The taller eastern slab is
upright on Seventh Street and leans back from Sixth.
"""
from art import clear_glass, glass, glow, metal, silvered, warm, washed
from architecture import mechanical

PLACE = {'name': 'Indeed Tower',
 'at': [-97.74434972, 30.26902089],
 'angle': -15.69,
 'group': 'building',
 'order': 84,
 'view': [4, 1, 70.36, 17.444, 42, -29.31],
 'detail': 67,
 'replace': [[5.57, 3.35, 3, 3]],
 'anchor': [15, -27, 165.2]}

# Plan edges from the municipal outline, squared to the block.
WEST, EAST, SOUTH, NORTH = -10.1, 28.2, -42.8, 41.7
INNER, OUTER = 1.7, 18.0          # west side of the tall slab, east side of the low one
SOFFIT, OFFICE, DECK, ROOF, CROWN = 10.34, 50.51, 135.29, 144.21, 165.2
FLOOR = (ROOF-OFFICE)/21
GARAGE = (OFFICE-SOFFIT)/12
LEVELS = [SOFFIT+GARAGE*i for i in range(12)]+[OFFICE+FLOOR*i for i in range(22)]
LEAN = 16.0/(CROWN-SOFFIT)

SKIN = silvered("6f9fc0")
PARKING = silvered("6494b5")
SCREEN = silvered("a5c3d1")
ROOMS = (glow("83aac4"), warm("8fb0c2"), glow("9db4c0"), glow("7ba3bf"))
LINE = metal("38566c")
FIN = metal("e6eef0")
RIM = washed("c9efff")
STEEL = metal("c3cdd1")
STONE = "ded6c4"
SLOT = glass("2c3b47")
TIMBER = "a8784f"


def south_lean(z): return SOUTH+LEAN*(z-SOFFIT)
def north_lean(z): return NORTH-LEAN*(z-SOFFIT)


def crown_at(y):
    """The rim falls in one plane from Sixth Street to Seventh."""
    return CROWN+(150.5-CROWN)*(y-south_lean(CROWN))/(NORTH-south_lean(CROWN))


def parapet_at(y):
    """The low slab's rim falls the other way."""
    return 139.2+(146.6-139.2)*(y-SOUTH)/(north_lean(146.6)-SOUTH)


def skin(m, a, b, z, top):
    """Glaze between two edges, given as functions of height, with floor lines."""
    cuts = [z]+[c for c in (OFFICE, ROOF) if z < c < top]+[top]
    for lo, hi in zip(cuts, cuts[1:]):
        m.quad((*a(lo), lo), (*b(lo), lo), (*b(hi), hi), (*a(hi), hi),
               PARKING if hi <= OFFICE else SKIN)
    if not m.detail:
        return
    for level in LEVELS:
        if z+.1 < level < top-.1:
            w = m.wall(a(level), b(level))
            if w.length > .4:
                w.panel(w.length/2, level-.11, w.length, .22, LINE, .07)


def joints(m, x, sign, spans, limit):
    """Upright joints on a long side, on one grid from Sixth to Seventh.

    'spans' lists (south, north, bottom, top) panes and 'limit' gives the height
    at which the leaning end crosses a joint.
    """
    if not m.detail:
        return
    n = round((NORTH-SOUTH)/3.07)
    for i in range(1, n):
        y = SOUTH+(NORTH-SOUTH)*i/n
        for south, north, z, top in spans:
            hi = min(top, limit(y))
            if south+.1 < y < north-.1 and hi > z+1:
                m.wire((x+.09*sign, y, z), (x+.09*sign, y, hi), .055, LINE)


def draw(*seed):
    """A repeatable number from 0 to 1 for each room."""
    k = 2166136261
    for v in seed:
        k = ((k ^ (v+17))*16777619) & 0xffffffff
        k ^= k >> 13
        k = (k*1540483477) & 0xffffffff
        k ^= k >> 15
    return (k % 1009)/1009


def rooms(m, at, count, face, keep=lambda u, z: True):
    """Scattered occupied bays, identical at both detail levels.

    'at' maps a fraction across the face and a height to a point on the glass.
    """
    for j, (z, top) in enumerate(zip(LEVELS, LEVELS[1:])):
        for i in range(count):
            level = .19 if z >= OFFICE-.1 else .012
            if draw(face, i//2, j) > level or draw(face, i, j, 5) > .72:
                continue
            u, v, lo, hi = (i+.05)/count, (i+.95)/count, z+.35, top-.3
            if all(keep(a, b) for a in (u, v) for b in (lo, hi)):
                m.quad(at(u, lo), at(v, lo), at(v, hi), at(u, hi), ROOMS[int(draw(face, i//2, j, 9)*3.99)])


def light_rooms(m):
    """Occupied offices on all six main faces, clear of the terraces and lean."""
    d, n = .05, round((NORTH-SOUTH)/3.07)
    south_end, north_end = OFFICE+10*FLOOR, (OFFICE+8*FLOOR, OFFICE+14*FLOOR)
    y = lambda u: SOUTH+(NORTH-SOUTH)*u
    rooms(m, lambda u, z: (WEST-d, y(1-u), z), n, 1, lambda u, z: y(1-u) < north_lean(z)-.2 and z < DECK
          and not (y(1-u) < SOUTH+4.4 and OFFICE < z < south_end))
    rooms(m, lambda u, z: (EAST+d, y(u), z), n, 2, lambda u, z: y(u) > south_lean(z)+.2
          and not (y(u) > NORTH-4.1 and north_end[0] < z < north_end[1]))
    rooms(m, lambda u, z: (WEST+(OUTER-WEST)*u, SOUTH-d, z), 9, 3, lambda u, z: z < DECK
          and not (WEST+(OUTER-WEST)*u < 4.3 and OFFICE < z < south_end))
    rooms(m, lambda u, z: (EAST-(EAST-INNER)*u, NORTH+d, z), 9, 4, lambda u, z:
          not (EAST-(EAST-INNER)*u > 15.3 and north_end[0] < z < north_end[1]))
    rooms(m, lambda u, z: (OUTER+(EAST-OUTER)*u, south_lean(z)-d, z), 4, 5)
    rooms(m, lambda u, z: (INNER-(INNER-WEST)*u, north_lean(z)+d, z), 4, 6, lambda u, z: z < DECK)


def fixed(x, y): return lambda z: (x, y)


def terraces(m, x, y, inner, back, z, top, count):
    """Two-storey open corners. x, y is the outside corner of the recess."""
    west = x < inner
    lo, hi = min(x, inner), max(x, inner)
    if west:
        rear, cheek = m.wall((lo, back), (hi, back)), m.wall((hi, back), (hi, y))
    else:
        rear, cheek = m.wall((hi, back), (lo, back)), m.wall((lo, back), (lo, y))
    for w in (rear, cheek):
        w.panel(w.length/2, z, w.length, top-z, SKIN, 0)
    cx, cy, w, d = (lo+hi)/2, (y+back)/2, hi-lo, abs(back-y)
    h = (top-z)/count
    for i in range(count+1):
        if i in (0, count):
            ring = [(lo, cy-d/2), (hi, cy-d/2), (hi, cy+d/2), (lo, cy+d/2)]
            if i:
                m.quad(*[(*p, top) for p in ring[::-1]], TIMBER)
            else:
                m.quad(*[(*p, z) for p in ring], "c9c8c1")
        else:
            m.box(cx, cy, z+h*i-.45, w, d, .5, "d5d8d6")
        if m.detail and i < count:
            sy, sx = (.12, .12) if west else (-.12, -.12)
            floor = z+h*i+.05
            m.wire((lo, y+sy, floor+1.05), (hi, y+sy, floor+1.05), .05, STEEL)
            m.wire((x+sx, y, floor+1.05), (x+sx, back, floor+1.05), .05, STEEL)
    sx = .45 if west else -.45
    m.column(x+sx, y+(.45 if west else -.45), z, .34, top-z, "c4c9c8", 6, cap=False)


def trusses(m, p, q, a, b, depth=1.1, kick=0.):
    """Frames behind the crown glass. 'kick' is the lean of the foot."""
    if not m.detail:
        return
    w = m.wall(p, q)
    n = max(2, round(w.length/6.1))
    for i in range(n+1):
        s, h = w.length*i/n, a+(b-a)*i/n
        m.wire(w.pt(s, ROOF, kick-depth), w.pt(s, h-.3, -depth), .15, STEEL)
        if i < n:
            t, k = w.length*(i+1)/n, a+(b-a)*(i+1)/n
            ends = (ROOF, k-.4) if i % 2 else (h-.4, ROOF)
            lean = [kick*(ends[0] == ROOF), kick*(ends[1] == ROOF)]
            m.wire(w.pt(s, ends[0], lean[0]-depth), w.pt(t, ends[1], lean[1]-depth), .1, STEEL)
    # Pale joints on the outer glass read as the steel seen through it.
    n = round(w.length/3.07)
    for i in range(1, n):
        s, h = w.length*i/n, a+(b-a)*i/n
        m.wire(w.pt(s, ROOF, kick+.09), w.pt(s, h, .09), .06, STEEL)
    m.wire(w.pt(0, (ROOF+a)/2, kick/2+.09), w.pt(w.length, (ROOF+b)/2, kick/2+.09), .08, STEEL)
    m.wire(w.pt(0, (ROOF+a)/2, kick/2-depth), w.pt(w.length, (ROOF+b)/2, kick/2-depth), .12, STEEL)


def stone_front(m, w, z, top, seed, start=0., tint=STONE):
    """Pale stone with tall dark openings at an irregular but fixed rhythm."""
    pattern = (1.5, 2.6, 1.1, 1.9, 3.2, 1.3, 2.1, 1.6)
    s, k = start+1.1, seed
    while True:
        size = pattern[(k*3) % 8]
        if s+size > w.length-.8:
            break
        base = z if k % 3 else z+(top-z)*.46
        if m.detail or size > 1.5:
            w.panel(s+size/2, base, size, top-.5-base, SLOT, .06)
            if k % 5 == 2:
                w.panel(s+size/2, base+.4, size*.72, 2.5, warm("b9a88a"), .1)
        s += size+pattern[(k*5+2) % 8]*1.05
        k += 1


def base(m):
    """An open glass lobby on Sixth Street, then stone fronts to Seventh."""
    m.quad((WEST, NORTH, SOFFIT), (EAST, NORTH, SOFFIT), (EAST, SOUTH, SOFFIT),
           (WEST, SOUTH, SOFFIT), TIMBER)
    split, back = -21.5, 4.4
    solid = [(WEST+.7, split), (EAST-.7, split), (EAST-.7, NORTH-.7), (WEST+.7, NORTH-.7)]
    m.prism(solid, -4, SOFFIT, STONE, cap=False)
    walls = m.walls(solid)
    stone_front(m, walls[1], -1.2, SOFFIT, 1)
    stone_front(m, walls[2], .2, SOFFIT, 4)
    lobby = [(WEST+1.6, SOUTH+back), (EAST-back, SOUTH+back), (EAST-back, split), (WEST+1.6, split)]
    m.prism(lobby, -4, SOFFIT, clear_glass("9fc4cf"), cap=False)
    # A pale rear wall and floor keep the double-height room legible.
    m.quad((lobby[0][0]+.4, split-.4, -2), (lobby[1][0]-.4, split-.4, -2),
           (lobby[1][0]-.4, split-.4, SOFFIT-.1), (lobby[0][0]+.4, split-.4, SOFFIT-.1), "d9ccb2")
    # Lit bays of the double-height lobby, kept apart by darker glass.
    for w, picks in zip(m.walls(lobby)[:2], ((0, 2, 3, 5, 7), (1, 3))):
        n = round(w.length/2.9)
        for i in picks:
            w.panel(w.length*(i+.5)/n, 2.9, w.length/n-.3, 3.3, warm("c8c3ae"), .05)
            if i % 2:
                w.panel(w.length*(i+.5)/n, -1.2, w.length/n-.3, 3.7, warm("c8c3ae"), .05)
    for w in m.walls(lobby)[:2]:
        n = round(w.length/2.9)
        for i in range(n+1):
            if m.detail:
                w.panel(min(max(w.length*i/n, .06), w.length-.06), -3, .12, SOFFIT+3, LINE, .08)
        if m.detail:
            for z in (2.7, 6.4):
                w.panel(w.length/2, z, w.length, .1, LINE, .09)
    sides = 12 if m.detail else 6
    for x in (-8.6, 2.3, 13.7, 26.4):
        m.column(x, SOUTH+1.5, -4, .72, SOFFIT+4, "c6c5bf", sides, cap=False)
    m.column(26.4, -29.2, -4, .72, SOFFIT+4, "c6c5bf", sides, cap=False)
    for x in (-4.5, 6.5, 17.5):
        m.light(x, SOUTH+2.6, SOFFIT-2.4, 8, "ffd39a")
    m.light(EAST-2.2, -32, SOFFIT-2.4, 8, "ffd39a")


def podium(m):
    """The single-storey pavilion beside the plaza, separate from the shaft."""
    plan = [(WEST+.4, 7.5), (WEST+.4, 41.4), (-23.3, 41.8), (-23.4, 40.5), (-28.0, 40.8),
            (-28.9, 26.8), (-24.3, 26.5), (-18.4, 7.6)]
    top = 8.7
    m.prism(plan, -4, top, STONE, "e9e8e3")
    for i, w in enumerate(m.walls(plan)):
        if i and w.length > 6:
            stone_front(m, w, .3, top, i)
    if m.detail:
        for w in m.walls(plan)[1:]:
            w.box(w.length/2, top, w.length, .4, .45, "d3cdbf", -.2)


def build(m):
    base(m)
    podium(m)
    light_rooms(m)
    # South: the upright, finned end of the low slab with stacked corner terraces.
    sx, sd, s_top = 4.2, 4.3, OFFICE+10*FLOOR
    rail = parapet_at(SOUTH)
    for x, u, z, top in ((WEST, OUTER, SOFFIT, OFFICE), (sx, OUTER, OFFICE, s_top),
                         (WEST, OUTER, s_top, DECK)):
        skin(m, fixed(x, SOUTH), fixed(u, SOUTH), z, top)
    front = m.wall((WEST, SOUTH), (OUTER, SOUTH))
    for i in range(10):
        s = .16+(front.length-.32)*i/9
        if m.detail:
            front.box(s, SOFFIT, .2, .62, rail-SOFFIT, FIN, .31, top=False)
        else:
            front.panel(s, SOFFIT, .3, rail-SOFFIT, FIN, .4)
    # West: one flat sheet whose north edge leans back.
    west_n = lambda z: (WEST, north_lean(z))
    for y, z, top in ((SOUTH, SOFFIT, OFFICE), (SOUTH+sd, OFFICE, s_top), (SOUTH, s_top, DECK)):
        skin(m, west_n, fixed(WEST, y), z, top)
    joints(m, WEST, -1, [(SOUTH, NORTH, SOFFIT, OFFICE), (SOUTH+sd, NORTH, OFFICE, s_top),
                         (SOUTH, NORTH, s_top, DECK)], lambda y: SOFFIT+(NORTH-y)/LEAN)
    terraces(m, WEST, SOUTH, sx, SOUTH+sd, OFFICE, s_top, 5)
    # Northwest: the leaning end of the low slab and the exposed flank beside it.
    skin(m, lambda z: (INNER, north_lean(z)), west_n, SOFFIT, DECK)
    m.tri((INNER, NORTH, SOFFIT), (INNER, north_lean(DECK), DECK), (INNER, NORTH, DECK), SKIN)
    # Southeast: the leaning end of the tall slab and the flank of the low one.
    lean = lambda x: lambda z: (x, south_lean(z))
    skin(m, lean(OUTER), lean(EAST), SOFFIT, ROOF)
    m.tri((OUTER, SOUTH, SOFFIT), (OUTER, south_lean(DECK), DECK), (OUTER, SOUTH, DECK), SKIN)
    if m.detail:
        for z in LEVELS[2:]:
            if z < DECK:
                for a, b in (((OUTER, SOUTH), (OUTER, south_lean(z))), ((INNER, NORTH), (INNER, north_lean(z)))):
                    w = m.wall(a, b)
                    w.panel(w.length/2, z-.11, w.length, .22, LINE, .07)
        for k in range(1, 4):
            x = OUTER+(EAST-OUTER)*k/4
            m.wire((x, south_lean(SOFFIT)-.09, SOFFIT), (x, south_lean(ROOF)-.09, ROOF), .055, LINE)
            x = WEST+(INNER-WEST)*k/4
            m.wire((x, north_lean(SOFFIT)+.09, SOFFIT), (x, north_lean(DECK)+.09, DECK), .055, LINE)
    # East and north: upright faces of the tall slab, open at three corner terraces.
    nx, nd, n_low, n_top = 15.4, 4.0, OFFICE+8*FLOOR, OFFICE+14*FLOOR
    east_s = lambda z: (EAST, south_lean(z))
    for y, x, z, top in ((NORTH, EAST, SOFFIT, n_low), (NORTH-nd, nx, n_low, n_top),
                         (NORTH, EAST, n_top, ROOF)):
        skin(m, east_s, fixed(EAST, y), z, top)
        skin(m, fixed(x, NORTH), fixed(INNER, NORTH), z, top)
    joints(m, EAST, 1, [(SOUTH, NORTH, SOFFIT, n_low), (SOUTH, NORTH-nd, n_low, n_top),
                        (SOUTH, NORTH, n_top, ROOF)], lambda y: SOFFIT+(y-SOUTH)/LEAN)
    if m.detail:
        for k in range(1, 9):
            x = INNER+(EAST-INNER)*k/9
            for z, top in ((SOFFIT, n_low), (n_low, n_top), (n_top, ROOF)):
                if x < nx or z != n_low:
                    m.wire((x, NORTH+.09, z), (x, NORTH+.09, top), .055, LINE)
    terraces(m, EAST, NORTH, nx, NORTH-nd, n_low, n_top, 3)
    # The penthouse steps back behind a roof terrace on the low slab.
    m.cap([(WEST, SOUTH), (OUTER, SOUTH), (OUTER, south_lean(DECK)), (INNER, south_lean(DECK)),
           (INNER, north_lean(DECK)), (WEST, north_lean(DECK))], DECK, "dedcd3")
    skin(m, fixed(INNER, NORTH), lean(INNER), DECK, ROOF)
    skin(m, lean(INNER), lean(OUTER), DECK, ROOF)
    high = parapet_at(north_lean(146.6))
    tip = north_lean(high)
    m.quad((WEST, north_lean(DECK), DECK), (WEST, SOUTH, DECK), (WEST, SOUTH, rail),
           (WEST, tip, high), SCREEN)
    m.quad((INNER, north_lean(DECK), DECK), (WEST, north_lean(DECK), DECK), (WEST, tip, high),
           (INNER, tip, high), SCREEN)
    m.quad((WEST, SOUTH, DECK), (OUTER, SOUTH, DECK), (OUTER, SOUTH, rail), (WEST, SOUTH, rail), SCREEN)
    m.quad((OUTER, SOUTH, DECK), (OUTER, south_lean(DECK), DECK), (OUTER, south_lean(rail), rail),
           (OUTER, SOUTH, rail), SCREEN)
    m.rail([(INNER, tip, high), (WEST, tip, high), (WEST, SOUTH, rail), (OUTER, SOUTH, rail),
            (OUTER, south_lean(rail), rail)], .2, RIM, 4)
    if m.detail:
        n = round((NORTH-SOUTH)/3.07)
        for i in range(1, n):
            y = SOUTH+(NORTH-SOUTH)*i/n
            if y < tip:
                m.wire((WEST-.09, y, DECK), (WEST-.09, y, parapet_at(y)), .06, STEEL)
    # A sloping glass crown encloses the pale roof and its machinery.
    foot, peak = south_lean(ROOF), south_lean(CROWN)
    m.cap([(INNER, foot), (EAST, foot), (EAST, NORTH), (INNER, NORTH)], ROOF, "dcdcd5")
    low = crown_at(NORTH)
    m.quad((INNER, foot, ROOF), (EAST, foot, ROOF), (EAST, peak, CROWN), (INNER, peak, CROWN), SCREEN)
    m.quad((EAST, foot, ROOF), (EAST, NORTH, ROOF), (EAST, NORTH, low), (EAST, peak, CROWN), SCREEN)
    m.quad((EAST, NORTH, ROOF), (INNER, NORTH, ROOF), (INNER, NORTH, low), (EAST, NORTH, low), SCREEN)
    m.quad((INNER, NORTH, ROOF), (INNER, foot, ROOF), (INNER, peak, CROWN), (INNER, NORTH, low), SCREEN)
    rim = [(INNER, peak, CROWN), (EAST, peak, CROWN), (EAST, NORTH, low), (INNER, NORTH, low)]
    m.rail(rim, .26, RIM, 4, True)
    for (p, q) in zip(rim, rim[1:]+rim[:1]):
        trusses(m, p[:2], q[:2], p[2], q[2], kick=peak-foot if p[1] == q[1] == peak else 0.)
    mechanical(m, 14.4, 19.5, ROOF, 13.2, 23, 4.3, "c9cbc8", vents=0)
    mechanical(m, 15.6, -3.6, ROOF, 15.5, 8.2, 5.1, metal("596a76"), vents=3)
    m.light(EAST, peak, CROWN+.3, 7.1, "ff7855", True)
    m.light(EAST, NORTH, low+.3, 6.1, "ff795c", True)
