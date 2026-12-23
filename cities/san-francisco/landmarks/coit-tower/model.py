"""Coit Tower. Local measurements in metres. See source.json."""
from math import cos, sin, tau
from art import ashlar, glass, lit_stone, metal

PLACE = {'name': 'Coit Tower',
 'at': [-122.4058852, 37.8024571],
 'angle': 119.115,
 'group': 'attraction',
 'order': 4,
 'view': [0, 0, 28.2, 18.55, 54, -87],
 'detail': 54,
 'replace': [[[19.07, -11.21], [20.54, -4.93], [6.18, -1.47], [6.96, 1.37], [2.3, 2.4], [2.63, 3.84],
              [0.68, 4.44], [1.1, 6.23], [-1.5, 7.08], [-1.29, 7.82], [-5.47, 10.5], [-10.59, 11.18],
              [-12.5, 10.8], [-12.85, 9.89], [-15.69, 10.65], [-16.43, 7.87], [-17.9, 7.35],
              [-19.74, 4.06], [-20.54, 1.26], [-20.02, -3.09], [-19.28, -3.31], [-20.04, -6.21],
              [-17.15, -7.05], [-16.28, -8.78], [-13.19, -10.59], [-7.64, -11.11], [-5.99, -10.01],
              [-3.24, -10.79], [-2.47, -7.92], [3.96, -9.58], [4.55, -7.41]]]}


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    x, y = (-11, 1)
    m.column(x, y, -3, 10, 10, stone, 24)
    m.column(x, y, 7, 8.1, 43, stone, 24, 6.9)
    for i in range(12):
        a = tau * i / 12
        m.beam((x + 8 * cos(a), y + 8 * sin(a), 6), (x + 6.85 * cos(a), y + 6.85 * sin(a), 51), 0.64, stone, 6)
        m.column(x + 7.2 * cos(a), y + 7.2 * sin(a), 51, 1.18, 9, stone, 8)
    m.column(x, y, 50, 8.6, 1.2, stone, 24)
    m.column(x, y, 51, 5.8, 9, glass('596773'), 24)
    m.column(x, y, 60, 8.6, 3, stone, 24)
    m.column(x, y, 63, 7.9, 0.8, lit_stone('ffdfab'), 24)
    if m.detail:
        for z in range(11, 48, 6):
            m.column(x, y, z, 8.13 - (z - 7) * 0.028, 0.27, trim, 24)
