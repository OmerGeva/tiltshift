"""Insignia South Tower, 588 Bell Street, Seattle.

Bell Street lies on the negative Y side and 6th Avenue on the positive X side.
Only this tower and the podium wing beneath it are modelled. The shared
courtyard and the north tower begin beyond the flat joint at Y = 14.2.
"""
from art import clear_glass, glass, metal, warm, window

BASE, STOREY, FLOORS = 6.55, 2.94, 39      # first slab, spacing, storeys above it
ROOF, HOUSE, SLAB, SCREEN, TOP = 121.9, 126.75, 132.75, 134.1, 135.5
LEDGE, DECK = 17.9, 27.15                  # podium terrace and podium roof
JOINT = 14.2

PLACE = dict(
    name="Insignia South Tower", at=[-122.342868804, 47.616588141], angle=48.8,
    group="attraction", view=[0, 0, 62, 17.65, 60, -84], detail=60,
    replace=[[[-42.1, -14.3], [-2.9, -14.3], [-2.9, -16.5], [9.5, -16.5], [9.5, -13.8],
              [22.8, -13.8], [22.8, -9.7], [28.1, -9.7], [28.1, JOINT], [-42.1, JOINT]]],
    lot=dict(ground=[[-43.1, -17.4], [24.2, -17.4], [24.2, -11], [29.6, -11],
                     [29.6, JOINT + .1], [-43.1, JOINT + .1]], surface="plaza"),
)

GLASS = glass("7a949b")
DEEP = glass("4f6267")
BAND = "dce1e0"
WHITE = "e9e8e2"
CREAM = "ddd8cb"
SOFFIT = "d8cfc0"
PANEL = "a8b6b4"
GREY = "9aa09a"
MULLION = metal("c3cbcc")
SCREENING = metal("a4b1b4")
DARK = metal("50585a")
TIMBER = "764632"
GUARD = clear_glass("b9d4db")
ROOFING = "c9c8c1"
SEDUM = "7e8550"

# Enclosed plan, counterclockwise from the Bell Street and 5th Avenue corner.
BODY = [(-21.4, -11.3), (-3.3, -11.3), (-3.3, -13.2), (6, -13.2), (6, -11.3), (22.8, -11.3),
        (22.8, -3), (20.7, -3), (20.7, 11.5), (11.7, 11.5), (11.7, 12.4), (8.6, 12.4), (8.6, 11.5),
        (-7.7, 11.5), (-7.7, 12.4), (-10.5, 12.4), (-10.5, 11.5), (-21.4, 11.5),
        (-21.4, 6.8), (-23, 6.8), (-23, -3.4), (-21.4, -3.4)]
# West, south, east, north, first slab, and the open sides.
BALCONIES = [(-21.4, -13.9, -16.2, -11.3, 5, "wse"), (-6.2, -13.2, -3.3, -11.3, 3, "ws"),
             (6, -13.2, 8.8, -11.3, 3, "se"), (17.4, -13.8, 22.8, -11.3, 0, "wse"),
             (20.7, 6.9, 23.1, 11.5, 8, "sen"), (-21.7, 11.5, -17, 14.15, 8, "wne")]


def slab(k):
    return BASE + STOREY * k


def lamp(*seed):
    """Return a lit pane for a few rooms, or None. The same at both levels."""
    n = 2166136261
    for v in seed:
        n = (n ^ (v + 1)) * 2654435761 % 2**32
        n ^= n >> 15
    if n % 100 >= 11:
        return None
    return (warm("75878d"), window("69818d"), warm("7d8a8b"))[n // 100 % 3]


def span(face, a, b, z, h, tint, out):
    face.panel((a + b) / 2, z, b - a, h, tint, out)


def tower(m):
    m.prism(BODY, 0, ROOF - .2, GLASS, cap=False)
    for j, face in enumerate(m.walls(BODY)):
        n = max(1, round(face.length / 1.52))
        step = face.length / n
        large = face.length > 3
        # The podium hides the lower storeys everywhere except on Bell Street.
        first = 8 if j and (face.a[1] > 11 or face.a[0] < -20) else 1
        bottom = slab(first) - 1.2
        # Opaque pale panels fill whole bays between the glazed rooms.
        solid = [i for i in range(n) if n > 4 and (i * 5 + j * 3) % 7 in (2, 3)]
        for i in solid:
            span(face, i * step, (i + 1) * step, bottom, ROOF - .3 - bottom, PANEL, .035)
        for k in range(first, FLOORS + 1):
            if m.detail or large:
                span(face, 0, face.length, slab(k) - .34, .62, BAND, .07)
        for k in range(first, FLOORS):
            for i in range(n):
                tint = i not in solid and lamp(j, k, i // 2) or None
                if tint and (i % 2 == 0 or (j + k) % 3):
                    span(face, i * step + .09, (i + 1) * step - .09, slab(k) + .34, 2.16, tint, .06)
        if m.detail:
            for i in range(n + 1):
                span(face, max(0, i * step - .055), min(face.length, i * step + .055), bottom,
                     ROOF - .3 - bottom, MULLION, .1)
            # A transom sets off the low opening light in alternate bays.
            for k in range(first, FLOORS):
                for i in range(j % 2, n, 3):
                    if i not in solid:
                        span(face, i * step + .06, (i + 1) * step - .06, slab(k) + .92, .07, MULLION, .09)


def balcony(m, w, s, e, n, z, sides):
    x, y = (w + e) / 2, (s + n) / 2
    runs = dict(s=((w, s), (e, s)), e=((e, s), (e, n)), n=((e, n), (w, n)), w=((w, n), (w, s)))
    low, top = z - .24, z
    m.quad((w, s, top), (e, s, top), (e, n, top), (w, n, top), SOFFIT)
    if m.detail:
        m.quad((w, n, low), (e, n, low), (e, s, low), (w, s, low), SOFFIT)
    for side in sides:
        a, b = runs[side]
        m.quad((*a, low), (*b, low), (*b, top), (*a, top), WHITE)
        if m.detail:
            face = m.wall(a, b)
            face.panel(face.length / 2, top + .06, face.length - .08, .96, GUARD, -.07)
            face.panel(face.length / 2, top + 1.02, face.length, .06, MULLION, -.05)


def balconies(m):
    for w, s, e, n, first, sides in BALCONIES:
        for k in range(first, FLOORS):
            balcony(m, w, s, e, n, slab(k), sides)


def crown(m):
    lid = [(-21.8, -11.5), (-21.6, -14), (-16, -14), (-16, -11.5), (-6.4, -11.5), (-6.4, -13.4),
           (9, -13.4), (9, -11.5), (17.2, -11.5), (17.2, -14), (23, -14), (23, -2.8), (20.9, -2.8),
           (20.9, 6.8), (23.2, 6.8), (23.2, 11.7), (11.9, 11.7), (11.9, 12.6), (8.4, 12.6), (8.4, 11.7),
           (-7.5, 11.7), (-7.5, 12.6), (-10.7, 12.6), (-10.7, 11.7), (-16.8, 11.7), (-16.8, 14.3), (-21.8, 14.3)]
    m.prism(lid, ROOF - .5, ROOF, WHITE, ROOFING, bottom=True)
    # The roof terrace west of the lounge, then the lounge above Bell Street.
    m.box(-8.4, -7.1, ROOF, 24.6, 7.2, .75, WHITE, top="cbbfa9", bottom=False)
    m.box(13.55, -7.1, ROOF, 18.5, 8.6, HOUSE - ROOF - .45, GLASS, top=False, bottom=False)
    m.box(13.55, -7.1, HOUSE - .45, 18.9, 9, .45, WHITE, top=ROOFING)
    # A long plant enclosure rises from the slim bay on the 5th Avenue end.
    west, south, east, north = -23, -3.4, 14.8, 6.8
    ring = [(west, south), (east, south), (east, north), (west, north)]
    well = [(-20.7, -1.9), (-20.7, 4.4), (-13.2, 4.4), (-13.2, -1.9)]
    m.prism(ring, ROOF - .1, SCREEN, SCREENING, cap=False)
    m.cap(ring, SLAB, ROOFING, [well])
    m.sides(well, HOUSE, well, SLAB, DARK)
    m.cap(well[::-1], HOUSE, DARK)
    m.sides(ring[::-1], SLAB, ring[::-1], SCREEN, SCREENING)
    m.box(-.3, 2.45, SLAB, 6.5, 6.5, TOP - SLAB, BAND, top=ROOFING, bottom=False)
    m.column(-17, 1.25, HOUSE, 2.35, 4.6, GREY, 16 if m.detail else 8, cap=DARK)
    for x, w, d, h in ((-10, 3, 4.6, 1.1), (6.2, 3.4, 5, 1.2), (11.2, 3, 5.6, .9)):
        m.box(x, 1.7, SLAB, w, d, h, GREY, bottom=False)
    for face in m.walls(ring):
        span(face, 0, face.length, SCREEN - .32, .32, BAND, .06)
        if m.detail:
            n = round(face.length / 1.7)
            for i in range(1, n):
                span(face, face.length * i / n - .05, face.length * i / n + .05, ROOF + .1,
                     SCREEN - ROOF - .4, MULLION, .05)
            for z in (124.6, 127.35, 130.1):
                span(face, 0, face.length, z, .12, BAND, .07)
    lounge = m.walls([(4.3, -11.4), (22.8, -11.4), (22.8, -2.8), (4.3, -2.8)])
    for j, face in enumerate(lounge[:2]):
        n = round(face.length / 2.1)
        for i in range(n):
            s = face.length * (i + .5) / n
            if (i + j) % 4 == 1:
                face.panel(s, ROOF + .5, 1.7, 3.1, warm("778b92"), .06)
            if m.detail:
                face.panel(s - face.length / n / 2, ROOF, .12, 4.4, MULLION, .09)
    if m.detail:
        path = [(4.1, -11.1), (-20.9, -11.1), (-20.9, -3.7)]
        for a, b in zip(path[1:], path):
            face = m.wall(a, b)
            face.panel(face.length / 2, ROOF, face.length, 1.75, GUARD, .1)
            face.panel(face.length / 2, ROOF + 1.75, face.length, .06, MULLION, .1)


def punched(m, face, seed, z, rows, bay, width, height, every=0, margin=.8, frame=None):
    """Rows of apartment windows. Every nth bay is an open loggia."""
    n = max(1, round((face.length - 2 * margin) / bay))
    for i in range(n):
        s = margin + (face.length - 2 * margin) * (i + .5) / n
        loggia = every and i % every == every - 1
        for k in range(rows):
            base = z + k * STOREY
            tint = lamp(seed, k, i) or (DEEP if loggia else GLASS)
            face.panel(s, base, width, height, tint, .05)
            if loggia and m.detail:
                face.box(s, base - .22, width + .3, .8, .2, WHITE, .38)
                face.panel(s, base, width + .2, .95, GUARD, .76)
            elif m.detail:
                for t in (-width / 6, width / 4):
                    face.panel(s + t, base, .08, height, MULLION, .08)
                face.panel(s, base + .72, width, .07, MULLION, .085)
        if frame and i:
            face.box(s - (face.length - 2 * margin) / n / 2, 0, .75, .3, LEDGE - .5, frame, .14)


def guard(m, points, z):
    if m.detail:
        for a, b in zip(points, points[1:]):
            face = m.wall(a, b)
            face.panel(face.length / 2, z, face.length, 1, GUARD, -.12)
            face.panel(face.length / 2, z + 1, face.length, .06, MULLION, -.1)


def block(m, w, s, e, n, z, top, tint, cap=ROOFING):
    m.box((w + e) / 2, (s + n) / 2, z, e - w, n - s, top - z, tint, top=cap, bottom=False)
    return m.walls([(w, s), (e, s), (e, n), (w, n)])


def podium(m):
    # 5th Avenue wing. Five pale storeys carry two set back above a terrace.
    south, _, _, west = block(m, -42.1, -14.3, -10, JOINT, 0, LEDGE, CREAM)
    punched(m, south, 41, 7.1, 4, 3.2, 1.9, 1.95, 4)
    punched(m, west, 42, 7.1, 4, 3.2, 1.9, 1.95, 3)
    for j, face in enumerate((south, west)):
        n = round(face.length / 5)
        for i in range(n):
            shop = warm("8b897c") if (i + j) % 3 == 0 else DEEP
            face.panel(face.length * (i + .5) / n, .35, face.length / n - .9, 4.5, shop, .05)
        span(face, 0, face.length, 5.25, .35, WHITE, .1)
    south, _, _, west = block(m, -40, -12.6, -21.4, JOINT, LEDGE, DECK, WHITE)
    punched(m, south, 43, LEDGE + .5, 3, 3, 2, 2, 3)
    punched(m, west, 44, LEDGE + .5, 3, 3, 2, 2, 3)
    south, east, north, west = block(m, -42.15, -14.35, -32.2, -7, 0, DECK + .3, CREAM)
    for j, face in enumerate((south, west)):
        punched(m, face, 45 + j, 7.1, 7, 3.1, 1.9, 1.95)
        span(face, .7, face.length - .7, .35, 4.3, DEEP, .05)
    guard(m, [(-32.2, -14.3), (-10, -14.3)], LEDGE)
    guard(m, [(-42.1, JOINT), (-42.1, -7)], LEDGE)
    guard(m, [(-40, JOINT), (-40, -7)], DECK)
    guard(m, [(-32.2, -12.6), (-21.4, -12.6)], DECK)
    m.box(-31, 4.2, DECK, 12.4, 14.6, .22, WHITE, top=SEDUM, bottom=False)
    m.box(-37.2, -10.6, DECK + .3, 6, 4, .2, WHITE, top=SEDUM, bottom=False)

    # 6th Avenue wing. Grey piers, a projecting terrace and two white storeys.
    south, east, _, _ = block(m, 20.7, -9.7, 28.1, JOINT, 0, LEDGE - .45, GREY)
    punched(m, east, 51, 6.9, 4, 3.35, 2.2, 2.35, 3, .5, GREY)
    punched(m, south, 52, 6.9, 4, 3, 1.9, 2.3)
    for i in range(6):
        face = east
        face.panel(face.length * (i + .5) / 6, .3, 2.9, 4.7, warm("8b8d82") if i in (1, 4) else DEEP, .05)
    m.box(25.05, 2.25, LEDGE - .45, 8.7, 23.9, .45, WHITE, top=ROOFING)
    south, east, _, _ = block(m, 20.7, -7.7, 27, JOINT, LEDGE, DECK, WHITE)
    punched(m, east, 53, LEDGE + .5, 3, 3.6, 2.7, 2, 3, .4)
    punched(m, south, 54, LEDGE + .5, 3, 3, 2.1, 2)
    guard(m, [(22.8, -9.7), (29.4, -9.7), (29.4, JOINT)], LEDGE)
    guard(m, [(22.8, -7.7), (27, -7.7), (27, JOINT)], DECK)

    # The joint with the shared courtyard, closed by a plain wall.
    _, _, north, _ = block(m, -21.4, 11.4, 20.7, JOINT, 0, DECK, CREAM)
    for k in (5, 6):
        for i in range(8):
            face, s = north, north.length * (i + .5) / 8
            face.panel(s, slab(k) + .4, 2.3, 2, lamp(61, k, i) or GLASS, .05)


def street(m):
    # Timber clad homes step out toward Bell Street below the glass bay.
    south, east, _, west = block(m, -2.9, -16.5, 9.5, -11.2, 0, 12, TIMBER)
    for j, face in enumerate((south, east, west)):
        n = 3 if j == 0 else 1
        for i in range(n):
            s = face.length * (i + .5) / n
            for z, h in ((.3, 3.3), (4.5, 2.7), (8.5, 2.6)):
                tint = warm("83796a") if (i + j + int(z)) % 4 == 1 else DEEP
                face.panel(s, z, min(3.1, face.length - 1.6), h, tint, .05)
                if m.detail:
                    for t in (-.52, .52):
                        face.panel(s + t, z, .1, h, DARK, .08)
        if m.detail:
            for i in range(1, 24):
                span(face, 0, face.length, i * .5, .045, "5e3729", .03)
    guard(m, [(-2.9, -11.4), (-2.9, -16.5), (9.5, -16.5), (9.5, -11.4)], 12)
    m.box(3.3, -16.85, 3.75, 11.6, .9, .16, BAND)
    # Screened base and canopy under the 6th Avenue corner, beside the lobby.
    south, east, _, _ = block(m, 15.6, -13.6, 22.8, -11.2, 0, 5.9, GREY)
    if m.detail:
        for face in (south, east):
            for i in range(1, round(face.length / 1.2)):
                span(face, i * 1.2 - .03, i * 1.2 + .03, .3, 5.3, PANEL, .04)
    m.box(16.8, -13.75, 5.9, 14.4, 5.1, .35, WHITE)
    lobby = m.wall((9.5, -11.3), (15.6, -11.3))
    for i in range(4):
        lobby.panel(.76 + i * 1.52, .15, 1.34, 5.2, warm("8c8878") if i in (1, 2) else DEEP, .12)
    m.light(*lobby.xy(3, 1.6), 3.6, 7, "ffd49a")
    m.light(3.3, -17, 3, 6, "ffc98c")
    m.light(28.7, 3, 4, 6, "ffd7a4")
    m.light(-28, -15, 4, 6, "ffd7a4")


def build(m):
    tower(m)
    balconies(m)
    crown(m)
    podium(m)
    street(m)
