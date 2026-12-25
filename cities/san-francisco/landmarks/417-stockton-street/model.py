"""417 Stockton Street, an eight-storey 1907 hotel beside the Stockton Tunnel.

Metres in a frame turned to the lot. The origin is the middle of the Stockton
Street wall: +X runs east to the street, +Y north to the tunnel, so the long
building stretches along -X. See source.json for measurements.
"""
from math import cos, pi, sin

from art import clay, glass, leaf, lit, metal, warm, window

OUTLINE = [(0, -6.0), (0, 6.05), (-7.47, 6.05), (-7.47, 4.36), (-15.56, 4.36),
           (-15.56, 6.05), (-23.6, 6.05), (-23.6, 4.15), (-33.4, 4.15), (-33.4, 5.95),
           (-38.04, 5.95), (-38.04, 1.43), (-40.04, -.93), (-41.9, -.94), (-41.9, -6.0)]

PLACE = dict(name="417 Stockton Street", at=[-122.4071683, 37.7898383], angle=8.44,
             group="building", order=60, view=[-14, 0, 16, 19.35, 54, -50], detail=54,
             replace=[[[-41.6, -5.7], [-.3, -5.7], [-.3, 4.1], [-37.7, 4.1], [-37.7, 1.4],
                       [-39.9, -1.2], [-41.6, -1.2]]])

GREY, GREY_LIGHT, SILL = "878a90", "94979c", "c4c3bf"
CREAM, CREAM_LIGHT, CREAM_SHADE = "e9e2cf", "f2ecdc", "cfc7b2"
TILE, TILE_EDGE, MAROON, SOFFIT = "b9b4aa", "a9a59c", "8d4353", "55575c"
FRAME, IRON, GREEN, WHITE = "2b2d30", "5a5c60", "24594a", "f0ede4"
DARK, BLIND, BAYFRAME = glass("45525c"), glass("a7a593"), "d9d7d0"
TILE_SLOPE = "aeaaa1"
PLANT, POT = leaf("5d7f4a"), "b5714c"

SILLS = (9.7, 12.75, 15.9, 19.1, 22.3, 25.55)   # floors three to eight
DECK, FOOT = 29.2, -3.0
BAYS = (-31.9, -27.2, -22.4, -18.3, -14.1)      # centres of the south bay windows
FRONT = (-3.4, 0., 3.4)

# Occupied rooms: street (floor, bay), south bays (floor, bay), punched windows.
STREET_ROOMS = {(0, 2), (1, 0), (2, 1), (3, 2), (5, 0)}
BAY_ROOMS = {(0, 1), (1, 3), (2, 0), (2, 4), (3, 2), (4, 1), (5, 3), (4, 4)}
SIDE_ROOMS = {(1, 1), (3, 0), (4, 1), (5, 4)}


def slab(w, a, b, lo, hi, out, tint, faces="lrtb", back=0.):
    """A block standing off a wall, without the hidden rear."""
    m, p = w.model, w.pt
    m.quad(p(a, lo, out), p(b, lo, out), p(b, hi, out), p(a, hi, out), tint)
    if "l" in faces:
        m.quad(p(a, lo, back), p(a, lo, out), p(a, hi, out), p(a, hi, back), tint)
    if "r" in faces:
        m.quad(p(b, lo, out), p(b, lo, back), p(b, hi, back), p(b, hi, out), tint)
    if "t" in faces:
        m.quad(p(a, hi, out), p(b, hi, out), p(b, hi, back), p(a, hi, back), tint)
    if "b" in faces:
        m.quad(p(a, lo, back), p(b, lo, back), p(b, lo, out), p(a, lo, out), tint)


def room(n):
    return warm("b59f78") if n % 2 else window("a99a7d")


def eave(m, w, a, b, crest, drop, reach):
    """Pale tiled skirt with a maroon edge, carried on brackets."""
    p, low = w.pt, 28.32
    m.quad(p(a, drop, reach), p(b, drop, reach), p(b, crest, .06), p(a, crest, .06), TILE_SLOPE)
    m.quad(p(a, low, reach), p(b, low, reach), p(b, drop, reach), p(a, drop, reach), MAROON)
    m.quad(p(a, low, 0), p(b, low, 0), p(b, low, reach), p(a, low, reach), SOFFIT)
    for s, flip in ((a, False), (b, True)):
        r = [p(s, low, 0), p(s, low, reach), p(s, drop, reach), p(s, crest, .06)]
        m.quad(*(r[::-1] if flip else r), TILE_EDGE)
    step = .95 if m.detail else 2.85
    n = round((b-a)/step)
    for i in range(n):
        s = a+(b-a)*(i+.5)/n
        slab(w, s-.12, s+.12, 27.98, low, reach-.25, GREY_LIGHT, "lrb")
    if m.detail:
        slab(w, a, b, 28.56, 28.66, reach+.05, TILE_EDGE, "lrtb", reach)


def sash(w, s, z, wide, high, lit_as=None, frame=FRAME, sill=True, blind=False):
    m = w.model
    w.panel(s, z, wide, high, frame, .03)
    pane = lit_as or DARK
    w.panel(s, z+.1, wide-.2, high-.2, pane, .06)
    if m.detail:
        if blind and not lit_as:
            w.panel(s, z+high*.5, wide-.2, high*.5-.1, BLIND, .075)
        w.panel(s, z+high*.5-.04, wide-.12, .09, frame, .1)
    if sill:
        if m.detail:
            slab(w, s-wide/2-.12, s+wide/2+.12, z-.16, z, .16, SILL)
        else:
            w.panel(s, z-.16, wide+.24, .16, SILL, .08)


def street_window(w, y, f, bay):
    """Wide middle sash between two narrow ones."""
    m, s, z, high = w.model, y+6.0, SILLS[f], 2.1
    on = (f, bay) in STREET_ROOMS
    w.panel(s, z, 2.35, high, FRAME, .03)
    for k, (off, wide) in enumerate(((-.84, .46), (0, .98), (.84, .46))):
        pane = room(f+bay) if on and (k == 1 or f % 2) else DARK
        w.panel(s+off, z+.12, wide, high-.24, pane, .06)
        if m.detail:
            if pane is DARK and (f*2+bay+k) % 5 < 3:
                w.panel(s+off, z+1.08, wide, .9, BLIND, .075)
            w.panel(s+off, z+1.03, wide, .08, FRAME, .09)
    if m.detail:
        slab(w, s-1.2, s-1.1, z, z+high, .1, FRAME, "lr")
        slab(w, s+1.1, s+1.2, z, z+high, .1, FRAME, "lr")
    if 0 < f < 5:
        slab(w, s-1.33, s+1.33, z-.17, z, .17, SILL, "lrtb" if m.detail else "t")


def iron_box(m, w, a, b, z, far, tint=IRON, bars=0, tall=.9):
    """Small balcony: a thin deck and an open rail on three sides."""
    p, near = w.pt, .04
    slab(w, a, b, z-.1, z, far, tint, "lrtb", near)
    for h in ((.45, tall) if m.detail else (tall,)):
        path = [p(a, z+h, near), p(a, z+h, far), p(b, z+h, far), p(b, z+h, near)]
        for u, v in zip(path, path[1:]):
            m.wire(u, v, .032, tint)
    if m.detail and bars:
        for j in range(bars+1):
            s = a+(b-a)*j/bars
            m.wire(p(s, z, far), p(s, z+tall, far), .017, tint)
        for s in (a, b):
            m.wire(p(s, z, (near+far)/2), p(s, z+tall, (near+far)/2), .017, tint)


def greenery(m, w, a, b, z, out):
    n = 4 if m.detail else 1
    step = (b-a)/n
    for i in range(n):
        s = a+step*(i+.5)
        x, y = w.xy(s, out)
        if m.detail:
            m.ellipsoid(x, y, z+.32, .2, step*.52, .3+.06*(i % 2), PLANT, 6, 3)
        else:
            m.box(x, y, z, .3, step*.9, .55, PLANT, bottom=False)


def fire_escape(m, w):
    a, b, far = 4.65, 7.35, 1.1
    levels = (4.65,)+SILLS
    for i, z in enumerate(levels):
        tint = CREAM_SHADE if i == 0 else IRON
        reach = far+.15 if i == 0 else far
        iron_box(m, w, a, b, z+.02, reach, tint, 9)
        if i < len(levels)-1:
            up, rung = levels[i+1], CREAM_SHADE if i == 0 else "85868a"
            for off in ((.42, .92) if m.detail else (.7,)):
                m.wire(w.pt(a+.75, z, off), w.pt(b-.7, up, off), .05, rung)
            if m.detail:
                for j in range(1, 11):
                    s, t = a+.75+(b-a-1.45)*j/11, z+(up-z)*j/11
                    m.wire(w.pt(s, t, .42), w.pt(s, t, .92), .032, rung)
                m.wire(w.pt(a+.6, z+.85, .95), w.pt(b-.85, up+.75, .95), .02, IRON)
    # The last ladder bends round the eave and hooks over the parapet.
    for s in (b-.75, b-.35):
        path = [w.pt(s, 25.6, 1.05), w.pt(s, 28.0, 1.25), w.pt(s, 31.5, 1.2),
                w.pt(s, 31.5, -.9), w.pt(s, 30.1, -.95)]
        for u, v in zip(path, path[1:]):
            m.wire(u, v, .035, "8f9195")
    if m.detail:
        for j in range(1, 14):
            z = 25.7+j*.42
            m.wire(w.pt(b-.75, z, 1.22), w.pt(b-.35, z, 1.22), .022, "8f9195")


def awning(m, w, a, b):
    """Striped canvas, kept blank."""
    p, wall, lip = w.pt, .1, 1.2
    n = max(3, round((b-a)/.2)) if m.detail else max(3, round((b-a)/.45))
    n += 1-n % 2
    for i in range(n):
        s, t = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        tint = WHITE if i % 2 else GREEN
        m.quad(p(s, 2.72, lip), p(t, 2.72, lip), p(t, 3.62, wall), p(s, 3.62, wall), tint)
        m.quad(p(s, 2.45, lip), p(t, 2.45, lip), p(t, 2.72, lip), p(s, 2.72, lip), tint)
    m.quad(p(a, 2.47, wall), p(b, 2.47, wall), p(b, 2.47, lip), p(a, 2.47, lip), "9aa59a")
    m.quad(p(a, 2.45, wall), p(a, 2.45, lip), p(a, 2.72, lip), p(a, 3.62, wall), GREEN)
    m.quad(p(b, 2.45, lip), p(b, 2.45, wall), p(b, 3.62, wall), p(b, 2.72, lip), GREEN)


def lower_floors(m, w):
    """Cream street front: plain ground floor and the tall dining room above."""
    full = w.length
    slab(w, 0, full, FOOT, 4.2, .1, CREAM, "lr")
    slab(w, 0, full, 4.2, 4.42, .24, CREAM_LIGHT)
    slab(w, 0, full, 4.42, 8.75, .08, CREAM, "lr")
    # Main cornice under a narrow strip of grey roof tiles.
    slab(w, -.02, full+.02, 8.75, 9.05, .22, CREAM_SHADE, "lrb")
    slab(w, -.04, full+.04, 9.05, 9.45, .62, CREAM_LIGHT)
    p = w.pt
    for a, b in ((-.04, 1.25), (3.85, 4.6), (7.4, 8.1), (10.75, full+.04)):
        m.quad(p(a, 9.47, .66), p(b, 9.47, .66), p(b, 9.98, .04), p(a, 9.98, .04), clay("77797d"))
        for s, flip in ((a, 0), (b, 1)):
            r = [p(s, 9.47, .04), p(s, 9.47, .66), p(s, 9.98, .04)]
            m.tri(*(r[::-1] if flip else r), "686a6e")
    # One broad window on the south side, three together on the north.
    for i, (a, b) in enumerate(((1.35, 3.2), (4.85, 6.65), (6.85, 8.65), (8.85, 10.65))):
        mid = (a+b)/2
        if m.detail:
            slab(w, a-.1, b+.1, 5.35, 8.35, .16, CREAM_LIGHT, "lrtb", .08)
            w.panel(mid, 4.6, b-a-.1, .55, CREAM_SHADE, .1)
        w.panel(mid, 5.45, b-a, 2.8, glass("4a4844"), .18)
        if i in (0, 2):
            w.panel(a+(b-a)*.25, 5.55, (b-a)*.42, 1.85, warm("c19a66"), .2)
        if m.detail:
            w.panel(mid, 7.45, b-a, .1, CREAM_LIGHT, .22)
            w.panel(mid, 5.45, .06, 2.8, CREAM_LIGHT, .23)
    for s in (.5, 4.05, 11.5):
        slab(w, s-.33, s+.33, 4.42, 8.75, .22, CREAM_LIGHT, "lr", .08)
        if m.detail:
            slab(w, s-.42, s+.42, 8.15, 8.45, .32, CREAM_LIGHT, "lrtb", .22)
            w.panel(s, 4.95, .34, 3.0, CREAM_SHADE, .24)
    if m.detail:
        for i in range(30):       # scalloped brackets beneath the cornice
            s = full*(i+.5)/30
            slab(w, s-.09, s+.09, 8.82, 9.05, .5, CREAM_SHADE, "lrb", .22)
        for i in range(44):
            w.panel(full*(i+.5)/44, 4.24, .13, .12, CREAM_SHADE, .26)
    # Pavement level: two planted windows, menu case, glazed entrance.
    for s, wide in ((1.95, 2.0), (4.95, 1.25), (7.4, 1.2)):
        w.panel(s, .75, wide, 2.1, glass("38423f"), .12)
    w.panel(9.0, -.05, 1.8, 2.6, warm("b8986a"), .12)
    if m.detail:
        for s in (8.1, 9.0, 9.9):
            slab(w, s-.05, s+.05, -.05, 2.55, .18, CREAM_LIGHT, "lr", .1)
        w.panel(6.15, 1.1, .5, .8, "8e8c86", .16)
    awning(m, w, .85, 3.05)
    awning(m, w, 4.25, 5.65)
    awning(m, w, 6.75, 10.35)
    for s in (6.2, 10.75):
        x, y = w.xy(s, .24)
        m.box(x, y, 2.75, .24, .34, .34, lit("ffc98c"))
    x, y, z = w.pt(8.6, 2.3, 1.3)
    m.light(x, y, z, 4.2, "ffbf84")
    pots = ((.55, .3), (1.25, .42), (2.0, .34), (2.7, .4), (3.45, .3), (4.2, .36),
            (4.95, .4), (5.75, .32), (6.5, .28), (10.95, .42))
    for i, (s, r) in enumerate(pots if m.detail else pots[1::4]):
        x, y = w.xy(s, .65)
        m.column(x, y, 0, r*.72, .42, POT if i % 3 else "6f7772", 6, r)
        m.ellipsoid(x, y, .42+r*1.3, r*1.15, r*1.15, r*(1.6+.4*(i % 2)), PLANT, 6, 4)


def street_front(m):
    w = m.wall((0, -6.0), (0, 6.05))
    for f in range(6):
        for bay, y in enumerate(FRONT):
            street_window(w, y, f, bay)
    lower_floors(m, w)
    # Iron planter balconies on floors three and eight.
    for y in (FRONT[0], FRONT[2]):
        s = y+6
        iron_box(m, w, s-1.25, s+1.25, 9.6, .6, IRON, 8, .6)
        greenery(m, w, s-1.1, s+1.1, 9.62, .38)
    iron_box(m, w, .75, 11.3, 25.45, .85, "4a4c50", 30, .75)
    for a, b in ((1.3, 3.9), (8.1, 10.8)):
        greenery(m, w, a, b, 25.46, .5)
    if m.detail:
        for i in range(19):       # stepped corbels under the top balcony
            s = 1.0+10.05*i/18
            slab(w, s-.13, s+.13, 24.75, 25.35, .42, GREY_LIGHT, "lrb")
            slab(w, s-.07, s+.07, 24.5, 24.75, .22, GREY_LIGHT, "lrb")
    else:
        slab(w, .85, 11.2, 24.75, 25.35, .4, GREY_LIGHT, "lrb")
    eave(m, w, .5, w.length, 29.45, 28.62, 1.05)
    fire_escape(m, w)
    # Blank projecting sign on two brackets.
    x, y = w.xy(.32, .72)
    m.box(x, y, 10.7, 1.0, .26, 11.3, GREEN)
    for z in (11.0, 21.6):
        m.box(.13, y, z, .3, .14, .14, FRAME)
    if m.detail:
        for z in (10.7, 21.92):
            m.box(x, y, z, 1.06, .32, .08, FRAME)


def south_side(m):
    w = m.wall((-41.9, -6.0), (0, -6.0))
    for i, x in enumerate(BAYS):
        ring = [(x-1.5, -6.0), (x-.72, -6.95), (x+.72, -6.95), (x+1.5, -6.0)]
        m.prism(ring, 8.8, 28.32, GREY, cap=False, bottom=True)
        faces = [m.wall(ring[k], ring[k+1]) for k in range(3)]
        for f, z in enumerate(SILLS):
            on = (f, i) in BAY_ROOMS
            for k, face in enumerate(faces):
                wide = face.length-(.34 if k == 1 else .38)
                paint = room(f+i) if on and k != (f % 2)*2 else None
                face.panel(face.length/2, z+.1, wide, 2.0, BAYFRAME, .03)
                face.panel(face.length/2, z+.22, wide-.24, 1.76, paint or DARK, .05)
                if m.detail:
                    face.panel(face.length/2, z+1.08, wide-.2, .08, BAYFRAME, .08)
                    slab(face, 0, face.length, z-.18, z+.02, .1, GREY_LIGHT, "tb")
                    slab(face, 0, face.length, z+2.3, z+2.42, .14, GREY_LIGHT, "tb")
                elif k == 1:
                    face.panel(face.length/2, z-.16, face.length, .14, GREY_LIGHT, .04)
    # Punched windows: x, width, height, offset from the floor line, first floor.
    columns = ((-36.4, 1.0, 1.9, .1, 0), (-16.2, .55, 1.2, .6, 0), (-11.4, 1.0, 1.9, -1.45, 1),
               (-8.4, 1.15, 1.9, .1, 2), (-6.45, .55, 1.15, .6, 2))
    for c, (x, wide, high, off, first) in enumerate(columns):
        for f in range(first, 6):
            on = room(f+c) if (f, c) in SIDE_ROOMS else None
            sash(w, x+41.9, SILLS[f]+off, wide, high, on,
                 BAYFRAME if wide > .8 else FRAME, True, (f+c) % 3 == 0)
    # Painted sign field, left blank inside its green border.
    slab(w, 36.9, 40.6, 20.6, 27.0, .05, WHITE, "lrtb")
    for lo in (20.72, 26.8):
        w.panel(38.75, lo, 3.46, .08, GREEN, .075)
    for s in (37.06, 40.44):
        w.panel(s, 20.72, .08, 6.16, GREEN, .075)
    eave(m, w, .4, 40.1, 29.92, 28.62, 1.25)


def courts(m):
    """Plain light courts and the stepped back wall."""
    walls = m.walls(OUTLINE)
    picks = ((3, 2, 0), (7, 3, 0), (10, 1, 0), (11, 1, 0), (12, 1, 0), (13, 1, 0))
    for k, n, _ in picks:
        w = walls[k]
        for j in range(n):
            for f in range(6):
                on = room(f) if (f*3+j*2+k) % 11 == 0 else None
                sash(w, w.length*(j+.5)/n, SILLS[f]+.15, 1.05, 1.8, on, BAYFRAME, m.detail)


def rooftop(m):
    m.cap(OUTLINE, DECK, "a39f97")
    # Low parapets, with the raised front and its corner piers.
    for i, (a, b) in enumerate(zip(OUTLINE, OUTLINE[1:]+OUTLINE[:1])):
        if i == 0:
            continue
        w = m.wall(a, b)
        top = 29.92
        m.quad(w.pt(0, DECK, -.4), w.pt(0, top, -.4), w.pt(w.length, top, -.4),
               w.pt(w.length, DECK, -.4), TILE_EDGE)
        m.quad(w.pt(0, top, 0), w.pt(w.length, top, 0), w.pt(w.length, top, -.4),
               w.pt(0, top, -.4), TILE)
        m.quad(w.pt(0, DECK, 0), w.pt(w.length, DECK, 0), w.pt(w.length, top, 0),
               w.pt(0, top, 0), GREY)
    m.box(-.35, .02, DECK-.05, .7, 9.2, 1.4, GREY_LIGHT, top=TILE, bottom=False)
    m.box(-.36, .02, 30.5, .84, 9.2, .14, TILE)
    m.box(-.42, -.2, DECK, 1.0, 1.5, 1.62, GREY_LIGHT, top=TILE, bottom=False)
    for y in (-5.28, 5.33):
        m.box(-.76, y, 28.32, 1.56, 1.48, 2.5, GREY, bottom=False)
        r = [(-1.62, y-.82), (.1, y-.82), (.1, y+.82), (-1.62, y+.82)]
        m.prism(r, 30.82, 30.94, TILE, bottom=True)
        tip = [(-.76+dx, y+dy) for dx, dy in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))]
        m.prism(r, 30.94, 31.3, TILE, roof=tip)
    if m.detail:
        for y in (-2.7, 2.35):
            m.quad((.015, y-.5, 29.6), (.015, y+.5, 29.6), (.015, y+.5, 30.35),
                   (.015, y-.5, 30.35), TILE_EDGE)
    # Lift house and the long raised skylights, placed from roof returns.
    m.box(-9.0, -2.9, DECK, 3.1, 3.3, 2.65, "b9b7b0", bottom=False)
    m.box(-9.0, -2.9, 31.85, 3.35, 3.55, .16, TILE)
    m.box(-8.3, -2.2, 32.0, .7, .7, .5, metal("a5a8a8"), bottom=False)
    for x0, x1, top in ((-32.1, -23.9, 30.6), (-21.3, -15.5, 30.8)):
        m.box((x0+x1)/2, -.3, DECK, x1-x0, 1.3, top-DECK-.25, "c4c2bb", top=False, bottom=False)
        ring = [(x0, -.95), (x1, -.95), (x1, .35), (x0, .35)]
        ridge = [(x0+.3, -.35), (x1-.3, -.35), (x1-.3, -.25), (x0+.3, -.25)]
        m.prism(ring, top-.25, top, glass("9fb0b4"), roof=ridge)
        if m.detail:
            n = round((x1-x0)/1.2)
            for j in range(1, n):
                x = x0+(x1-x0)*j/n
                m.box(x, -.3, top-.3, .07, 1.36, .12, "d7d5ce", bottom=False)
    m.box(-18.5, 1.4, DECK, 2.1, .7, 1.4, "bdbbb4", bottom=False)
    # Ducts and units crowd the back corner.
    m.box(-36.5, -1.9, DECK, 1.3, 1.3, 1.6, metal("aeb1b0"), bottom=False)
    m.box(-35.4, -1.1, DECK, 1.1, 1.2, 1.3, metal("bbbdba"), bottom=False)
    m.box(-38.9, -1.9, DECK, .55, 4.3, 1.25, metal("9fa3a3"), .75, bottom=False)
    m.box(-41.0, -1.45, DECK, .7, .9, 2.5, metal("b3b5b2"), bottom=False)
    m.box(-38.4, -3.7, DECK, .8, .8, 2.3, metal("b3b5b2"), bottom=False)
    # Pole with a plain cloth. The flag reading of these returns is an estimate.
    m.column(-34.8, -4.6, DECK, .07, 6.4, "d8d8d4", 5)
    cloth = [(-34.75, -4.5), (-34.2, -3.4), (-34.1, -2.3), (-33.6, -1.4)]
    for (ax, ay), (bx, by) in zip(cloth, cloth[1:]):
        q = [(ax, ay, 33.7), (bx, by, 33.7), (bx, by, 35.4), (ax, ay, 35.4)]
        m.quad(*q, "d9d6cc")
        m.quad(*[(x-.02, y+.01, z) for x, y, z in q[::-1]], "d9d6cc")
    if m.detail:
        for x, y, h in ((-14.6, 1.7, 1.2), (-16.6, -3.7, 1.05), (-25.5, -3.8, .8),
                        (-24.5, 1.6, .75), (-23.1, .2, .85), (-4.3, -.6, .9), (-6.3, 1.2, .6)):
            m.column(x, y, DECK, .22, h, metal("a4a7a6"), 7)
            m.column(x, y, DECK+h, .32, .16, metal("8d9190"), 7)
        for y in (-3.5, 2.9):
            m.box(-4.6, y, DECK, .7, .9, .55, metal("b5b7b4"), bottom=False)


def build(m):
    # The street and south walls are cream only at the front, grey elsewhere.
    m.prism(OUTLINE, FOOT, DECK, GREY, cap=False)
    street_front(m)
    south_side(m)
    courts(m)
    rooftop(m)
