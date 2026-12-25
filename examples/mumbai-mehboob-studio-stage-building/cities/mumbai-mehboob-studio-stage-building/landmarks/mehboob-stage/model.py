"""Mehboob Studio, Stage 3. The studio yard is on the negative Y side."""

from art import glass, lit, metal, standing_seam, warm

W, D = 45.25, 43.48  # Machine-inferred footprint, main rectangle
X, Y = W / 2, D / 2
EAVE, RIDGE = 17.5, 22.5  # Estimates
BAY = W / 8

PLACE = dict(
    name="Mehboob Studio Stage 3",
    at=[72.82505275, 19.05263008],
    angle=98.17,
    view=[0, -5, 9, 18.55, 58, 292],
    replace=[[(-X, -Y), (X, -Y), (X, Y), (-11.44, Y), (-11.44, 24.73), (-X, 24.73)]],
    lot=dict(
        ground=[(-22.9, -23.2), (22.9, -23.2), (22.9, 22.0), (-11.2, 22.0), (-11.2, 25.0), (-22.9, 25.0)],
        surface="plaza",
    ),
)

WALL = "d3c0b8"
TRIM = "f2efe9"
DOOR = "b9b6b0"
RIB = "96938f"
STAIN = "55524f"
ROOF = standing_seam("596067")
FASCIA = metal("474d53")
KERB = "a9583f"


def shell(m):
    # Blind walls, with gables at the two ends of the ridge.
    m.quad((-X, -Y, 0), (X, -Y, 0), (X, -Y, EAVE), (-X, -Y, EAVE), WALL)
    m.quad((X, Y, 0), (-X, Y, 0), (-X, Y, EAVE), (X, Y, EAVE), WALL)
    for s in (-1, 1):
        x = s * X
        m.quad((x, -s * Y, 0), (x, s * Y, 0), (x, s * Y, EAVE), (x, -s * Y, EAVE), WALL)
        m.tri((x, -s * Y, EAVE), (x, s * Y, EAVE), (x, 0, RIDGE), WALL)


def roof(m):
    a, over = X + 0.45, Y + 0.7
    low = EAVE - 0.7 * (RIDGE - EAVE) / Y
    t = 0.32
    for s in (-1, 1):
        m.quad((-s * a, s * over, low + t), (-s * a, 0, RIDGE + t), (s * a, 0, RIDGE + t), (s * a, s * over, low + t), ROOF)
        m.quad((-s * a, s * over, low), (s * a, s * over, low), (s * a, 0, RIDGE), (-s * a, 0, RIDGE), FASCIA)
        m.quad((s * a, s * over, low), (-s * a, s * over, low), (-s * a, s * over, low + t), (s * a, s * over, low + t), FASCIA)
        for e in (-1, 1):
            p = [(e * a, s * over, low), (e * a, 0, RIDGE), (e * a, 0, RIDGE + t), (e * a, s * over, low + t)]
            m.quad(*(p if s * e < 0 else p[::-1]), FASCIA)
    m.box(0, 0, RIDGE + 0.2, 2 * a, 0.9, 0.3, FASCIA)
    if m.detail:
        # Lap lines between the roofing sheets.
        for s in (-1, 1):
            for k in (0.34, 0.67):
                y, z = s * over * k, RIDGE + t - (RIDGE - low) * k
                m.box(0, y, z - 0.02, 2 * a, 0.16, 0.08, FASCIA)


def pilasters(m):
    for i in range(9):
        x = -X + 0.4 + i * (W - 0.8) / 8
        # The middle one stops on the portal beam.
        z = 10.1 if i == 4 else 0
        m.box(x, -Y - 0.17, z, 0.75, 0.38, EAVE - 0.25 - z, TRIM)
        m.box(x, Y + 0.17, 0, 0.75, 0.38, EAVE - 0.25, TRIM)
    for s in (-1, 1):
        for i in range(1, 8):
            y = -Y + i * D / 8
            top = EAVE + (RIDGE - EAVE) * (1 - abs(y) / Y) - 0.3
            m.box(s * (X + 0.17), y, 0, 0.38, 0.75, top, TRIM)


def bar(m, a, b, half, y):
    """A flat raking member on the front wall."""
    (x, z), (u, v) = a, b
    if x > u:
        x, z, u, v = u, v, x, z
    f, k = y - 0.34, -Y
    m.quad((x, f, z - half), (u, f, v - half), (u, f, v + half), (x, f, z + half), TRIM)
    m.quad((x, f, z + half), (u, f, v + half), (u, k, v + half), (x, k, z + half), TRIM)
    m.quad((x, k, z - half), (u, k, v - half), (u, f, v - half), (x, f, z - half), TRIM)


def portal(m):
    m.box(0, -Y - 0.19, 8.6, 2 * BAY, 0.42, 1.5, TRIM)
    for s in (-1, 1):
        bar(m, (s * (BAY - 0.4), 10.4), (0, 14.9), 0.38, -Y)
    # Weathered canopy over the pair of tall sliding doors. The sign stays blank.
    m.box(0, -Y - 0.7, 5.75, 2 * BAY - 0.8, 1.4, 0.24, TRIM, top=STAIN)
    m.box(0, -Y - 0.06, 0.05, 5.9, 0.16, 5.35, DOOR)
    m.box(0, -Y - 0.16, 0.05, 0.12, 0.1, 5.3, STAIN)
    if m.detail:
        for i in range(20):
            x = -2.8 + i * 5.6 / 19
            m.box(x, -Y - 0.16, 0.1, 0.07, 0.06, 5.2, RIB, top=False, bottom=False)
        m.box(0, -Y - 0.2, 5.4, 6.4, 0.24, 0.16, FASCIA)
        m.box(0, -Y - 1.44, 5.8, 2.2, 0.06, 0.34, "d9d6cf")


def fittings(m):
    for i in range(1, 8):
        m.box(-X + (i + 0.5) * BAY, -Y - 0.03, 15.9, 0.6, 0.12, 0.7, glass("4a4442"))
    # Three working floodlights and the lamp under the canopy.
    for x, z in ((-X + 1.5 * BAY, 3.8), (0, 7.4), (X - 1.4 * BAY, 3.8)):
        m.box(x, -Y - 0.3, z, 0.5, 0.5, 0.35, lit("fff1d2"))
        m.light(x, -Y - 1.3, z, 7, "ffe2b0")
    m.box(0, -Y - 0.8, 5.6, 1.5, 0.3, 0.12, warm("ffe0a8"))
    if m.detail:
        for s in (-1, 1):
            m.box(s * (2.5 * BAY + 0.2), -Y - 0.1, 0, 3 * BAY - 0.5, 0.24, 0.22, KERB)
        for x in (-X + 1.0 * BAY + 0.9, X - 1.0 * BAY - 0.9):
            for z in (0.15, 1.1):
                m.box(x, -Y - 0.35, z, 0.95, 0.45, 0.85, "c9c7c0")
                m.box(x, -Y - 0.6, z + 0.12, 0.6, 0.06, 0.6, "6c6d6c")
        m.box(-BAY - 0.9, -Y - 0.12, 1.2, 0.6, 0.25, 0.7, "a8322a")
        for x in range(-3, 4):
            m.box(x * BAY + 1, Y + 0.03, 15.9, 0.6, 0.12, 0.7, glass("4a4442"))


def annex(m):
    # Small projection in the footprint's rear corner. Its height is an estimate.
    m.box(-17.03, Y + 1.5, 0, 11.18, 2.99, 8, WALL)
    m.box(-17.03, Y + 1.6, 8, 11.5, 3.3, 0.3, FASCIA)
    m.box(-17.03, Y + 3.03, 0, 1.4, 0.12, 2.5, RIB)
    for x in (-20.2, -13.8):
        m.box(x, Y + 3.03, 4.6, 1.5, 0.12, 1.3, warm("a8927a") if x < -15 else glass("4b565c"))


def build(m):
    shell(m)
    roof(m)
    pilasters(m)
    portal(m)
    fittings(m)
    annex(m)
