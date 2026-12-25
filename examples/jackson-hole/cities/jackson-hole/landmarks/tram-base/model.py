"""Jackson Hole Mountain Resort lower terminal. The cables rise toward negative X."""

import json
from pathlib import Path

from art import along, edges, glass, rectangle, warm

PLACE = dict(
    name="Jackson Hole Aerial Tram",
    at=[-110.82789364, 43.58754555],
    angle=-17,
    anchor=[15, 6, 24.52],  # Snow cap on the entrance tower
    view=[0, -1, 8, 19.07, 55, 58],
    replace=[
        [
            [-14, -12],
            [14, -12],
            [14, -10.5],
            [17.5, -10.5],
            [17.5, 8.5],
            [14, 8.5],
            [14, 10],
            [-14, 10],
        ]
    ],
    lot=dict(ground=[-15, -13, 20, 11], surface="plaza"),
)

STEEL = "364652"
TRIM = "566671"
CEDAR = "976349"
SNOW = "f4faff"
ICE = "cadce8"
STONE = "928878"

# Elevations relative to the origin. Each side starts at its first corner.
# Walk counterclockwise from the southwest corner in the rotated model frame.
GROUND = json.loads(Path(__file__).with_name("foundation.json").read_text())


def foundation(m, name, x, y, width, depth, top, tint):
    """Follow the grade along the footing and keep the floor above it level."""
    corners = rectangle(x, y, width, depth)
    ring = []
    for (a, b), heights in zip(edges(corners), GROUND[name], strict=True):
        if not m.detail:
            heights = heights[:1]
        for i, height in enumerate(heights):
            ring.append((*along(a, b, i / len(heights)), height))
    for a, b in edges(ring):
        m.quad(a, b, (*b[:2], top), (*a[:2], top), tint)
    m.cap([(u, v) for u, v, _ in ring], top, tint)


def hall(m):
    foundation(m, "hall", 0, -1, 28, 22, 6, STONE)
    m.box(0, -1, 6, 29, 22.6, 0.55, STEEL)
    m.box(4, -1, 6.55, 19, 21.8, 10.4, CEDAR)
    m.box(0, -1, 16.7, 28, 22, 1.1, STEEL)
    for s in (-1, 1):
        y = -1 + s * 11
        for i in range(9):
            x = -12 + i * 3
            m.box(
                x,
                y + s * 0.06,
                1.05,
                2.55,
                0.15,
                4.35,
                warm("bdcbd1") if i in (1, 4, 5, 7) else glass("526a7a"),
            )
            if i >= 3:
                m.box(
                    x,
                    y + s * 0.06,
                    8,
                    2.77,
                    0.18,
                    7.65,
                    warm("a3bdca") if i in (4, 7) else glass("567a91"),
                )
        for i in range(10):
            x = -13.5 + i * 3
            m.box(x, y + s * 0.23, 6.55, 0.28, 0.44, 10.25, STEEL)
        for z in [10.7, 13.5]:
            m.box(4, y + s * 0.18, z, 18.4, 0.17, 0.18, TRIM)
        if m.detail:
            for i in range(9):
                x = -12 + i * 3
                m.box(x, y + s * 0.17, 1, 0.15, 0.19, 4.5, TRIM)
            for i in range(3):
                for d in (-1, 1):
                    m.beam(
                        (-12 + 3 * i - 1.45 * d, y, 6.6), (-12 + 3 * i + 1.45 * d, y, 16.7), 0.105, TRIM
                    )


def roof(m):
    # The crown is highest near the uphill end. A pale edge separates snow from fascia.
    profile = [(-14.8, 20.3), (-11, 21.65), (-8, 22), (-5, 21.8), (13, 17.8)]
    for (x, z), (u, v) in zip(profile, profile[1:]):
        for y in (-12.45, 10.45):
            m.quad((x, y, 17.1), (u, y, 17.1), (u, y, v), (x, y, z), TRIM)
        for y in (-12.7, 10.7):
            m.quad((x, y, z), (u, y, v), (u, y, v + 0.55), (x, y, z + 0.55), ICE)
        m.quad(
            (x, -12.7, z + 0.55), (u, -12.7, v + 0.55), (u, 10.7, v + 0.55), (x, 10.7, z + 0.55), SNOW
        )
    for x, z in [profile[0], profile[-1]]:
        m.box(x, -1, 17, 0.22, 23.4, z - 17 + 0.55, STEEL, top=SNOW)


def village_entrance(m):
    foundation(m, "wing", 15, -1, 5, 19, 11.7, CEDAR)
    m.box(15, -1, 11.7, 5.8, 19.8, 0.6, STEEL, top=SNOW)
    for i in range(6):
        m.box(
            17.56, -8.6 + i * 2.7, -1.21, 0.14, 2.4, 10.41, glass("486577") if i % 3 else warm("a7bbae")
        )
    foundation(m, "tower", 15, 6, 4.4, 5.6, 23.8, "8c5941")
    m.box(15, 6, 23.8, 5.2, 6.4, 0.72, STEEL, top=SNOW)
    for i in range(3):
        m.box(17.25, 4.6 + i * 1.4, 15, 0.18, 0.75, 7.4, warm("e6ceac") if i == 1 else glass("567689"))
    m.box(18, -2, 5.4, 3, 14, 0.45, STEEL, top=SNOW)
    for post, y in [("south", -8), ("middle", -2), ("north", 4)]:
        foundation(m, post, 19, y, 0.25, 0.25, 5.4, TRIM)
    if m.detail:
        for j in range(6):
            for z in (1.25, 5.25):
                m.box(17.68, -8.6 + j * 2.7, z, 0.16, 2.45, 0.23, TRIM)


def portals(m):
    for y in [-6, 4]:
        m.box(-5.7, y, 6.6, 0.2, 7.5, 9.8, "202d39")
        for s in [-1, 1]:
            m.box(-10, y + s * 3.6, 6.55, 9, 0.45, 1, TRIM)
            m.beam((-14, y + s * 1.3, 15.5), (-46, y + s * 1.3, 21.5), 0.065, STEEL)
        m.box(-10, y, 15.4, 10, 3.6, 0.4, STEEL)
    m.box(-13.9, -1, 6.55, 0.7, 1, 10.2, STEEL)


def cabin(m):
    x, y = -19, -6
    m.box(x, y, 7.7, 7, 4.4, 0.42, STEEL)
    m.box(x, y, 8.12, 7.5, 4.75, 1.28, "c32622")
    m.box(x, y, 9.4, 7.45, 4.68, 1.84, glass("304858"))
    m.box(x, y, 11.24, 7.55, 4.8, 0.43, "e03528", top="b9c7ce")
    for side in [-1, 1]:
        if m.detail:
            for k in range(5):
                m.box(x - 3.68 + k * 1.84, y + side * 2.34, 9.4, 0.12, 0.12, 1.84, "ce2921")
            for k in [-1, 0, 1]:
                m.box(x + side * 3.72, y + k * 2.28, 9.4, 0.14, 0.14, 1.84, "d53a28")
        m.beam((x + side * 2, y, 11.65), (x, y, 16.4), 0.18, STEEL)
    m.box(x, y, 16.25, 3, 3.4, 0.4, STEEL)
    for side in [-1, 1]:
        m.box(x, y + side * 2.41, 8.97, 7.49, 0.09, 0.15, "f1c299")
        m.box(x + side * 3.78, y, 8.97, 0.08, 4.75, 0.15, "f1c299")
        for k in [-1, 1]:
            m.box(x + side * 3.78, y + k * 1.85, 8.43, 0.12, 0.32, 0.19, warm("fff0d7"))
            m.box(
                x + side * 3.77,
                y + k * 1.1,
                9.53,
                0.1,
                1.94,
                1.54,
                warm("7497af") if k == 1 else glass("46647b"),
            )
        m.box(x, y + side * 2.39, 9.55, 1.62, 0.09, 1.5, warm("889dae"))


def uphill_facade(m):
    for side in [-1, 1]:
        m.box(-14.8, -1 + side * 10.8, 5.7, 0.56, 0.56, 14.55, STEEL)
    for j in range(9):
        m.box(
            -14.96, -11 + j * 2.5, 17.55, 0.18, 2.21, 2.21, glass("486178") if j % 4 else warm("a2b4c3")
        )
    for y0 in [-9.3, -2.7, 0.7, 7.3]:
        m.box(-14.35, y0, 6.8, 0.35, 0.35, 10.2, TRIM)
        m.box(-14.35, y0, 14.6, 0.5, 0.5, 0.45, warm("fff2d9"))
    for y0 in [-9, -4, 2, 7]:
        m.box(-14.05, y0, 1, 0.2, 3.8, 3.8, glass("546e85"))
    if m.detail:
        for i in range(12):
            m.box(-14.6, -1.9 + i * 0.17, 6.6, 0.12, 0.07, 1.2, TRIM)
        for i in range(5):
            m.box(-14.2, -10.8 + i * 5, 16.3, 0.25, 0.6, 0.32, warm("ffdfb3"))
        for i in range(8):
            m.box(13.25 + i * 0.5, 3.12, 2, 0.14, 0.2, 19, "ae7855")


def build(m):
    hall(m)
    roof(m)
    village_entrance(m)
    portals(m)
    cabin(m)
    uphill_facade(m)
