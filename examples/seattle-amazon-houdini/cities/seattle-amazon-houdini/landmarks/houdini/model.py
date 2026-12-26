"""Amazon Houdini, the Troy Block in Seattle's South Lake Union.

Two separate L-shaped glass towers around a courtyard, over the kept brick
fronts of the 1927 Troy Laundry and the 1925 Boren Investment warehouse.
Thomas Street is on the negative Y side and Fairview Avenue on positive X.
Z = 0 is the courtyard, 27.5 m in the 2021 federal lidar.
"""
from zlib import crc32

from art import ashlar, brick, glass, leaf, metal, warm

PLACE = dict(
    name="Amazon Houdini",
    at=[-122.33509974, 47.62143983],
    angle=0.2,
    group="attraction",
    view=[2, -4, 20, 17.95, 60, -40],
    detail=90,
    replace=[
        [[-46.2, 19.2], [-9.5, 19.2], [-9.5, 25], [9.2, 25], [9.2, -2], [18, -2], [18, -5.5], [41.4, -5.5],
         [42.2, 10], [42.2, 52], [0.5, 52], [-9.5, 55.7], [-46.2, 55.7]],
        [[-42.9, 8.5], [-42.9, -51.3], [-2.5, -51.3], [-2.5, -54.4], [44, -54.4], [44, -37], [45.7, -37],
         [45.7, -25], [44, -25], [44, 6], [42.4, 6], [41.4, -5.5], [6.7, -5.5], [6.7, -18.7], [-9.4, -18.7],
         [-9.4, 8.5]],
    ],
    lot=dict(ground=[[-47.4, -55.8], [47, -55.8], [47, 53.2], [-8.4, 53.2], [-8.4, 56.9], [-47.4, 56.9]],
             surface="plaza"),
)

PANE = "3a5263"
CLEAR, ROOM = glass(PANE), warm(PANE)
DARK = glass("263541")
DEEP = glass("1d2932")
MULLION = metal("67747d")
SILVER = metal("b9c0c4")
ROOF = "d3d5d2"
SCREEN = metal("d5d9da")
SOFFIT = "b9bdbd"
EQUIPMENT = metal("a3a9ab")
SEDUM = "858a45"
BRICK = brick("9c4636")
TRIM = ashlar("e8e2d5")
CONCRETE = ashlar("a7a398")
SASH = glass("46565a")
SASH_LIT = warm("46565a")
STEEL = "2e3a37"
PAVING = "b5b3ac"
WOOD = "94694b"

SOUTH_TOP, NORTH_TOP = 47.0, 50.6
LEDGE = 14.8                          # underside of the towers over the laundry
LOW = 9.3                             # laundry roof behind its parapets


def blend(a, b, t):
    return "".join("%02x" % round(int(a[i:i+2], 16) * (1-t) + int(b[i:i+2], 16) * t) for i in (0, 2, 4))


def levels(z0, z1, top):
    """Floors counted down from the roof, so every face shares the same lines."""
    out, z, n = [], top, 0
    while z > z0 + .5:
        low = max(z0, z - 4)
        if low < z1 - .5:
            out.append((low, min(z, z1), n))
        z, n = z - 4, n + 1
    return out


def facade(m, a, b, z0, z1, top, skin, key):
    """Curtain wall with one spandrel band and one strip of windows a floor."""
    m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), CLEAR)
    w = m.wall(a, b)
    bays = max(1, round(w.length / 3.05))
    step = w.length / bays
    for low, high, n in levels(z0, z1, top):
        t = min(1, n / 9)
        if skin == "red":
            tint, share = metal(blend("75686a", "963c33", min(1, t * 1.25))), .47
        elif skin == "bronze":
            tint, share = metal(blend("6a6766", "7c4b3b", t)), .47
        else:
            tint, share = DARK, .34
        sill = low + 4 * share
        # The colored band sits above each window strip, up to the next floor.
        if high - low > 1.9:
            w.panel(w.length / 2, high - 4 * share, w.length, 4 * share, tint, .06)
            head = high - 4 * share
            if head - low > 1:
                for i in range(bays):
                    room = crc32(f"{key}/{n}/{i // 2}".encode()) % 100
                    seat = crc32(f"{key}/{n}/{i}/desk".encode()) % 100
                    if room < 27 and seat < 72:
                        w.panel((i + .5) * step, low + .12, step - .26, head - low - .24, ROOM, .05)
                if m.detail:
                    w.panel(w.length / 2, low + .75, w.length, .07, MULLION, .08)
        elif high - low > .3:
            w.panel(w.length / 2, low, w.length, high - low, tint, .06)
    if m.detail:
        for i in range(bays + 1):
            w.panel(min(max(i * step, .06), w.length - .06), z0, .11, z1 - z0, MULLION, .11)
        w.box(w.length / 2, z1 - .06, w.length + .2, .3, .32, SILVER)


def soffit(m, x0, y0, x1, y1, z):
    m.quad((x0, y1, z), (x1, y1, z), (x1, y0, z), (x0, y0, z), SOFFIT)


def deck(m, x0, y0, x1, y1, z, tint=ROOF):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def block(m, x0, y0, x1, y1, z0, z1, tint, top=None):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=False)


def storefront(m, a, b, z0, z1, key):
    """Recessed ground-floor glass, with a few bright bays."""
    w = m.wall(a, b)
    m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), DEEP)
    bays = max(1, round(w.length / 3))
    step = w.length / bays
    for i in range(bays):
        if crc32(f"{key}/{i}".encode()) % 100 < 38:
            w.panel((i + .5) * step, z0 + .3, step - .3, min(3.4, z1 - z0 - .6), ROOM, .04)
        if m.detail:
            w.panel(i * step + .06, z0, .12, z1 - z0, MULLION, .08)
    if m.detail and z1 - z0 > 4.5:
        w.panel(w.length / 2, z0 + 3.8, w.length, .16, MULLION, .09)


def screen(m, x0, y0, x1, y1, z0, z1):
    """An open equipment screen, with both of its faces."""
    t = .3
    for a in ((x0, y0, x1, y0 + t), (x0, y1 - t, x1, y1), (x0, y0 + t, x0 + t, y1 - t), (x1 - t, y0 + t, x1, y1 - t)):
        block(m, *a, z0, z1, SCREEN)


def south_tower(m):
    t = SOUTH_TOP
    f = [((-41.6, 8.5), (-41.6, -9), 7, t, "red"), ((-41.6, -9), (-42.9, -9), 7, t, "blue"),
         ((-42.9, -9), (-42.9, -44.3), 7, t, "blue"), ((-42.9, -44.3), (-41.7, -44.3), 7, t, "blue"),
         ((-41.7, -44.3), (-41.7, -51.3), 7, 43, "blue"), ((-41.7, -51.3), (-31, -51.3), 7, 43, "blue"),
         ((-31, -51.3), (-31, -49.7), 7, 43, "blue"), ((-41.7, -44.3), (-31, -44.3), 43, t, "blue"),
         ((-31, -44.3), (-31, -49.7), 43, t, "blue"), ((-31, -49.7), (-2, -49.7), 7, t, "red"),
         ((-2, -49), (30.1, -49), LEDGE, t, "red"), ((30.1, -49), (30.1, -29.3), LEDGE, t, "red"),
         ((30.1, -29.3), (26.5, -29.3), LEDGE, t, "blue"), ((26.5, -29.3), (26.5, -18.7), LOW, t, "blue"),
         ((26.5, -18.7), (6.7, -18.7), LOW, t, "blue"), ((6.7, -18.7), (-9.4, -18.7), 0, t, "blue"),
         ((-9.4, -18.7), (-9.4, 5.2), 0, t, "blue"), ((-9.4, 5.2), (-18.5, 5.2), 0, t, "blue"),
         ((-18.5, 5.2), (-18.5, 8.5), 7, t, "blue"), ((-18.5, 8.5), (-41.6, 8.5), 7, t, "blue")]
    for i, (a, b, z0, z1, skin) in enumerate(f):
        facade(m, a, b, z0, z1, t, skin, f"s{i}")
    m.cap([(-42.9, -44.3), (-31, -44.3), (-31, -49.7), (-2, -49.7), (-2, -49), (30.1, -49), (30.1, -29.3),
           (26.5, -29.3), (26.5, -18.7), (-9.4, -18.7), (-9.4, 5.2), (-18.5, 5.2), (-18.5, 8.5), (-41.6, 8.5),
           (-41.6, -9), (-42.9, -9)], t, ROOF)
    deck(m, -41.7, -51.3, -31, -44.3, 43)
    # Silver reveal at the jog in the Thomas Street wall.
    block(m, -2.8, -50.05, -1.2, -48.9, 7, t + .3, SILVER)
    soffit(m, -42.9, -44.3, -41.6, -9, 7)
    soffit(m, -41.6, -44.3, -18.5, 8.5, 7)
    soffit(m, -18.5, -44.3, -2, -18.7, 7)
    soffit(m, -41.7, -51.3, -2, -44.3, 7)
    soffit(m, -2, -49, 30.1, -29.3, LEDGE)
    # Lower floors stand back from the street.
    ring = [(-39.6, 5.2), (-39.6, -39.5), (-29.5, -39.5), (-29.5, -46.6), (-2, -46.6)]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        storefront(m, a, b, 0, 7, f"sl{i}")
    storefront(m, (-18.5, 5.2), (-39.6, 5.2), 0, 7, "sln")
    for i, (a, b) in enumerate((((-2, -46), (27, -46)), ((27, -46), (27, -29.3)), ((27, -29.3), (26.5, -29.3)))):
        storefront(m, a, b, LOW, LEDGE, f"su{i}")
    m.quad((-2, -46.6, 0), (-2, -46, 0), (-2, -46, LEDGE), (-2, -46.6, LEDGE), DEEP)
    m.quad((-2, -49, 7), (-2, -46, 7), (-2, -46, LEDGE), (-2, -49, LEDGE), DEEP)
    block(m, -40.6, -50.2, -38.8, -48.4, 0, 7, SILVER)      # steel-clad entrance pier
    m.light(-35, -45, 5.6, 8, "ffd9a0")
    # Sloped glass canopy along Boren Avenue.
    m.quad((-43.6, 8.5, 6.4), (-43.6, -9, 6.4), (-41.5, -9, 7.1), (-41.5, 8.5, 7.1), SILVER)
    # Roof: 50.7 m screens and a 53.1 m elevator house.
    screen(m, -34, -9.6, -14, 3.6, t, 50.7)
    screen(m, -17, -38.4, 11, -24.5, t, 50.7)
    block(m, -30.5, -37, -19.5, -23.5, t, 53.1, SCREEN)
    block(m, -24, -22, -15.2, 2.4, t, 50.5, EQUIPMENT)
    block(m, -31, -20, -24, -8, t, 49.8, EQUIPMENT)
    block(m, -11.8, -36.8, 7, -28, t, 50.6, EQUIPMENT)
    block(m, -34, -30, -30.5, -24, t, 49.5, SCREEN)
    block(m, -30, -4, -26, -.5, t, 49.9, EQUIPMENT)


def north_tower(m):
    t = NORTH_TOP
    f = [((-37.2, 50.9), (-37.2, 34), 7.6, t, "blue"), ((-37.2, 34), (-33.4, 34), 7.6, t, "blue"),
         ((-33.4, 34), (-33.4, 25), 7.6, 47, "blue"), ((-33.4, 25), (.5, 25), 7.6, 47, "blue"),
         ((.5, 25), (9.2, 25), 0, t, "blue"), ((-33.4, 34), (.5, 34), 47, t, "blue"),
         ((9.2, 25), (9.2, -2), 0, t, "blue"), ((9.2, -2), (18, -2), LOW, t, "blue"),
         ((18, -2), (18, -5.5), 15.1, t, "blue"), ((18, -5.5), (41.4, -5.5), 15.1, t, "bronze"),
         ((41.4, -5.5), (41.4, 10), 15.1, t, "bronze"), ((42.2, 10), (42.2, 47), 0, t, "blue"),
         ((41.4, 47), (41.4, 52), 0, 47, "blue"), ((41.4, 52), (30.5, 52), 0, 47, "blue"),
         ((41.4, 47), (30.5, 47), 47, t, "blue"), ((30.5, 47), (30.5, 52), 47, t, "blue"),
         ((30.5, 52), (.5, 52), 0, t, "blue"), ((.5, 50.9), (-37.2, 50.9), 7.6, t, "blue")]
    for i, (a, b, z0, z1, skin) in enumerate(f):
        facade(m, a, b, z0, z1, t, skin, f"n{i}")
    for a, b, z1 in (((41.4, 10), (42.2, 10), t), ((42.2, 47), (41.4, 47), t), ((.5, 52), (.5, 50.9), t),
                     ((.5, 25), (.5, 34), t)):
        z0 = 47 if a == (.5, 25) else 0
        p, q = (b, a) if a == (.5, 25) else (a, b)
        m.quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), DARK)
    m.cap([(.5, 25), (9.2, 25), (9.2, -2), (18, -2), (18, -5.5), (41.4, -5.5), (41.4, 10), (42.2, 10), (42.2, 47),
           (30.5, 47), (30.5, 52), (.5, 52)], t, ROOF)
    deck(m, 30.5, 47, 41.4, 52, 47)
    deck(m, -33.4, 25, .5, 34, 47)
    # The west wing hides its equipment in a well behind the top of the wall.
    deck(m, -37.2, 34, .5, 50.9, 46.8)
    for q in (((-36.8, 34, -36.8, 50.9), 1), ((-36.8, 50.5, .5, 50.5), 1), ((.5, 34.4, -36.8, 34.4), 1),
              ((.5, 50.9, .5, 34), 1)):
        x0, y0, x1, y1 = q[0]
        m.quad((x0, y0, 46.8), (x1, y1, 46.8), (x1, y1, t), (x0, y0, t), SCREEN)
    block(m, -26, 39, -6.8, 47.4, 46.8, 50.5, EQUIPMENT)
    block(m, -36, 41, -30, 49, 46.8, 48.2, EQUIPMENT)
    block(m, -5, 36, -1.5, 49.5, 46.8, 49, EQUIPMENT)
    block(m, 41.1, 9.2, 42.55, 10.8, 0, t + .3, SILVER)      # reveal at the Fairview jog
    soffit(m, -37.2, 25, .5, 50.9, 7.6)
    soffit(m, 18, -5.5, 41.4, 10, 15.1)
    soffit(m, 9.2, -2, 18, 10, 15.1)
    for i, (a, b) in enumerate((((-31, 48.4), (-31, 27.5)), ((-31, 27.5), (.5, 27.5)), ((.5, 48.4), (-31, 48.4)))):
        storefront(m, a, b, 0 if i else 4.3, 7.6, f"nl{i}")
    m.quad((.5, 25, 0), (.5, 27.5, 0), (.5, 27.5, 7.6), (.5, 25, 7.6), DEEP)
    m.quad((.5, 50.9, 0), (.5, 48.4, 0), (.5, 48.4, 7.6), (.5, 50.9, 7.6), DEEP)
    storefront(m, (18, -3), (39, -3), LOW, 15.1, "nu0")
    storefront(m, (39, -3), (39, 10), LOW, 15.1, "nu1")
    m.quad((39, 10, 0), (42.2, 10, 0), (42.2, 10, 15.1), (39, 10, 15.1), DEEP)
    # Roof: 54.8 m screens around plant, and a 57.3 m elevator house.
    screen(m, 13, .5, 34.4, 40.5, t, 54.8)
    block(m, 18.5, 26, 29.3, 39.5, t, 57.3, SCREEN)
    block(m, 14.6, .8, 22.8, 20.2, t, 54.6, EQUIPMENT)
    block(m, 18.8, 20.2, 30, 26, t, 54.3, EQUIPMENT)
    block(m, 25.6, 3, 31, 7.5, t, 54.5, EQUIPMENT)


def sash(m, w, s, z, width, h, lit=False, trim=True):
    """Steel industrial window with pale sill and head."""
    w.panel(s, z, width, h, SASH_LIT if lit else SASH, .05)
    if trim:
        w.panel(s, z - .22, width + .3, .22, TRIM, .09)
    if m.detail:
        n = max(2, round(width / .75))
        for i in range(1, n):
            w.panel(s - width / 2 + width * i / n, z, .06, h, STEEL, .08)
        for i in range(1, 3):
            w.panel(s, z + h * i / 3, width, .06, STEEL, .08)
        if trim:
            w.panel(s, z + h, width + .3, .18, TRIM, .09)


def front(m, a, b, top, bays, key, two=True):
    """A run of the laundry's brick front, between piers."""
    m.quad((*a, 0), (*b, 0), (*b, top), (*a, top), BRICK)
    w = m.wall(a, b)
    mid = w.length / 2
    w.panel(mid, 0, w.length, 1.1, CONCRETE, .08)
    w.panel(mid, top - 1.45, w.length, .38, TRIM, .12)
    w.box(mid, top - .02, w.length, .75, .28, TRIM, out=-.2)
    step = w.length / bays
    for i in range(bays):
        s = (i + .5) * step
        lit = crc32(f"{key}/{i}".encode()) % 100 < 45
        if two:
            for z, on in ((3.0, lit), (7.4, not lit and i % 3 == 1)):
                for d in (-.235, .235):
                    sash(m, w, s + d * step, z, step * .36, 2.7, on)
        else:
            sash(m, w, s, 3.2, step * .68, 4.5, lit)
        if m.detail:
            w.box(i * step + .45, 1.1, .9, .3, top - 2.55, BRICK)
            w.panel(i * step + .45, top - 2.1, .55, .45, TRIM, .19)
    return w


def laundry(m):
    deck(m, 6.7, -54, 36, -2, LOW, SEDUM)
    deck(m, -2.5, -54, 6.7, -46, LOW, SEDUM)
    deck(m, 36, -54, 43.6, -5.6, 11.4, SEDUM)
    # Thomas Street: taller west pavilion, long low wall, then the two-story corner.
    front(m, (-2.5, -54.4), (2, -54.4), 12.2, 1, "tw")
    m.quad((-2.5, -46.6, 0), (-2.5, -54.4, 0), (-2.5, -54.4, LOW), (-2.5, -46.6, LOW), CONCRETE)
    block(m, -2.45, -54.35, 2, -50, LOW, 12.2, BRICK, ROOF)
    front(m, (2, -54.4), (32.2, -54.4), 10.1, 6, "ts", two=False)
    block(m, 2, -54.38, 36, -53.9, LOW, 10.1, BRICK, TRIM)
    # Covered way into the block, under a steel canopy.
    m.quad((32.2, -54.4, 0), (36, -54.4, 0), (36, -54.4, 10.1), (32.2, -54.4, 10.1), BRICK)
    w = m.wall((32.2, -54.4), (36, -54.4))
    w.panel(1.9, 0, 3.2, 6.2, DEEP, .05)
    w.panel(1.9, .1, 2.2, 2.7, ROOM, .08)
    w.panel(1.9, 8.65, 3.8, .38, TRIM, .12)
    w.box(1.9, 5.2, 3.7, 2.4, .25, metal("59615f"), out=1.2)
    m.light(34.1, -55.2, 4.2, 5, "ffd39a")
    front(m, (36, -54.4), (44, -54.4), 12.2, 2, "tc")
    block(m, 36, -54.35, 44, -53.9, 11.4, 12.2, BRICK, TRIM)
    block(m, 35.7, -54.35, 36, -5.6, LOW, 12.0, BRICK, TRIM)
    # Fairview Avenue, with the gabled entrance pavilion.
    front(m, (44, -54.4), (44, -37), 12.2, 3, "fs")
    front(m, (44, -25), (44, 6), 12.2, 5, "fn")
    block(m, 43.5, -54.35, 43.98, 6, 11.4, 12.2, BRICK, TRIM)
    m.quad((43.5, 6, 0), (43.5, -5.6, 0), (43.5, -5.6, 11.4), (43.5, 6, 11.4), CONCRETE)
    m.quad((44, 6, 0), (43.5, 6, 0), (43.5, 6, 12.2), (44, 6, 12.2), BRICK)
    m.quad((43.5, -5.6, LOW), (36, -5.6, LOW), (36, -5.6, 11.4), (43.5, -5.6, 11.4), CONCRETE)
    m.quad((36, -5.6, LOW), (43.5, -5.6, LOW), (43.5, 10, LOW), (36, 10, LOW), ROOF)
    pavilion(m)
    # Skylights over the arcade.
    for x in (11, 17.2, 23.6, 30):
        block(m, x - 1.6, -15.6, x + 1.6, -9.8, LOW, 10.3, SILVER, glass("7f98a3"))
    # Courtyard end of the arcade, in a broad pale frame.
    m.quad((6.7, -2, 0), (6.7, -18.7, 0), (6.7, -18.7, LOW), (6.7, -2, LOW), DEEP)
    m.quad((6.7, -2, 0), (9.2, -2, 0), (9.2, -2, LOW), (6.7, -2, LOW), DEEP)
    w = m.wall((6.7, -2), (6.7, -18.7))
    w.panel(8.35, 8.2, 16.7, 1.1, SILVER, .3)
    for s in (.5, 16.2):
        w.panel(s, 0, 1, 8.2, SILVER, .3)
    for s in (4, 7, 12.4):
        w.panel(s, .2, 2.2, 3.2, ROOM, .06)


def pavilion(m):
    x, a, b, eave, peak = 45.7, -37, -25, 12.2, 13.7
    mid = (a + b) / 2
    m.quad((x, a, 0), (x, b, 0), (x, b, eave), (x, a, eave), BRICK)
    m.tri((x, a + .9, eave), (x, b - .9, eave), (x, mid, peak), BRICK)
    m.quad((43.6, a, 0), (x, a, 0), (x, a, eave), (43.6, a, eave), BRICK)
    m.quad((x, b, 0), (43.6, b, 0), (43.6, b, eave), (x, b, eave), BRICK)
    deck(m, 43.6, a, x, b, eave, TRIM)
    m.tri((43.9, b - .9, eave), (43.9, a + .9, eave), (43.9, mid, peak), BRICK)
    for s, y in ((-1, a + .9), (1, b - .9)):
        p, q = ((y, eave), (mid, peak)) if s < 0 else ((mid, peak), (y, eave))
        m.quad((x + .15, p[0], p[1]), (x + .15, q[0], q[1]), (43.9, q[0], q[1]), (43.9, p[0], p[1]), TRIM)
        m.quad((x + .15, p[0], p[1] - .3), (x + .15, q[0], q[1] - .3), (x + .15, q[0], q[1]), (x + .15, p[0], p[1]), TRIM)
    w = m.wall((x, a), (x, b))
    w.panel(6, 0, 12, 1.1, CONCRETE, .08)
    w.panel(6, 10.75, 12, .38, TRIM, .12)
    w.panel(6, 11.95, 12, .3, TRIM, .14)
    for i, s in enumerate((2.5, 9.5)):
        sash(m, w, s, 3.0, 2.8, 2.7, i == 0)
        sash(m, w, s, 7.4, 2.8, 2.7, i == 1)
    # Terra-cotta arch, simplified, around the paired doors.
    n = 10 if m.detail else 6
    w.arch(6, 0, 4.3, 10.3, TRIM, .12, n)
    w.arch(6, 0, 2.9, 9.4, SASH, .17, n)
    w.panel(6, 5.0, 2.9, 1.7, BRICK, .2)
    w.panel(6, 1.0, 2.7, 3.7, "6b4630", .2)
    for s in (5.4, 6.6):
        w.panel(s, 1.6, .75, 2.4, SASH_LIT, .23)
    for i in range(3):
        m.box(x + .3 * (3 - i) / 2 + .1, mid, 0, .3 * (3 - i) + .2, 4, .33 * (i + 1), CONCRETE, bottom=False)
    m.light(x + 1, mid, 4.6, 5, "ffd39a")


def warehouse(m):
    """Boren Investment building: six bays a side, with a terrace on its roof."""
    x0, y0, x1, y1, roof, top = -46.2, 19.2, -9.5, 55.7, 4.3, 5.2
    deck(m, x0, y0, x1, y1, roof, "a9a69d")
    m.quad((x0, y0, 0), (x1, y0, 0), (x1, y0, roof), (x0, y0, roof), CONCRETE)
    m.quad((x1, y0, 0), (x1, y1, 0), (x1, y1, roof), (x1, y0, roof), CONCRETE)
    for side, (a, b) in enumerate((((x1, y1), (x0, y1)), ((x0, y1), (x0, y0)))):
        m.quad((*a, 0), (*b, 0), (*b, top), (*a, top), BRICK)
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, .55, CONCRETE, .06)
        w.box(w.length / 2, roof, w.length, .4, top - roof, BRICK, out=-.2, top=SILVER)
        step = w.length / 6
        for i in range(7):
            s = min(max(i * step, .35), w.length - .35)
            w.box(s, 0, .7, .5, top - .35, BRICK, top=TRIM)
        for i in range(6):
            s = (i + .5) * step
            on = (i * 5 + side * 2) % 6 in (1, 4)
            if side and i in (1, 2):
                w.panel(s, .1, step - 1.3, 3.5, "3c4b46", .05)       # loading doors
                w.panel(s, 1.7, step - 1.7, 1.5, SASH_LIT if i == 1 else SASH, .08)
                if m.detail:
                    for d in (-1.5, 0, 1.5):
                        w.panel(s + d, .1, .08, 3.5, STEEL, .1)
            else:
                for d, width in ((0, 1.9), (-1.75, 1.2), (1.75, 1.2)):
                    sash(m, w, s + d, 1.1, width, 2.6, on and d == 0, trim=False)
            if m.detail:
                w.panel(s, 4.1, 2.6, .55, brick("7f3a2e"), .04)
    w = m.wall((x0, y0), (x1, y0))
    for i in range(3):
        sash(m, w, 5 + i * 6, 1.3, 2.6, 1.9, i == 1, trim=False)
    # Timber decks, benches and the angled seating block on the terrace.
    deck(m, -44.5, 20.6, -20, 24.2, roof + .08, WOOD)
    deck(m, -45, 24.2, -39, 40, roof + .08, WOOD)
    p = [(-38, 25.6), (-32.4, 26.6), (-33.6, 32), (-38.8, 31)]
    m.sides(p, roof, p, roof + .5, WOOD)
    m.quad(*[(x, y, roof + z) for (x, y), z in zip(p, (.5, 2, 2, .5))], WOOD)
    for (a, za), (b, zb) in zip(zip(p, (.5, 2, 2, .5)), zip(p[1:] + p[:1], (2, 2, .5, .5))):
        m.quad((*a, roof + .5), (*b, roof + .5), (*b, roof + zb), (*a, roof + za), WOOD)
    if m.detail:
        for x in range(-43, -11, 4):
            m.box(x, 19.35, roof, .08, .08, 1.0, SILVER, bottom=False)
        m.beam((x0, 19.35, roof + 1), (x1, 19.35, roof + 1), .05, SILVER, 4)
        for x in (-29, -23, -17):
            block(m, x - 2, 22.4, x + 2, 23.4, roof, roof + .5, leaf("66753f"))


def courtyard(m):
    deck(m, -46, 8.5, -9.4, 19.2, .05, PAVING)
    deck(m, -9.4, -18.7, 6.7, 25, .05, PAVING)
    deck(m, 6.7, -2, 9.2, 25, .05, PAVING)
    deck(m, -39.6, 5.2, -9.4, 8.5, .05, PAVING)
    if m.detail:
        for x in range(-44, -12, 4):
            deck(m, x, 11, x + .18, 16.5, .09, "8f8d87")
        for i in range(8):                                    # stair to the terrace
            block(m, -20 + i * .45, 17.4, -19.55 + i * .45, 19.1, 0, .5 * (i + 1), WOOD)
    for x, y in ((-40.6, 17.2), (-34.4, 17.4), (-26.5, 17.6), (-8.5, 21.6), (-1, 21.6), (-7.4, -4.8), (-30, 13.2)):
        block(m, x - 1.1, y - .8, x + 1.1, y + .8, 0, .45, "7a4a38", leaf("5f7440"))
        m.tree(x, y, .45, 5.0)
    for x, y in ((-3, 6), (-22, 13)):
        m.light(x, y, 5, 8, "ffcf96")


def build(m):
    south_tower(m)
    north_tower(m)
    laundry(m)
    warehouse(m)
    courtyard(m)
