"""Pupin Hall, brick and limestone above 120th Street, with its rooftop observatory."""
from math import cos, sin, pi
from art import ashlar, brick, clear_glass, glass, metal, standing_seam, warm

# X runs along 120th Street and Y points to the street. Z is measured from the
# north roadway, so the raised campus plaza meets the south front at PLAZA.
PLACE = dict(name="Pupin Hall", at=[-73.96141, 40.80996], angle=-28.9,
             group="attraction", replace=[[-1, 4, 50, 15], [31.2, 2.4, 6, 2.4]],
             clear=[[-1.1, 1.8, 56, 33.6]],
             view=[0, 0, 26, 18.2, 58, 14], detail=70, anchor=[-1.1, 1.3, 56])

W, E, N, S = -28.9, 26.7, 13.0, -6.5
MID, A, B = -3.4, -15.4, 13.0      # recessed south front between the wings
PLAZA, EAVE, SLOPE = 11, 43.4, .5
LEFT, RIGHT = -9.6, 7.35           # penthouse between the two hipped roofs

BRICK = brick("9f6e5e")
STONE = ashlar("e8dcc4")
TRIM = "ded4c1"
SPANDREL = "e4dfd3"
COPPER = standing_seam("83b5a4")
VERDIGRIS = metal("6fa995")
DOME = metal("638d86")
DARK = metal("3b3f40")
DECK = "a39c90"
PANE = glass("4d5c68")
ROOM = warm("bab5a6")  # pale blinds by day


def plan(e=0):
    """The footprint grown outward by e, corner for corner."""
    return [(W-e, S-e), (A+e, S-e), (A+e, MID-e), (B-e, MID-e),
            (B-e, S-e), (E+e, S-e), (E+e, N+e), (W-e, N+e)]


def pane(i, floor, side):
    return ROOM if (3*i*i+5*i+11*floor+7*side+2*i*floor) % 19 < 4 else PANE


def window(m, w, s, z, tint, trim=True, unit=False):
    w.panel(s, z, 1.5, 2.1, tint, .1)
    if m.detail:
        w.panel(s, z-.2, 1.85, .2, TRIM, .13)
        if trim:
            w.panel(s, z+2.1, 1.85, .28, TRIM, .13)
        w.panel(s, z+1.02, 1.5, .09, TRIM, .13)
        if unit:
            w.box(s, z+1.12, .8, .4, .45, "c9c8c2", .28)


def bays(m, w, places, side, base):
    """One column per bay: plain floors, a two-story arch, then the top floor."""
    for i, s in enumerate(places):
        for floor in range(6):
            if base == PLAZA and floor == 0 and side == 2 and 2 <= i <= 7:
                continue  # the glass lobby stands here
            window(m, w, s, 12.1+3.4*floor, pane(i, floor, side), floor > 0,
                   side < 5 and floor > 0 and (5*i+3*floor+side) % 7 < 3)
        window(m, w, s, 32.75, pane(i, 6, side), False)
        if m.detail:
            w.arch(s, 35.5, 2.1, 3.1, "b47c66", .06, 8)
            w.panel(s, 34.9, 1.5, .75, SPANDREL, .11)
            w.arch(s, 35.7, 1.5, 2.55, pane(i, 7, side), .11, 8)
            w.panel(s, 38.2, .34, .6, TRIM, .15)
        else:
            w.panel(s, 35.7, 1.5, 2.3, pane(i, 7, side))
        window(m, w, s, 39.75, pane(i, 8, side), False)
        if base < PLAZA:
            tint = pane(i, 9, side)
            if m.detail:
                w.arch(s, 7.2, 2.1, 3.1, "b47c66", .06, 8)
                w.arch(s, 7.4, 1.5, 2.55, tint, .11, 8)
                w.panel(s, 6.55, 1.5, .8, SPANDREL, .11)
                w.panel(s, 4.4, 1.5, 2.1, pane(i, 11, side), .11)
            else:
                w.panel(s, 7.4, 1.5, 2.3, tint)
                w.panel(s, 4.4, 1.5, 2.1, pane(i, 11, side))


def spread(a, b, n):
    return [a+(b-a)*(i+.5)/n for i in range(n)]


def facades(m):
    walls = m.walls(plan())
    wide = walls[6].length
    layout = {0: (spread(2.0, 11.5, 4), PLAZA), 2: (spread(.8, 27.6, 9), PLAZA),
              4: (spread(2.2, 11.7, 4), PLAZA), 5: (spread(2.8, 16.45, 4), 4),
              6: (spread(2.2, 11.7, 4)+spread(14.5, 41.3, 9)
                  + spread(wide-11.5, wide-2.0, 4), 4),
              7: (spread(2.8, 16.45, 4), 4)}
    for k, (places, base) in layout.items():
        bays(m, walls[k], places, k, base)
    # Limestone piers mark the corners of both wings, back and front.
    for k, spots in {0: (1, 12.5), 1: (1.55,), 3: (1.55,), 4: (1, 12.7),
                     5: (1, 18.25), 6: (1, 13.1, 42.7, wide-1), 7: (1, 18.25)}.items():
        for s in spots:
            w = walls[k]
            w.panel(s, 4 if k > 4 else PLAZA, 1.9, 38.3-(0 if k > 4 else 7), STONE, .07)


def bands(m):
    """String courses, the main cornice and its copper cresting."""
    for z, h, e in [(10.7, .5, .2), (14.72, .3, .16), (31.8, .5, .28), (38.95, .3, .16)]:
        if m.detail or z == 31.8:
            m.sides(plan(e), z, plan(e), z+h, TRIM)
            m.sides(plan(e), z+h, plan(), z+h+.03, TRIM)
            m.sides(plan(), z-.03, plan(e), z, TRIM)
    profile = [(0, 42.1), (.4, 42.35), (.4, 42.75), (.95, 43.05), (.95, 43.3)]
    if not m.detail:
        profile = [(0, 42.1), (.95, 43.05), (.95, 43.3)]
    for (e, z), (f, top) in zip(profile, profile[1:]):
        m.sides(plan(e), z, plan(f), top, TRIM)
    m.sides(plan(.95), 43.3, plan(.9), 43.8, VERDIGRIS)
    m.sides(plan(.9), 43.8, plan(.7), 43.8, VERDIGRIS)
    m.sides(plan(.7), 43.8, plan(.7), EAVE, VERDIGRIS)


def hip(m, side):
    """Equal-pitch copper roof over a wing and its half of the central bar."""
    e = .8
    wall, notch, cut = (W-e, A+e, LEFT) if side < 0 else (E+e, B-e, RIGHT)
    south, mid, north = S-e, MID-e, N+e
    half = abs(notch-wall)/2
    axis = (wall+notch)/2
    run = (north-mid)/2-half
    def p(x, y, d):
        return x, y, EAVE+SLOPE*d
    tip, fork = p(axis, south+half, half), p(axis, mid+half, half)
    peak = p(axis-side*run, mid+half+run, half+run)
    end = p(cut, mid+half+run, half+run)
    sw, se, inner = p(wall, south, 0), p(notch, south, 0), p(notch, mid, 0)
    nw, cs, cn = p(wall, north, 0), p(cut, mid, 0), p(cut, north, 0)
    faces = [(nw, sw, tip, fork, peak), (sw, se, tip), (se, inner, fork, tip),
             (inner, cs, end, peak, fork), (cn, nw, peak, end)]
    for face in faces:
        if side > 0:
            face = face[::-1]
        for i in range(1, len(face)-1):
            m.tri(face[0], face[i], face[i+1], COPPER)
    if m.detail:
        ridge = VERDIGRIS
        for a, b in [(sw, tip), (se, tip), (tip, fork), (fork, peak), (nw, peak), (peak, end)]:
            m.beam(a, b, .13, ridge, 4)


def dormer(m, x, y, dx, dy):
    """A window box facing dx,dy. Its copper cap runs back into the slope."""
    r = 1.05
    def at(s, d, z):
        return x-dx*d-dy*s, y-dy*d+dx*s, z
    z0, z1, z2 = EAVE+.7, 45.7, 46.15
    a, b, c, d = at(-r, 0, z0), at(r, 0, z0), at(r, 0, z1), at(-r, 0, z1)
    back = 3.4
    m.quad(a, b, c, d, VERDIGRIS)
    m.quad(b, at(r, back, z0), at(r, back, z1), c, VERDIGRIS)
    m.quad(at(-r, back, z0), a, d, at(-r, back, z1), VERDIGRIS)
    front, rear = at(0, .55, z2), at(0, back+.9, z2)
    m.tri(d, c, front, COPPER)
    m.quad(c, at(r, back, z1), rear, front, COPPER)
    m.quad(at(-r, back, z1), d, front, rear, COPPER)
    for s in (-.46, .46):
        m.quad(at(s-.36, -.04, z0+.35), at(s+.36, -.04, z0+.35),
               at(s+.36, -.04, z1-.12), at(s-.36, -.04, z1-.12), PANE)


def block(m, x0, x1, y0, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def penthouse(m):
    south, deck, top = -3.1, 47.15, 48.2
    ring = [(LEFT, south), (RIGHT, south), (RIGHT, N), (LEFT, N)]
    inner = [(LEFT+.4, south+.4), (RIGHT-.4, south+.4), (RIGHT-.4, N-.4), (LEFT+.4, N-.4)]
    m.prism(ring, EAVE-.3, top, BRICK, cap=False)
    m.cap(ring, top, TRIM, [inner])
    m.prism(inner[::-1], deck, top, BRICK, cap=False)
    m.cap(inner, deck, DECK)
    front = m.wall((LEFT, south), (RIGHT, south))
    front.box(front.length/2, 47.45, front.length+.7, .5, .4, VERDIGRIS, .2)
    for i, s in enumerate(spread(1, 15.95, 5)):
        window(m, front, s, 44.75, pane(i, 10, 2))
    rear = m.wall((RIGHT, N), (LEFT, N))
    for i, s in enumerate(spread(1, 15.95, 5)):
        window(m, rear, s, 44.85, pane(i, 10, 6))
    # The observatory story, with the open telescope terrace east of the dome.
    block(m, -9.1, -4.9, -2.6, 3.6, deck, 50.1, BRICK, VERDIGRIS)
    block(m, -4.9, 6.85, -2.6, -2.2, deck, 49.7, BRICK, TRIM)
    block(m, 6.45, 6.85, -2.2, 1.4, deck, 49.7, BRICK, TRIM)
    n = 32 if m.detail else 16
    x, y, r = -1.1, 1.27, 3.62
    m.column(x, y, deck, r-.05, 4.1, BRICK, n, cap=False)
    m.column(x, y, 51.05, r+.14, .3, DOME, n)
    m.dome(x, y, 51.3, r, 3.62, DOME, n, 8 if m.detail else 5)
    if m.detail:
        # A raised shutter follows the dome from the south rim past the crown.
        rail = [(-(r+.09)*cos(pi*i/16), 51.3+(r+.09)*sin(pi*i/16)) for i in range(11)]
        for (a, z), (b, top) in zip(rail, rail[1:]):
            m.quad((x-.62, y+a, z), (x+.62, y+a, z), (x+.62, y+b, top), (x-.62, y+b, top), VERDIGRIS)
        for s in (-.62, .62):
            m.rail([(x+s, y+a, z+.03) for a, z in rail], .08, DARK, 4)
        m.column(4.7, -.3, deck, 1.35, 1.9, "deddd5", 14, cap=False)
        m.dome(4.7, -.3, deck+1.9, 1.35, 1.25, "e9e8e2", 14, 4)
    # Copper stair roof and the cooling units on the north deck.
    block(m, -8.2, -5.1, 4.1, 8.1, deck, 48.9, BRICK)
    m.prism([(-8.4, 3.9), (-4.9, 3.9), (-4.9, 8.3), (-8.4, 8.3)], 48.9, 49.8, COPPER,
            roof=[(-6.7, 5.5), (-6.6, 5.5), (-6.6, 6.7), (-6.7, 6.7)])
    block(m, 3, 6.1, 4, 11.6, deck, 50.3, "b9b6ad")
    if m.detail:
        for i in range(4):
            for j in range(2):
                m.column(3.8+1.5*j, 5+1.87*i, 50.3, .6, .16, DARK, 10)


def lobby(m):
    """Dark glass entrance on the raised plaza."""
    lip = [(W, -14.8), (E, -14.8), (E, S), (B, S), (B, MID), (A, MID), (A, S), (W, S)]
    m.prism(lip, -1.5, PLAZA, STONE, cap="9a7466")
    for x0, x1, y0 in ((-6, 3.2, -9.3), (3.2, 9.4, -7.65)):
        block(m, x0, x1, y0, MID, PLAZA, 13.85, glass("38424a"))
        block(m, x0-.15, x1+.15, y0-.65, MID, 13.85, 14.65, DARK, "b9b4ab")
        if m.detail:
            count = round((x1-x0)/1.55)
            for i in range(count+1):
                m.box(x0+(x1-x0)*i/count, y0-.05, PLAZA, .12, .14, 2.85, DARK, top=False, bottom=False)
    for x0, x1 in ((-21.5, -10.3), (8.2, 19.2)):
        block(m, x0, x1, -14.4, -10.3, PLAZA, PLAZA+.55, "8d6a5c", "6f8f5c")
    door = m.wall((-6, -9.3), (3.2, -9.3))
    door.panel(4.6, PLAZA+.05, 3, 2.3, ROOM, .06)
    m.light(-1.4, -10.6, PLAZA+2, 6, "ffc47d")


def terrace(m):
    """The low stone base projects toward the sidewalk on 120th Street."""
    block(m, W, E, N, 18.8, -1.6, 3.7, STONE, DECK)
    front = m.wall((E, 18.8), (W, 18.8))
    front.box(front.length/2, 3.4, front.length, .3, .5, TRIM, .1)
    for i, s in enumerate(spread(1.5, front.length-1.5, 17)):
        front.panel(s, .4, 1.7, 2.2, pane(i, 11, 6), .06)


def skybridge(m):
    """Arched glass bridge from the ninth-floor level to the building east."""
    x0, x1, y0, y1 = E, 35.3, -.55, 3.2
    block(m, x0, x1, y0, y1, 32.3, 32.7, TRIM)
    m.box((x0+x1)/2, (y0+y1)/2, 32.0, x1-x0, y1-y0, .3, TRIM, top=False)
    block(m, x0, x1, y0+.1, y1-.1, 32.7, 35.9, clear_glass("9cc3c6"))
    block(m, x0, x1, y0-.1, y1+.1, 35.9, 36.3, TRIM)
    if m.detail:
        for y in (y0, y1):
            for i in range(8):
                m.box(x0+(x1-x0)*(i+.5)/8, y, 32.7, .12, .16, 3.2, TRIM, top=False, bottom=False)
            arc = [(x0+(x1-x0)*i/8, y, 31.9-1.7*(1-sin(pi*i/8))) for i in range(9)]
            m.rail(arc, .13, TRIM, 4)
            for a in arc[1:-1]:
                m.beam(a, (a[0], y, 32.1), .07, TRIM, 4)


def build(m):
    m.prism(plan(), -1.6, 42.2, BRICK, cap=False)
    facades(m)
    bands(m)
    for side in (-1, 1):
        hip(m, side)
    penthouse(m)
    lobby(m)
    terrace(m)
    skybridge(m)
    for x, y, dx, dy in [(-22.2, -5.4, 0, -1), (-13, -2.3, 0, -1), (-22.2, 11.9, 0, 1),
                         (-13.6, 11.9, 0, 1), (-27.8, -.4, -1, 0), (-27.8, 6.9, -1, 0),
                         (19.9, -5.4, 0, -1), (11, -2.3, 0, -1), (19.9, 11.9, 0, 1),
                         (11.5, 11.9, 0, 1), (25.6, -.4, 1, 0), (25.6, 6.7, 1, 0)]:
        if m.detail:
            dormer(m, x, y, dx, dy)
        else:
            m.box(x-1.7*dx, y-1.7*dy, 44.1, 2.1+1.3*abs(dx), 2.1+1.3*abs(dy), 1.9, VERDIGRIS, bottom=False)
    for x, y in ((-27, -2.6), (-27, 9.4), (-16.8, 9.4), (14.9, 9.1)):
        m.box(x, y, 44.4, 1.1, 1.5, 4, BRICK, top=DARK, bottom=False)
    for x in (-16.6, 15):
        m.box(x, 4.7, 46.9, 3.2, 1.7, 2.1, "9d9d93", bottom=False)
