"""Richardson & Cruddas street-front works shed. Sir J.J. Road is on the negative Y side.

Plan from one machine-inferred footprint. Every height and the bay grid are estimates.
"""

from art import glass, metal, standing_seam, warm

WEST, EAST = -79.1, 80.82  # Street front and rear
NORTH, SOUTH = -21.65, 18.12  # Three equal bays share this frontage
BAY = (SOUTH - NORTH) / 3
VALLEYS = [NORTH + BAY * i for i in range(4)]
RIDGES = [NORTH + BAY * (i + 0.5) for i in range(3)]
EAVE, PEAK = 10.6, 13.8

# Start, end, north side, south side. The plan steps in on the north and out on the south.
SEGMENTS = [
    (WEST, -47.82, NORTH, SOUTH),
    (-47.82, -21.0, NORTH, 21.65),
    (-21.0, -13.06, -17.58, 21.65),
    (-13.06, EAST, -17.58, SOUTH),
]
OUTLINE = [
    [NORTH, WEST - 1], [SOUTH, WEST - 1], [SOUTH, -47.82], [21.65, -47.82],
    [21.65, -13.06], [SOUTH, -13.06], [SOUTH, EAST], [-17.58, EAST],
    [-17.58, -21.0], [NORTH, -21.0],
]

PLACE = dict(
    name="Richardson & Cruddas Works",
    at=[72.8334796, 18.96574774],
    angle=-94.2465,
    view=[0, -66, 7, 19.25, 62, 66],
    replace=[OUTLINE],
    lot=dict(ground=[-22.7, -81.2, 22.7, 81.9], surface="plaza"),
)

SHEET = "bd8a7d"  # Faded red corrugated iron
SIDE = "a48479"
RUST = "7c5044"
SLAT = "a37868"
SHADOW = "3d312f"
BASE = "4b4745"
PANEL = "ddd6c9"
PANE = glass("52656b")
OPEN = "20262a"
ROOF = standing_seam("57524f")
UPPER = standing_seam("4a4745")
CAP = metal("6d625c")


def height(x):
    if x > SOUTH:
        return EAVE - (x - SOUTH) * 0.35
    offset = min(abs(x - r) for r in RIDGES)
    return PEAK - (PEAK - EAVE) * offset / (BAY / 2)


def end(m, left, right, y, tint, rear=False, z=0):
    """A closed sheet-iron end following the roof."""
    stops = [left, *sorted(x for x in VALLEYS + RIDGES if left + 0.01 < x < right - 0.01), right]
    for a, b in zip(stops, stops[1:]):
        face = [(a, y, z), (b, y, z), (b, y, height(b)), (a, y, height(a))]
        m.quad(*(face[::-1] if rear else face), tint)


def roofs(m):
    for front, back, left, right in SEGMENTS:
        stops = [left, *sorted(x for x in VALLEYS + RIDGES if left + 0.01 < x < min(right, SOUTH) - 0.01), min(right, SOUTH)]
        front -= 0.35 if front == WEST else 0
        back += 0.35 if back == EAST else 0
        for a, b in zip(stops, stops[1:]):
            m.quad((a, front, height(a)), (b, front, height(b)), (b, back, height(b)), (a, back, height(a)), ROOF)
        if right > SOUTH:
            m.quad((SOUTH, front, EAVE), (right, front, height(right)), (right, back, height(right)), (SOUTH, back, EAVE), ROOF)
    for x in VALLEYS[1:3]:
        m.box(x, (WEST + EAST) / 2, EAVE + 0.02, 0.5, EAST - WEST, 0.14, RUST, bottom=False)


def monitors(m):
    """Raised ridge roofs begin behind the street gables."""
    half, front, back = 2.4, WEST + 7.5, EAST - 5
    low, eave, peak = 12.45, 14.25, 15.4
    middle, length = (front + back) / 2, back - front
    for i, x in enumerate(RIDGES):
        for side in (-1, 1):
            edge = x + side * half
            wall = m.wall((edge, back), (edge, front)) if side < 0 else m.wall((edge, front), (edge, back))
            wall.panel(length / 2, low, length, eave - low, SHADOW, 0)
            wall.panel(length / 2, low + 0.1, length, 0.42, RUST, 0.04)
            count = 28 if m.detail else 0
            for j in range(1, count):
                wall.panel(length * j / count, low + 0.52, 0.16, eave - low - 0.52, RUST, 0.05)
        for y, rear in ((front, False), (back, True)):
            for face in (
                [(x - half, y, low - 0.05), (x + half, y, low - 0.05), (x + half, y, eave), (x - half, y, eave)],
                [(x - half, y, eave), (x + half, y, eave), (x, y, peak)],
            ):
                face = face[::-1] if rear else face
                m.quad(*face, SIDE) if len(face) == 4 else m.tri(*face, SIDE)
        over = half + 0.4
        drop = eave - 0.19
        m.quad((x - over, front - 0.4, drop), (x, front - 0.4, peak), (x, back + 0.4, peak), (x - over, back + 0.4, drop), UPPER)
        m.quad((x, front - 0.4, peak), (x + over, front - 0.4, drop), (x + over, back + 0.4, drop), (x, back + 0.4, peak), UPPER)
        m.box(x, middle, peak - 0.03, 0.42, length + 0.8, 0.13, CAP, bottom=False)
        m.box(x, (WEST - 0.35 + front) / 2, PEAK - 0.03, 0.42, front - WEST + 0.35, 0.13, CAP, bottom=False)


def louvres(m, wall, z, tall, rows):
    """Weathered horizontal sun slats over a dark opening."""
    length = wall.length
    wall.panel(length / 2, z, length, tall, SHADOW, 0.03)
    if m.detail:
        step = tall / rows
        for i in range(rows):
            low = z + step * i + 0.02
            m.quad(wall.pt(0, low, 0.34), wall.pt(length, low, 0.34),
                   wall.pt(length, low + step * 0.62, 0.12), wall.pt(0, low + step * 0.62, 0.12), SLAT)
        for i in range(19):
            wall.box(0.08 + (length - 0.16) * i / 18, z, 0.09, 0.1, tall, RUST, 0.36)
    else:
        step = tall / 3
        for i in range(3):
            wall.panel(length / 2, z + step * i + 0.05, length, step * 0.6, SLAT, 0.2)
    wall.box(length / 2, z + tall - 0.04, length, 0.5, 0.12, RUST, 0.22)


def facade(m):
    wall = m.wall((NORTH, WEST), (SOUTH, WEST))
    length = wall.length
    end(m, NORTH, SOUTH, WEST, SHEET, z=0)
    wall.panel(length / 2, 0, length, 3.9, BASE, 0.03)
    louvres(m, wall, 3.9, 1.6, 6)
    wall.box(length / 2, 5.55, length, 0.12, 1.95, PANEL, 0.08)  # Blank sign panel
    wall.panel(length / 2, 7.55, length, 1.15, PANE, 0.05)
    louvres(m, wall, 8.7, 1.8, 8)

    count = 44
    pitch = length / count
    for i in (4, 9, 17, 24, 25, 38):
        wall.panel((i + 0.5) * pitch, 7.6, pitch - 0.12, 1.02, warm("8d8061"), 0.08)
    if m.detail:
        for i in range(count + 1):
            wall.panel(min(max(i * pitch, 0.04), length - 0.04), 7.55, 0.055, 1.15, RUST, 0.1)
        for i in (2, 7, 12, 15, 20, 29, 33, 41):  # Sashes propped open
            s = (i + 0.5) * pitch
            wall.panel(s, 7.62, pitch - 0.1, 0.98, OPEN, 0.07)
            m.quad(wall.pt(s - 0.4, 7.64, 0.42), wall.pt(s + 0.4, 7.64, 0.42),
                   wall.pt(s + 0.4, 8.6, 0.1), wall.pt(s - 0.4, 8.6, 0.1), PANE)

    for bay in range(3):
        s = BAY * (bay + 0.5)
        width, panes = 7.5, 12
        wall.panel(s, 10.8, width, 1.2, PANE, 0.05)
        for i in ((3,), (8,), (1,))[bay]:
            wall.panel(s + width * ((i + 0.5) / panes - 0.5), 10.85, 0.5, 1.08, warm("8d8061"), 0.08)
        if bay == 2:
            wall.panel(s - 0.3, 10.82, 1.85, 1.16, OPEN, 0.07)
        if m.detail:
            for i in range(panes + 1):
                wall.panel(s + width * (i / panes - 0.5), 10.8, 0.05, 1.2, RUST, 0.1)
        x = RIDGES[bay]
        for side in (-1, 1):
            edge = x + side * BAY / 2
            m.beam((edge, WEST - 0.38, EAVE - 0.05), (x, WEST - 0.38, PEAK - 0.05), 0.11, SHADOW, 4)
    # Plain diamond board on the middle gable, without its lettering.
    x, y = RIDGES[1], WEST - 0.09
    m.quad((x - 1.95, y, 12.76), (x, y, 12.12), (x + 1.95, y, 12.76), (x, y, 13.4), "c9b9a4")
    for s in (BAY, BAY * 2):
        wall.box(s, EAVE - 0.5, 0.95, 0.65, 0.6, RUST, 0.3)
    # Low plain compound wall along the frontage.
    m.box((NORTH + SOUTH) / 2, WEST - 0.85, 0, SOUTH - NORTH, 0.26, 2.3, "c9c5bb", bottom=False)
    m.box((NORTH + SOUTH) / 2, WEST - 0.85, 2.3, SOUTH - NORTH, 0.36, 0.12, "8c857d")


def side(m, a, b, top, seed):
    """Long walls repeat the front's window band between plain stanchions."""
    wall = m.wall(a, b)
    length = wall.length
    wall.panel(length / 2, 0, length, top, SIDE, 0)
    wall.panel(length / 2, 0, length, 1.6, BASE, 0.03)
    if length < 6:
        return
    glaze = min(7.2, top - 2.3)
    wall.panel(length / 2, glaze, length - 0.6, 1.35, PANE, 0.04)
    bays = round(length / 6.7)
    pitch = length / bays
    for i in range(bays):
        if (i * 7 + seed) % 5 == 0:
            wall.panel((i + 0.28 + 0.12 * (i % 4)) * pitch, glaze + 0.06, 0.95, 1.22, warm("8d8061"), 0.07)
    for i in range(bays + 1):
        s = min(max(i * pitch, 0.12), length - 0.12)
        wall.panel(s, 0, 0.24, top - 0.05, RUST, 0.12)
        if m.detail and i < bays:
            for j in range(1, 6):
                wall.panel((i + j / 6) * pitch, glaze, 0.055, 1.35, RUST, 0.08)
    wall.box(length / 2, top - 0.22, length, 0.34, 0.2, RUST, 0.14)


def shell(m):
    for i, (_, _, left, _) in enumerate(SEGMENTS):
        if i == 0 or SEGMENTS[i - 1][2] != left:
            run = [s for s in SEGMENTS if s[2] == left]
            side(m, (left, run[-1][1]), (left, run[0][0]), height(left), i)
    side(m, (SOUTH, WEST), (SOUTH, -47.82), EAVE, 1)
    side(m, (21.65, -47.82), (21.65, -13.06), height(21.65), 3)
    side(m, (SOUTH, -13.06), (SOUTH, EAST), EAVE, 2)
    end(m, SOUTH, 21.65, -47.82, SIDE)
    end(m, SOUTH, 21.65, -13.06, SIDE, rear=True)
    end(m, NORTH, -17.58, -21.0, SIDE, rear=True)
    end(m, -17.58, SOUTH, EAST, SIDE, rear=True)
    rear = m.wall((SOUTH, EAST), (-17.58, EAST))
    rear.panel(rear.length / 2, 7.2, rear.length - 1, 1.35, PANE, 0.05)
    for i in (3, 11, 16):
        rear.panel(1.5 + i * 1.9, 7.26, 0.95, 1.22, warm("8d8061"), 0.08)
    for i in range(3):  # Plain works doors, an estimate
        s = 6.6 + BAY * i
        rear.panel(s, 0, 4.6, 5, RUST, 0.05)
        if m.detail:
            rear.panel(s, 0, 0.1, 5, SHADOW, 0.08)


def build(m):
    shell(m)
    facade(m)
    roofs(m)
    monitors(m)
